---
title: "Claude Fable 5.2 & Mythos 5.2 Launch: Stricter Prefix Checks, Narrowed Advisor Pool, Fast Mode at $16/$80"
slug: anthropic-claude-fable-5-2-mythos-5-2-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://platform.claude.com/docs/en/release-notes/api"
published: 2026-11-09
retrieved: 2026-11-15
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [claude-fable-5-2, claude-mythos-5-2, anthropic, model-release, pricing, thinking, computer-use, advisor-tool, fast-mode]
status: verified
---

# Claude Fable 5.2 & Mythos 5.2 Launch: Stricter Prefix Checks, Narrowed Advisor Pool, Fast Mode at $16/$80

> **Source:** Anthropic · Claude Platform release notes (API changelog) · [Nov 9, 2026 entry](https://platform.claude.com/docs/en/release-notes/api) · retrieved 2026-11-15 (direct fetch)
> **Evidence grade:** A2 — official first-party API/platform release-notes documentation, dated entry, direct fetch this cycle (platform.claude.com was reachable).

## Why this matters
Anthropic's second point release of the Fable/Mythos line (`claude-fable-5-2`, `claude-mythos-5-2`, GA Nov 9, 2026) carries the same headline price as Fable 5/5.1 but tightens several integration contracts that will 400 previously-working requests — a stricter prefix check now applies to every account regardless of age, the advisor pattern is restricted to same-family models only, and computer use requires the newer toolset everywhere except Bedrock.

## Key claims
- **New models, same headline price as Fable 5/5.1.** `claude-fable-5-2` and `claude-mythos-5-2`: 1M-token context window, 128K max output tokens, always-on adaptive thinking, $8/MTok input and $40/MTok output — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Mythos 5.2 is gated.** Available only to organisations verified through Anthropic's verification programs (e.g. the Cyber Verification Program) — same access model as Mythos 5/5.1 — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Prefix check now enforced for every account, not just newer ones.** If a request edits the `system` prompt, `tools`, or an earlier message and then replays a thinking block from a later turn, the request returns a 400 error — this closes the age-gated exception that Fable 5.1/Mythos 5.1 applied only to post-Aug-31-2026 accounts — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Thinking blocks readable only within the Fable/Mythos 5.2 pair (plus the 5.5 family on some platforms).** On the Claude API and Claude Models on Google Cloud, Fable 5.2 and Mythos 5.2 read thinking blocks produced by Opus 5.5, Sonnet 5.5, and Haiku 5.5; no other model reads blocks from Fable 5.2/Mythos 5.2, and the API silently drops those blocks if a conversation moves to a model outside this set — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Computer use requires `computer_toolset_20260801`.** Requests declaring the older `computer_20251124` toolset return a 400 error on every platform except Amazon Bedrock — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Advisor pool narrowed to same-family models (beta).** A Fable 5.2 or Mythos 5.2 executor accepts only Fable 5.2 or Mythos 5.2 as its advisor; every other advisor model returns a 400 error. Conversely, every executor model on the platform accepts Fable 5.2 as its advisor — a tighter restriction than the advisor feature's original design (see the Aug 2026 Managed Agents page) — Anthropic, Claude Platform release notes, Nov 9 2026.
- **30-day data-retention floor and account-bound thinking** carry over unchanged from Fable 5.1/Mythos 5.1: neither model is available under zero data retention without an explicit exception, and thinking blocks work only in the account that produced them or a linked account — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Dreams (research preview) now supports Fable 5.2** — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Fast mode launched for Fable 5.2.** Up to 2.5x higher output tokens/second at $16/MTok input and $80/MTok output (2x standard price); set `speed: "fast"` on the request, no beta header required — Anthropic, Claude Platform release notes, Nov 9 2026.
- **Availability.** Claude API, Amazon Bedrock, Claude Platform on AWS, Claude Models on Google Cloud, Claude in Microsoft Foundry — Anthropic, Claude Platform release notes, Nov 9 2026.

## Durable principles (the teaching)
1. A same-price point release can still ship *tightening* changes rather than new capability — the prefix-check exception that previously protected older accounts was removed outright, which is the opposite direction from a typical "give existing integrations a grace period" migration and worth flagging explicitly in any upgrade note.
2. Restricting the advisor pattern to same-family models (after an earlier, more open design) signals that cross-model-family advisor consultation introduces the same thinking-block-replay incompatibility already seen elsewhere in this product line — treat "can model X advise model Y" as a per-release-pair compatibility check, not a stable platform guarantee.
3. Fast mode's pricing shape (2x base price for ~2.5x throughput, no beta header) is now the established pattern across Fable 5/5.1/5.2 — a durable cost/latency trade-off reference point rather than a one-off promotional feature.

## Key quotes (fair use — short)
> "Both models enforce the prefix check regardless of account age." — Anthropic, Claude Platform release notes, Nov 9 2026.
> "A Fable 5.2 or Mythos 5.2 executor accepts only Fable 5.2 or Mythos 5.2 as its advisor." — Anthropic, Claude Platform release notes, Nov 9 2026.

## Applicability
- **fleet-eng** — before relying on thinking-block replay across a Fable/Mythos 5.2 conversation, audit any code path that edits `system`/`tools`/prior messages mid-conversation, since the previous per-account exception no longer applies; any advisor-pattern design spanning model families needs a same-family fallback now that Fable 5.2/Mythos 5.2 reject cross-family advisors.
- **synthex** — Fast mode at $16/$80 is the relevant throughput/cost lever for latency-sensitive content pipelines already budgeted for Fable-tier pricing.

## Links & further reading
- [Claude Platform release notes (API)](https://platform.claude.com/docs/en/release-notes/api)
- Related: [[knowledge/ai-llm/anthropic-claude-fable-5-1-mythos-5-1-launch]]
- Related: [[knowledge/ai-llm/anthropic-claude-5-5-family-launch]]
- Related: [[knowledge/agent-engineering/anthropic-managed-agents-budgets-advisor-data-residency-aug-2026]]
