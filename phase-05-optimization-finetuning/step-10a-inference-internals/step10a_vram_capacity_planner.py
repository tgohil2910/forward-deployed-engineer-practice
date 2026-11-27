def estimate_vram_gb(
    params_b: float,
    precision_bytes: float,
    layers: int,
    kv_heads: int,
    head_dim: int,
    seq_len: int,
    batch_size: int,
    kv_bytes: float = 2.0,
) -> dict:
    weights_gb = params_b * precision_bytes
    kv_per_tok = 2 * layers * kv_heads * head_dim * kv_bytes
    kv_total_gb = (kv_per_tok * seq_len * batch_size) / (1024 ** 3)
    overhead_gb = 1.5 + 0.1 * weights_gb
    return {
        "weights_gb": round(weights_gb, 2),
        "kv_cache_gb": round(kv_total_gb, 2),
        "total_gb": round(weights_gb + kv_total_gb + overhead_gb, 2),
    }
