---
type: capability-source
source_type: arxiv
capability_type: rag_memory
relevance_score: 46
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-06-16-capability-decoupled-mixture-of-experts-for-parametric-knowledge-injection.md"
hermes_lane: research-ops
discovered: 2026-06-16
source: "https://arxiv.org/abs/2606.14243v1"
projects: [pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi]
---

# Decoupled Mixture-of-Experts for Parametric Knowledge Injection

Knowledge injection aims to equip large language models (LLMs) with external, domain-specific, or time-sensitive knowledge. Existing approaches typically face a trade-off between flexibility and integration: retrieval-augmented generation keeps knowledge outside the model but only provides prompt-level augmentation, whereas post-training based methods encode new knowledge into shared parameters but may introduce catastrophic forgetting, knowledge conflict, and costly updates. In this paper, we propose Decoupled Mixture-of-Experts (DMoE), a modular architecture for parametric knowledge injection that decouples both experts and the router from the base model. DMoE converts external knowledge c

- Source: https://arxiv.org/abs/2606.14243v1
- Matched projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability type: rag_memory
- Expected leverage: low
- Effort: 1-3 days spike
- Risk: research-only until independently reproduced
- Recommended action: ignore unless repeated by future scans
- CRM intake: blocked approval task proposal
- Hermes lane: research-ops
