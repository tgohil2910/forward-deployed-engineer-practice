import time
import uuid
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class Span:
    name: str
    start_ms: float
    duration_ms: float = 0.0
    attrs: Dict[str, Any] = field(default_factory=dict)


class TraceRecorder:
    def __init__(self, tenant: str):
        self.trace_id = str(uuid.uuid4())[:8]
        self.tenant = tenant
        self.spans: List[Span] = []

    @contextmanager
    def span(self, name: str, **attrs):
        s = Span(name=name, start_ms=time.perf_counter() * 1000, attrs=dict(attrs))
        try:
            yield s
        finally:
            s.duration_ms = round(time.perf_counter() * 1000 - s.start_ms, 3)
            self.spans.append(s)

    def summary(self) -> dict:
        return {
            "trace_id": self.trace_id,
            "tenant": self.tenant,
            "total_ms": round(sum(s.duration_ms for s in self.spans), 3),
            "spans": [{"name": s.name, "ms": s.duration_ms, "attrs": s.attrs} for s in self.spans],
        }
