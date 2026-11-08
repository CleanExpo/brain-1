---
title: "OpenAI Agents/Responses API, Oct 25–31 2026: Delegation Controls, Context Compaction, Session Review, Time Awareness"
slug: openai-agents-api-oct-2026-delegation-context-compaction-time-awareness
domain: agent-engineering
subtopic: agent-tooling
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-10-31
retrieved: 2026-11-01
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [openai, agents-api, responses-api, decisions-api, delegation, context-compaction, time-awareness, prompt-caching, realtime-api]
status: verified
---

# OpenAI Agents/Responses API, Oct 25–31 2026: Delegation Controls, Context Compaction, Session Review, Time Awareness

> **Source:** OpenAI · official SDK changelog, direct-fetched · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) (versions 3.38.0–3.42.0) · retrieved 2026-11-01
> **Evidence grade:** A2 — direct-fetched official SDK changelog. `platform.openai.com`, `developers.openai.com`, `openai.com`, and `help.openai.com` were unreachable from this environment (DNS failure); no secondary/announcement-level detail (rollout scope, pricing, docs prose) could be cross-checked this week, so treat the feature *names* below as confirmed and any usage detail as inferred from the API-field names alone.

## Why this matters
Across five consecutive SDK releases in one week, OpenAI shipped a cluster of agent-session-management primitives — delegation, context compaction, session review, and time awareness — alongside incremental Realtime/caching features. Taken together, these read as OpenAI building out long-running-agent-session infrastructure (the kind Anthropic has shipped piecemeal under "Managed Agents" and Claude Agent SDK hooks), not a single named product launch.

## Key claims
- **v3.38.0 (2026-10-25):** added delegation controls and prompt cache lifetimes to the API; expanded Live Decision item and question types (Decisions API surface) — `openai-python` changelog, Features.
- **v3.39.0 (2026-10-26):** added the `gpt-6.1-terra` model identifier — see the companion ai-llm page for model-level detail.
- **v3.40.0 (2026-10-27):** added prompt cache breakpoint TTL options to the API — `openai-python` changelog, Features.
- **v3.41.0 (2026-10-28):** Realtime API gained typed references in response inputs; added response tool usage models; agent sessions became filterable by metadata; a chore entry notes documentation was added for "upcoming model shutdowns" (see OpenAI's deprecations page for specifics, not independently verified this week) — `openai-python` changelog, Features/Chores.
- **v3.42.0 (2026-10-31):** a larger batch of agent-infrastructure features: agent context compaction settings, agent session review and tool settings, experimental agent time awareness, image edit markup overlays, organization external key management, SIP DTMF commands and delivery events, and improved WebSocket recovery/delivery reporting — `openai-python` changelog, Features.

## Durable principles (the teaching)
1. "Context compaction," "session review," and "time awareness" as named agent-session settings signal that long-running agent sessions (not single-turn calls) are becoming a first-class API concern across vendors — this mirrors Anthropic's session-budget/advisor-pattern work logged under Managed Agents (Aug 2026) and is worth tracking as a convergent industry pattern, not an OpenAI-specific feature.
2. A flurry of small, named API settings shipped across consecutive patch/minor SDK versions (5 releases in 7 days) is a low-ceremony way vendors roll out agent infrastructure — watching the SDK changelog catches these weeks before any blog post or docs page describes them in prose.
3. "Experimental" labels (e.g., agent time awareness here) mean the field/behavior may still change shape before GA — don't build hard dependencies on experimental agent-session fields without a fallback path.

## Key quotes (fair use — short)
> "feat(api): add agent context compaction settings" / "feat(api): add agent session review and tool settings" / "feat(api): add experimental agent time awareness" — `openai-python` CHANGELOG, v3.42.0, 2026-10-31

## Applicability
- **fleet-eng** — if any OpenAI-backed agent session runs long enough to hit context limits, the new context-compaction and session-review settings are worth evaluating as an alternative to custom truncation/summarization logic once OpenAI publishes usage docs.
- **synthex** — agent session metadata filtering (v3.41.0) is relevant to any workflow that needs to query/audit OpenAI agent sessions by tag rather than ID.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- Related: [[knowledge/ai-llm/openai-gpt-6-1-terra-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-sdk-orchestration-docs]]
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
