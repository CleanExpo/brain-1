---
type: capability-source
source_type: arxiv
capability_type: agent_runtime
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-06-16-capability-selective-agentic-recovery-for-uav-autonomy-with-a-persistent-mission-runtime.md"
hermes_lane: engineering
discovered: 2026-06-16
source: "https://arxiv.org/abs/2606.14219v1"
projects: [pi-dev-ops, disaster-recovery, nrpg-onboarding, carsi]
---

# Selective Agentic Recovery for UAV Autonomy with a Persistent Mission Runtime

Agentic AI can support unmanned aerial vehicle (UAV) autonomy by providing high-level recovery reasoning when local waypoint- or setpoint-based execution encounters blocked passages, repeated no-progress behavior, or mission-level ambiguity. On physical UAVs, however, remote reasoning is most useful when it is invoked selectively, since each call introduces latency, resource cost, backend uncertainty, and a need to validate the returned decision. This paper presents Persistent Mission Runtime (PMR), a UAV recovery framework that keeps the mission loop and safety-critical execution local while using an external agentic reasoner only as an on-demand recovery module. The reasoner selects from p

- Source: https://arxiv.org/abs/2606.14219v1
- Matched projects: pi-dev-ops, disaster-recovery, nrpg-onboarding, carsi
- Capability type: agent_runtime
- Expected leverage: low
- Effort: 3-7 days sandbox
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: engineering
