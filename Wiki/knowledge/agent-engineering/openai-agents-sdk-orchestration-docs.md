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
retrieved: 2026-10-25
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [openai-agents-sdk, swarm, handoffs, orchestration, official-docs, default-model, testing, httpx2, decisions-api, computer-use, browser-use, ultrafast, mcp]
status: verified
---

# OpenAI Agents SDK — Multi-Agent Orchestration & Handoffs

> **Source:** OpenAI · official documentation + GitHub/SDK release changelogs · [docs](https://openai.github.io/openai-agents-python/) · [openai-agents-python releases](https://github.com/openai/openai-agents-python/releases) · [openai-agents-js releases](https://github.com/openai/openai-agents-js/releases) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/refs/heads/main/CHANGELOG.md) · retrieved 2026-10-25
> **Evidence grade:** B2 — official primary-source vendor documentation and dated GitHub/SDK release changelogs (direct-fetched, A2-equivalent for dates/feature names), actively maintained; pricing/positioning claims layered on top come from independent reporting since openai.com/platform.openai.com/developers.openai.com were unreachable this cycle (DNS failure, consistent with prior weeks).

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
- **Agents API reaches public beta (Sept 10, 2026, `openai-python` v3.13.0), alongside a separate Live API the same day.** The Agents API exposes OpenAI's Codex harness/sandbox infrastructure as a general-purpose API — hosted or self-hosted sandboxes, no extra fee beyond token/tool usage per independent reporting — distinct from (and a superset of) the Agents SDK orchestration layer documented above. The Live API is a real-time, full-duplex voice-model endpoint — OpenAI SDK changelog (A2-equivalent for date/shipped-feature) + independent reporting (B2 for pricing/positioning, unconfirmed against a primary pricing page).
- **MCP `connector_id` parameter deprecated, Sept 18, 2026 (`openai-python` v3.16.0).** A breaking/deprecation change for anyone integrating MCP connectors through the Agents/Responses APIs — migrate off `connector_id` before it is removed — OpenAI SDK changelog (A2-equivalent).
- **Computer-use capability added to the (then-beta) Agents API, Sept 29, 2026 (`openai-python` v3.22.0)**, timed with GPT-6.1 Sol and OpenAI's DevDay 2026 (Sept 29) — see the GPT-6 Sol/Luna launch page for the model-side details.
- **Decisions API reaches public beta, Oct 6, 2026 (`openai-python` v3.26.0: "standalone Decisions support").** A standalone `POST /v1/decisions` endpoint built on GPT-6 Luna, returning typed answers to developer-defined questions over text and/or image input: **predicates** (calibrated probability a statement is true), **choices** (pick from fixed options + confidence), and **scores** (rubric-style ratings). OpenAI's vendor-claimed speed is roughly 10x faster than calling Luna via the Responses API (one source gives ~150ms vs. ~1.6s, not independently measured). Pricing is disputed across secondary sources — one figure given is $0.10/MTok input with no separate output charge, but another source says OpenAI has not published a Decisions-specific rate distinct from base Luna pricing ($0.10/$0.50) — treat pricing as unconfirmed pending a primary-source check. A breaking change to the Decisions input/question types shipped Oct 22, 2026 (`openai-python` v3.37.0): `instructions`/`DecisionInputMessage` became a union type (string or structured parts) — OpenAI SDK changelog (A2-equivalent for shipped dates/features) + independent reporting (B2 for pricing/framing).
- **Browser and computer toolsets added to the Agents API, Oct 14, 2026 (`openai-python` v3.31.0, "part 1 of 4").** Lets an agent operate a hosted browser via screenshots/accessibility tree/DOM, extending the Sept 29 computer-use beta — OpenAI SDK changelog.
- **"Ultrafast" service tier added for Agents, ~Oct 17, 2026 (`openai-python` v3.35.0).** Set via `service_tier: "ultrafast"`; broadly available for GPT-6 Astra, preview for GPT-5.6 Sol; recommends WebSockets; US-only data residency (no EU regional endpoint support) — independent reporting describes it as the fastest tier in the API, roughly 6x the Standard rate (unconfirmed against a primary pricing page). This is a new, faster tier layered on top of the existing "Fast mode" (itself a 2026-07/08 rename of the earlier "Priority Processing" feature, already logged in this page's history).
- **Vertex AI support added for the Responses API, Oct 21, 2026 (`openai-python` v3.36.0).** A new third-party cloud integration path, joining existing Azure/Bedrock availability for Responses-API workloads — OpenAI SDK changelog.
- **Regional processing residency options added, Oct 14, 2026 (same release train as the browser/computer toolsets).** New EU/non-US data-residency controls for API requests — OpenAI SDK changelog.

## Durable principles (the teaching)
1. Distinguish "handoff" (full control transfer, statelessness preserved) from "agent-as-tool" (sub-invocation, control returns) as two separate, composable delegation primitives — don't conflate them.
2. A manager/orchestrator-retains-control topology and a handoff/delegate-fully topology are both first-class supported patterns; the right choice depends on whether the delegating agent needs to remain in the loop.
3. Keep the abstraction surface minimal — an educational-to-production migration path (Swarm → Agents SDK) worked because the core primitives stayed simple.
4. Defaulting an orchestration SDK to its vendor's cheapest model tier (rather than the flagship) when no model is specified is a cost-conscious framework design choice worth mirroring in any fleet-internal agent-construction helper that currently defaults to an unspecified or flagship model.
5. A major-version SDK bump (here, HTTP-client-layer replacement) can silently break custom transport/auth/TLS configuration even when the agent-framework-level API is unchanged — pin and test the underlying client-library major version explicitly before upgrading an orchestration SDK that depends on it.
6. A dedicated "typed decision" endpoint (predicate/choice/score outputs from a cheap model, rather than free-text from a chat model parsed downstream) is a distinct orchestration primitive from both "handoff" and "agent-as-tool" — it trades flexibility for speed and schema guarantees, and is the right primitive when a pipeline step is really a classification/routing decision rather than open-ended generation.
7. OpenAI's Agents API (hosted sandboxes/harness-as-a-service, launched Sept 2026) and the Agents SDK (the orchestration library documented above) are two different things sharing a name — track them as separate surfaces with separate changelogs, since a reference to "the Agents API" in vendor materials after Sept 2026 is ambiguous without checking which one.

## Applicability
- **Fleet engineering (Pi-CEO/Pi-Dev-Ops)** — Gives a named vocabulary ("handoff" vs. "agent-as-tool" vs. "manager orchestration" vs. "typed decision") for classifying Pi-CEO's existing CoS-routing, subagent Agent-tool calls, and fork patterns, and a reference implementation to diff against when designing new dispatch logic. The MCP `connector_id` deprecation (Sept 18, 2026) is a direct action item for any Pi-Dev-Ops MCP integration against OpenAI's connectors.
- **Synthex** — Applicable to content-pipeline agents that need to fully hand off a task (e.g. drafting agent hands off to a fact-check agent) versus pipelines that just need to call a sub-agent as a tool and keep synthesizing (e.g. SEO researcher called as a tool by the copywriter). The Decisions API's predicate/choice/score primitives are a closer fit than a full chat completion for pipeline gates like "is this draft safe to publish" or "which category does this lead belong to."

## Links & further reading
- [OpenAI Agents SDK documentation](https://openai.github.io/openai-agents-python/)
- [OpenAI Swarm (predecessor, archived/educational)](https://github.com/openai/swarm)
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- [OpenAI releases Decisions API in public beta, powered by GPT-6 Luna — Unite.AI](https://unite.ai/openai-releases-decisions-api-in-public-beta-powered-by-gpt-6-luna)
- Related: [[knowledge/ai-llm/openai-gpt-6-sol-luna-launch]]
- Related: [[knowledge/ai-llm/openai-gpt-6-astra-launch]]
