from dataclasses import dataclass
from enum import Enum


class ModelTier(str, Enum):
    SLM_FAST = "slm-8b-fast"
    MID_MOE = "moe-balanced"
    LRM_DEEP = "lrm-reasoning"
    VLM_VISION = "vlm-multimodal"


@dataclass
class RouteRequest:
    prompt: str
    has_images: bool = False
    requires_formal_proof_or_codegen: bool = False
    max_latency_ms: int = 2000


def route_query(req: RouteRequest) -> dict:
    if req.has_images:
        return {"tier": ModelTier.VLM_VISION, "reason": "Visual payload requires patch encoder"}
    low = req.prompt.lower()
    hard_signals = ("reconcile", "sql migration", "root cause", "compare contracts", "prove")
    if req.requires_formal_proof_or_codegen or any(k in low for k in hard_signals):
        if req.max_latency_ms >= 1500:
            return {"tier": ModelTier.LRM_DEEP, "reason": "Multi-step reasoning within budget"}
        return {"tier": ModelTier.MID_MOE, "reason": "Complex query capped by tight SLA"}
    if len(req.prompt) < 180:
        return {"tier": ModelTier.SLM_FAST, "reason": "Short routine request optimal for SLM"}
    return {"tier": ModelTier.MID_MOE, "reason": "General synthesis default"}
