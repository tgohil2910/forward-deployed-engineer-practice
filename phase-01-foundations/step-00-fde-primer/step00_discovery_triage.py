from dataclasses import dataclass
from typing import List


@dataclass
class EngagementProfile:
    uses_private_changing_docs: bool
    needs_strict_citations: bool
    multi_step_external_actions: bool
    sub_500ms_latency_budget: bool
    on_prem_vram_gb: int
    needs_custom_format_or_tone: bool
    labeled_examples_count: int


def recommend_fde_stack(p: EngagementProfile) -> dict:
    pillars: List[str] = ["Baseline LLM + Structured Outputs"]
    warnings: List[str] = []

    if p.uses_private_changing_docs or p.needs_strict_citations:
        pillars.append("Hybrid RAG (BM25 + Dense + Reranker + Citation Enforcement)")
    if p.multi_step_external_actions:
        pillars.append("Bounded Agent Loop + MCP Tool Servers + HITL Checkpoints")
    if p.needs_custom_format_or_tone and p.labeled_examples_count >= 500:
        pillars.append("LoRA / SFT Specialization on Compact Model")
    elif p.needs_custom_format_or_tone:
        warnings.append("Defer fine-tuning: collect >=500 verified golden traces first; use few-shot + schemas now.")
    if 0 < p.on_prem_vram_gb <= 24:
        pillars.append("Quantized SLM (AWQ/GGUF 4-bit) on vLLM/llama.cpp")
    if p.sub_500ms_latency_budget:
        pillars.append("LLM Router (SLM fast-path) + Streaming + Prompt/Semantic Cache")

    return {"recommended_pillars": pillars, "fde_warnings": warnings}
