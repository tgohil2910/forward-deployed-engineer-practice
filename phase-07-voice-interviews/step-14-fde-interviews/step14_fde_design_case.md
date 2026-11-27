# Step 14 FDE System Design Case Template: 500-Seat Insurance Claims Copilot

1. **Discovery & SLAs:** Target QPS, p95 TTFT, PII/VPC boundaries, abstention accuracy.
2. **Retrieval & Model Routing:** OCR + Parent-Child + Hybrid RRF + Cross-Encoder + Tiered SLM/LRM Router.
3. **Agent Tools & HITL:** MCP Claim Lookup (Read) vs Adjudication Payout (HITL Gate).
4. **Evals & Observability:** Golden 250-claim test suite, LLM-as-a-Judge Faithfulness, OTel trace IDs.
5. **Security & Scale Economics:** Indirect injection defense, Gateway failover, GPU vs API TCO.
