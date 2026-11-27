import importlib.util
from pathlib import Path

def _load(rel):
    p = Path(__file__).resolve().parents[1] / rel
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_inference_and_lora():
    v = _load("step-10a-inference-internals/step10a_vram_capacity_planner.py")
    est = v.estimate_vram_gb(8.0, 2.0, 32, 8, 128, 8192, 32)
    assert est["weights_gb"] == 16.0 and est["kv_cache_gb"] > 0

    sp = _load("step-10b-quantization-engines/step10b_quant_spec_sim.py")
    assert sp.expected_tokens_per_step(0.8, 4) > 2.5

    lr = _load("step-11-finetuning-alignment/step11_lora_distill_prep.py")
    res = lr.lora_param_count(4096, 32, 16)
    assert res["trainable_pct"] < 1.0
