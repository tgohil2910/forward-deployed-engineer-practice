import math
from typing import Iterable, List


def softmax(logits: List[float], temperature: float = 1.0) -> List[float]:
    t = max(temperature, 1e-6)
    m = max(logits)
    exps = [math.exp((z - m) / t) for z in logits]
    total = sum(exps)
    return [e / total for e in exps]


def precision_recall_f1(y_true: Iterable[int], y_pred: Iterable[int]) -> dict:
    tp = fp = fn = 0
    for yt, yp in zip(y_true, y_pred):
        if yt == 1 and yp == 1:
            tp += 1
        elif yt == 0 and yp == 1:
            fp += 1
        elif yt == 1 and yp == 0:
            fn += 1
    prec = tp / max(tp + fp, 1)
    rec = tp / max(tp + fn, 1)
    f1 = 2 * prec * rec / max(prec + rec, 1e-12)
    return {"tp": tp, "fp": fp, "fn": fn, "precision": round(prec, 4), "recall": round(rec, 4), "f1": round(f1, 4)}
