import importlib.util
from pathlib import Path

def _load(rel):
    p = Path(__file__).resolve().parents[1] / rel
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_agents_mcp_and_graph():
    a = _load("step-06a-agent-loops/step06a_agent_loops.py")
    seq = iter([
        {"type": "tool", "tool": "issue_refund", "args": {"amount": 500}},
        {"type": "final", "content": "Escalated"},
    ])
    res = a.run_bounded_react({"issue_refund": lambda amount: "OK"}, lambda _: next(seq), "Refund", hitl_approve=lambda t, args: False)
    assert res["status"] == "completed"
    assert any("HITL_DENIED" in x["content"] for x in res["trace"])

    m = _load("step-06b-memory-mcp-multiagent/step06b_mcp_memory.py")
    srv = m.InMemoryMCPServer("crm")
    srv.register(m.MCPTool("ping", "Ping CRM", {}, lambda: "pong"))
    assert srv.call_tool("ping", {})["content"] == "pong"

    g_mod = _load("step-07-harness-langgraph/step07_langgraph_harness.py")
    g = g_mod.MiniStateGraph()
    g.add_node("draft", lambda s: {**s, "attempts": s["attempts"] + 1})
    g.add_conditional_edges("draft", lambda s: "__END__" if s["attempts"] >= 2 else "draft")
    out = g.invoke({"attempts": 0}, "draft")
    assert out["attempts"] == 2
