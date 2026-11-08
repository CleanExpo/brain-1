---
type: capability-scout-report
date: 2026-09-08
candidate_count: 11
---

# Capability Scout Report — 2026-09-08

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

### Compression Beyond the Uncompressed: A Two-Stage Training Recipe for Soft Context Compression in RAG

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2609.05152v1)
- Projects: pi-dev-ops, restoreassist, dr-nrpg, nrpg-onboarding, carsi
- Capability: rag_memory
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Retrieval-Augmented Generation (RAG) enhances language models with external knowledge, but the lengthy retrieved context inflates the input and degrades inference efficiency. Soft context compression encodes each document into a substantially shorter embedding sequence. However, most existing approaches are trained by distilling outputs from uncompressed RAG systems, inherently limiting their performance relative to the original model. To address this limitation, we propose DEX-Comp, a two-stage training recipe: Pure Distillation warm-starts the compression model on the uncompressed RAG's correct responses only, and Hard Exploration then runs reinforcement learning solely on queries the unco

### Embedding Surgery: Localized Updates for Adaptive Ranking Correction in Dense Retrieval

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2609.05110v1)
- Projects: pi-dev-ops, restoreassist, disaster-recovery, dr-nrpg
- Capability: rag_memory
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Dense retrieval systems are core components of modern search engines, recommendation platforms, and retrieval-augmented generation pipelines. They encode documents and queries into dense embeddings, enabling efficient semantic search via vector similarity. However, because document embeddings are computed offline and stored in static indexes, these systems struggle to adapt to user feedback or evolving search intent. To address this limitation, we introduce \emph{embedding surgery}, a lightweight approach for adaptive ranking correction in dense retrieval. The method applies localized, minimal updates to selected document embeddings at query time, guided by editorial feedback, user interacti

### Shadow Queries for Private Retrieval in Vector Databases

- Score: 51
- Source: [arxiv](https://arxiv.org/abs/2609.04767v1)
- Projects: pi-dev-ops, restoreassist, dr-nrpg, nrpg-onboarding, carsi
- Capability: rag_memory
- Maturity: research
- Leverage: low
- Action: watchlist
- Risk: research-only until independently reproduced

Large language models (LLMs) increasingly rely on information retrieval (IR) systems, such as Retrieval-Augmented Generation (RAG), to incorporate domain-specific knowledge without costly re-training. These systems often store pre-computed document embeddings in cloud-based vector databases. However, such embeddings are vulnerable to embedding inversion attacks (EIAs), which can reconstruct their underlying text. Existing defenses, such as adding noise or scaling embeddings, often provide limited privacy or significantly reduce retrieval utility. We propose SHAQ (shadow query generation), a semantic-decomposition and embedding-decoupling defense against EIAs. SHAQ is based on the insight tha

## Operating Notes

- This report is discovery intelligence, not approval to install or ship dependencies.
- Production adoption still needs sandbox validation, security review, and human approval.
- High-scoring repeated signals should become skill candidates or project DoD proposals.
- CRM intake payloads use `obsidian_path` as the join key between Unite-Group CRM, Hermes, and Brain-1.
