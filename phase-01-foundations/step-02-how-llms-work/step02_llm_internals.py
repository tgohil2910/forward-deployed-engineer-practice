import math
from typing import List, Tuple


def cosine_similarity(a: List[float], b: List[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / ((na * nb) + 1e-12)


def greedy_with_logprob(logits: List[float]) -> Tuple[int, float]:
    m = max(logits)
    exps = [math.exp(z - m) for z in logits]
    tot = sum(exps)
    probs = [e / tot for e in exps]
    idx = max(range(len(logits)), key=lambda i: logits[i])
    return idx, round(math.log(probs[idx] + 1e-12), 6)
