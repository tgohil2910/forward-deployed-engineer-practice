import time
from typing import Callable, List, Tuple


class ProviderCircuitBreaker:
    def __init__(self, failure_threshold: int = 3, reset_seconds: float = 30.0):
        self.failure_threshold = failure_threshold
        self.reset_seconds = reset_seconds
        self.failures = 0
        self.opened_at = 0.0

    def allow(self) -> bool:
        if self.failures < self.failure_threshold:
            return True
        if time.time() - self.opened_at > self.reset_seconds:
            self.failures = 0
            return True
        return False

    def record_failure(self) -> None:
        self.failures += 1
        if self.failures >= self.failure_threshold:
            self.opened_at = time.time()


def call_with_fallback(providers: List[Tuple[str, ProviderCircuitBreaker, Callable]], prompt: str) -> dict:
    for name, cb, fn in providers:
        if not cb.allow():
            continue
        try:
            return {"provider": name, "response": fn(prompt)}
        except Exception:
            cb.record_failure()
    raise RuntimeError("All LLM gateway providers tripped or failed")
