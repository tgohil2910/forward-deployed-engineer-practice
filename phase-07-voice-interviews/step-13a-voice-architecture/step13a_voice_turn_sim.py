from enum import Enum


class VoiceState(str, Enum):
    LISTENING = "LISTENING"
    THINKING = "THINKING"
    SPEAKING = "SPEAKING"


class VoiceTurnController:
    def __init__(self):
        self.state = VoiceState.LISTENING
        self.active_generation_id = 0

    def on_user_speech_start(self) -> dict:
        cancelled_gen = None
        if self.state in (VoiceState.SPEAKING, VoiceState.THINKING):
            cancelled_gen = self.active_generation_id
            self.active_generation_id += 1
        self.state = VoiceState.LISTENING
        return {"state": self.state.value, "cancelled_generation_id": cancelled_gen}

    def on_end_of_turn(self, semantic_complete: bool, silence_ms: int) -> dict:
        threshold = 280 if semantic_complete else 950
        if silence_ms >= threshold:
            self.state = VoiceState.THINKING
            self.active_generation_id += 1
            return {"triggered": True, "generation_id": self.active_generation_id}
        return {"triggered": False, "wait_more_ms": threshold - silence_ms}
