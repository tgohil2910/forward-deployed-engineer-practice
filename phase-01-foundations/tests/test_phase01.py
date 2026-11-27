import importlib.util
from pathlib import Path

def _load(rel):
    p = Path(__file__).resolve().parents[1] / rel
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_discovery_triage():
    m = _load("step-00-fde-primer/step00_discovery_triage.py")
    res = m.recommend_fde_stack(m.EngagementProfile(True, True, True, False, 24, True, 120))
    assert any("Hybrid RAG" in x for x in res["recommended_pillars"])
    assert any("HITL" in x for x in res["recommended_pillars"])
    assert len(res["fde_warnings"]) == 1  # defers fine-tuning < 500 examples

def test_ml_and_llm_internals():
    m1 = _load("step-01-ai-ml-essentials/step01_ml_essentials_lab.py")
    probs = m1.softmax([2.0, 1.0, 0.1])
    assert abs(sum(probs) - 1.0) < 1e-6
    prf = m1.precision_recall_f1([1, 0, 1, 0], [1, 1, 1, 0])
    assert prf["recall"] == 1.0
    m2 = _load("step-02-how-llms-work/step02_llm_internals.py")
    assert m2.cosine_similarity([1.0, 0.0], [1.0, 0.0]) > 0.999
    idx, lp = m2.greedy_with_logprob([1.0, 5.0, 0.5])
    assert idx == 1 and lp < 0.0

def test_llm_router():
    m3 = _load("step-03-model-selection-routing/step03_llm_router.py")
    r1 = m3.route_query(m3.RouteRequest("Reset password?", has_images=False))
    r2 = m3.route_query(m3.RouteRequest("Inspect chart", has_images=True))
    r3 = m3.route_query(m3.RouteRequest("Reconcile ledger entries across invoices"))
    assert r1["tier"] == m3.ModelTier.SLM_FAST
    assert r2["tier"] == m3.ModelTier.VLM_VISION
    assert r3["tier"] == m3.ModelTier.LRM_DEEP
