---
type: capability-scout-report
date: 2026-06-16
candidate_count: 15
---

# Capability Scout Report — 2026-06-16

External AI capability discoveries mapped against the Pi-CEO project registry.

## Top Candidates

### microsoft/agent-framework

- Score: 96
- Source: [github](https://github.com/microsoft/agent-framework)
- Projects: pi-dev-ops, nrpg-onboarding, oh-my-codex, ccw-crm
- Capability: agent_runtime
- Maturity: adoptable
- Leverage: high
- Action: create sandbox spike and draft skill candidate
- Risk: dependency and security review required

A framework for building, orchestrating and deploying AI agents and multi-agent workflows with support for Python and .NET.

### max-sixty/worktrunk

- Score: 71
- Source: [github](https://github.com/max-sixty/worktrunk)
- Projects: pi-dev-ops, ccw-crm
- Capability: agent_runtime
- Maturity: adoptable
- Leverage: medium
- Action: write Brain-1 synthesis and queue for human review
- Risk: dependency and security review required

Worktrunk is a CLI for Git worktree management, designed for parallel AI agent workflows

### cline/cline

- Score: 71
- Source: [github](https://github.com/cline/cline)
- Projects: pi-dev-ops
- Capability: agent_runtime
- Maturity: adoptable
- Leverage: medium
- Action: write Brain-1 synthesis and queue for human review
- Risk: dependency and security review required

Autonomous coding agent as an SDK, IDE extension, or CLI assistant.

### pydantic/pydantic-ai

- Score: 66
- Source: [github](https://github.com/pydantic/pydantic-ai)
- Projects: pi-dev-ops, nrpg-onboarding
- Capability: agent_runtime
- Maturity: adoptable
- Leverage: medium
- Action: watchlist
- Risk: dependency and security review required

AI Agent Framework, the Pydantic way

### mschwarzmueller/ai-agents-workflows-course

- Score: 63
- Source: [github](https://github.com/mschwarzmueller/ai-agents-workflows-course)
- Projects: pi-dev-ops, nrpg-onboarding, ccw-crm, carsi
- Capability: agent_runtime
- Maturity: watch
- Leverage: medium
- Action: watchlist
- Risk: immature signal; keep out of production

Course resources for my "AI Agents & Workflows - The Practical Guide" (https://acad.link/ai-agents) course.

### coleam00/Linear-Coding-Agent-Harness

- Score: 63
- Source: [github](https://github.com/coleam00/Linear-Coding-Agent-Harness)
- Projects: pi-dev-ops
- Capability: agent_runtime
- Maturity: sandbox
- Leverage: medium
- Action: watchlist
- Risk: immature signal; keep out of production

Linear Autonomous Coding Agent Harness

### punkpeye/awesome-mcp-servers

- Score: 61
- Source: [github](https://github.com/punkpeye/awesome-mcp-servers)
- Projects: pi-dev-ops
- Capability: mcp_connector
- Maturity: adoptable
- Leverage: medium
- Action: watchlist
- Risk: dependency and security review required

A collection of MCP servers.

### microsoft/playwright-mcp

- Score: 61
- Source: [github](https://github.com/microsoft/playwright-mcp)
- Projects: pi-dev-ops
- Capability: mcp_connector
- Maturity: adoptable
- Leverage: medium
- Action: watchlist
- Risk: dependency and security review required

Playwright MCP server

### Regulating the Machine Contributor: Governance and Policy Alignment in Open Source

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2606.14594v1)
- Projects: pi-dev-ops, restoreassist, dr-nrpg
- Capability: agent_runtime
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

AI-assisted software development has moved from line-level autocomplete to agents that can plan changes, edit files, and submit pull requests with limited human supervision. Open-source software, however, evolves through a process designed for humans: contributor agreements, codes of conduct, and review norms all assume a legally accountable person who can attest to provenance and answer reviewer questions. Autonomous and semi-autonomous AI contributors strain those assumptions, and the 2025-2026 record of agent-driven incidents, AI-generated nuisance volume, and platform-level shutdowns shows that the gap is operationally consequential. Several open-source organisations have responded with

### From Shield to Target: Denial-of-Service Attacks on LLM-Based Agent Guardrails

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2606.14517v1)
- Projects: pi-dev-ops, nrpg-onboarding, ccw-crm
- Capability: agent_runtime
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

LLM-based guardrails have emerged as a highly effective defense against prompt injection and jailbreak attacks in autonomous agents. However, we reveal that the very reasoning and task-following capabilities enabling this protection introduce a novel vulnerability: attackers can inject crafted data to trap the guardrail in extended reasoning loops, effectuating a systematic denial-of-service (DoS) attack. To systematically expose this threat, we design a beam-search optimization framework that crafts natural-language payloads to maximize guardrail reasoning length, utilizing an LLM proposer guided by a strategy bank. Based on the observation of guardrail's schema-following nature, we also pr

### Selective Agentic Recovery for UAV Autonomy with a Persistent Mission Runtime

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2606.14219v1)
- Projects: pi-dev-ops, disaster-recovery, nrpg-onboarding, carsi
- Capability: agent_runtime
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Agentic AI can support unmanned aerial vehicle (UAV) autonomy by providing high-level recovery reasoning when local waypoint- or setpoint-based execution encounters blocked passages, repeated no-progress behavior, or mission-level ambiguity. On physical UAVs, however, remote reasoning is most useful when it is invoked selectively, since each call introduces latency, resource cost, backend uncertainty, and a need to validate the returned decision. This paper presents Persistent Mission Runtime (PMR), a UAV recovery framework that keeps the mission loop and safety-critical execution local while using an external agentic reasoner only as an on-demand recovery module. The reasoner selects from p

### TASR: Training-Free Adaptive Stopping for Iterative Retrieval

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2606.13814v1)
- Projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability: agent_runtime
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Iterative retrieval-augmented generation agents commonly overspend by continuing to retrieve after the model has converged on an answer, incurring calls that change neither the prediction nor the supporting evidence. Existing remedies learn a stopping policy from labeled trajectories, tying the decision to a trained component that requires retraining for each new model or task. We propose TASR (Training-Free Adaptive Stopping Rule), a one-line predicate that fires when the model repeats its previous-round normalized answer and the isotonically calibrated logit margin exceeds 0.25. No classifier or value head is learned; the threshold is fixed across all twenty-four (model, retriever, corpus)

### Learning to Reason by Analogy via Retrieval-Augmented Reinforcement Fine-Tuning

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2606.13680v1)
- Projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability: rag_memory
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Retrieval-augmented generation (RAG) has become a standard mechanism for grounding language models in external knowledge, yet conventional retrieval based on lexical or semantic similarity is poorly suited for complex reasoning tasks: a semantically similar problem may demand an entirely different solution strategy, while a superficially different problem may share the same underlying reasoning pattern. We propose Retrieval-Augmented Reinforcement Fine-Tuning (RA-RFT), a post-training framework that teaches language models to reason by analogy. RA-RFT uses gold-relevance distillation to train a retriever that ranks contexts by expected reasoning benefit rather than semantic overlap, and then

### Marker-Inc-Korea/AutoRAG

- Score: 46
- Source: [github](https://github.com/Marker-Inc-Korea/AutoRAG)
- Projects: pi-dev-ops, nrpg-onboarding
- Capability: rag_memory
- Maturity: adoptable
- Leverage: low
- Action: ignore unless repeated by future scans
- Risk: dependency and security review required

AutoRAG: An Open-Source Framework for Retrieval-Augmented Generation (RAG) Evaluation & Optimization with AutoML-Style Automation

### Decoupled Mixture-of-Experts for Parametric Knowledge Injection

- Score: 46
- Source: [arxiv](https://arxiv.org/abs/2606.14243v1)
- Projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability: rag_memory
- Maturity: research
- Leverage: low
- Action: ignore unless repeated by future scans
- Risk: research-only until independently reproduced

Knowledge injection aims to equip large language models (LLMs) with external, domain-specific, or time-sensitive knowledge. Existing approaches typically face a trade-off between flexibility and integration: retrieval-augmented generation keeps knowledge outside the model but only provides prompt-level augmentation, whereas post-training based methods encode new knowledge into shared parameters but may introduce catastrophic forgetting, knowledge conflict, and costly updates. In this paper, we propose Decoupled Mixture-of-Experts (DMoE), a modular architecture for parametric knowledge injection that decouples both experts and the router from the base model. DMoE converts external knowledge c

## Operating Notes

- This report is discovery intelligence, not approval to install or ship dependencies.
- Production adoption still needs sandbox validation, security review, and human approval.
- High-scoring repeated signals should become skill candidates or project DoD proposals.
- CRM intake payloads use `obsidian_path` as the join key between Unite-Group CRM, Hermes, and Brain-1.
