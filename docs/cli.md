# CLI reference

```
ft <command> [args]
```

| Command | Purpose |
|---|---|
| `ft serve` | Start the API server (OpenAI `/v1/*`, Anthropic `/v1/messages`, Responses) |
| `ft info` | Forecast a model's GPU memory for a serve configuration, without loading it |
| `ft shell` | Chat with a server in the terminal |
| `ft ctl` | Query and manage a running server over HTTP |
| `ft launch` | Configure and launch a coding agent against a server |
| `ft checkpoint` | Convert an HF checkpoint to the FTW fast-load format |
| `ft bench bw` | Benchmark CPU vs PCIe bandwidth to calibrate hybrid MoE decode |
| `ft bench serve` | Benchmark prefill / decode speed of a running server through its API |

`ft --version` prints the installed version (torch-free; nightly wheels carry a
`+g<sha>` build stamp, tagged releases a bare version). Every command supports
`--help`.

## ft serve

```bash
ft serve --model <path-or-hf-id> [options]
```

`--model` is the only required flag — dtype, attention backend, MoE backend,
MoE cache size, KV capacity, CUDA-graph sizes and the tool-call/reasoning
parsers all resolve automatically from the checkpoint and the GPU.

### Model

| Flag | Default | Meaning |
|---|---|---|
| `--model-path`, `--model` | required | Local dir, HF repo id, a `.gguf` file, or an FTW dir (auto-detected) |
| `--served-model-name` | basename of `--model` | Model id reported by `/v1/models` |
| `--hf-overrides` | — | JSON object applied to the checkpoint's config as vLLM's `--hf-overrides`: a nested config section updates key by key, any other value is replaced whole. A YaRN `rope_parameters` override serves `original_max_position_embeddings * factor` positions |

### Server & runtime

| Flag | Default | Meaning |
|---|---|---|
| `--host` | 127.0.0.1 | Bind address |
| `--port` | 1919 | Bind port |
| `--api-key` | `$FREETOKEN_API_KEY`, else off | Require the key on every route except `/health`, as `Authorization: Bearer <key>` or `x-api-key: <key>`; other requests get a 401 |
| `--dist-port` | `--port` + 1 | Internal TP rendezvous port (loopback-only regardless of `--host`) |
| `--ssl-certfile` | disabled | PEM certificate chain for HTTPS; requires `--ssl-keyfile` |
| `--ssl-keyfile` | disabled | PEM private key for HTTPS; requires `--ssl-certfile` |
| `--launch-nonce` | unset | Optional non-secret local-supervisor correlation token, echoed only by loopback `/v1/runtime/identity` (which also requires `--api-key` when set) |
| `--gpu` | GPU 0 | GPU to run on: a UUID from `nvidia-smi -L` or an `nvidia-smi` index; see [below](#choosing-a-gpu) |
| `--max-running-requests` | 4 | Max concurrently running requests |
| `--max-output-tokens` | 32768 | Default output budget for requests that omit one |
| `--ladder-step-size` | 32768 | KV tokens per automatic ladder rung; with `--enable-kv-ladder`, startup KV is at least twice this value |
| `--max-seq-len-override` | from checkpoint | Max sequence length |
| `--max-prefill-length` | 8192 | Chunked-prefill chunk size in tokens; with offloaded experts see [performance/prefill.md](performance/prefill.md) |
| `--cuda-graph-max-bs`, `--graph` | = max running requests | Max batch size captured as CUDA graphs |
| `--decode-log-interval` | 40 | Scheduler status line every N decode steps |

To serve HTTPS directly, provide the certificate and private key together:

```bash
ft serve --model ... --host 0.0.0.0 \
  --ssl-certfile /etc/ssl/example/fullchain.pem \
  --ssl-keyfile /etc/ssl/example/privkey.pem
```

### Choosing a GPU

For example, a machine with an RTX 5090 and an RTX 3060 Ti:

```console
$ nvidia-smi -L
GPU 0: NVIDIA GeForce RTX 3060 Ti (UUID: GPU-2f3a9b1c-8d7e-4a05-b6c1-0e5f9a3d7b42)
GPU 1: NVIDIA GeForce RTX 5090 (UUID: GPU-9e8d7c6b-5a49-4f13-8207-c1b0a4e6d3f5)
```

```bash
ft serve --model ... --gpu 1             # by nvidia-smi index -- the 5090
ft serve --model ... --gpu GPU-9e8d7c6b  # the same card by UUID (a unique prefix is enough)
```

### KV cache & memory

| Flag | Default | Meaning |
|---|---|---|
| `--memory-ratio` | 0.9 | Fraction of free VRAM the engine may use (weights + MoE cache + KV) |
| `--vram-reserve-mb` | 0 | VRAM (MiB) left free for the rest of the machine at the largest prefill: startup runs one max-length chunk and shrinks the MoE expert cache until the reserve stays free; 0 skips the check |
| `--skip-preflight` | off | Load the weights even when the pre-load memory forecast says the configuration cannot fit; see [ft info](#ft-info) |
| `--num-pages` / `--num-tokens` | auto | KV capacity override in pages / tokens (mutually exclusive; auto sizes from VRAM left after weights and MoE cache) |
| `--embed-weights` | gpu | Where the input token embedding tables live. `host` pins them in host RAM as they load (they never occupy VRAM) and each lookup reads its rows over PCIe, so their VRAM goes to the expert cache and KV (2.37 GiB on Qwen3.8-27B). Decode reads one row per token, so speed is unchanged. A table tied to the LM head stays on the GPU; a model whose only table is tied is refused. `ft info` suggests it; Gemma-4 E2B / E4B's per-layer table is the one that moves, the way those models fit an 8 GB GPU |
| `--online-quant` | fp8 | Convert the layers that the checkpoint stores in bf16 at load. `fp8` quantizes the bf16 linears (≥1024 outputs, untied lm_head) to fp8 with one scale per row, same as `--quant-backend linear.none=fp8`: faster decode, more KV, slightly different outputs. `df11` compresses the Linear layers and input embedding tables losslessly to about 11 bits per weight and decodes them bit-for-bit on use: about 30% less VRAM for those weights, at the cost of a decode per use. Layers the checkpoint quantizes, the LM head, a table tied to it, vision encoders and layers whose weight the model reads directly are left as they are, and so are tables under TP > 1; refused when no layer qualifies. `none` keeps bf16. The fp8 default steps aside when `--quant-backend` has a `linear` or `linear.none` entry or `--online-quant-modules` is given (next-speed only) |
| `--online-quant-modules` | all | Limit `--online-quant` to these modules: comma-separated checkpoint module names or glob patterns, e.g. `model.layers.*.self_attn,model.embed_tokens` (`model.language_model.layers.*` where the checkpoint nests the text model); a name also covers the modules under it, and one that selects no convertible layer is refused. A fused layer (`qkv_proj`) must be covered in all of its checkpoint parts |
| `--page-size` | 1 | KV page size; DSV4 forces 128, the TRTLLM backend needs 16/32/64, SWA models require 1 |
| `--dense-offload-layers` | 0 | `N` or `auto`: dense models keep N decoder layers in pinned host RAM and stream them over PCIe every forward; the freed VRAM goes to the KV cache. `auto` offloads the fewest layers that reach `--kv-reserve-tokens`. Costs decode speed (each offloaded layer crosses PCIe once per token); long prefills hide most of the copies. Single GPU, dense models only |
| `--embed-device` | gpu | Deprecated alias: `cpu` is `--embed-weights host` (logs a warning), `gpu` the default |
| `--cache-type` | radix | `radix` (prefix reuse; SWA/GDN-aware variants picked automatically) or `naive` |
| `--attention-backend`, `--attn` | auto | `trtllm`/`fi`/`fa`/`triton`/`dsv4_sparse`/`dsa`; `prefill,decode` pair allowed; auto picks per model + GPU |
| `--kv-cache-dtype` | auto | How K and V are stored. `auto` (alias `bf16`) keeps the compute dtype. `fp8_per_token_head` (e4m3, alias `fp8`) and `int8_per_token_head` store 8 bits per element plus one fp32 scale per token and head (two per MLA latent row, for ckv and kpe), about half the KV memory; `nvfp4` stores e2m1 values plus one e4m3 scale per 16 channels, about 0.28x (see [NVFP4 KV cache](#nvfp4-kv-cache)); see [Quantized KV cache](#quantized-kv-cache). The `triton`, `qsa_sparse`, `m3_sparse` and `dsa` backends read them; `auto` picks one of these. They need `--dtype bfloat16` and no tensor parallelism. An `mtp` draft stores its KV in the same format. DeepSeek-V4 stores only `fp8_ds_mla` (window and compressed KV as e4m3 with one ue8m0 scale per 64 channels and bf16 rope, 584 B per row; indexer keys as MXFP4, 68 B) and DeepSeek-V4.1 only `nvfp4_ds_mla` (window KV as MXFP8, compressed KV as NVFP4, indexer keys as MXFP4); the names follow vLLM, and `auto` picks them on those models |
| `--indexer-kv-dtype` | auto | Storage dtype of the sparse-attention indexer key cache: `auto` (compute dtype), `bfloat16` (or `bf16`) or `fp8` |
| `--mamba-ssm-cache-dtype` | `$FREETOKEN_MAMBA_SSM_DTYPE`, else float32 | Storage dtype of the linear-attention (GDN / KDA) recurrent (SSM) state: `float32`, `bfloat16` or `float16`; the conv state stays in `--dtype`. The checkpoint's `mamba_ssm_dtype` is not read. The 16-bit dtypes halve the state memory and its decode traffic, at some precision cost on long outputs. `fp32`, `bf16` and `fp16` are accepted too |

### Quantized KV cache

`ft serve --kv-cache-dtype fp8` (the same as `fp8_per_token_head`) halves the bytes per
cached token (8-bit codes instead of 16), so a card that held N tokens holds close to 2N.
Each `(token, kv head)` row keeps its own fp32 scale, which costs ~3% back at
`head_dim=128`. `int8_per_token_head` has the same layout with int8 codes. Requirements
and trade-offs:

- Needs an attention backend that decodes the codes: **triton** for plain paged and
  hybrid-SWA pools, **qsa_sparse**, **m3_sparse** and **dsa** for the sparse ones.
  `--attn auto` selects it and an explicit `fi`/`fa`/`trtllm` is refused.
- Works on the plain paged, hybrid-SWA, QSA sparse (Qwen3.8-Flash-Next), MiniMax-M3
  block-sparse and MLA/DSA KV pools. On QSA the block-selection index keys follow
  `--indexer-kv-dtype`, and on DSA the index-key and tail tiers stay 16-bit; only the
  selected K/V or latent rows are read back as codes. DeepSeek-V4 / V4.1 store their own `fp8_ds_mla` / `nvfp4_ds_mla`
  layouts instead.
- Needs `--dtype bfloat16` and `--tp 1`.
- Accuracy is checkpoint-dependent. Expect it to matter most on long contexts and on
  models with outlier key channels; keep `auto` when a run must be bit-reproducible.
- `ft ctl stats` / `/v1/cache/status` report the smaller `kv_bytes_per_token`, and
  `ft ctl cache --kv N` moves the same (now cheaper) pool.

### MoE offload

See [models.md](models.md#moe-strategies) for what each strategy does, [performance/prefill.md](performance/prefill.md) for prefill speed, and [performance/decode.md](performance/decode.md) for decode speed.

| Flag | Default | Meaning |
|---|---|---|
| `--moe-strategy` | auto | `fused`/`offload`/`cpu`/`hybrid`; auto → offload; fused on unified-memory GPUs (GB10), see [models.md](models.md#unified-memory-gpus-gb10--dgx-spark). `--moe-backend` is the deprecated old spelling |
| `--quant-backend` | auto | Kernel per quantized layer type, `layer[.kind]=name` entries: `linear=marlin,moe=b12x` or `moe.nvfp4=triton`. A layer-level entry applies to every kind whose table lists the name |
| `--nvfp4-backend` | — | Deprecated: stands in for `--quant-backend moe.nvfp4=<marlin\|b12x\|triton>` (`flashinfer` means b12x); cannot be combined with `--quant-backend` |
| `--moe-cache-size` / `--moe-cache-rate` / `--moe-cache-mem` / `--moe-cache-auto` | auto | GPU expert-cache size as slots / fraction of all experts / memory such as `12GiB` / sized from free VRAM (mutually exclusive; auto is enabled by default for offload-family strategies) |
| `--moe-cache-scope` | unified | `unified`: one LRU pool of slots per expert quant (quant type and bank layout), so all MoE layers share one pool when they share a quant format; `per-layer`: each layer has its own pool. `per-layer` does not combine with `--moe-strategy cpu` or `--moe-cpu-layers` |
| `--moe-cache-split` | equal | How the pools share the slots: `equal` (in proportion to their layer counts), or `profile:<path>`: every pool keeps `top_k` slots and the rest go to the most used experts in the profile's per-layer expert counts. With `offload`, a pool smaller than the expert count lowers `--max-running-requests` to its slots / top_k |
| `--kv-reserve-tokens` | 8192 | KV token floor reserved before `--moe-cache-auto` fills experts |
| `--kv-reserve-share` | 0.1 | Share of the cache budget `--moe-cache-auto` keeps for KV, capped at the model context; 0 gives the experts everything but `--kv-reserve-tokens` |
| `--enable-kv-ladder` | off | With `--moe-cache-auto --max-running-requests 1`: start KV at 2x `--ladder-step-size`, then grow in one-step rungs before requests that could reach the current bound; MoE slots shrink to keep the same VRAM budget, up to the model context limit |
| `--moe-cpu-threads` | physical cores - 2, fewer under a cgroup CPU quota | CPU worker threads for the cpu/hybrid executor (auto leaves one core to the engine thread and one to the GPU handshake coordinator) |
| `--moe-cpu-layers` | all on GPU | With `offload`/`hybrid`: which MoE layers decode on CPU (`3,7,11`, a count, a fraction, or `auto`). `auto` is for hosts that cap CUDA pinned memory (Windows/WSL): it pins layers from the middle out until CUDA refuses one and OS-locks the rest (`FREETOKEN_PIN_BUDGET_GB` and FTW checkpoints lock from a size estimate instead), see [models.md](models.md#hosts-that-cap-pinned-memory-wsl); every value needs an expert format the CPU executor serves (bf16, fp8_block, mxfp8, nvfp4, mxfp4, GGUF on x86 CPUs, except gpt-oss GGUF files whose per-expert biases decode on the GPU only) |
| `--moe-hybrid-max-fetch` | auto | With `hybrid`: max experts fetched over PCIe per layer per step; rest computed on CPU |
| `--moe-locked-fetch` | auto | With `hybrid` and locked layers: share of a locked layer's misses fetched per step into its GPU slots through pinned staging. Auto takes p / (2p + c) from the `ft bench bw` row of the layer's kind (at most 1 per step without a row); 0 = locked layers decode on CPU only |
| `--moe-locked-max-fetch` | 8 | Most experts a locked layer fetches per step; sizes the staging (that many rows of the widest expert, per bank) |
| `--moe-collect-stats` | off | Log decode MoE stats with each decode log line: hit rate, and per layer-step the misses, experts fetched and experts computed on CPU, for pinned, locked and CPU-only layers; every 256 decode steps also the worst layers and a routing oracle bound |
| `--disable-moe-prefill-hit-d2d` | hit-D2D on | Stream all of a prefill's experts over PCIe instead of copying the cache-resident ones device-side (the split needs CUDA >= 13 or HIP batch copies). `--moe-prefill-hit-d2d` (upstream's opt-in) is still accepted as a no-op |
| `--disable-moe-prefill-overlap` | overlap on | Disable the two-buffer prefill copy overlap |

### Speculative decoding

A draft proposes tokens per request and the target verifies them, so greedy output matches plain
decoding up to bf16 ties. With a speculative algorithm, `--max-running-requests` defaults to 1
(the fastest single request and the most context).

| Flag | Default | Meaning |
|---|---|---|
| `--speculative-algorithm`, `--spec-algo` | off | Draft method. `mtp` drafts with the checkpoint's multi-token-prediction layer: Qwen3.5 / Qwen3.6 HF or GGUF checkpoints, Qwen3.8-Flash-Next HF or GGUF, and Qwen4-35B-A3B HF; Gemma-4 (dense, E2B / E4B and MoE) keeps no draft in the target file and drafts from an `mtp-*.gguf` assistant sidecar (architecture `gemma4-assistant`) given with `--speculative-draft-model-path` / `--spec-draft-model`. `dflash` drafts a block of tokens per step with a DFlash 2 draft checkpoint over the target's layer outputs, for the Qwen3.5 / Qwen3.6 / Qwen3.8 family, Qwen3.8-Flash-Next and Qwen4-35B-A3B: `incoai/Qwen3.8-27B-DFlash2` for Qwen3.8-27B, `incoai/Qwen3.6-35B-A3B-DFlash2` for Qwen3.6-35B-A3B, `incoai/Qwen3.8-Flash-Next-DFlash2` for Qwen3.8-Flash-Next (or its GGUF release, `incoai/Qwen3.8-Flash-Next-DFlash2-GGUF`, as BF16, Q4_K_M, Q5_K_M, Q6_K or Q8_0), `RadixArk/Qwen4-35B-A3B-Dflash2` for Qwen4-35B-A3B. `dspark` drafts a block of tokens per step with the DSpark draft Inkling 2 Mini ships in its checkpoint (`mtp.safetensors`) |
| `--speculative-num-steps`, `--spec-num-steps` | the method's default (3 for `mtp`, the draft's `block_size` - 1 for `dflash` and `dspark`) | Draft tokens per decode step, 1 to 8 for `mtp`; 1 to the draft's `block_size` - 1 for `dflash` and `dspark` |
| `--speculative-draft-model-path`, `--spec-draft-model` | the target checkpoint | Where the draft weights load from. A Qwen3.8-Flash-Next target also takes a Strata MTP pack (a GGUF that keeps the checkpoint's `mtp.*` tensors under their HF names); a `qwen4exp` GGUF target (Qwen3.8-Flash-Next, Qwen4-35B-A3B) drafts from its own `nextn` block (unsloth's Qwen4-35B-A3B files keep one), or from a Strata pack or an `mtp-*.gguf` sidecar of the same model (ggml-org's Qwen4-35B-A3B release) given here; a Qwen3.5 / Qwen3.6 GGUF target drafts from its own `nextn` MTP block (the block llama.cpp keeps after the last decoder layer), or from an `mtp-*.gguf` sidecar of the same model (unsloth's `MTP/` releases) given here; for `mtp`, a separate checkpoint folder is an HF-target option, read with the target's quantization config, and a GGUF target refuses a folder draft. `dflash` requires it: the DFlash 2 draft checkpoint (bf16 safetensors with its `config.json`, or a local `.gguf` from `incoai/Qwen3.8-Flash-Next-DFlash2-GGUF`, served natively at its BF16, Q4_K_M, Q5_K_M, Q6_K or Q8_0 types), whose `target_layer_ids`, hidden size and vocabulary must match the target (`num_target_layers` too, when the checkpoint records it). `dspark` reads `mtp.safetensors` from the target checkpoint, or from the directory or Hub repo given here |
| `--speculative-token-map`, `--spec-token-map` | off | `mtp` only. A file of distinct little-endian int32 token ids (`python scripts/make_token_map.py MODEL` writes one): the draft computes its logits over those LM head rows alone, from a copy made at startup whose size is logged. That VRAM comes out of the expert cache when `--moe-cache-auto` sizes it (the default for hybrid and offload without a cache size), and out of the KV cache otherwise. The target still verifies over the whole vocabulary, so the output distribution does not depend on the file, only the acceptance rate does. A tied or block-FP8 LM head is refused |

Speculative decoding needs `--tp 1` and runs without overlap scheduling; a target with sliding-window KV is served only by the Gemma-4 assistant, which reads the target's cache through a read-only view, and by `dspark`; every other target with sliding-window KV is refused at startup, and so is every target with DSV4 window-tier KV. The Gemma-4 assistant keeps no KV of its own: it reads the target's cache, so it adds nothing to the KV budget and its weights cost about 149 MiB for the E4B draft, about 425-428 MiB for the 12b and 26B-A4B Q8_0 ones. `mtp` refuses an FTW checkpoint as the draft source, since FTW drops the `mtp.*` tensors, and a Qwen3.5 / Qwen3.6 GGUF converted without its MTP layer (llama.cpp `--no-mtp`) when no `mtp-*.gguf` sidecar is given: such a trunk has no draft of its own to read, while a `--no-mtp` trunk plus a sidecar works (the trunk config's shapes, the sidecar's weights). Speculative decoding does not combine with `--prefill-layer-major`.

On a Qwen3.8-Flash-Next or Qwen4 target, `dflash` hands the draft each tapped layer's residual streams the way the released drafts were trained: averaged for Qwen3.8-Flash-Next, merged by the next layer's attention mix for Qwen4. The draft checkpoint does not record this, so the target's model decides; a `qwen4exp` GGUF target counts as Qwen4 when its `tokenizer.ggml.pre` is `qwen4` (llama.cpp's name for the Qwen4 vocabulary; Qwen3.8-Flash-Next files carry `qwen35`). Set `FREETOKEN_DFLASH_TAP_VIA_ATTN_MIX` to `1` (attention mix) or `0` (average) for a draft trained the other way; the wrong choice lowers the acceptance rate, not the output.

`dspark` keeps the draft's context K/V as extra layers of the target's KV pool, its local layers in the sliding-window group and its global layer in the full group, so they share the target's slots, frees and prefix-cache resume points; they take the target's `--kv-cache-dtype` (with `fp8_per_token_head`, GSM8K acceptance stays at 3.5 tokens per step). On Inkling 2 Mini that adds 3 layers to the target's 48 (8 KiB per window token, 4 KiB per full token in bf16).

`dflash` keeps the draft's context in a per-request ring of the draft's sliding window (2048 positions for the released drafts) and, on a hybrid GDN target, in a window on the GDN state slots, so a prefix-cache hit restores it with the GDN snapshot; the window adds `(window + 64) x hidden` activation-dtype bytes to every GDN slot (`/v1/cache/status` counts them). A target without GDN layers needs `--cache-type naive`. DFlash v1 drafts are refused, and so is a quantized safetensors draft: the GGUF release is the quantized path. A quantized GGUF draft loads its linear weights at the file's own ggml types (Q4_K_M, Q5_K_M, Q6_K or Q8_0) and dequantizes only the selector codebooks and the K/V context copy; a BF16/F16/F32 GGUF loads floats throughout. With sampling, the drafts are drawn from the draft's own distribution over its top-16 candidates and verified by rejection sampling against the target's distribution, so the output distribution is the target's.

### API behaviour

| Flag | Default | Meaning |
|---|---|---|
| `--sampling-defaults` | model | Fill unspecified sampling params from the checkpoint's `generation_config.json` (`none` = framework defaults) |
| `--tool-call-parser` | auto | Tool-call format; auto-inferred from the model family |
| `--reasoning-parser` | auto | Splits chain-of-thought into `reasoning_content`; auto-inferred; `off` disables |
| `--enable-cache-report` | off | Report prefix-cache hits in each response's usage block |
| `--enable-metrics-report` | off | Serve a per-request `metrics` object next to usage ([below](#per-request-performance-metrics)) |
| `--[no-]enable-timings-report` | on | Attach a llama.cpp-shaped per-request `timings` object to responses |
| `--anthropic-inline-system` | auto | Placement of late Anthropic system instructions: `auto`, `preserve`, or `fold` |

Every chat completion, completion and Responses response also carries a llama.cpp-shaped
`timings` object next to `usage` (`cache_n`, `prompt_n`, `prompt_ms`, `prompt_per_token_ms`,
`prompt_per_second`, `predicted_n`, `predicted_ms`, `predicted_per_token_ms`,
`predicted_per_second`, plus `queue_ms` as a FreeToken extension and `draft_n` /
`draft_n_accepted` under speculative decoding, `mtp` and `dflash` alike), so frontends like
llama-swap and Open Web UI show per-request prefill/decode rates. All spans are measured in
the scheduler: `queue_ms` covers admission to the first prefill chunk, `prompt_ms` the first
chunk to the first sampled token (chunk gaps included), `predicted_ms` the first to the last
committed token; `prompt_n` counts only the evaluated tokens and the decode rates divide by
`predicted_n - 1`, as in llama.cpp. Values are not rounded. On streams the object rides the
final chunk (the usage chunk when one is asked for, else the finish chunk; on `/v1/responses`
the `response.completed` / `response.incomplete` event's data); a multi-prompt or `n > 1`
`/v1/completions` request reports the first prompt's first choice, as llama.cpp does.
`/v1/messages` never carries it (llama.cpp emits no timings there either).

A streaming chat completion, completion or Responses request may set the llama.cpp top-level
body field `"timings_per_token": true` to carry the block with growing values on every chunk
that follows an ack: text and reasoning deltas, tool-argument fragments, and the finish chunk
(or the usage chunk with `include_usage`). With `--no-enable-timings-report` the field is ignored.

It is on by default (upstream FreeToken defaults it off); `--no-enable-timings-report` drops it.
`cache_n` reveals the prefix-cache hit whatever `--enable-cache-report` says, which controls
only `usage.prompt_tokens_details.cached_tokens`.

### Per-request performance metrics

`--enable-metrics-report` adds a `metrics` object to each response on `/v1/chat/completions`,
`/v1/messages` and `/v1/responses`. It is not part of any of those protocols, which is why it is
off by default; clients that do not read it are unaffected.

```json
{
  "usage": { "prompt_tokens": 8192, "completion_tokens": 256, "total_tokens": 8448 },
  "metrics": {
    "ttft_ms": 320.5,
    "prefill_tokens": 2048,
    "cached_prompt_tokens": 6144,
    "prefill_time_ms": 410.0,
    "prefill_tokens_per_second": 4995.12,
    "decode_tokens": 256,
    "decode_time_ms": 5120.8,
    "decode_tokens_per_second": 49.8,
    "total_time_ms": 5480.2
  }
}
```

| Field | Meaning |
| --- | --- |
| `ttft_ms` | Time to the first generated token, from the point the request entered the generation path |
| `prefill_tokens` | Prompt tokens actually forwarded: `prompt_tokens - cached_prompt_tokens` |
| `cached_prompt_tokens` | Prompt tokens served from the prefix cache instead of recomputed |
| `prefill_time_ms` | The scheduler's own prefill span: admission to the token sampled off the last prefill chunk |
| `prefill_tokens_per_second` | `prefill_tokens / prefill_time_ms` |
| `decode_tokens` | Generated tokens (same as `usage.completion_tokens`) |
| `decode_time_ms` | First generated token to the last |
| `decode_tokens_per_second` | `(decode_tokens - 1) / decode_time_ms`; the first token comes out of prefill, so it spans no decode interval |
| `total_time_ms` | Request latency up to the terminal engine reply, excluding HTTP framing |

Reading the numbers:

- `prefill_time_ms` is measured inside the scheduler, which is the point of the flag: a client
  timing SSE frames cannot see when prefill starts or ends. The others are measured at the API
  layer and carry the same IPC hops a client's own timestamps would.
- `ttft_ms` is larger than `prefill_time_ms` by the time the request spent queued before
  admission. Under load that gap is the queue, not the model.
- Every span is **this request's share of shared work**. Its prefill chunk is co-scheduled with
  other prompts and its decode steps are batched with other requests, so the throughputs
  describe this request under that load, not isolated engine benchmarks. For those,
  send one request at a time.
- `cached_prompt_tokens` here always reports the real prefix-cache hit, whether or not
  `--enable-cache-report` is set; that flag governs the billing fields in `usage`. Without it
  `prefill_tokens_per_second` would be computed over tokens that were never forwarded.

Streaming responses carry `metrics` on the same final message as usage, so the request has to ask
for usage too: `stream_options: {"include_usage": true}` on `/v1/chat/completions`. On
`/v1/messages` it rides `message_delta`; on `/v1/responses`, `response.completed`.
`/v1/completions` does not serve `metrics`: it does not go through the shared generation core.

`timings.prompt_ms` and `metrics.prefill_time_ms` are both scheduler spans from the first prefill
chunk to the first sampled token, so they agree closely; `timings.queue_ms` is the wait before it.
`metrics.ttft_ms` and the `metrics` decode spans are taken at the API layer and include queueing
and IPC hops.

### Image input

Experimental. Needs a checkpoint whose family registers a vision encoder ([models.md](models.md#image-input) lists them and how each one
maps the flags below); a request carrying images is rejected otherwise. Images are accepted on all three protocols (OpenAI `image_url`,
Anthropic `image` blocks, Responses `input_image`) as an http(s) URL or base64. Images inside a tool
result (an Anthropic `tool_result` block from Claude Code's Read, a Responses `function_call_output`
from Codex's view_image) are moved to the user turn that follows the tool message, as vLLM does,
because chat templates render tool messages as plain text.
`GET /v1/stats` reports what the server accepts as `model.input_modalities` (`["text"]` or `["text", "image"]`),
so a client can gate its attachment controls without reading the checkpoint config.

| Flag | Default | Meaning |
| --- | --- | --- |
| `--text-model-only` | off | Serve a multimodal checkpoint text-only: no encoder tower is built (its VRAM goes to the KV/expert pools) and every multimodal input is rejected. Same as `--mm-disable` with every encoder kind |
| `--mm-disable` | none | Encoder towers to leave unbuilt (`vision`, `audio`); every input they would serve is rejected |
| `--mmproj` | found next to the model | GGUF models only: the llama.cpp vision tower file (`mmproj-*.gguf`), see [Image input](models.md#image-input). Without it, FreeToken takes a `*mmproj*.gguf` that fits the model (output width, tower type, image tokens) from the model file's own folder, BF16 before F32, F16 and quantized files. With none, or with files of several models it cannot tell apart, the model serves text only; a repo that keeps each quant in a subfolder and the mmproj at the top needs `--mmproj`. The log names the file it loads |
| `--mm-encoder-weights` | host | Where the encoder tower's block weights live. `host` streams them from pinned host banks two blocks at a time behind the compute, so the GPU holds two blocks instead of the whole tower; small images pay the copy time, large ones hide it behind the compute. `gpu` keeps them resident. An encoder without a block stack stays resident either way |
| `--image-min-tokens`, `--image-max-tokens` | processor defaults | Per-image token budget: the image processor resizes every image to take between these many tokens, converted to the family's own units by its processor. A family with fixed budgets honors the maximum only and refuses one below its smallest budget at start-up |
| `--mm-processor-kwargs` | none | JSON object of extra keyword arguments for the checkpoint's image processor call, for knobs the token budget does not cover; applied after the budget, so an explicit key wins |
| `--mm-embed-cache-device` | cpu | Where encoded image embeddings live between prefill chunks. `cpu` keeps them out of the VRAM budget; `cuda` skips the copy back |
| `--allowed-media-domains` | any | Comma-separated hostname allowlist for image URLs; requests for other domains are rejected with a 400. Empty allows any domain. Redirects are re-checked against the list and may not land on a private or loopback address |
| `--allowed-local-media-path` | off | Directory `file://` image refs may be read from; unset rejects local files |

### Audio transcription

Experimental. `--stt-model` loads a Whisper checkpoint (`WhisperForConditionalGeneration`) next to the LLM and serves
OpenAI's `POST /v1/audio/transcriptions` and `POST /v1/audio/translations` (multipart: `file`, `model`, `language`,
`prompt`, `temperature`, `response_format` = `json` | `text` | `verbose_json` | `srt` | `vtt`). Needs the `audio`
extra (`uv sync --extra audio`: PyAV, which bundles ffmpeg, and python-multipart).

The model runs in its own worker process through transformers (fp16), outside the paged LLM engine; requests are
transcribed one at a time. The worker loads and warms up before the engine starts, so the engine sizes its caches
around it (whisper-large-v3-turbo: about 1.8 GiB). Audio longer than 30 s uses Whisper's sequential long-form
decoding. `GET /v1/models` lists the STT model as a second card.

| Flag | Default | Meaning |
| --- | --- | --- |
| `--stt-model` | off | Local directory or Hugging Face id; a Hugging Face repo downloads its top-level files only |
| `--stt-gpu` | the LLM's first GPU | GPU UUID or nvidia-smi index for the STT worker |
| `--stt-no-timestamps` | off | For fine-tunes that no longer emit timestamp tokens (TheStageAI/thewhisper-*): long-form decoding seeks by them and drops text without, so this decodes fixed 30 s windows in batches instead. Segments are then whole windows and a word cut at a window edge may be garbled |

```bash
ft serve --model ~/models/Qwen3.6-35B-A3B --stt-model openai/whisper-large-v3-turbo
curl -F file=@meeting.mp3 -F model=whisper -F response_format=srt localhost:1919/v1/audio/transcriptions
```

## ft info

```bash
ft info <model> [ft serve flags] [--json] [--gpu-memory-gib N | --gpu-free-gib N]
```

Forecasts what `ft serve <model> [flags]` would put on the GPU, and whether it
fits, without reading a single weight: it resolves the configuration the way the
engine does, builds the model on PyTorch's meta device, and sizes every pool
with the engine's own sizing code. It runs in a few seconds, needs no CUDA, and
takes every `ft serve` flag, so "what if" combinations can be tried before a
multi-minute load:

```bash
ft info ~/models/Qwen3.8-27B-NVFP4 --text-model-only
ft info Qwen/Qwen3-30B-A3B --gpu-memory-gib 24 --max-running-requests 1
```

The report lists:

- the architecture, the format each layer type is stored in on the GPU, and the
  checkpoint's dtypes;
- the weights resident on the GPU per category (attention, linear attention,
  MLP, routed experts, embeddings / lm_head, vision encoder, MTP heads, rope
  tables) next to what the checkpoint stores, so a skipped vision tower
  (`--text-model-only`), MTP heads the engine does not load, or offloaded experts
  living in host RAM are visible;
- the budget: `--memory-ratio` x free memory, minus weights, the MoE expert slot
  cache, the GDN state pool (slots x bytes), and the KV cache (bytes per token x
  tokens);
- what lives outside the budget: the attention backend's workspace, the page
  table, the CUDA graphs, the prefill activations of one `--max-prefill-length`
  chunk, and `--vram-reserve-mb`; the "free after init" line is the number the
  engine logs as `Free memory after initialization`;
- a verdict -- `fits`, `tight` or `does not fit` -- with the max context and the
  number of concurrent requests, and tips: flag changes with their predicted
  effect, plus the cheapest combination that fits.

Free memory comes from NVML for the local GPU (`--gpu` picks the card), minus
the CUDA context the engine creates first. `--gpu-memory-gib N` plans for an
empty card of N GiB instead, `--gpu-free-gib N` for N GiB free as `nvidia-smi`
reports it. Without a GPU and without these flags the weights and per-token
costs are still reported. `--json` prints the same data for tools; the exit code
is 1 when the configuration does not fit, else 0.

Weights come from the meta-built model, whose parameters are exactly what the
loader fills (tensors the family skips are absent, re-quantized ones already
have their stored size); the checkpoint column reads only the safetensors
headers -- from the local directory, the Hugging Face cache, or the Hub through
HTTP range requests. The load overhead (kernel modules, library handles), the
prefill activations and the CUDA graph memory are estimates and are labelled so.

`ft serve` (and the offline `LLM` class) runs the same forecast right before it
loads the weights, against the free memory it has just measured. A configuration
whose KV cache cannot be sized even before those estimates is refused within
seconds, with the forecast and the tips in the log, instead of failing with
`Not enough memory for KV cache` after the load. A tight one only logs a warning
and continues. `--skip-preflight` loads regardless.

## ft shell

```bash
ft shell                                    # attach to a running server
ft shell --model ~/models/Qwen3.6-35B-A3B   # serve + chat in one process
```

- Attach mode talks to `--server URL` (default `http://127.0.0.1:1919`)
- `--api-key KEY` (default `$FREETOKEN_API_KEY`) attaches to a server started with `--api-key`; with `--model` the shell uses that server's own key
- `/help` inside the shell lists the commands (`/think`, `/cache`, `/reset`).

## ft ctl

```bash
ft ctl [--base-url http://127.0.0.1:1919] [--api-key KEY] [--timeout 10] [--json] <subcommand>
```

`--api-key` defaults to `$FREETOKEN_API_KEY`.

| Subcommand | Endpoint | Purpose |
|---|---|---|
| `health` | `GET /health` | Server status, model, load progress |
| `stats` | `GET /v1/stats` | Throughput, latency, VRAM, pool occupancy, accepted input modalities |
| `generate [prompt] [--max-tokens N] [--ignore-eos]` | `POST /generate` | Raw completion smoke test (no chat template) |
| `cache` | `GET /v1/cache/status` | Cache pool table |
| `cache --moe N \| --kv N \| --mamba N \| --swa N [--wait 300]` | `POST /v1/cache/rebuild` | Live pool resizing without a restart (`k`/`m` suffixes; `--kv`/`--swa` in tokens) |
| `requests [--since N] [--limit N]` | `GET /v1/requests` | Recent request ring |

## ft launch

```bash
ft launch {claude,codex,dsh,hermes,openclaw,opencode} [options] [-- <agent args>]
```

Discovers the served model via `/v1/models`, writes the agent's provider
config, installs the agent CLI if missing, then launches it. Cloud API keys
(`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, …) are cleared from the child
environment so the agent cannot silently fall back to a paid endpoint.
When `/v1/stats` reports `image` among `model.input_modalities`, the written
config declares the model image-capable, which Codex, OpenCode, OpenClaw and
dsh require before their image tools and attachments send anything; Claude
Code and Hermes need no declaration.

| Flag | Meaning |
|---|---|
| `--server URL` | Server to point the agent at (default `http://127.0.0.1:1919`) |
| `--api-key KEY` | Key of a server started with `--api-key` (default `$FREETOKEN_API_KEY`). The agent gets it in its environment; Hermes and OpenClaw keep it in their config files |
| `--dry-run` | Print the planned config changes and command, touch nothing |
| `-y`, `--yes` | Approve install/config prompts |
| `--config` | Configure without launching |
| `--install-only` | Just install the agent CLI (needs no server) |
| `--force-reinstall` | Re-run the agent installer |
| `-- <args>` | Forwarded verbatim to the agent |

## ft checkpoint

```bash
ft checkpoint --model <hf_dir> --out <ftw_dir> [--dtype bfloat16] [--moe-backend offload] [--quant-backend moe.nvfp4=b12x] [--shard-gib 8] [--gpu <uuid-or-index>]
```

Converts an HF safetensors checkpoint to FTW, FreeToken's self-contained
fast-load format; point `ft serve --model` at the output dir. MoE experts are
always packed into expert banks, which serve the fused and the offload
strategies alike (DeepSeek-V4 experts serve offload only);
`--moe-backend` is kept for compatibility. See the FTW caveats in
[models.md](models.md#notes); FTW files from older builds can be repaired with
[scripts/ftw_hotfix.py](ftw-hotfix.md) instead of reconverting.

## ft bench bw

```bash
ft bench bw --model /path/to/model.gguf   # every MoE layer kind of a checkpoint (GGUF or HF)
ft bench bw                               # canonical geometry per expert format
ft bench bw --gpu 1                       # a specific GPU (UUID or nvidia-smi index, as for ft serve)
```

Measures host-RAM vs PCIe bandwidth with the real cpu/offload MoE kernels and writes one
row per MoE layer kind, which `ft serve --moe-strategy hybrid --moe-hybrid-max-fetch -1` reads
to split each layer's misses. A layer kind without a row is measured at startup instead (one or
two seconds per kind, cached in `~/.cache/freetoken/hybrid_split/<gpu-uuid>.json`;
`FREETOKEN_HYBRID_STARTUP_BENCH=0` falls back to a fixed cap of 1).

- One profile per GPU, at `~/.cache/freetoken/benchbw/<gpu-uuid>.json`; a profile from other
  hardware or another profile version is ignored.
- A row's key is the layer's CPU format and options, expert shape, top_k and CPU worker
  threads; a layer without an exact row keeps a fetch cap of 1. Bench with the same
  `--cpu-threads` as the server's `--moe-cpu-threads`.
- Each run replaces the rows it benched and keeps the others.
- What to measure: `--model` (checkpoint paths or presets), `--dtype`, `--formats`, `--isa`.
- `--threshold` (default 2.0) sets each row's `recommended`: hybrid when CPU bandwidth beats
  PCIe by that factor.

On NVLink-C2C hosts, see [models.md](models.md#nvlink-c2c-hosts-gh200--gb200)
for `FREETOKEN_H2D_BLOCKS_PER_BANK` if `PCIe-gather` sits well below the linear H2D ceiling.

### NVFP4 KV cache

`ft serve --kv-cache-dtype nvfp4` stores each K or V row as packed E2M1 codes
(`head_dim / 2` bytes, even channel in the low nibble) and one E4M3 scale per 16
channels in the pool's scale tensor, with no per-row or global scale. At head_dim
128 a row costs 72 bytes, versus 256 for bf16 and 132 for `fp8_per_token_head`.
Head dimensions must be divisible by 16, and it needs `--dtype bfloat16` and
`--tp 1` like the 8-bit formats.

It works on the plain paged, hybrid-SWA (and the full-attention part of
hybrid-linear models), QSA sparse and MLA/DSA pools, read by the `triton`,
`qsa_sparse` and `dsa` backends; `auto` picks one of these. MiniMax-M3's
block-sparse pool, Inkling 2's own attention kernels and DeepSeek-V4 / V4.1
refuse it at startup. On MLA/DSA only the latent rows are quantized (a 512 + 64
latent row takes 324 bytes instead of 1152); indexer keys, kpool tails and
recurrent states keep their precision.

The block scales are computed per written row, so appending a token never
rescales an existing prefix. A block scale is `amax / 6` rounded to E4M3 and
held in [2^-9, 448]: a 16-channel group whose largest magnitude is below about
0.012 keeps fewer distinct values, one above 2688 saturates. K/V are restored inside attention; Q and the
attention arithmetic keep the compute precision. The MoE weight option
`--nvfp4-backend` is independent.

NVFP4 is opt-in: assess quality on your checkpoint and workload before using it
for long-context inference. Capacity savings do not guarantee faster decode;
packing, reconstruction, and the selected attention backend affect throughput.

## ft bench serve

```bash
ft serve --model <path> --enable-cache-report --enable-timings-report [options]   # in one terminal
ft bench serve --workload aime --save main.json                                     # in another
```

The standard end-to-end speed number for PRs and issues. It only sends requests to a running
server (`--base-url`, default `http://127.0.0.1:1919`); how the server is launched is part of
the report. `--backend` picks the endpoint, with the names `vllm bench serve` uses: `openai`
(default) sends the raw prompt to `/v1/completions`, `openai-chat` sends it as a user message to
`/v1/chat/completions`, so the chat template applies. Without the template a reasoning model
may not stop on its own, so `aime` / `gsm8k` outputs tend to run to `--output-len`.

Launch requirements:

- `--enable-cache-report --enable-timings-report`.
- The default `--cache-type radix`. The bench flushes the prefix cache before each batch, so no
  batch reuses an earlier one; requests in the same batch can still share the chat-template
  prefix, which the hit warning reports.
- A single-GPU server: the prefix-cache flush is not supported under `--tp` > 1.
- `--moe-strategy hybrid`: run `ft bench bw --model <same checkpoint>` first. Without its row a
  layer fetches at most 1 expert per step and hybrid looks slow.
- MoE offload / hybrid: state the expert-cache size (`--moe-cache-size` or `--moe-cache-rate`).
- One server on an otherwise idle GPU. For an A/B, launch both sides with the same flags.

Workloads (`--workload`):

| Workload | Prompts | Output |
|---|---|---|
| `aime` (default) | AIME 2025 problems | natural stop, `--output-len` cap (default 2048) |
| `gsm8k` | GSM8K test questions | natural stop, `--output-len` cap (default 2048) |
| `random` | random token ids decoded to text, `--input-len` tokens (default 8192) | exactly `--output-len` tokens (default 128) |

Use `aime` / `gsm8k` for decode on MoE offload / hybrid and with speculative decoding: expert
routing and draft acceptance depend on real text. `random` suits prefill and fused MoE, and warns
on a MoE model.

- `--bs` requests are sent at once (default 1; 4 covers multi-request use). `--num-prompts`
  (default 10 x bs) prompts in dataset order, the same set on every run (AIME has 30 problems,
  so larger runs repeat them in later batches). One warmup batch runs first.
- `--ignore-eos` makes `aime` / `gsm8k` generate exactly `--output-len` tokens.
- Sampling is the checkpoint's recommendation (the server's default); `--save` records it.
- `--dataset-path` reads a local jsonl instead of the download (`problem` field for aime,
  `question` for gsm8k).
- `random` decodes token ids with the model's tokenizer, read from the server's model path
  (`/v1/models`); pass `--tokenizer` when the bench runs on another machine.

Metrics:

- Prefill and decode tok/s are the server's per-request `timings` (`prompt_per_second`,
  `predicted_per_second`, the llama.cpp definitions), averaged over requests as llama.cpp's
  speed-bench does. Prefill counts only tokens not served from the prefix cache.
- Prefill tok/s depends on the prompt length: `aime` / `gsm8k` prompts are a few hundred tokens,
  so their prefill is mostly fixed cost. Measure prefill with `random --input-len 8192` (or
  16k / 32k), and always report the input length with the number. A prompt longer than the
  server's `--max-extend-tokens` (default 8192) prefills in more than one step, so 8192 tokens
  plus the chat template (`openai-chat`) is slower per token than 8192 raw tokens.
- With speculative decoding: acceptance rate and acceptance length (tokens per verify step).

Latencies are measured at the client and follow `vllm bench serve`: TTFT, TPOT, ITL in ms,
`output_throughput`. TPOT is the decode time per token (1000 / TPOT is a decode tok/s too);
ITL is the gap between streamed chunks, whose tail shows stalls.
`--save` writes the summary, the run settings and every request's numbers as JSON.
For an A/B, run the same command against both servers and compare the two results.

