---
type: capability-source
source_type: arxiv
capability_type: rag_memory
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-09-08-capability-shadow-queries-for-private-retrieval-in-vector-databases.md"
hermes_lane: research-ops
discovered: 2026-09-08
source: "https://arxiv.org/abs/2609.04767v1"
projects: [pi-dev-ops, restoreassist, dr-nrpg, nrpg-onboarding, carsi]
---

# Shadow Queries for Private Retrieval in Vector Databases

Large language models (LLMs) increasingly rely on information retrieval (IR) systems, such as Retrieval-Augmented Generation (RAG), to incorporate domain-specific knowledge without costly re-training. These systems often store pre-computed document embeddings in cloud-based vector databases. However, such embeddings are vulnerable to embedding inversion attacks (EIAs), which can reconstruct their underlying text. Existing defenses, such as adding noise or scaling embeddings, often provide limited privacy or significantly reduce retrieval utility. We propose SHAQ (shadow query generation), a semantic-decomposition and embedding-decoupling defense against EIAs. SHAQ is based on the insight tha

- Source: https://arxiv.org/abs/2609.04767v1
- Matched projects: pi-dev-ops, restoreassist, dr-nrpg, nrpg-onboarding, carsi
- Capability type: rag_memory
- Expected leverage: low
- Effort: 1-3 days spike
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: research-ops
