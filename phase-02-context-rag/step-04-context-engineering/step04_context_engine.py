from dataclasses import dataclass, field
from typing import List


@dataclass
class ContextManager:
    system_prompt: str
    pinned_facts: List[str] = field(default_factory=list)
    history: List[dict] = field(default_factory=list)
    compacted_summary: str = ""
    max_raw_turns: int = 4

    def add_turn(self, role: str, content: str) -> None:
        self.history.append({"role": role, "content": content})
        if len(self.history) > self.max_raw_turns * 2:
            self._compact_oldest()

    def _compact_oldest(self) -> None:
        evicted = self.history[:-4]
        self.history = self.history[-4:]
        lines = [f"- {m['role']}: {m['content'][:120]}" for m in evicted]
        self.compacted_summary = (self.compacted_summary + "\n" + "\n".join(lines)).strip()[-2000:]

    def render_messages(self, live_context_xml: str, user_query: str) -> List[dict]:
        msgs = [{"role": "system", "content": self.system_prompt}]
        if self.pinned_facts or self.compacted_summary:
            mem = "<session_state>\n"
            if self.pinned_facts:
                mem += "<pinned>" + "; ".join(self.pinned_facts) + "</pinned>\n"
            if self.compacted_summary:
                mem += f"<summary>{self.compacted_summary}</summary>\n"
            mem += "</session_state>"
            msgs.append({"role": "user", "content": mem})
        msgs.extend(self.history)
        msgs.append({"role": "user", "content": f"{live_context_xml}\n<query>{user_query}</query>"})
        return msgs
