def expected_tokens_per_step(accept_prob: float, draft_k: int) -> float:
    # Geometric draft acceptance expectancy + bonus verification token
    expected = sum((accept_prob ** i) for i in range(1, draft_k + 1)) + 1.0
    return round(expected, 3)
