from dataclasses import dataclass
from typing import List


@dataclass
class JudgeVerdict:
    reasoning: str
    supported_claims: int
    total_claims: int
    faithful: bool


def compute_faithfulness(verdicts: List[JudgeVerdict]) -> dict:
    total = max(len(verdicts), 1)
    pass_rate = sum(1 for v in verdicts if v.faithful) / total
    claim_ratio = sum(v.supported_claims for v in verdicts) / max(sum(v.total_claims for v in verdicts), 1)
    return {"case_pass_rate": round(pass_rate, 4), "claim_faithfulness": round(claim_ratio, 4)}
