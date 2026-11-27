# Forward Deployed Engineer — Practice Labs & Tests

Companion hands-on starter repository for **Course 119: Forward Deployed Engineer (12 Weeks / 72 Hours)** on [lms.triple5.online](https://lms.triple5.online/course/view.php?id=119).

- **Mentors:** Prof. Tushar Gohil (Lead Mentor) & Prof. Ashish Kharvar (Co-Mentor), Dept. of IT / AI & DS, SCET Surat
- **Curriculum Attribution:** Modeled on [amitshekhariitbhu/forward-deployed-engineer-roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap) by **Amit Shekhar** ([Outcome School](https://outcomeschool.com)), Apache-2.0.

## Repository Structure (Steps 0–14)
| Phase Folder | Steps | Practice Modules |
| :--- | :---: | :--- |
| `phase-01-foundations/` | Steps 0–3 | Discovery triage, ML essentials, LLM sampling/logprobs, tiered LLM router |
| `phase-02-context-rag/` | Steps 4–5 | Prefix-cache context manager, ACL chunking & BM25, RRF + semantic cache |
| `phase-03-agents-tools/` | Steps 6–7 | Bounded ReAct + HITL, MCP server & memory, LangGraph cyclical harness |
| `phase-04-evals-security/` | Steps 8–9 | Golden eval harness, OpenTelemetry spans tracer, injection & PII guardrails |
| `phase-05-optimization-finetuning/` | Steps 10–11 | GPU VRAM planner, speculative decode/GGUF/vLLM selector, LoRA/DPO prep |
| `phase-06-system-design/` | Step 12 | Cloud vs self-host TCO calculator, circuit-breaker LLM gateway |
| `phase-07-voice-interviews/` | Steps 13–14 | WebRTC turn/barge-in controller, TTS clause chunker, SIP/DTMF/AMD bridge, Design RFC |

## Quickstart & Running Tests
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```
