def monthly_api_vs_gpu_breakeven(
    monthly_requests: int,
    avg_in_tokens: int,
    avg_out_tokens: int,
    api_in_per_1m: float,
    api_out_per_1m: float,
    gpu_monthly_cost: float,
    gpu_sustained_tps: float,
) -> dict:
    api_cost = (monthly_requests * avg_in_tokens / 1e6) * api_in_per_1m + (
        monthly_requests * avg_out_tokens / 1e6
    ) * api_out_per_1m
    needed_tokens = monthly_requests * (avg_in_tokens * 0.2 + avg_out_tokens)
    capacity_tokens = gpu_sustained_tps * 86400 * 30 * 0.35
    gpus_needed = max(1, int(-(-needed_tokens // capacity_tokens)))
    self_host_cost = gpus_needed * gpu_monthly_cost
    return {
        "api_monthly_usd": round(api_cost, 2),
        "self_host_gpus_needed": gpus_needed,
        "self_host_monthly_usd": round(self_host_cost, 2),
        "cheaper_option": "self_host" if self_host_cost < api_cost else "managed_api",
    }
