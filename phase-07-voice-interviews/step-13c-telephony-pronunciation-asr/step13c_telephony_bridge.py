def normalize_for_tts(text: str, pron_dict: dict) -> str:
    out = text
    for term, phonetic in pron_dict.items():
        out = out.replace(term, phonetic)
    return out
