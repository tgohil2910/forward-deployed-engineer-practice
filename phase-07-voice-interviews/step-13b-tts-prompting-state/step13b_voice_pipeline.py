import re
from typing import Iterator


def stream_voice_chunks(tokens: Iterator[str], min_chars: int = 22) -> Iterator[str]:
    buf = ""
    for tok in tokens:
        buf += tok
        if len(buf) >= min_chars and re.search(r"[.!?,\n]\s*$", buf):
            yield buf.strip()
            buf = ""
    if buf.strip():
        yield buf.strip()
