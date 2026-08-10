---
title: "Claude Opus 5 Launch: 1M-Context Default, Thinking-On-By-Default, Effort Ladder to `max`"
slug: anthropic-claude-opus-5-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://www.anthropic.com/news/claude-opus-5"
published: 2026-07-24
retrieved: 2026-07-26
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [claude-opus-5, anthropic, model-release, context-window, pricing, effort, thinking, tool-use, fallbacks, prompt-caching]
status: verified
---

# Claude Opus 5 Launch: 1M-Context Default, Thinking-On-By-Default, Effort Ladder to `max`

> **Source:** Anthropic · official product announcement + platform docs · [Introducing Claude Opus 5](https://www.anthropic.com/news/claude-opus-5) · [What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) · retrieved 2026-07-26
> **Evidence grade:** A2 — official first-party vendor announcement and API reference documentation; benchmark comparisons (Frontier-Bench, CursorBench, OSWorld, ARC-AGI 3, AutomationBench) are Anthropic-reported, not third-party verified.

## Why this matters
Claude Opus 5 (GA July 24, 2026) is a step-change Opus-tier release at unchanged Opus 4.8 pricing, introducing three API-level behavior changes — thinking on by default, mid-conversation tool changes, and an effort ladder extended to `max` — that any fleet integration on `claude-opus-4-8` needs to account for before migrating, plus a breaking constraint on disabling thinking.

## Key claims
- **New model, unchanged price.** `claude-opus-5` has a 1M-token context window (default and maximum, no smaller variant), 128K max output tokens, priced at $5/million input and $25/million output tokens — identical to Opus 4.8 — Anthropic, platform docs.
- **Thinking on by default (breaking behavior change).** Unlike Opus 4.8 (thinking off unless requested), Opus 5 runs with thinking on by default; the model decides when/how much to think, controlled via the `effort` parameter. `max_tokens` is a hard limit on thinking + response combined, so workloads ported from Opus 4.8 without thinking need their `max_tokens` revisited — Anthropic, platform docs.
- **Effort ladder extended to `max`.** Full ladder is `low`, `medium`, `high` (default), `xhigh`, `max` — the top tier for deepest reasoning. Disabling thinking (`thinking: {"type": "disabled"}`) is only accepted at `high` effort or below; setting it with `xhigh`/`max` returns a 400 error — a breaking change from Opus 4.8, where disabling thinking was independent of effort level — Anthropic, platform docs.
- **Mid-conversation tool changes (beta).** Tools can be added/removed between turns while preserving prompt cache, instead of resending a fixed tool list for the session; requires beta header `mid-conversation-tool-changes-2026-07-01` — Anthropic, platform docs.
- **Default fallbacks mode (beta).** The `fallbacks` parameter gains a `"default"` mode applying Anthropic's own recommended fallback models by refusal category, instead of a developer-maintained model list; requires beta header `server-side-fallback-2026-07-01` — Anthropic, platform docs.
- **Lower prompt-cache floor.** Minimum cacheable prompt length drops to 512 tokens (from 1,024 on Opus 4.8), letting shorter prompts create cache entries with no code changes — Anthropic, platform docs.
- **Fast mode (research preview, API-only).** Available for Opus 5 on the Claude API only (not Bedrock/Vertex/Foundry yet), priced at $10/million input and $50/million output tokens — Anthropic, platform docs.
- **Anthropic-reported benchmarks:** doubles Opus 4.8 on Frontier-Bench v0.1; within 0.5% of Claude Fable 5 on CursorBench 3.2 at half the cost; surpasses Fable 5 on OSWorld 2.0 at one-third the cost; 3x next-best model on ARC-AGI 3; ~1.5x next competitor's pass rate on Zapier's AutomationBench — Anthropic, news announcement (unverified against independent leaderboards).
- **Availability.** GA on the Claude API (`claude-opus-5`), AWS Bedrock (`anthropic.claude-opus-5`), Google Cloud Vertex AI, and Microsoft Foundry; Opus 4.8 remains available on all platforms — Anthropic, platform docs.

## Durable principles (the teaching)
1. When a vendor flips a model's default reasoning behavior (thinking-off → thinking-on), the token-accounting contract changes with it (`max_tokens` now covers thinking + output) — any migration must re-budget output limits, not just swap the model ID string.
2. An effort/reasoning-depth ladder that gates certain configurations (here: no disabled-thinking above `high`) is becoming a standard cross-vendor lever (compare GPT-5.6's `none→max` ladder) — but each vendor attaches different hard constraints to the top tiers, so ladder parity across vendors cannot be assumed without checking the constraint table.
3. "Same price, more capability" launches (unchanged $/token vs. the prior tier) still carry hidden migration costs — behavior changes and breaking API constraints, not price, are usually the real integration risk at a same-tier version bump.

## Key quotes (fair use — short)
> "Claude Opus 5 is a step-change improvement over Claude Opus 4.8, with the largest gains in deep reasoning, agentic and long-horizon tasks, and test-time compute scaling." — Anthropic, What's new in Claude Opus 5
> "Setting `thinking: {"type": "disabled"}` with effort `xhigh` or `max` returns a 400 error." — Anthropic, What's new in Claude Opus 5

## Applicability
- **fleet-eng** — the effort-ladder/thinking-disabled interaction and the `max_tokens` re-budgeting requirement are direct migration blockers for any harness still pinned to `claude-opus-4-8`; mid-conversation tool changes and default fallbacks are reference designs for the Workflow tool's dynamic tool-list and error-recovery paths.
- **synthex** — the lower prompt-cache floor (512 tokens) benefits short, high-frequency system-prompt patterns that previously fell below the caching threshold.

## Links & further reading
- [Introducing Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)
- [What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5)
- [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)
- [Effort](https://platform.claude.com/docs/en/build-with-claude/effort)
- Related: [[knowledge/ai-llm/openai-gpt-5-6-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-sdk-orchestration-docs]]
