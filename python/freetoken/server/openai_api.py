from __future__ import annotations

import asyncio
import contextlib
import json
import logging
import time
import uuid
from collections.abc import AsyncIterator, Callable
from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import ValidationError
from starlette.background import BackgroundTask
from freetoken.core import SamplingParams
from freetoken.message import TokenizeMsg
from freetoken.tokenizer.effort import EFFORT_SCALE, KNOWN_REASONING_EFFORTS

from .api_models import (
    ChatCompletionRequest,
    CompletionRequest,
    ModelCard,
    ModelList,
    TokenizeRequest,
    TokenizeResponse,
    ToolChoiceObject,
)
from .function_call_parser import ToolCallItem
from .maintenance import maintenance_gate
from .request_logger import log_request
from .logprobs import (
    chat_content_entry,
    chat_logprobs_error,
    completion_logprobs_error,
    completions_logprobs,
)
from .generation import (
    BACKEND_FAILED,
    DEFAULT_MAX_OUTPUT_TOKENS,
    ChoiceFanOut,
    ContentDelta,
    GenDone,
    GenerationError,
    GenSpec,
    GenTimings,
    GenUsage,
    ReasoningDelta,
    ToolCallArgsDelta,
    ToolCallsDelta,
    ToolCallStart,
    build_metrics,
    enqueue_tokenize,
    prompt_token_ids,
    generate_events,
    generate_full,
    metrics_enabled,
    prerender_error,
    render_messages,
    resolve_sampling,
    timings_block,
    submit_generation,
)

logger = logging.getLogger(__name__)

#: The wire superset plus "off", DeepSeek's disable synonym that
#: effort_toggle_kwargs has always honored.
_ACCEPTED_EFFORTS = (*KNOWN_REASONING_EFFORTS, "off")


def _thinking_type(req: Any) -> str | None:
    """The DeepSeek-wire thinking toggle, or None for absent/foreign shapes
    (which stay ignored, as extra="allow" ignored them before the field existed)."""
    if isinstance(req.thinking, dict):
        value = req.thinking.get("type")
        if value in ("enabled", "disabled"):
            return value
    return None



def apply_default_thinking_mode(
    ctk: dict[str, Any] | None,
    default_mode: str | None,
) -> dict[str, Any] | None:
    """Merge the server's --default-thinking-mode into a request's template kwargs.

    Call it last, after the protocol toggles (reasoning_effort, thinking.type,
    reasoning.effort) are folded in: any thinking key they or the caller set wins,
    and the server default only fills a request that left thinking unset. The
    default is broadcast in every spelling, like the protocol toggles. "auto" (the
    default) is a no-op.
    """
    from .model_meta import _THINKING_KWARG_KEYS, thinking_toggle_kwargs

    if default_mode not in ("chat", "thinking"):
        return ctk
    ctk = dict(ctk or {})
    if any(key in ctk for key in _THINKING_KWARG_KEYS):
        return ctk
    return {**thinking_toggle_kwargs(default_mode == "thinking"), **ctk}


def chat_request_to_genspec(
    req: ChatCompletionRequest,
    model_sampling: dict[str, Any],
    default_max_tokens: int = DEFAULT_MAX_OUTPUT_TOKENS,
    default_thinking_mode: str | None = None,
    timings_per_token: bool = False,
) -> GenSpec:
    """OpenAI ChatCompletionRequest -> GenSpec (the OpenAI 'to_sampling_params')."""
    from .model_meta import effort_toggle_kwargs

    ctk = req.chat_template_kwargs
    thinking_type = _thinking_type(req)
    if req.reasoning_effort or thinking_type:
        ctk = effort_toggle_kwargs(req.reasoning_effort, ctk, thinking_type=thinking_type)
    ctk = apply_default_thinking_mode(ctk, default_thinking_mode)
    sampling_params = _resolve_sampling(
        req, model_sampling, default_max_tokens=default_max_tokens, timings_per_token=timings_per_token
    )
    sampling_params.logprobs = req.logprobs
    sampling_params.top_logprobs = req.top_logprobs or 0
    return GenSpec(
        messages=render_messages([m.model_dump(exclude_none=True) for m in req.messages]),
        sampling_params=sampling_params,
        chat_template_kwargs=ctk,
        template_tools=_tools_for_template(req),
        parser_tools=(_all_tool_dicts(req.tools) if _should_parse_tools(req) else None),
    )


def _all_tool_dicts(tools) -> list[dict[str, Any]]:
    return [t.model_dump(exclude_none=True) for t in (tools or [])]


def register_openai_routes(
    app: FastAPI,
    get_state: Callable[[], Any],
    get_model_sampling: Callable[[], dict[str, Any]],
) -> None:
    @app.api_route("/v1", methods=["GET", "POST", "HEAD", "OPTIONS"])
    async def v1_root():
        return {"status": "ok"}

    @app.post("/v1/chat/completions")
    async def v1_chat_completions(req: ChatCompletionRequest, request: Request):
        log_request("/v1/chat/completions", req, request)
        state = get_state()
        if (gate := maintenance_gate(state)) is not None:
            return gate
        return await handle_chat_completion(req, request, state, get_model_sampling())

    @app.post("/v1/tokenize")
    async def v1_tokenize(req: TokenizeRequest):
        """Count tokens without generating. Raw text or chat messages.

        llama.cpp exposes the same endpoint (POST /tokenize) so OpenAI-compatible
        clients can pre-validate prompt size against max_model_len before sending.
        The messages path renders through the SAME chat template a generation
        would use (via prompt_token_ids), so the count matches the
        usage.prompt_tokens a real request would report.
        """
        state = get_state()
        if req.input is None and req.messages is None:
            return create_error_response(
                "either 'input' (raw text or list of texts) or 'messages' is required"
            )
        try:
            if req.messages is not None:
                # Messages path: render via the chat template, matching a real generation.
                if not req.messages:
                    return create_error_response("messages: at least one message is required")
                # Convert exactly as /v1/chat/completions does -- tools, chat_template_kwargs,
                # reasoning_effort / thinking and the server's default thinking mode all change
                # the rendered prompt -- so the count equals the request's usage.prompt_tokens.
                try:
                    chat_req = ChatCompletionRequest.model_validate(
                        {
                            "model": "",
                            **req.model_dump(
                                exclude={"input", "add_special_tokens"}, exclude_none=True
                            ),
                        }
                    )
                    spec = chat_request_to_genspec(
                        chat_req,
                        {},
                        default_thinking_mode=getattr(
                            state.config, "default_thinking_mode", "auto"
                        ),
                    )
                except (ValidationError, ValueError) as exc:
                    return create_error_response(str(exc))
                ids = await prompt_token_ids(
                    spec.messages, spec.template_tools, spec.chat_template_kwargs or {}, state
                )
                return TokenizeResponse(tokens=len(ids), token_ids=ids)
            # Raw text path: direct tokenizer encode, no chat template.
            tokenizer = await asyncio.to_thread(state.frontend_tokenizer)
            texts = req.input if isinstance(req.input, list) else [req.input]
            token_ids: list[int] = []
            for text in texts:
                ids = await asyncio.to_thread(
                    tokenizer.tokenizer.encode,
                    text,
                    add_special_tokens=req.add_special_tokens,
                )
                token_ids.extend(ids)
            return TokenizeResponse(tokens=len(token_ids), token_ids=token_ids)
        except GenerationError as exc:
            return create_error_response(str(exc), code=exc.code)
        except Exception as exc:  # noqa: BLE001 -- tokenizer init/load failure -> server error
            return create_error_response(f"tokenization failed: {exc}", status_code=500)

    @app.post("/v1/completions")
    async def v1_completions(req: CompletionRequest, request: Request):
        log_request("/v1/completions", req, request)
        state = get_state()
        if (gate := maintenance_gate(state)) is not None:
            return gate
        return await handle_completion(req, request, state, get_model_sampling())

    @app.get("/v1/models")
    async def v1_models():
        state = get_state()
        model_id = _served_model_name(state)
        ctx = _model_context_length(state)
        efforts, default_effort = await _effort_fields(state)
        cards = [ModelCard(
            id=model_id,
            root=state.config.model_path,
            max_model_len=ctx,
            context_length=ctx,
            supported_reasoning_efforts=efforts,
            default_reasoning_effort=default_effort,
        )]
        if (stt_model := getattr(state.config, "stt_model", None)) is not None:
            cards.append(ModelCard(id=state.config.stt_served_name, root=stt_model))
        return ModelList(data=cards)

    @app.get("/v1/models/{model_id:path}")
    async def v1_model(model_id: str):
        """Retrieve metadata for the currently served model.

        OpenAI-compatible clients may use this endpoint to validate a model
        name before sending completion requests.
        """
        state = get_state()
        served_model_id = _served_model_name(state)

        if model_id != served_model_id:
            return create_error_response(
                f"The model '{model_id}' does not exist",
                status_code=404,
                err_type="invalid_request_error",
                param="model",
                code="model_not_found",
            )

        ctx = _model_context_length(state)
        efforts, default_effort = await _effort_fields(state)
        return ModelCard(
            id=served_model_id,
            root=state.config.model_path,
            max_model_len=ctx,
            context_length=ctx,
            supported_reasoning_efforts=efforts,
            default_reasoning_effort=default_effort,
        )

# How often a non-streaming handler looks at the transport while the engine
# generates. The streaming path checks per chunk; one second bounds an abandoned
# request's extra decode work without measurable polling overhead.
_DISCONNECT_POLL_SECONDS = 1.0


async def _abort_users(state: Any, uid: int | Callable[[], list[int]]) -> None:
    uids = uid() if callable(uid) else [uid]
    # gathered: each abort_user sleeps 0.1 s, so n choices in a row would hold the handler up
    results = await asyncio.shield(
        asyncio.gather(*(state.abort_user(u) for u in uids), return_exceptions=True)
    )
    for live_uid, result in zip(uids, results):
        if isinstance(result, Exception):
            logger.error("Failed to deliver abort for user %s: %r", live_uid, result)


async def _await_watching_disconnect(
    awaitable, request: Request | None, state: Any, uid: int | Callable[[], list[int]]
):
    """Run an in-flight generation awaitable while watching the transport — the
    non-streaming twin of stream_with_cancellation. Returns the awaitable's result,
    or None when the client disconnected first: the same shielded abort_user is
    delivered so an abandoned request stops burning decode slots instead of running
    to max_tokens (with --max-running-requests 1 that is a full outage for its
    remaining budget). ``uid`` may be a callable returning every uid to abort (OpenAI ``n``)."""
    gen = asyncio.ensure_future(awaitable)
    if request is None:
        return await gen
    try:
        while True:
            done, _ = await asyncio.wait({gen}, timeout=_DISCONNECT_POLL_SECONDS)
            if done:
                return gen.result()
            if await request.is_disconnected():
                break
    except asyncio.CancelledError:
        # The handler itself was cancelled (server shutdown): deliver the abort,
        # then let the cancellation propagate — mirrors stream_with_cancellation.
        try:
            await _abort_users(state, uid)
        finally:
            gen.cancel()
        raise
    # Client gone. Deliver the AbortMsg first (the decode stops sooner), then
    # wind down the drain task; its result is undeliverable either way.
    await _abort_users(state, uid)
    gen.cancel()
    try:
        await gen
    except asyncio.CancelledError:
        pass
    except Exception:  # noqa: BLE001 — the response is undeliverable, only cleanup matters
        pass
    return None


def _client_disconnected_response() -> JSONResponse:
    # 499 — nginx's "client closed request". The client is gone; this status is
    # for the access log, not the wire.
    return create_error_response(
        "client disconnected before the response was ready",
        status_code=499,
        err_type="client_disconnected",
    )


def _chat_logprobs_conflict(req: ChatCompletionRequest, state: Any) -> str | None:
    """Fail-close chat logprobs when a semantic parsing layer can hide or reclassify
    generated tokens. A reasoning parser routes tokens out of visible content (and its
    stream buffering re-chunks text), and tool parsing consumes tokens into tool_calls,
    so logprob entries could not be aligned 1:1 with visible content tokens — and hidden
    reasoning-token strings must never surface through logprobs entries. The raw
    /v1/completions path has no semantic layer and keeps full logprobs support."""
    if not req.logprobs:
        return None
    if getattr(state.config, "reasoning_parser", None):
        return (
            "logprobs on /v1/chat/completions are not supported when the server runs a "
            "reasoning parser: reasoning tokens are hidden from message content, so "
            "logprob entries cannot be aligned with it. Use /v1/completions for raw "
            "token logprobs."
        )
    if _should_parse_tools(req):
        return (
            "logprobs with tool parsing on /v1/chat/completions are not supported: "
            "tool-call tokens are consumed into tool_calls, so logprob entries cannot "
            "be aligned with message content. Send tool_choice='none' or use "
            "/v1/completions for raw token logprobs."
        )
    return None


async def handle_chat_completion(
    req: ChatCompletionRequest,
    request: Request | None,
    state: Any,
    model_sampling: dict[str, Any],
):
    if req.function_call is not None:
        return create_error_response("function_call is not supported; use tools/tool_choice instead")
    if req.logit_bias is not None:
        return create_error_response("logit_bias is not supported")
    logprobs_error = chat_logprobs_error(req)
    if logprobs_error is not None:
        return create_error_response(logprobs_error, param="top_logprobs")
    logprobs_conflict = _chat_logprobs_conflict(req, state)
    if logprobs_conflict is not None:
        return create_error_response(logprobs_conflict, param="logprobs")
    if _response_format_unsupported(req.response_format):
        return create_error_response(
            "response_format json_object/json_schema is not supported (no constrained decoding)",
            param="response_format",
        )
    if req.n != 1:
        return create_error_response("Only n=1 is supported", param="n")
    # Case/whitespace and the "off" disable synonym stay accepted here because
    # effort_toggle_kwargs normalizes and honors them downstream.
    effort = req.reasoning_effort.strip().lower() if isinstance(req.reasoning_effort, str) else None
    if effort and effort not in _ACCEPTED_EFFORTS:
        return create_error_response(
            f"reasoning_effort must be one of {', '.join(_ACCEPTED_EFFORTS)}; "
            f"got {req.reasoning_effort!r}",
            param="reasoning_effort",
        )
    if isinstance(req.thinking, dict):
        thinking_type = req.thinking.get("type")
        if thinking_type is not None and thinking_type not in ("enabled", "disabled"):
            return create_error_response(
                f"thinking.type must be 'enabled' or 'disabled'; got {thinking_type!r}",
                param="thinking",
            )

    try:
        default_max_tokens = (
            getattr(state.config, "max_output_tokens", None) or DEFAULT_MAX_OUTPUT_TOKENS
        )
        spec = chat_request_to_genspec(
            req,
            model_sampling,
            default_max_tokens=default_max_tokens,
            default_thinking_mode=getattr(state.config, "default_thinking_mode", "auto"),
            # stamp per-token only when the server opted into timings too; llama.cpp
            # publishes partial timings on streams, so non-stream requests never pay
            timings_per_token=bool(
                req.stream
                and req.timings_per_token
                and getattr(state.config, "enable_timings_report", False)
            ),
        )
    except ValueError as exc:
        return create_error_response(str(exc), param=_sampling_error_param(exc))

    if req.stream:
        # Non-stream requests already surface render failures as a clean 400
        # through GenerationError; only the stream path needs the pre-check.
        err = await prerender_error(spec, state)
        if err is not None:
            return create_error_response(str(err), code=err.code)

    try:
        uid = await submit_generation(spec, state)
    except GenerationError as exc:
        return create_error_response(str(exc), code=exc.code)

    if req.stream:
        chunks = stream_chat_completion_chunks(uid, req, state, spec)
        if request is not None:
            chunks = state.stream_with_cancellation(chunks, request, uid)
        return StreamingResponse(chunks, media_type="text/event-stream")

    try:
        result = await _await_watching_disconnect(
            generate_full(uid, spec, state, source="/v1/chat/completions"), request, state, uid
        )
    except GenerationError as exc:
        return _reply_error_response(str(exc), exc.code)
    if result is None:
        return _client_disconnected_response()
    message: dict[str, Any] = {"role": "assistant", "content": result.content}
    if result.reasoning:
        message["reasoning_content"] = result.reasoning
    if result.tool_calls:
        message["tool_calls"] = _tool_calls_to_openai(result.tool_calls)

    choice: dict[str, Any] = {
        "index": 0,
        "message": message,
        "finish_reason": result.finish_reason,
    }
    if req.logprobs:
        choice["logprobs"] = {"content": [chat_content_entry(e) for e in result.logprobs]}

    response: dict[str, Any] = {
        "id": f"chatcmpl-{uid}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": req.model,
        "choices": [choice],
        "usage": _usage(
            result.prompt_tokens,
            result.completion_tokens,
            _reported_cached(state, result.cached_tokens),
        ),
    }
    if metrics_enabled(state):
        response["metrics"] = build_metrics(
            prompt_tokens=result.prompt_tokens,
            completion_tokens=result.completion_tokens,
            cached_tokens=result.cached_tokens,
            timings=result.gen_timings,
        )
    if (timings := timings_block(state, result.timings)) is not None:
        response["timings"] = timings
    return response


async def stream_chat_completion_chunks(
    uid: int,
    req: ChatCompletionRequest,
    state: Any,
    spec: GenSpec | None = None,
) -> AsyncIterator[bytes]:
    """Format generate_events() into the OpenAI chat.completion.chunk SSE stream."""
    if spec is None:
        spec = chat_request_to_genspec(
            req,
            {},
            default_thinking_mode=getattr(state.config, "default_thinking_mode", "auto"),
        )
    yield _sse(
        _chat_chunk(
            req,
            uid,
            [{"delta": {"role": "assistant", "content": ""}, "index": 0, "finish_reason": None}],
        )
    )

    timings: dict[str, Any] | None = None
    gen_timings = GenTimings()
    # timings ride the stream's LAST chunk only: the usage chunk when the client asked
    # for one, otherwise the finish chunk
    include_usage = bool(req.stream_options and req.stream_options.include_usage)
    continuous_usage = include_usage and bool(req.stream_options.continuous_usage_stats)
    # the final usage chunk reads it too, so a stream cut by an error reports what it produced
    usage = GenUsage()

    def emit(chunk: dict[str, Any]) -> bytes:
        if continuous_usage:
            chunk["usage"] = _reported_usage(state, usage)
        # per-token: post-ack chunks carry the ack's snapshot. Request-side gate: the
        # terminal snapshot rides every request, so post-terminal residue must stay clean.
        if req.timings_per_token and (t := timings_block(state, usage.timings)) is not None:
            chunk["timings"] = t
        return _sse(chunk)

    tool_calls_sent = 0
    open_tool: dict[str, Any] | None = None
    events = generate_events(uid, spec, state, source="/v1/chat/completions", usage=usage)
    while True:
        try:
            ev = await events.__anext__()
        except StopAsyncIteration:
            break
        except GenerationError as exc:
            # Request failed before producing output — emit an error chunk + [DONE] so the
            # client gets a terminal signal instead of a stalled stream.
            yield _sse(
                {"error": {"message": str(exc), "type": _reply_error_type(exc.code), "code": exc.code}}
            )
            break
        if isinstance(ev, ReasoningDelta):
            yield emit(
                _chat_chunk(
                    req,
                    uid,
                    [{"delta": {"reasoning_content": ev.text}, "index": 0, "finish_reason": None}],
                )
            )
        elif isinstance(ev, ContentDelta):
            choice: dict[str, Any] = {"delta": {"content": ev.text}, "index": 0, "finish_reason": None}
            if ev.logprobs:
                choice["logprobs"] = {"content": [chat_content_entry(e) for e in ev.logprobs]}
            yield emit(_chat_chunk(req, uid, [choice]))
        elif isinstance(ev, ToolCallStart):
            open_tool = {
                "index": tool_calls_sent,
                "ordinal": ev.tool_index,
                "sent": "",
                "stable": ev.args_prefix_stable,
            }
            yield emit(
                _chat_chunk(
                    req, uid,
                    [{
                        "delta": {"tool_calls": [{
                            "index": open_tool["index"],
                            "id": _tool_call_id(ev.name, open_tool["index"]),
                            "type": "function",
                            "function": {"name": ev.name, "arguments": ""},
                        }]},
                        "index": 0, "finish_reason": None,
                    }],
                )
            )
        elif isinstance(ev, ToolCallArgsDelta):
            # Clients concatenate argument fragments, so only prefix-stable
            # fragments stream; otherwise the full arguments arrive at close.
            if open_tool is not None and open_tool["stable"] and ev.fragment:
                open_tool["sent"] += ev.fragment
                yield emit(
                    _chat_chunk(
                        req, uid,
                        [{
                            "delta": {"tool_calls": [{
                                "index": open_tool["index"],
                                "function": {"arguments": ev.fragment},
                            }]},
                            "index": 0, "finish_reason": None,
                        }],
                    )
                )
        elif isinstance(ev, ToolCallsDelta):
            for call in ev.calls:
                if open_tool is not None and open_tool["ordinal"] == call.tool_index:
                    # Close of a ToolCallStart-opened call: send whatever of the
                    # final (authoritative) arguments wasn't streamed yet.
                    final = call.parameters or ""
                    remainder = (
                        final[len(open_tool["sent"]):]
                        if final.startswith(open_tool["sent"])
                        else final if not open_tool["sent"] else ""
                    )
                    if remainder:
                        yield emit(
                            _chat_chunk(
                                req, uid,
                                [{
                                    "delta": {"tool_calls": [{
                                        "index": open_tool["index"],
                                        "function": {"arguments": remainder},
                                    }]},
                                    "index": 0, "finish_reason": None,
                                }],
                            )
                        )
                    open_tool = None
                    tool_calls_sent += 1
                    continue
                # Standalone complete call (buffered fallback path).
                for delta in _tool_call_deltas([call], start_index=tool_calls_sent):
                    yield emit(
                        _chat_chunk(
                            req, uid,
                            [{"delta": {"tool_calls": [delta]}, "index": 0, "finish_reason": None}],
                        )
                    )
                tool_calls_sent += 1
        elif isinstance(ev, GenDone):
            timings = ev.timings
            gen_timings = ev.gen_timings
            done = _chat_chunk(req, uid, [{"delta": {}, "index": 0, "finish_reason": ev.finish_reason}])
            if not include_usage and (t := timings_block(state, timings)) is not None:
                done["timings"] = t
            yield emit(done)

    if include_usage:
        final: dict[str, Any] = {
            "id": f"chatcmpl-{uid}",
            "object": "chat.completion.chunk",
            "created": int(time.time()),
            "model": req.model,
            "choices": [],
            "usage": _reported_usage(state, usage),
        }
        if metrics_enabled(state):
            final["metrics"] = build_metrics(
                prompt_tokens=usage.prompt_tokens,
                completion_tokens=usage.completion_tokens,
                cached_tokens=usage.cached_tokens,
                timings=gen_timings,
            )
        if (t := timings_block(state, timings)) is not None:
            final["timings"] = t
        yield _sse(final)

    yield b"data: [DONE]\n\n"


#: OpenAI's own ceiling for ``n``.
MAX_N = 128


async def handle_completion(
    req: CompletionRequest,
    request: Request | None,
    state: Any,
    model_sampling: dict[str, Any],
):
    unsupported = _completion_unsupported_reason(req)
    if unsupported is not None:
        return create_error_response(unsupported)
    if not 1 <= req.n <= MAX_N:
        return create_error_response(f"n must be between 1 and {MAX_N}", param="n")
    try:  # surfaces out-of-range sampling fields as a 400 rather than a 500 from the worker
        default_max_tokens = (
            getattr(state.config, "max_output_tokens", None) or DEFAULT_MAX_OUTPUT_TOKENS
        )
        _resolve_sampling(req, model_sampling, default_max_tokens=default_max_tokens)
    except ValueError as exc:
        return create_error_response(str(exc), param=_sampling_error_param(exc))

    # stamp per-token only when the server opted into timings too; llama.cpp publishes
    # partial timings on streams, so non-stream requests never pay for the snapshots
    timings_pt = bool(
        req.stream
        and req.timings_per_token
        and getattr(state.config, "enable_timings_report", False)
    )
    prompts = [req.prompt] if isinstance(req.prompt, str) else req.prompt
    assert isinstance(prompts, list)
    if not prompts:
        return create_error_response("prompt must not be empty", param="prompt")
    if _is_token_prompt(req.prompt):
        # token ids go to the engine as they are; one list of ints is one prompt
        prompts = [req.prompt] if isinstance(req.prompt[0], int) else req.prompt
        bad = await _token_prompt_error(state, prompts)
        if bad is not None:
            return create_error_response(bad, param="prompt")

    def _tokenize_msg(uid: int, prompt: Any) -> TokenizeMsg:
        sampling = _resolve_sampling(
            req, model_sampling, default_max_tokens=default_max_tokens, timings_per_token=timings_pt
        )
        if isinstance(prompt, str):
            return TokenizeMsg(uid=uid, text=prompt, sampling_params=sampling)
        return TokenizeMsg(uid=uid, text="", sampling_params=sampling, input_ids=list(prompt))

    if req.stream:
        if len(prompts) != 1:
            return create_error_response("Streaming completions only support a single prompt")
        fan_out = _completion_fan_out(req.n, prompts[0], _tokenize_msg, state)
        try:
            await fan_out.start()
        except GenerationError as exc:
            return create_error_response(str(exc), code=exc.code)
        chunks = stream_completion_chunks(fan_out, req, state)
        if request is not None:
            chunks = state.stream_with_cancellation(chunks, request, fan_out.take_live_uids)

        async def abort_if_never_streamed() -> None:
            # Choice 0 is already submitted; a body that never starts never reaches cleanup.
            fan_out.abort_live()

        return StreamingResponse(
            chunks, media_type="text/event-stream", background=BackgroundTask(abort_if_never_streamed)
        )

    choices: list[dict[str, Any]] = []
    prompt_tokens = 0
    completion_tokens = 0
    cached_tokens = 0
    # with several prompts the timings are the FIRST prompt's own spans (its first
    # choice's), as llama.cpp returns arr[0]; one clock across the sequential loop would
    # mix the later prompts' queue and prefill into the rates
    first_timings: dict[str, Any] | None = None
    for prompt_index, prompt in enumerate(prompts):
        fan_out = _completion_fan_out(req.n, prompt, _tokenize_msg, state)
        try:
            await fan_out.start()
        except GenerationError as exc:
            return create_error_response(str(exc), code=exc.code)

        async def _drain_one(fan_out: ChoiceFanOut = fan_out, prompt_index: int = prompt_index):
            nonlocal prompt_tokens, completion_tokens, cached_tokens, first_timings
            texts = [""] * req.n
            entries: list[list[dict]] = [[] for _ in range(req.n)]
            finish_reasons = ["stop"] * req.n
            try:
                async with contextlib.aclosing(fan_out.events()) as events:
                    async for index, ack in events:
                        # Every choice re-reports the shared prompt; OpenAI counts it once per prompt.
                        if index == 0:
                            prompt_tokens += ack.prompt_tokens_delta
                            cached_tokens += ack.cached_tokens
                        completion_tokens += ack.completion_tokens_delta
                        texts[index] += ack.incremental_output
                        if req.logprobs is not None and ack.logprobs is not None:
                            entries[index].append(ack.logprobs)
                        if ack.finished:
                            finish_reasons[index] = getattr(ack, "finish_reason", None) or "stop"
                            if prompt_index == 0 and index == 0:
                                first_timings = getattr(ack, "timings", None)
            except GenerationError as exc:
                return _reply_error_response(str(exc), exc.code)
            return [
                {
                    "index": prompt_index * req.n + index,
                    "text": texts[index],
                    "finish_reason": finish_reasons[index],
                    "logprobs": (
                        completions_logprobs(entries[index]) if req.logprobs is not None else None
                    ),
                }
                for index in range(req.n)
            ]

        result = await _await_watching_disconnect(
            _drain_one(), request, state, fan_out.take_live_uids
        )
        if result is None:
            return _client_disconnected_response()
        if isinstance(result, JSONResponse):
            return result
        choices.extend(result)

    response: dict[str, Any] = {
        "id": f"cmpl-{uuid.uuid4().hex}",
        "object": "text_completion",
        "created": int(time.time()),
        "model": req.model,
        "choices": choices,
        "usage": _usage(prompt_tokens, completion_tokens, _reported_cached(state, cached_tokens)),
    }
    if (timings := timings_block(state, first_timings)) is not None:
        response["timings"] = timings
    return response


def _completion_fan_out(
    n: int, prompt: Any, tokenize_msg: Callable[[int, Any], TokenizeMsg], state: Any
) -> ChoiceFanOut:
    async def submit(uid: int) -> None:
        try:
            await state.send_one(tokenize_msg(uid, prompt))
        except (OverflowError, TypeError, ValueError) as exc:
            # msgpack refused the message: the tokenizer never saw uid (same as enqueue_tokenize)
            raise GenerationError(f"could not encode request: {exc}") from exc

    async def consume(uid: int) -> AsyncIterator[Any]:
        async for ack in state.wait_for_ack(uid):
            if getattr(ack, "error", None):
                raise GenerationError(ack.error, code=getattr(ack, "error_code", None))
            yield ack
            if ack.finished:
                return

    def releases_siblings(ack: Any) -> bool:
        # The first reply only reports admission; the prompt is cached by the first sampled token.
        return ack.finished or ack.completion_tokens_delta > 0

    return ChoiceFanOut(n, state, submit, consume, releases_siblings)


async def stream_completion_chunks(
    fan_out: ChoiceFanOut, req: CompletionRequest, state: Any
) -> AsyncIterator[bytes]:
    completion_id = f"cmpl-{fan_out.uids[0]}" if fan_out.uids else f"cmpl-{uuid.uuid4().hex}"

    def chunk(choices: list[dict[str, Any]], **extra: Any) -> dict[str, Any]:
        return {
            "id": completion_id,
            "object": "text_completion.chunk",
            "created": int(time.time()),
            "model": req.model,
            "choices": choices,
            **extra,
        }

    usage = GenUsage()
    text_offsets = [0] * req.n
    unfinished = req.n
    # the request's timings: choice 0's scheduler spans, as on the buffered path
    raw_timings: dict[str, Any] | None = None
    include_usage = bool(req.stream_options and req.stream_options.include_usage)
    continuous_usage = include_usage and bool(req.stream_options.continuous_usage_stats)

    def emit(payload: dict[str, Any]) -> bytes:
        if continuous_usage:
            payload["usage"] = _reported_usage(state, usage)
        # per-token: same request-side check as the chat stream - the terminal ack carries
        # timings for every request, only the flag decides who gets a block on each chunk
        if req.timings_per_token and (t := timings_block(state, raw_timings)) is not None:
            payload["timings"] = t
        return _sse(payload)

    try:
        async with contextlib.aclosing(fan_out.events()) as events:
            async for index, ack in events:
                if index == 0:
                    if getattr(ack, "timings", None) is not None:
                        raw_timings = ack.timings
                    usage.prompt_tokens += ack.prompt_tokens_delta
                    usage.cached_tokens += ack.cached_tokens
                usage.completion_tokens += ack.completion_tokens_delta
                if ack.incremental_output:
                    yield emit(chunk([{
                        "text": ack.incremental_output,
                        "index": index,
                        "finish_reason": None,
                        "logprobs": (
                            completions_logprobs([ack.logprobs], text_offsets[index])
                            if req.logprobs is not None and ack.logprobs is not None
                            else None
                        ),
                    }]))
                    text_offsets[index] += len(ack.incremental_output)
                if ack.finished:
                    finish_reason = getattr(ack, "finish_reason", None) or "stop"
                    done_chunk = chunk(
                        [{"text": "", "index": index, "finish_reason": finish_reason, "logprobs": None}]
                    )
                    unfinished -= 1
                    # timings ride the stream's LAST chunk only: the request's last finish
                    # chunk when no usage chunk follows
                    if not unfinished and not include_usage and (
                        t := timings_block(state, raw_timings)
                    ) is not None:
                        done_chunk["timings"] = t
                    yield emit(done_chunk)
    except GenerationError as exc:
        yield _sse({"error": {"message": str(exc), "type": _reply_error_type(exc.code), "code": exc.code}})
        yield b"data: [DONE]\n\n"
        return

    if include_usage:
        final = chunk([], usage=_reported_usage(state, usage))
        if (t := timings_block(state, raw_timings)) is not None:
            final["timings"] = t
        yield _sse(final)
    yield b"data: [DONE]\n\n"


def _reply_error_type(code: str | None) -> str:
    return "server_error" if code == BACKEND_FAILED else "invalid_request_error"


def _reply_error_response(message: str, code: str | None) -> JSONResponse:
    """A failed generation reply: a dead backend is a server fault (500), anything else a bad request."""
    status = 500 if code == BACKEND_FAILED else 400
    return create_error_response(message, status_code=status, err_type=_reply_error_type(code), code=code)


def create_error_response(
    message: str,
    status_code: int = 400,
    err_type: str = "invalid_request_error",
    param: str | None = None,
    code: str | None = None,
) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={
            "error": {
                "message": message,
                "type": err_type,
                "param": param,
                "code": code,
            }
        },
    )


def _resolve_sampling(
    req: ChatCompletionRequest | CompletionRequest,
    model_sampling: dict[str, Any],
    default_max_tokens: int = DEFAULT_MAX_OUTPUT_TOKENS,
    timings_per_token: bool = False,
) -> SamplingParams:
    sampling_params = resolve_sampling(
        temperature=req.temperature,
        top_k=req.top_k,
        top_p=req.top_p,
        max_tokens=req.max_tokens,
        ignore_eos=req.ignore_eos,
        model_sampling=model_sampling,
        stop=req.stop,
        default_max_tokens=default_max_tokens,
        presence_penalty=req.presence_penalty,
        frequency_penalty=req.frequency_penalty,
        timings_per_token=timings_per_token,
    )
    if isinstance(req, CompletionRequest) and req.logprobs is not None:
        sampling_params.logprobs = True
        sampling_params.top_logprobs = req.logprobs
    return sampling_params


def _sampling_error_param(exc: ValueError) -> str | None:
    message = str(exc)
    fields = ("max_tokens", "presence_penalty", "frequency_penalty")
    return next((name for name in fields if message.startswith(name)), None)


def _tools_for_template(req: ChatCompletionRequest) -> list[dict[str, Any]] | None:
    if not _should_parse_tools(req):
        return None

    tools = req.tools or []
    if isinstance(req.tool_choice, ToolChoiceObject):
        selected = req.tool_choice.function.name
        tools = [tool for tool in tools if tool.function.name == selected]

    return [tool.model_dump(exclude_none=True) for tool in tools]


def _should_parse_tools(req: ChatCompletionRequest) -> bool:
    return bool(req.tools) and req.tool_choice != "none"


def _tool_calls_to_openai(calls: list[ToolCallItem]) -> list[dict[str, Any]]:
    result = []
    for index, call in enumerate(calls):
        result.append(
            {
                "id": _tool_call_id(call.name, index),
                "index": index,
                "type": "function",
                "function": {
                    "name": call.name,
                    "arguments": call.parameters,
                },
            }
        )
    return result


def _tool_call_deltas(calls: list[ToolCallItem], start_index: int = 0) -> list[dict[str, Any]]:
    """OpenAI tool_calls stream deltas. ``start_index`` offsets the slot index so
    calls arriving across multiple ToolCallsDelta events (streamed one per call as
    each closes) don't all collapse into slot 0."""
    deltas: list[dict[str, Any]] = []
    for offset, call in enumerate(calls):
        index = start_index + offset
        call_id = _tool_call_id(call.name, index)
        deltas.append(
            {
                "index": index,
                "id": call_id,
                "type": "function",
                "function": {"name": call.name, "arguments": ""},
            }
        )
        deltas.append({"index": index, "function": {"arguments": call.parameters}})
    return deltas


def _tool_call_id(name: str | None, index: int) -> str:
    prefix = (name or "tool").replace("_", "-")[:24]
    return f"call_{prefix}_{index}_{uuid.uuid4().hex[:8]}"


def _chat_chunk(req: ChatCompletionRequest, uid: int, choices: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "id": f"chatcmpl-{uid}",
        "object": "chat.completion.chunk",
        "created": int(time.time()),
        "model": req.model,
        "choices": choices,
    }


def _sse(payload: dict[str, Any]) -> bytes:
    return f"data: {json.dumps(payload, ensure_ascii=False)}\n\n".encode()


def _reported_cached(state: Any, cached_tokens: int) -> int:
    """The prefix-cache hit to report; 0 unless --enable-cache-report is set."""
    return cached_tokens if getattr(state.config, "enable_cache_report", False) else 0


def _reported_usage(state: Any, usage: GenUsage) -> dict[str, Any]:
    return _usage(usage.prompt_tokens, usage.completion_tokens, _reported_cached(state, usage.cached_tokens))


def _usage(prompt_tokens: int, completion_tokens: int, cached_tokens: int = 0) -> dict[str, Any]:
    usage: dict[str, Any] = {
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": prompt_tokens + completion_tokens,
    }
    # sglang convention: the details object appears only for a nonzero hit, so a
    # disabled report and a 0-token hit serialize identically.
    if cached_tokens > 0:
        usage["prompt_tokens_details"] = {"cached_tokens": cached_tokens}
    return usage


def _response_format_unsupported(response_format: dict[str, Any] | None) -> bool:
    # We have no constrained/guided decoding; only plain text ('text' or unset) is honored.
    return response_format is not None and response_format.get("type") not in (None, "text")


def _completion_unsupported_reason(req: CompletionRequest) -> str | None:
    logprobs_error = completion_logprobs_error(req)
    if logprobs_error is not None:
        return logprobs_error
    if req.echo:
        return "echo is not supported"
    if req.suffix is not None:
        return "suffix is not supported"
    if req.logit_bias is not None:
        return "logit_bias is not supported"
    if _response_format_unsupported(req.response_format):
        return "response_format json_object/json_schema is not supported (no constrained decoding)"
    return None


async def _token_prompt_error(state: Any, prompts: list[list[int]]) -> str | None:
    """Why token-id prompts cannot run (empty, or an id outside the tokenizer's vocabulary), or None."""
    if any(not p for p in prompts):
        return "a token-id prompt must not be empty"
    build = getattr(state, "frontend_tokenizer", None)
    vocab = len((await asyncio.to_thread(build)).tokenizer) if build is not None else None
    for p in prompts:
        bad = next((t for t in p if t < 0 or (vocab is not None and t >= vocab)), None)
        if bad is not None:
            return f"token id {bad} is outside the vocabulary" + (f" (0..{vocab - 1})" if vocab else "")
    return None


def _is_token_prompt(prompt: Any) -> bool:
    return (
        isinstance(prompt, list)
        and bool(prompt)
        and (
            all(isinstance(item, int) for item in prompt)
            or all(isinstance(item, list) and all(isinstance(token, int) for token in item) for item in prompt)
        )
    )


async def _effort_fields(state: Any) -> tuple[list[str] | None, str | None]:
    """The checkpoint's probed effort vocabulary for /v1/models, or (None, None)
    when there is no frontend tokenizer, it fails to build, or the model has no
    effort knob — a metadata route must never 500 over this."""
    build = getattr(state, "frontend_tokenizer", None)
    if build is None:
        return None, None
    try:
        manager = await asyncio.to_thread(build)
        profile = await asyncio.to_thread(manager.effort_profile)
    except Exception:  # noqa: BLE001 -- metadata only; the generation path reports real faults
        return None, None
    from freetoken.tokenizer.effort import effective_efforts

    served = effective_efforts(profile)
    if not served:
        return None, None
    ordered = sorted(served, key=lambda name: -EFFORT_SCALE.get(name, 0.0))
    return ordered, profile.default


def _served_model_name(state: Any) -> str:
    return getattr(state.config, "served_model_name", None) or state.config.model_path


def _model_context_length(state: Any) -> int | None:
    """The usable context: ``min(model ceiling, allocated KV tokens)``.

    This is the clamp the engine already applies to its own ``max_seq_len`` (Engine.__init__,
    and again in _refresh_seq_state after a rebuild), and therefore the limit the scheduler
    admits against. The frontend process holds an unclamped ServerArgs copy, so publishing
    ``config.max_seq_len`` here advertised the model's positional ceiling instead -- e.g. 262144
    against a 178176-token pool, so the engine and this route disagreed about one quantity.

    `ft launch` reads this to size each agent's context window (opencode's ``limit.context``,
    codex's ``context_window``, ``CLAUDE_CODE_MAX_CONTEXT_TOKENS``), so overstating it stops
    those agents compacting before the KV pool runs out.
    """
    try:  # never 500 a metadata route: max_seq_len walks into the HF config on some builds
        value = int(state.config.max_seq_len)
    except Exception:  # noqa: BLE001
        return None
    if value <= 0:
        return None
    try:
        # Local import: api_server imports this module, so a module-level one would cycle.
        from .api_server import kv_pool_geometry

        num_pages, _ = kv_pool_geometry(state)
        # Only the engine's meta knows the resolved page size; the frontend's config copy may not.
        page_size = int((getattr(state, "cache_pools", None) or {}).get("page_size", 0) or 0)
        kv_tokens = num_pages * page_size
    except Exception:  # noqa: BLE001
        kv_tokens = 0
    # 0 before the ("meta", …) ack lands; the ceiling is the best available answer until then.
    return min(value, kv_tokens) if kv_tokens > 0 else value
