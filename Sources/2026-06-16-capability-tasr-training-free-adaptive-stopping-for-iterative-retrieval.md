---
type: capability-source
source_type: arxiv
capability_type: agent_runtime
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-06-16-capability-tasr-training-free-adaptive-stopping-for-iterative-retrieval.md"
hermes_lane: engineering
discovered: 2026-06-16
source: "https://arxiv.org/abs/2606.13814v1"
projects: [pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi]
---

# TASR: Training-Free Adaptive Stopping for Iterative Retrieval

Iterative retrieval-augmented generation agents commonly overspend by continuing to retrieve after the model has converged on an answer, incurring calls that change neither the prediction nor the supporting evidence. Existing remedies learn a stopping policy from labeled trajectories, tying the decision to a trained component that requires retraining for each new model or task. We propose TASR (Training-Free Adaptive Stopping Rule), a one-line predicate that fires when the model repeats its previous-round normalized answer and the isotonically calibrated logit margin exceeds 0.25. No classifier or value head is learned; the threshold is fixed across all twenty-four (model, retriever, corpus)

- Source: https://arxiv.org/abs/2606.13814v1
- Matched projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability type: agent_runtime
- Expected leverage: low
- Effort: 3-7 days sandbox
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: engineering
