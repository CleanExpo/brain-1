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
retrieved: 2026-08-16
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [openai-agents-sdk, swarm, handoffs, orchestration, official-docs, default-model, testing, httpx2]
status: verified
---

# OpenAI Agents SDK — Multi-Agent Orchestration & Handoffs

> **Source:** OpenAI · official documentation + GitHub release changelogs · [docs](https://openai.github.io/openai-agents-python/) · [openai-agents-python releases](https://github.com/openai/openai-agents-python/releases) · [openai-agents-js releases](https://github.com/openai/openai-agents-js/releases) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/refs/heads/main/CHANGELOG.md) · retrieved 2026-08-16
> **Evidence grade:** B2 — official primary-source vendor documentation and dated GitHub release changelogs, actively maintained; usually reliable but reflects vendor framing rather than independent evaluation.

## Why this matters
The Agents SDK is OpenAI's production successor to the experimental **Swarm** framework (github.com/openai/swarm, now archived with an explicit "replaced by the OpenAI Agents SDK" notice pointing here) and is the industry-standard reference implementation of the "handoff" primitive for multi-agent delegation — directly comparable to Pi-CEO's CoS-routing and subagent-dispatch mechanics.

## Key claims
- **Lightweight, few-abstraction design.** The SDK is explicitly built to "build agentic AI apps in a lightweight, easy-to-use package with very few abstractions," continuing Swarm's minimalism philosophy into a production-ready package.
- **Handoffs as the core delegation primitive.** Handoffs are described as "a powerful mechanism for coordinating and delegating work across multiple agents," letting one agent transfer full control of the conversation to another specialized agent.
- **Agents-as-tools is a distinct pattern from handoffs.** An agent can also be exposed as a callable tool to another agent (sub-invocation without transferring full control), giving two different composition primitives for different orchestration needs.
- **Explicit choice: handoffs vs. manager-style orchestration.** The docs include a dedicated "Agent orchestration" guide that helps developers "decide between handoffs and manager-style orchestration" depending on whether control should fully transfer or a central manager should retain oversight.
- **Swarm is retired, not just deprecated.** The predecessor repo carries the notice: "Swarm is now replaced by the OpenAI Agents SDK, which is a production-ready evolution of Swarm... We recommend migrating to the Agents SDK for all production use cases."
- **Default model changed to `gpt-5.6-luna` (Aug 11, 2026).** `openai-agents-python` v0.20.0 and `openai-agents-js` v0.15.0 both changed the SDK's default model (when none is explicitly set) to `gpt-5.6-luna`, the cheapest tier of the GPT-5.6 family, with the JS SDK additionally defaulting to `reasoning.effort: "none"` and `text.verbosity: "low"` — a deliberate cost-first default for agents that don't specify a model — GitHub release notes, Aug 11 2026.
- **First-class offline testing utilities added (Aug 15, 2026).** `openai-agents-python` v0.21.0 adds `agents.testing` / `agents.realtime.testing` / `agents.voice.testing`; `openai-agents-js` v0.16.0 adds `@openai/agents/testing` with `ScriptedModel`, `scriptedSandboxSession()`, and `ScriptedRealtimeTransport` — deterministic, scripted-response testing without live model calls, for both text and realtime/voice agent flows — GitHub release notes, Aug 15 2026.
- **v0.20.0 also adds MCP Python SDK v1/v2 support** and `RunState.add_input()` for durable pending input; GA settings for realtime input transcription (`gpt-live-transcribe`, `gpt-transcribe`, `gpt-realtime-whisper`) — GitHub release notes, Aug 11 2026.
- **Underlying `openai-python` SDK v3.0.0 (Aug 12, 2026) is a breaking release.** HTTPX2 becomes the default HTTP client (`httpx` is no longer installed automatically); TLS trust now comes from the OS trust store rather than `certifi`, which can break certificate verification for some environments; apps with custom HTTPX clients/transports/auth/hooks must migrate to HTTPX2 equivalents or use a temporary, type-checker-unsupported legacy-HTTPX escape hatch. `openai-agents-python` v0.21.0 pins compatibility to `openai>=3.0.0,<4` — GitHub release notes + CHANGELOG, Aug 12/15 2026.

## Durable principles (the teaching)
1. Distinguish "handoff" (full control transfer, statelessness preserved) from "agent-as-tool" (sub-invocation, control returns) as two separate, composable delegation primitives — don't conflate them.
2. A manager/orchestrator-retains-control topology and a handoff/delegate-fully topology are both first-class supported patterns; the right choice depends on whether the delegating agent needs to remain in the loop.
3. Keep the abstraction surface minimal — an educational-to-production migration path (Swarm → Agents SDK) worked because the core primitives stayed simple.
4. Defaulting an orchestration SDK to its vendor's cheapest model tier (rather than the flagship) when no model is specified is a cost-conscious framework design choice worth mirroring in any fleet-internal agent-construction helper that currently defaults to an unspecified or flagship model.
5. A major-version SDK bump (here, HTTP-client-layer replacement) can silently break custom transport/auth/TLS configuration even when the agent-framework-level API is unchanged — pin and test the underlying client-library major version explicitly before upgrading an orchestration SDK that depends on it.

## Applicability
- **Fleet engineering (Pi-CEO/Pi-Dev-Ops)** — Gives a named vocabulary ("handoff" vs. "agent-as-tool" vs. "manager orchestration") for classifying Pi-CEO's existing CoS-routing, subagent Agent-tool calls, and fork patterns, and a reference implementation to diff against when designing new dispatch logic.
- **Synthex** — Applicable to content-pipeline agents that need to fully hand off a task (e.g. drafting agent hands off to a fact-check agent) versus pipelines that just need to call a sub-agent as a tool and keep synthesizing (e.g. SEO researcher called as a tool by the copywriter).

## Links & further reading
- [OpenAI Agents SDK documentation](https://openai.github.io/openai-agents-python/)
- [OpenAI Swarm (predecessor, archived/educational)](https://github.com/openai/swarm)
