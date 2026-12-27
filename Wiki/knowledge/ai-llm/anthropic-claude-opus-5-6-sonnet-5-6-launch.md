---
title: "Claude Opus 5.6 & Sonnet 5.6 Launch: Same Pricing as 5.5, Structured Outputs No Longer Guaranteed, Thinking Always-On on Sonnet"
slug: anthropic-claude-opus-5-6-sonnet-5-6-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-12-21
retrieved: 2026-12-27
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [claude-opus-5-6, claude-sonnet-5-6, anthropic, model-release, pricing, structured-outputs, breaking-change, thinking, stop-reason]
status: verified
---

# Claude Opus 5.6 & Sonnet 5.6 Launch: Same Pricing as 5.5, Structured Outputs No Longer Guaranteed, Thinking Always-On on Sonnet

> **Source:** Anthropic · official API release notes + product changelog, direct-fetched · [Claude API release notes](https://platform.claude.com/docs/en/release-notes/api) · [Claude Opus 5.6 & Sonnet 5.6 announcement](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6) · [Structured Outputs v2](https://claude.com/changelog/structured-outputs-v2) · [Sonnet 5.6 thinking always-on](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on) · retrieved 2026-12-27
> **Evidence grade:** A2 — three official Anthropic first-party pages (API release notes, product changelog, Claude Code changelog), direct-fetched and cross-consistent; no capability benchmarks were claimed by Anthropic for this launch, so none are reported here.

## Why this matters
Anthropic replaced Opus 5.5/Sonnet 5.5 with Opus 5.6/Sonnet 5.6 on Dec 21, 2026, holding headline pricing flat but shipping two breaking API changes in the same release: structured outputs/strict tool use no longer guarantee schema conformance (new `schema_enforcement_failed` stop reason), and Sonnet can no longer turn thinking off at all. Any fleet integration doing strict JSON/tool-schema validation or disabling up-front thinking on Sonnet needs code changes before switching models.

## Key claims
- **Claude Opus 5.6 (`claude-opus-5-6`) and Claude Sonnet 5.6 (`claude-sonnet-5-6`) launched Dec 21, 2026, generally available.** Both are priced at "the same input and output token prices as the 5.5 models" (no new dollar figures published); available on the Claude API, Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry — Anthropic, product changelog (A2).
- **Opus 5.6 becomes the default Opus, Sonnet 5.6 the default Sonnet, on most Claude Code plans and providers,** per the same-day Claude Code 2.1.354 release — Anthropic, Claude Code changelog (A2).
- **Structured Outputs v2 is a breaking change on both new models: schema conformance is no longer guaranteed.** "The API no longer guarantees that a response matches your schema." Applies to JSON outputs and strict tool use. A new stop reason, `schema_enforcement_failed`, signals a non-conforming response; on Amazon Bedrock the same failure currently returns an HTTP 400 instead, so both cases must be handled — Anthropic, Structured Outputs v2 changelog (A2).
- **Thinking can no longer be disabled on Sonnet 5.6 — a breaking change from Sonnet 5.5.** Requests that previously set `thinking.type` to `between_tools` now fail with a 400 error; apps must switch to `adaptive` thinking before moving to Sonnet 5.6, where "Claude then decides how much to reason before it answers." Thinking is billed as output tokens; use `output_config.effort` to control volume — Anthropic, Sonnet 5.6 thinking changelog (A2).
- **Thinking summaries no longer stream on either model** — a summary now arrives in one block instead of incrementally, so UIs that show live partial summaries need a different progress indicator — Anthropic, product changelog (A2).
- **Data retention changed for Opus 5.6 specifically:** it requires 30-day data retention unless the organization is confirmed eligible for zero data retention (ZDR); Opus 5.5-era code assuming the prior retention default can break — Anthropic, API release notes (A2).
- **Enterprise rollout is opt-in with a forced deadline.** Both models are off by default for Enterprise orgs; an owner enables them under Organization settings → Models. From Jan 5, 2027, Enterprise access and defaults update to match current settings unless an owner opts out first — Anthropic, product changelog (A2).
- **Capability framing (vendor-stated, not independently benchmarked this cycle):** Opus 5.6 is described as able to "work for hours with little steering" on complex jobs (e.g. auditing a large codebase, tracing an outage to root cause) and better at reading charts/diagrams/3D designs; Sonnet 5.6 is framed as built for "everyday coding and professional work" at high volume — Anthropic, product changelog (A2). No comparative benchmark numbers were published alongside this launch, unlike the 5.5 launch.

## Durable principles (the teaching)
1. "Same price, same point-release number bump" is not a reliable signal of API compatibility — this cycle holds pricing flat on both tiers while removing a prior hard guarantee (schema conformance) and a prior opt-out (disabling thinking on Sonnet). Always diff the breaking-changes list for a point release even when pricing doesn't move.
2. When a vendor moves from "guaranteed schema match" to "best-effort schema match," the correct integration response is a dedicated failure-path check (a new stop reason or model-specific error code), not a broader retry loop — treat `schema_enforcement_failed` the same way the Bedrock 400 is treated, as a first-class branch in code, not an edge case.
3. Streaming behavior for auxiliary model output (here, thinking summaries) can regress independently of the core response stream when a model family changes — any UI that renders model output incrementally should verify streaming guarantees per-field, per-model, at every major version bump, not just for the final answer text.
4. A per-model data-retention default (Opus 5.6's mandatory 30-day retention absent ZDR) is a compliance-relevant property that can change between point releases of the "same" model tier — re-check retention defaults at every model swap for any workload with contractual or regulatory retention limits.

## Key quotes (fair use — short)
> "Structured Outputs v2 ... the API no longer guarantees that a response matches your schema. ... so update your app before you switch models." — Anthropic, Structured Outputs v2 changelog, 2026-12-21
> "Claude Sonnet 5.6 always has thinking on, so update any requests that skip up-front thinking before you switch. ... can't be turned off on Claude Sonnet 5.6, which is a breaking change from Claude Sonnet 5.5." — Anthropic, Sonnet 5.6 thinking changelog, 2026-12-21
> "Both models are priced the same as the 5.5 models." — Anthropic, product changelog, 2026-12-21 (paraphrase of exact page wording)

## Applicability
- **fleet-eng** — before routing any workload to `claude-opus-5-6` or `claude-sonnet-5-6`: (1) add a handler for the `schema_enforcement_failed` stop reason and the Bedrock-specific 400 equivalent anywhere strict JSON/tool schemas are enforced; (2) replace any `thinking.type: "between_tools"` call targeting Sonnet with `adaptive` before switching to 5.6; (3) confirm Opus 5.6 workloads' data-retention posture (30-day default vs. ZDR eligibility) against contractual requirements; (4) if a UI streams thinking summaries live, add a fallback for the new one-shot delivery.
- **synthex** — no new pricing tier to model into cost estimates this cycle (flat vs. 5.5); the main cost-relevant change is that thinking is now mandatory and billed as output tokens on Sonnet 5.6, so effort-level tuning (`output_config.effort`) becomes the main lever for controlling thinking-token spend on Sonnet workloads that previously disabled thinking entirely.

## Links & further reading
- [Claude API release notes](https://platform.claude.com/docs/en/release-notes/api)
- [Claude Opus 5.6 & Sonnet 5.6 — product changelog](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)
- [Structured Outputs v2](https://claude.com/changelog/structured-outputs-v2)
- [Thinking is always on in Claude Sonnet 5.6](https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on)
- [Thinking summaries no longer stream](https://claude.com/changelog/thinking-summaries-no-longer-stream)
- [Claude Opus 5.6 and data retention](https://claude.com/changelog/claude-opus-5-6-data-retention)
- Related: [[knowledge/ai-llm/anthropic-claude-5-5-family-launch]]
- Related: [[knowledge/agent-engineering/anthropic-platform-dec-2026-claude-tag-resumable-messages-2-1-354]]
