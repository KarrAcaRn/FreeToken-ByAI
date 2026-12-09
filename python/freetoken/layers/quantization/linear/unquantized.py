"""bf16 Linear: the low-M Triton kernel where it beats cuBLAS on this GPU, else torch; no scheme."""

from __future__ import annotations

from typing import Any

import torch
import torch.nn.functional as F

from ..registry import LayerKind, register_method
from ..scheme import QuantKind
from .base import LinearConfig, LinearKernel, LinearMethod


class TorchLinearKernel(LinearKernel):
    name = "torch"

    def apply(self, layer: Any, x: torch.Tensor) -> torch.Tensor:
        # an fp32 activation stream (DeepSeek-V4's compressors) upcasts the bf16 weight on the fly, as the reference does
        w, b = layer.weight, layer.bias
        if w.dtype != x.dtype:
            w = w.to(x.dtype)
            b = b.to(x.dtype) if b is not None else None
        return F.linear(x, w, b)


class TritonLinearKernel(TorchLinearKernel):
    """``bf16_linear``: per call, the split-K Triton kernel where its architecture's rule says it beats cuBLAS, else torch."""

    name = "triton"

    def worth_it(self, cfg: LinearConfig) -> bool:
        # NOTE: usable everywhere, so `linear=triton` (aimed at the quantized tables) still builds; bf16_linear runs torch where no rule is timed
        from freetoken.kernel.triton.bf16_linear import triton_path_enabled

        return torch.cuda.is_available() and triton_path_enabled(torch.cuda.current_device())

    def apply(self, layer: Any, x: torch.Tensor) -> torch.Tensor:
        from freetoken.kernel.triton.bf16_linear import bf16_linear

        if x.dtype != layer.weight.dtype:
            return super().apply(layer, x)
        return bf16_linear(x, layer.weight, layer.bias)


# Smaller outputs are routers and gate projections (MoE gate, GDN in_proj_ba): cheap to read
# and precision-sensitive, so the opt-in fp8 kernel leaves them in bf16.
ONLINE_FP8_MIN_OUT_FEATURES = 1024
_keep_lm_head_bf16 = False


def keep_lm_head_bf16(keep: bool) -> None:
    """Leave the LM head in bf16 under online fp8: the DSpark draft folds the target's head into its own tables in bf16."""
    global _keep_lm_head_bf16
    _keep_lm_head_bf16 = keep


class OnlineFp8LinearKernel(TritonLinearKernel):
    """Opt-in (``--online-quant fp8``): a bf16 checkpoint's weight is quantized at load to e4m3
    with one fp32 scale per output row and read through the W8A16 kernels, halving the bytes a
    bandwidth-bound decode step streams. Changes the model's numerics, so never auto-picked."""

    name = "fp8"

    def unusable_reason(self, cfg: LinearConfig) -> str | None:
        return None if torch.cuda.is_available() else "no CUDA device"

    def worth_it(self, cfg: LinearConfig) -> bool:
        return False

    @staticmethod
    def converts(layer: Any, w: torch.Tensor) -> bool:
        if w.dim() != 2 or w.dtype not in (torch.bfloat16, torch.float16) or w.shape[0] < ONLINE_FP8_MIN_OUT_FEATURES:
            return False
        # set by a model whose own kernel reads the weight as bf16
        if getattr(layer, "keeps_bf16_weight", False):
            return False
        if _keep_lm_head_bf16:
            from freetoken.layers.embedding import ParallelLMHead

            return not isinstance(layer, ParallelLMHead)
        return True

    def finalize(self, layer: Any) -> None:
        w = layer.weight
        if not w.is_cuda or not self.converts(layer, w):
            return
        # row chunks bound the fp32 temporaries (a 248k-vocab lm_head is 5 GB in fp32)
        q = torch.empty(w.shape, dtype=torch.float8_e4m3fn, device=w.device)
        scale = torch.empty(w.shape[0], dtype=torch.float32, device=w.device)
        rows = max(1, (64 << 20) // w.shape[1])
        for r0 in range(0, w.shape[0], rows):
            chunk = w[r0 : r0 + rows].float()
            s = chunk.abs().amax(dim=1).clamp(min=1e-12) / torch.finfo(torch.float8_e4m3fn).max
            q[r0 : r0 + rows] = (chunk / s[:, None]).to(torch.float8_e4m3fn)
            scale[r0 : r0 + rows] = s
        layer.weight = q
        layer.online_fp8_scale = scale

    def apply(self, layer: Any, x: torch.Tensor) -> torch.Tensor:
        scale = getattr(layer, "online_fp8_scale", None)
        if scale is None:
            return super().apply(layer, x)
        from freetoken.kernel.triton.fp8_pertensor_linear import fp8_pertensor_linear

        return fp8_pertensor_linear(x, layer.weight, scale, layer.bias)


@register_method(QuantKind.NONE, LayerKind.LINEAR)
class UnquantizedLinearMethod(LinearMethod):
    candidates = (TritonLinearKernel, TorchLinearKernel, OnlineFp8LinearKernel)
    split_dims = {"weight": (0, 1)}

    def create_weights(self, layer: Any) -> None:
        g = self.cfg
        layer.weight = torch.empty(g.out_features, g.in_features)
