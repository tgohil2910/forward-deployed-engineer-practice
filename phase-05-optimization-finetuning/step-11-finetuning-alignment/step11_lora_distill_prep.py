def lora_param_count(hidden_dim: int, num_layers: int, rank: int = 16, proj_matrices_per_layer: int = 4) -> dict:
    per_proj = 2 * hidden_dim * rank
    total_lora = per_proj * proj_matrices_per_layer * num_layers
    approx_base = (hidden_dim ** 2) * proj_matrices_per_layer * num_layers
    return {
        "trainable_lora_params": total_lora,
        "frozen_proj_params": approx_base,
        "trainable_pct": round(100.0 * total_lora / max(approx_base, 1), 3),
    }
