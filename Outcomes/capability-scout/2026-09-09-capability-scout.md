---
type: capability-scout-report
date: 2026-09-09
candidate_count: 12
---

# Capability Scout Report — 2026-09-09

External AI capability discoveries mapped against the Pi-CEO project registry.

## Top Candidates

### microsoft/agent-framework

- Score: 100
- Source: [github](https://github.com/microsoft/agent-framework)
- Projects: pi-dev-ops, margot, nrpg-onboarding, oh-my-codex, ccw-crm
- Capability: agent_runtime
- Maturity: adoptable
- Leverage: high
- Action: create sandbox spike and draft skill candidate
- Risk: dependency and security review required

A framework for building, orchestrating and deploying AI agents and multi-agent workflows with support for Python and .NET.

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

### AI-Native Orchestration in the 6G Continuum: Evolving Operator Platforms with Agentic AI

- Score: 71
- Source: [arxiv](https://arxiv.org/abs/2609.08441v1)
- Projects: pi-dev-ops, restoreassist, dr-nrpg, unite-group, ccw-crm
- Capability: agent_runtime
- Maturity: research
- Leverage: medium
- Action: write Brain-1 synthesis and queue for human review
- Risk: research-only until independently reproduced

As Sixth-Generation (6G) networks evolve towards a seamless Cloud-Edge-Internet of Things (IoT) continuum, autonomous orchestration across distributed compute and network domains becomes critical. Future 6G services will span multiple administrative and operator domains, making federation essential for ubiquitous, ultra-low-latency service continuity beyond individual footprints. This complexity demands AI-native mechanisms supporting intent-driven automation and closed-loop management. While the GSMA Operator Platform (OP) provides the architectural blueprint for multi-operator federation and network capability exposure, and the ETSI Software Development Group OpenOP (SDG OOP) offers a prim

### withastro/flue

- Score: 66
- Source: [github](https://github.com/withastro/flue)
- Projects: pi-dev-ops, nrpg-onboarding
- Capability: agent_runtime
- Maturity: adoptable
- Leverage: medium
- Action: watchlist
- Risk: dependency and security review required

The sandbox agent framework.

### cxbxmxcx/AI-Agent-Workflows

- Score: 63
- Source: [github](https://github.com/cxbxmxcx/AI-Agent-Workflows)
- Projects: pi-dev-ops, ccw-crm
- Capability: agent_runtime
- Maturity: sandbox
- Leverage: medium
- Action: watchlist
- Risk: immature signal; keep out of production

This repository is for the book - Build a Deep Research Agent from Scratch (working title)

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

### github/github-mcp-server

- Score: 61
- Source: [github](https://github.com/github/github-mcp-server)
- Projects: pi-dev-ops
- Capability: mcp_connector
- Maturity: adoptable
- Leverage: medium
- Action: watchlist
- Risk: dependency and security review required

GitHub's official MCP Server

### MemSentry: A Framework for Detecting Persistent Memory Poisoning in Agentic AI

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2609.08747v1)
- Projects: pi-dev-ops, disaster-recovery, nrpg-onboarding, synthex
- Capability: agent_runtime
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Agentic AI systems with persistent memory introduce a distinct attack surface known as memory poisoning, in which adversarially crafted content is stored in long-term memory and subsequently influences future agent behavior. Such attacks can suppress security alerts, facilitate privilege escalation, alter trust relationships, or override security policies without modifying the underlying model weights or system prompts. To address this threat, we present MemSentry, a formal, configuration-driven framework that intercepts proposed persistent-memory writes and produces deterministic Accept, Review, or Quarantine decisions. MemSentry evaluates each write by jointly considering source trust, sem

### MorphoOrgaAgent: A Foundation-Model-Based Multi-Agent System for Autonomous Organoid Analysis

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2609.08696v1)
- Projects: pi-dev-ops, nrpg-onboarding
- Capability: agent_runtime
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Organoids are three-dimensional tissue models whose morphology provides important insights into tumor development, disease progression, and drug testing. Extracting these morphological features relies heavily on manual segmentation, which is time-consuming and labor-intensive. Furthermore, performing quantitative statistical analysis typically requires custom coding skills and a mathematical background, presenting a major barrier for experimental biologists. To address these challenges, we introduce MorphoOrgaAgent, a multi-agent framework that achieves zero-shot organoid segmentation, automated data analysis, and report generation based on natural language input. The framework consists main

### Individual Text Corpora Predict User-Specific Knowledge: Benchmarks of Individualized Knowledge Simulation

- Score: 46
- Source: [arxiv](https://arxiv.org/abs/2609.08532v1)
- Projects: pi-dev-ops, dr-nrpg, nrpg-onboarding, carsi
- Capability: rag_memory
- Maturity: research
- Leverage: low
- Action: ignore unless repeated by future scans
- Risk: research-only until independently reproduced

This study examines whether individual text corpora (ICs) from search histories can be used to simulate individual knowledge. We collected ICs from 316 adults, who answered 36 multiple-choice knowledge items, and compared several large language models (LLMs) on this task, of which only Qwen3-1.7B proved viable. After task-specific fine-tuning via Low-Rank Adaptation (LoRA), Qwen3-1.7B outperformed both participants and a representative German norm sample on publicly available items. On non-public questions, however, the LLM performed worse than our participants, suggesting possible training data contamination for the public questions. When integrating ICs into retrieval-augmented generation

## Operating Notes

- This report is discovery intelligence, not approval to install or ship dependencies.
- Production adoption still needs sandbox validation, security review, and human approval.
- High-scoring repeated signals should become skill candidates or project DoD proposals.
- CRM intake payloads use `obsidian_path` as the join key between Unite-Group CRM, Hermes, and Brain-1.
