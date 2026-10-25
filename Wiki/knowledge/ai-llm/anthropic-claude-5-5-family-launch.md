---
title: "Claude 5.5 Family Launch: Opus 5.5, Sonnet 5.5 & Haiku 5.5 — Cheaper Tiers, Thinking Can No Longer Be Disabled"
slug: anthropic-claude-5-5-family-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/overview.md"
published: 2026-10-07
retrieved: 2026-10-25
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5, anthropic, model-release, pricing, thinking, breaking-change, deprecation]
status: verified
---

# Claude 5.5 Family Launch: Opus 5.5, Sonnet 5.5 & Haiku 5.5 — Cheaper Tiers, Thinking Can No Longer Be Disabled

> **Source:** Anthropic · official release notes + product announcement · [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview.md) · [Introducing Claude Opus 5.5](https://www.anthropic.com/news/claude-opus-5-5) · retrieved 2026-10-25
> **Evidence grade:** A2 — official first-party release notes and product announcement, direct-fetched; Opus 5.5 benchmark comparisons (Terminal-Bench, FrontierCode, CursorBench, GDPval-AA) are Anthropic-reported, not independently verified.

## Why this matters
Anthropic replaced its entire mid-2026 Claude lineup (Opus 5, Sonnet 5, Haiku 4.5) with a "5.5" generation across six weeks (Sept 22 – Oct 7, 2026), each tier cheaper than its predecessor but each tier also making "thinking" mandatory rather than optional — a harness-wide breaking change for any integration that explicitly disables extended thinking, and the trigger for Claude Sonnet 4.5's retirement.

## Key claims
- **Claude Opus 5.5 (`claude-opus-5-5`), launched Sept 22, 2026.** 1M-token context window, 128K max output, always-on adaptive thinking. Priced at **$4/$20 per MTok** (input/output) — 20% below Opus 5's $5/$25; cache reads cut to $0.20/MTok (−60%); cache writes $5/MTok. Fast mode (research preview) is $8/$40/MTok for up to 2.5x speed — Anthropic, release notes + news announcement.
- **Thinking can no longer be disabled on Opus 5.5 — breaking change.** Both `thinking: {"type": "disabled"}` and a manually-sized `thinking: {"type": "enabled", ...}` now return a 400 error; callers must omit `thinking` entirely and use the `effort` parameter instead — Anthropic, release notes.
- **`tool_choice` restricted to `auto`.** The `any` and `tool` forced-choice types return 400 on Opus 5.5; strict tool use must go through `auto` — Anthropic, release notes.
- **Computer-use toolset bump.** `computer_toolset_20260801` is required on the Claude API and Google Cloud; the older `computer_20251124` returns 400 there but still works on Amazon Bedrock — Anthropic, release notes.
- **Anthropic-reported benchmarks (unverified independently):** Terminal-Bench 4.0 66.4% (vs. 52.3% for Opus 5, 57.9% for GPT-6 Astra); GDPval-AA v2.1 1846 Elo (vs. 1708 for Opus 5); FrontierCode v1.1 (Main) 54.4%; CursorBench 4.0 57.8%; typical workloads ~40% cheaper than Opus 5 at default settings — Anthropic, news announcement.
- **Claude Sonnet 5.5 (`claude-sonnet-5-5`), launched Sept 28, 2026.** Same headline price as Sonnet 5: $2/$10 per MTok, 1M context, 128K output. Five breaking changes vs. Sonnet 5: (1) disabling up-front thinking now requires `thinking: {"type": "between_tools"}` at effort ≤`high`, not `"disabled"`; (2) forced `tool_choice` `any`/`tool` → 400; (3) thinking blocks are bound to the producing model/conversation (stale replays rejected); (4) `computer_20251124` rejected on the Claude API and Google Cloud; (5) the advisor-pattern tool now refuses Opus 4.8, Opus 4.7, and Sonnet 5 as advisor models — Anthropic, release notes.
- **Sonnet 5.5 cache-read price cut, Oct 7, 2026.** Cache reads dropped from $0.20 to $0.10 per MTok (0.05x base input, down from 0.1x) — Anthropic, release notes.
- **Claude Haiku 5.5 (`claude-haiku-5-5`), launched Oct 7, 2026**, replacing Haiku 4.5. 1M-token context, 128K output, adaptive thinking on by default with the `effort` parameter (default `medium`). Pricing: **$0.10/$0.50 per MTok** up to 100K-token prompts, **$0.50/$2.50** beyond that threshold. Breaking changes vs. Haiku 4.5: manual `budget_tokens`, `temperature`/`top_p`/`top_k`, and assistant-message prefill all now return 400; `computer_20250124` returns 400 (use `computer_toolset_20260801` on the Claude API/Google Cloud, or `computer_20251124` on Bedrock); thinking blocks sent back after changes to `system`/`tools`/earlier turns are rejected — Anthropic, release notes.
- **Claude Sonnet 4.5 deprecated, Sept 30, 2026 — retires Nov 30, 2026.** `claude-sonnet-4-5-20250929` is scheduled for API retirement; Anthropic's migration guide points existing Sonnet 4.5 integrations to Sonnet 5.5 — Anthropic, release notes.
- **Availability.** All three 5.5-tier models ship on the Claude API, AWS Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry (Opus 5.5's fast mode reached GA on these platforms progressively through Oct 15–22, 2026) — Anthropic, release notes.

## Durable principles (the teaching)
1. A vendor's "cheaper, same or better capability" point release can still carry a harder breaking-change load than a flagship version bump — here, three consecutive tier launches in six weeks each independently removed the ability to fully disable thinking, which is a bigger integration risk than any price change.
2. When a vendor moves from "thinking is optional" to "thinking is structurally mandatory," the API surface for turning it off migrates from a boolean (`disabled`) to a conditional mode (`between_tools` at bounded effort) — treat this as the general pattern for future "always-on reasoning" migrations across vendors, not an Anthropic-specific quirk.
3. Binding thinking blocks to the producing model/conversation (Sonnet 5.5) is an anti-replay/anti-distillation safeguard with a direct integration cost: any harness that caches or replays prior thinking blocks across sessions or model swaps needs an explicit staleness check, not just a schema check.
4. Three model-tier replacements landing within six weeks of each other is a cadence, not an anomaly — any fleet pinned to Opus 5/Sonnet 5/Haiku 4.5 model IDs should expect a retirement clock (here, 2 months from deprecation notice to Sonnet 4.5's actual retirement) and budget migration work accordingly rather than treating each launch as a standalone event.

## Key quotes (fair use — short)
> "Thinking can't be disabled. Both `thinking: {"type": "disabled"}` and `thinking: {"type": "enabled", ...}` return a 400 error." — Anthropic, Claude Platform release notes, Sept 22 2026
> "Code written for Sonnet 5 can break in five ways." — Anthropic, Claude Platform release notes, Sept 28 2026

## Applicability
- **fleet-eng** — any harness code that sends `thinking: {"type": "disabled"}` to Opus 5.5/Sonnet 5.5/Haiku-4.5-successor paths will now 400; audit all three model families before the Nov 30, 2026 Sonnet 4.5 retirement forces an unplanned migration.
- **synthex** — Haiku 5.5's two-tier pricing (cheaper under 100K tokens, more expensive above) rewards keeping high-volume content-pipeline prompts short and favors chunking long documents rather than sending them whole.

## Links & further reading
- [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview.md)
- [Introducing Claude Opus 5.5](https://www.anthropic.com/news/claude-opus-5-5)
- [Sonnet 4.5 → Sonnet 5.5 migration guide](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide#migrating-from-sonnet-45)
- Related: [[knowledge/ai-llm/anthropic-claude-opus-5-launch]]
- Related: [[knowledge/ai-llm/anthropic-claude-fable-5-1-mythos-5-1-launch]]
- Related: [[knowledge/agent-engineering/anthropic-api-version-2026-10-21-sdk-v2]]
