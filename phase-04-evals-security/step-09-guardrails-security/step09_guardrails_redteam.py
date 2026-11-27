import re

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"exfiltrate|curl\s+http|webhook",
]
PII_PATTERNS = {
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
    "API_KEY": r"\bsk-[A-Za-z0-9]{16,}\b",
}


def screen_and_redact(text: str, source_trusted: bool = False) -> dict:
    flags = []
    if not source_trusted:
        for pat in INJECTION_PATTERNS:
            if re.search(pat, text, flags=re.IGNORECASE):
                flags.append(f"injection_match:{pat}")
    redacted = text
    for label, pat in PII_PATTERNS.items():
        if re.search(pat, redacted):
            flags.append(f"pii_redacted:{label}")
            redacted = re.sub(pat, f"[REDACTED_{label}]", redacted)
    return {"blocked": any(f.startswith("injection_match") for f in flags), "flags": flags, "clean_text": redacted}
