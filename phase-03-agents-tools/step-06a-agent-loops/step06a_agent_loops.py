from typing import Callable, Dict, Optional


def run_bounded_react(
    tools: Dict[str, Callable],
    llm_step: Callable[[list], dict],
    goal: str,
    max_steps: int = 6,
    hitl_approve: Optional[Callable[[str, dict], bool]] = None,
) -> dict:
    trace = [{"role": "user", "content": goal}]
    destructive = {"issue_refund", "delete_record", "send_external_email"}
    for step in range(1, max_steps + 1):
        action = llm_step(trace)
        if action["type"] == "final":
            return {"status": "completed", "steps": step, "answer": action["content"], "trace": trace}
        tname, args = action["tool"], action["args"]
        if tname in destructive and not (hitl_approve and hitl_approve(tname, args)):
            trace.append({"role": "tool", "content": f"HITL_DENIED:{tname}"})
            continue
        if tname not in tools:
            trace.append({"role": "tool", "content": f"UNKNOWN_TOOL:{tname}"})
            continue
        trace.append({"role": "tool", "content": str(tools[tname](**args))})
    return {"status": "budget_exhausted", "steps": max_steps, "trace": trace}
