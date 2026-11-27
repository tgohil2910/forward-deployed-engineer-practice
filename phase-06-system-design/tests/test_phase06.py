import importlib.util
from pathlib import Path

def _load(rel):
    p = Path(__file__).resolve().parents[1] / rel
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_tco_and_gateway():
    t = _load("step-12a-hardware-deployment/step12a_infra_tco.py")
    low_vol = t.monthly_api_vs_gpu_breakeven(50_000, 1000, 300, 0.5, 1.5, 1800.0, 2000.0)
    assert low_vol["cheaper_option"] == "managed_api"

    g = _load("step-12b-llm-gateway-design/step12b_gateway_sim.py")
    cb1, cb2 = g.ProviderCircuitBreaker(1), g.ProviderCircuitBreaker(1)
    def fail(_): raise TimeoutError("503")
    res = g.call_with_fallback([("primary", cb1, fail), ("backup", cb2, lambda p: "ok:" + p)], "hi")
    assert res["provider"] == "backup" and not cb1.allow()
