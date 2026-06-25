---
type: capability-source
source_type: arxiv
capability_type: rag_memory
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-06-16-capability-learning-to-reason-by-analogy-via-retrieval-augmented-reinforcement-fine-tuning.md"
hermes_lane: research-ops
discovered: 2026-06-16
source: "https://arxiv.org/abs/2606.13680v1"
projects: [pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi]
---

# Learning to Reason by Analogy via Retrieval-Augmented Reinforcement Fine-Tuning

Retrieval-augmented generation (RAG) has become a standard mechanism for grounding language models in external knowledge, yet conventional retrieval based on lexical or semantic similarity is poorly suited for complex reasoning tasks: a semantically similar problem may demand an entirely different solution strategy, while a superficially different problem may share the same underlying reasoning pattern. We propose Retrieval-Augmented Reinforcement Fine-Tuning (RA-RFT), a post-training framework that teaches language models to reason by analogy. RA-RFT uses gold-relevance distillation to train a retriever that ranks contexts by expected reasoning benefit rather than semantic overlap, and then

- Source: https://arxiv.org/abs/2606.13680v1
- Matched projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability type: rag_memory
- Expected leverage: low
- Effort: 1-3 days spike
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: research-ops
