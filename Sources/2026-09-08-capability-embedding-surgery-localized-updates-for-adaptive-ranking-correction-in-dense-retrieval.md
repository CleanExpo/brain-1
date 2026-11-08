---
type: capability-source
source_type: arxiv
capability_type: rag_memory
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-09-08-capability-embedding-surgery-localized-updates-for-adaptive-ranking-correction-in-dense-retrieval.md"
hermes_lane: research-ops
discovered: 2026-09-08
source: "https://arxiv.org/abs/2609.05110v1"
projects: [pi-dev-ops, restoreassist, disaster-recovery, dr-nrpg]
---

# Embedding Surgery: Localized Updates for Adaptive Ranking Correction in Dense Retrieval

Dense retrieval systems are core components of modern search engines, recommendation platforms, and retrieval-augmented generation pipelines. They encode documents and queries into dense embeddings, enabling efficient semantic search via vector similarity. However, because document embeddings are computed offline and stored in static indexes, these systems struggle to adapt to user feedback or evolving search intent. To address this limitation, we introduce \emph{embedding surgery}, a lightweight approach for adaptive ranking correction in dense retrieval. The method applies localized, minimal updates to selected document embeddings at query time, guided by editorial feedback, user interacti

- Source: https://arxiv.org/abs/2609.05110v1
- Matched projects: pi-dev-ops, restoreassist, disaster-recovery, dr-nrpg
- Capability type: rag_memory
- Expected leverage: low
- Effort: 1-3 days spike
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: research-ops
