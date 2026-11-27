import importlib.util
from pathlib import Path

def _load(rel):
    p = Path(__file__).resolve().parents[1] / rel
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_voice_and_telephony():
    vt = _load("step-13a-voice-architecture/step13a_voice_turn_sim.py")
    ctrl = vt.VoiceTurnController()
    assert not ctrl.on_end_of_turn(semantic_complete=False, silence_ms=500)["triggered"]
    turn = ctrl.on_end_of_turn(semantic_complete=True, silence_ms=320)
    assert turn["triggered"]
    barge = ctrl.on_user_speech_start()
    assert barge["cancelled_generation_id"] == turn["generation_id"]

    vp = _load("step-13b-tts-prompting-state/step13b_voice_pipeline.py")
    chunks = list(vp.stream_voice_chunks(iter(["Hello ", "world, your order is ready. ", "Thank you!"]), min_chars=15))
    assert len(chunks) == 2

    tb = _load("step-13c-telephony-pronunciation-asr/step13c_telephony_bridge.py")
    assert "Triple Five" in tb.normalize_for_tts("Welcome to Triple5 LMS.", {"Triple5": "Triple Five"})
