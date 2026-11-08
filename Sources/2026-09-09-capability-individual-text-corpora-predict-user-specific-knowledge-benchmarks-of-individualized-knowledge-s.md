---
type: capability-source
source_type: arxiv
capability_type: rag_memory
relevance_score: 46
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-09-09-capability-individual-text-corpora-predict-user-specific-knowledge-benchmarks-of-individualized-knowledge-s.md"
hermes_lane: research-ops
discovered: 2026-09-09
source: "https://arxiv.org/abs/2609.08532v1"
projects: [pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi]
---

# Individual Text Corpora Predict User-Specific Knowledge: Benchmarks of Individualized Knowledge Simulation

This study examines whether individual text corpora (ICs) from search histories can be used to simulate individual knowledge. We collected ICs from 316 adults, who answered 36 multiple-choice knowledge items, and compared several large language models (LLMs) on this task, of which only Qwen3-1.7B proved viable. After task-specific fine-tuning via Low-Rank Adaptation (LoRA), Qwen3-1.7B outperformed both participants and a representative German norm sample on publicly available items. On non-public questions, however, the LLM performed worse than our participants, suggesting possible training data contamination for the public questions. When integrating ICs into retrieval-augmented generation

- Source: https://arxiv.org/abs/2609.08532v1
- Matched projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability type: rag_memory
- Expected leverage: low
- Effort: 1-3 days spike
- Risk: research-only until independently reproduced
- Recommended action: ignore unless repeated by future scans
- CRM intake: blocked approval task proposal
- Hermes lane: research-ops
