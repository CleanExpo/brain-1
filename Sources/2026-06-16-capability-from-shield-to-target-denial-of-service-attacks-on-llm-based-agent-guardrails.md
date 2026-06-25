---
type: capability-source
source_type: arxiv
capability_type: agent_runtime
relevance_score: 51
maturity: research
status: proposed
crm_status: intake-ready
obsidian_path: "Sources/2026-06-16-capability-from-shield-to-target-denial-of-service-attacks-on-llm-based-agent-guardrails.md"
hermes_lane: engineering
discovered: 2026-06-16
source: "https://arxiv.org/abs/2606.14517v1"
projects: [pi-dev-ops, nrpg-onboarding, ccw-crm]
---

# From Shield to Target: Denial-of-Service Attacks on LLM-Based Agent Guardrails

LLM-based guardrails have emerged as a highly effective defense against prompt injection and jailbreak attacks in autonomous agents. However, we reveal that the very reasoning and task-following capabilities enabling this protection introduce a novel vulnerability: attackers can inject crafted data to trap the guardrail in extended reasoning loops, effectuating a systematic denial-of-service (DoS) attack. To systematically expose this threat, we design a beam-search optimization framework that crafts natural-language payloads to maximize guardrail reasoning length, utilizing an LLM proposer guided by a strategy bank. Based on the observation of guardrail's schema-following nature, we also pr

- Source: https://arxiv.org/abs/2606.14517v1
- Matched projects: pi-dev-ops, nrpg-onboarding, ccw-crm
- Capability type: agent_runtime
- Expected leverage: low
- Effort: 3-7 days sandbox
- Risk: research-only until independently reproduced
- Recommended action: watchlist
- CRM intake: blocked approval task proposal
- Hermes lane: engineering
