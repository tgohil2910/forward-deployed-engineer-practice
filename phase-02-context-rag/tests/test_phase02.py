import importlib.util
from pathlib import Path

def _load(rel):
    p = Path(__file__).resolve().parents[1] / rel
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_context_and_rag():
    c = _load("step-04-context-engineering/step04_context_engine.py")
    cm = c.ContextManager("Static Policy", pinned_facts=["SLA=Enterprise"])
    for i in range(10):
        cm.add_turn("user", f"msg {i}")
    msgs = cm.render_messages("<retrieved>fact</retrieved>", "latest?")
    assert msgs[0]["content"] == "Static Policy"
    assert "SLA=Enterprise" in msgs[1]["content"]

    b = _load("step-05a-rag-core/step05a_ingestion_bm25.py")
    bm = b.MiniBM25(["Install guide for widget", "Exact replacement part SKU-9941-B spec", "General FAQ"])
    scores = bm.score("SKU-9941-B")
    assert scores[1] > scores[0] and scores[1] > scores[2]

    r = _load("step-05b-advanced-rag/step05b_advanced_rag.py")
    fused = r.reciprocal_rank_fusion([["d2", "d1", "d3"], ["d1", "d4", "d2"]])
    assert fused[0][0] in {"d1", "d2"}
