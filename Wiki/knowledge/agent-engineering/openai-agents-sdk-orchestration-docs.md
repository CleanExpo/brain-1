---
title: "OpenAI Agents SDK — Multi-Agent Orchestration & Handoffs"
slug: openai-agents-sdk-orchestration-docs
domain: agent-engineering
subtopic: orchestration
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://openai.github.io/openai-agents-python/"
published: 2025
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [openai-agents-sdk, swarm, handoffs, orchestration, official-docs]
status: verified
---

# OpenAI Agents SDK — Multi-Agent Orchestration & Handoffs

> **Source:** OpenAI · official documentation · [link](https://openai.github.io/openai-agents-python/) · retrieved 2026-07-12
> **Evidence grade:** B2 — official primary-source vendor documentation, actively maintained; usually reliable but reflects vendor framing rather than independent evaluation.

## Why this matters
The Agents SDK is OpenAI's production successor to the experimental **Swarm** framework (github.com/openai/swarm, now archived with an explicit "replaced by the OpenAI Agents SDK" notice pointing here) and is the industry-standard reference implementation of the "handoff" primitive for multi-agent delegation — directly comparable to Pi-CEO's CoS-routing and subagent-dispatch mechanics.

## Key claims
- **Lightweight, few-abstraction design.** The SDK is explicitly built to "build agentic AI apps in a lightweight, easy-to-use package with very few abstractions," continuing Swarm's minimalism philosophy into a production-ready package.
- **Handoffs as the core delegation primitive.** Handoffs are described as "a powerful mechanism for coordinating and delegating work across multiple agents," letting one agent transfer full control of the conversation to another specialized agent.
- **Agents-as-tools is a distinct pattern from handoffs.** An agent can also be exposed as a callable tool to another agent (sub-invocation without transferring full control), giving two different composition primitives for different orchestration needs.
- **Explicit choice: handoffs vs. manager-style orchestration.** The docs include a dedicated "Agent orchestration" guide that helps developers "decide between handoffs and manager-style orchestration" depending on whether control should fully transfer or a central manager should retain oversight.
- **Swarm is retired, not just deprecated.** The predecessor repo carries the notice: "Swarm is now replaced by the OpenAI Agents SDK, which is a production-ready evolution of Swarm... We recommend migrating to the Agents SDK for all production use cases."

## Durable principles (the teaching)
1. Distinguish "handoff" (full control transfer, statelessness preserved) from "agent-as-tool" (sub-invocation, control returns) as two separate, composable delegation primitives — don't conflate them.
2. A manager/orchestrator-retains-control topology and a handoff/delegate-fully topology are both first-class supported patterns; the right choice depends on whether the delegating agent needs to remain in the loop.
3. Keep the abstraction surface minimal — an educational-to-production migration path (Swarm → Agents SDK) worked because the core primitives stayed simple.

## Applicability
- **Fleet engineering (Pi-CEO/Pi-Dev-Ops)** — Gives a named vocabulary ("handoff" vs. "agent-as-tool" vs. "manager orchestration") for classifying Pi-CEO's existing CoS-routing, subagent Agent-tool calls, and fork patterns, and a reference implementation to diff against when designing new dispatch logic.
- **Synthex** — Applicable to content-pipeline agents that need to fully hand off a task (e.g. drafting agent hands off to a fact-check agent) versus pipelines that just need to call a sub-agent as a tool and keep synthesizing (e.g. SEO researcher called as a tool by the copywriter).

## Links & further reading
- [OpenAI Agents SDK documentation](https://openai.github.io/openai-agents-python/)
- [OpenAI Swarm (predecessor, archived/educational)](https://github.com/openai/swarm)
