---
title: "Building Agents with Model Context Protocol — Full Workshop"
slug: mcp-workshop-mahesh-murag-ai-engineer
domain: agent-engineering
subtopic: mcp
source_type: video
institution: "AI Engineer (conference) / Anthropic"
authors: ["Mahesh Murag"]
url: "https://www.youtube.com/watch?v=kQmXtrmQ5Zg"
published: 2025
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [mcp, video, workshop, agents, tool-use]
status: verified
---

# Building Agents with Model Context Protocol — Full Workshop

> **Source:** AI Engineer conference channel · video/workshop · [link](https://www.youtube.com/watch?v=kQmXtrmQ5Zg) · retrieved 2026-07-12
> **Evidence grade:** B2 — usually reliable source (established technical-conference channel), speaker is an Anthropic Applied AI team member speaking on Anthropic's own protocol; not an Anthropic-owned channel, so graded one notch below primary documentation.

## Why this matters
A hands-on, practitioner-level walkthrough of building MCP servers/clients and wiring them into agent loops — the applied counterpart to the formal spec, useful for onboarding engineers to MCP quickly.

## Key claims
- Presented as a full workshop by Mahesh Murag of Anthropic's Applied AI team, hosted on the AI Engineer conference YouTube channel — *video metadata, verified via search cross-reference.*
- Frames MCP as "a universal, open standard for connecting AI systems with data sources, replacing fragmented integrations with a single protocol" — *workshop framing, consistent with official Anthropic messaging.*
- Structured to progress from foundational MCP concepts through hands-on server/client building to the deeper relationship between MCP and agent architecture — *workshop structure, per cross-referenced summaries.*
- Emphasizes practical techniques for using MCP to build context-rich, agentic applications rather than only covering the protocol in the abstract — *workshop framing.*

## Durable principles (the teaching)
1. Learn MCP by building a minimal server and client pair first, then layer agent orchestration on top — the workshop's own progression.
2. Treat MCP tool/resource wiring as an agent-architecture decision, not just a plumbing detail — how context is exposed shapes what the agent can reliably do.

## Applicability
- **Fleet engineering** — Practical reference for engineers standing up new internal MCP servers (beyond Railway/Supabase/Vercel/x-docs) or debugging agent-to-MCP-server tool wiring.
- **Synthex** — Useful onboarding material when extending Synthex's MCP-exposed tooling (e.g. media worker tools) or building new agent-facing MCP servers.

## Links & further reading
- [Building Agents with Model Context Protocol — Full Workshop (YouTube)](https://www.youtube.com/watch?v=kQmXtrmQ5Zg)
- [MCP Specification](https://modelcontextprotocol.io/specification/2025-11-25)
