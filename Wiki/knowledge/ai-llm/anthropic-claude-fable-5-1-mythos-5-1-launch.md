---
title: "Claude Fable 5.1 & Mythos 5.1: Quartered Cache-Read Pricing, Mid-Conversation Effort & Thinking Controls"
slug: anthropic-claude-fable-5-1-mythos-5-1-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/overview"
published: 2026-09-01
retrieved: 2026-09-06
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [claude-fable-5-1, claude-mythos-5-1, anthropic, model-release, pricing, prompt-caching, thinking, tool-choice, beta-headers]
status: verified
---

# Claude Fable 5.1 & Mythos 5.1: Quartered Cache-Read Pricing, Mid-Conversation Effort & Thinking Controls

> **Source:** Anthropic · Claude Platform release notes · [Release notes overview](https://platform.claude.com/docs/en/release-notes/overview) · retrieved 2026-09-06 (direct fetch)
> **Evidence grade:** A2 — official first-party API/platform release-notes documentation, dated entries, direct fetch this cycle.

## Why this matters
Anthropic shipped point releases of its Fable and Mythos model lines (`claude-fable-5-1`, `claude-mythos-5-1`, GA Sep 1, 2026) at unchanged per-token price but with cache-read pricing cut to a quarter of every other current Claude model's rate — a meaningful cost lever for any high-repeat-prompt workload — alongside four new/beta API controls (tool-choice restriction, thinking-block cross-model compatibility rules, per-message effort, turn-scoped system messages) that change integration behavior for anything migrating from Fable 5/Mythos 5.

## Key claims
- **New models, same headline price.** `claude-fable-5-1` and `claude-mythos-5-1`: 1M-token context window (default), 128K max output tokens, always-on adaptive thinking, priced at $10/$50 per MTok input/output — identical to Claude Fable 5 — Anthropic, Claude Platform release notes, Sep 1 2026.
- **Cache-read price cut to a quarter of standard.** Cache reads on both models are $0.25/MTok — 0.025x the base input price, versus the 0.1x cache-read multiplier used on every other current Claude model — Anthropic, Claude Platform release notes, Sep 1 2026.
- **`tool_choice` restricted to `auto`/`none`.** Setting `tool_choice` to `"any"` or `"tool"` now returns a 400 error on these two models; strict tool use or structured outputs are the recommended path to force schema-conforming output instead — Anthropic, Claude Platform release notes.
- **Thinking-block cross-model compatibility rule.** Thinking blocks are preserved for replay only by the model that produced them, or a newer one; the API accepts thinking blocks from Opus 5, Fable 5, Mythos 5, and earlier models, but for accounts created after Aug 31, 2026, replaying a thinking block after the system prompt/tools/messages have changed returns a 400 error. A new beta header (`thinking-binding-controls-2026-08-01`) adds an `input_transformations` field and a `thinking.block_binding.prefix_mismatch_behavior` control — Anthropic, Claude Platform release notes.
- **Per-message effort (beta).** A `role: "system"` message carrying `output_config.effort` can now be inserted mid-conversation to change reasoning effort turn-by-turn while preserving the prompt cache, instead of only setting effort once per session; requires beta header `mid-conversation-output-config-2026-07-01`. Supported on Fable 5.1, Mythos 5.1, and Opus 5 — Anthropic, Claude Platform release notes.
- **Turn-scoped system messages (beta).** A mid-conversation system message can be marked `clear_at: "next_user_message"` so it renders for the current turn only, stays in history at no token cost afterward, and preserves the prompt cache — aimed at per-turn reminders that would otherwise accumulate; requires beta header `mid-conversation-system-clear-at-2026-08-21` — Anthropic, Claude Platform release notes.
- **Thinking-display "updates" mode (beta).** `thinking.display` accepts a third value, `"updates"`: the model's `thinking` field returns empty and progress updates between tool calls are returned as ordinary text instead, capped at one thinking block before a tool call; requires beta header `thinking-display-updates-2026-08-18`. Supported on Fable 5.1, Mythos 5.1, and Fable 5 — Anthropic, Claude Platform release notes.
- **Content marking.** Text from both models carries the Anthropic text watermark (per the Aug 2026 SynthID-Text rollout); media produced via the code execution tool carries C2PA Content Credentials when retrieved through the Files API — Anthropic, Claude Platform release notes.
- **Data retention floor.** Both models require 30-day data retention and are not available under zero data retention unless Anthropic expressly authorizes an exception — Anthropic, Claude Platform release notes.
- **Availability.** Claude API, Amazon Bedrock, Claude Platform on AWS/Google Cloud/Microsoft Foundry — Anthropic, Claude Platform release notes.

## Durable principles (the teaching)
1. A same-price version bump can still carry a real cost lever buried in a secondary rate (here, cache-read pricing cut 4x) — always diff the full pricing table, not just input/output token rates, when a vendor ships a ".1" model.
2. Vendors are converging on "cross-model thinking-block replay with a compatibility floor" (accept blocks from this model and older, reject or gate from anything newer/incompatible) as the standard mechanism for reasoning-trace continuity across model upgrades — any harness that persists and replays thinking blocks across a model-version bump needs to check this floor explicitly, not assume forward compatibility.
3. Mid-conversation, cache-preserving controls (effort-per-message, turn-scoped system messages) are the emerging pattern for adjusting agent behavior turn-by-turn without paying the full re-prompt/cache-invalidation cost — a design point directly reusable for any harness managing long-running agent sessions with per-turn effort or reminder injection needs.

## Key quotes (fair use — short)
> "Cache reads: $0.25 / MTok (0.025x base input price, down from 0.1x on other models)." — Anthropic, Claude Platform release notes, Sep 1 2026.
> "For new accounts (created after Aug 31, 2026): replaying blocks after system prompt/tools/message changes returns a 400 error." — Anthropic, Claude Platform release notes, Sep 1 2026.

## Applicability
- **fleet-eng** — the cache-read price cut directly benefits any harness with high-repeat system-prompt/tool-definition traffic against Fable/Mythos; the thinking-block replay floor and per-message effort/turn-scoped-system-message betas are direct reference points for the Workflow tool's session-resume and per-turn-instruction handling.
- **synthex** — the tool_choice restriction (`auto`/`none` only) is a migration check for any content-pipeline integration still forcing tool calls via `"any"`/`"tool"` on these model IDs.

## Links & further reading
- [Claude Platform release notes (overview)](https://platform.claude.com/docs/en/release-notes/overview)
- [API versions](https://platform.claude.com/docs/en/api/versioning)
- Related: [[knowledge/ai-llm/anthropic-claude-opus-5-launch]]
- Related: [[knowledge/agent-engineering/claude-code-auto-mode-default-and-agent-sdk-updates-aug-2026]]
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
