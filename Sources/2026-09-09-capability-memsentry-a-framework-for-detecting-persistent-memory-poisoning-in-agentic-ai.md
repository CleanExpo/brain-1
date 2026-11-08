---
type: capability-source
source_type: arxiv
capability_type: agent_runtime
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-09-09-capability-memsentry-a-framework-for-detecting-persistent-memory-poisoning-in-agentic-ai.md"
hermes_lane: engineering
discovered: 2026-09-09
source: "https://arxiv.org/abs/2609.08747v1"
projects: [pi-dev-ops, disaster-recovery, nrpg-onboarding, synthex]
---

# MemSentry: A Framework for Detecting Persistent Memory Poisoning in Agentic AI

Agentic AI systems with persistent memory introduce a distinct attack surface known as memory poisoning, in which adversarially crafted content is stored in long-term memory and subsequently influences future agent behavior. Such attacks can suppress security alerts, facilitate privilege escalation, alter trust relationships, or override security policies without modifying the underlying model weights or system prompts. To address this threat, we present MemSentry, a formal, configuration-driven framework that intercepts proposed persistent-memory writes and produces deterministic Accept, Review, or Quarantine decisions. MemSentry evaluates each write by jointly considering source trust, sem

- Source: https://arxiv.org/abs/2609.08747v1
- Matched projects: pi-dev-ops, disaster-recovery, nrpg-onboarding, synthex
- Capability type: agent_runtime
- Expected leverage: low
- Effort: 3-7 days sandbox
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: engineering
