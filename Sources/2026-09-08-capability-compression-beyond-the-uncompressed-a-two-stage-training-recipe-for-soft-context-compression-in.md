---
type: capability-source
source_type: arxiv
capability_type: rag_memory
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-09-08-capability-compression-beyond-the-uncompressed-a-two-stage-training-recipe-for-soft-context-compression-in.md"
hermes_lane: research-ops
discovered: 2026-09-08
source: "https://arxiv.org/abs/2609.05152v1"
projects: [pi-dev-ops, restoreassist, dr-nrpg, nrpg-onboarding, carsi]
---

# Compression Beyond the Uncompressed: A Two-Stage Training Recipe for Soft Context Compression in RAG

Retrieval-Augmented Generation (RAG) enhances language models with external knowledge, but the lengthy retrieved context inflates the input and degrades inference efficiency. Soft context compression encodes each document into a substantially shorter embedding sequence. However, most existing approaches are trained by distilling outputs from uncompressed RAG systems, inherently limiting their performance relative to the original model. To address this limitation, we propose DEX-Comp, a two-stage training recipe: Pure Distillation warm-starts the compression model on the uncompressed RAG's correct responses only, and Hard Exploration then runs reinforcement learning solely on queries the unco

- Source: https://arxiv.org/abs/2609.05152v1
- Matched projects: pi-dev-ops, restoreassist, dr-nrpg, nrpg-onboarding, carsi
- Capability type: rag_memory
- Expected leverage: low
- Effort: 1-3 days spike
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: research-ops
