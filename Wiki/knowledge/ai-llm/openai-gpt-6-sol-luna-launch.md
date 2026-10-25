---
title: "GPT-6 Sol & Luna: Mid-Tier and Low-Cost Siblings Join the GPT-6 Astra Family"
slug: openai-gpt-6-sol-luna-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-09-22
retrieved: 2026-10-25
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gpt-6-sol, gpt-6-luna, gpt-6-astra, gpt-6-1-sol, openai, model-release, pricing, devday]
status: verified
---

# GPT-6 Sol & Luna: Mid-Tier and Low-Cost Siblings Join the GPT-6 Astra Family

> **Source:** OpenAI · official SDK changelog (model identifiers, dates) + independent reporting (pricing, positioning) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · [OpenAI launches GPT-6 Sol and Luna with 50% lower API costs — ProPakistani](https://propakistani.pk/2026/09/24/openai-launches-gpt-6-sol-and-luna-with-50-lower-api-costs/) · retrieved 2026-10-25
> **Evidence grade:** B2 — model-identifier/version/date facts are A2-equivalent (direct-fetched official SDK changelog); pricing and benchmark claims rest on independent reporting only, since openai.com/platform.openai.com/developers.openai.com were unreachable from this environment (DNS failure, consistent with prior weeks' egress pattern) — re-verify pricing against OpenAI's own pricing page when reachable.

## Why this matters
GPT-6 Astra (logged Sept 3, 2026) was the flagship-only half of the GPT-6 launch; Sol and Luna fill out the Astra/Sol/Luna tier structure OpenAI has used since GPT-5.6 — and unlike the Terra tier GPT-5.6 had, **GPT-6 has no Terra**, so any fleet logic that assumes a four-tier OpenAI lineup needs correcting.

## Key claims
- **GPT-6 Sol and GPT-6 Luna model identifiers shipped Sept 22, 2026**, per `openai-python` v3.18.0 and the equivalent `openai-node` release the same day — OpenAI, SDK changelog (A2-equivalent for date/identifier).
- **Tier structure:** Astra (flagship) → Sol (mid-tier) → Luna (low-cost); OpenAI did not ship a GPT-6 Terra, so the GPT-6 family is three-tier, not four — independent reporting, cross-confirmed across multiple outlets.
- **Pricing (secondary-sourced, cross-confirmed across independent outlets):** Sol at **$2/$10 per MTok** (input/output), Luna at **$0.10/$0.50 per MTok** — both roughly half of GPT-5.6's standard rates at the time, which OpenAI reportedly attributed to "improvements in caching and inference." Context window ~1.05M tokens, up to 128K output tokens on both models — independent reporting (B2).
- **OpenAI's headline accuracy claim (self-reported, unverified independently):** GPT-6 Sol makes roughly half as many factual mistakes as GPT-5.6 Sol — independent reporting citing OpenAI (B2).
- **Availability:** `gpt-6-sol` and `gpt-6-luna` via the API, plus ChatGPT and Codex paid tiers; Luna additionally reaches Free and Go tiers in the desktop app — independent reporting (B2).
- **GPT-6.1 Sol model identifier shipped Sept 29, 2026**, per `openai-python` v3.21.0, timed with OpenAI's Sept 29, 2026 DevDay event. Secondary sources disagree on specs/pricing: one set reports the same pricing as GPT-6 Sol ($2/$10, cached input halved); another reports a long-context surcharge above a 272K-token threshold (rising to $4/$15). Context reported around 1.05M tokens / 922K max input, 128K max output — independent reporting (B2, conflicting — treat exact pricing as unconfirmed pending a primary-source check).
- **Computer-use capability added to the (then-beta) Agents API alongside GPT-6.1 Sol**, same day (`openai-python` v3.22.0) — see the companion agent-engineering page on OpenAI's Agents/Decisions API family for the full tooling timeline.

## Durable principles (the teaching)
1. A vendor's "flagship-first, tiers-follow" launch cadence (Astra alone on Sept 3, Sol/Luna three weeks later on Sept 22) means a single-model launch announcement is not evidence the full family is final — budget for mid-tier/low-cost siblings to land weeks after a flagship, and don't hard-code an assumed tier count (Terra existed for GPT-5.6, not for GPT-6).
2. When two competing vendors cut prices on their mid/low tiers within the same month (compare Anthropic's Opus 5.5 at −20% input/output, logged separately), treat it as a competitive-pricing cycle across the frontier-model market rather than an isolated vendor decision — useful context when deciding whether to lock in a rate or wait out a pricing war.
3. A model-identifier appearing in an SDK changelog is confirmation the model exists and is callable; it is not confirmation of its final/public pricing or context-window specs — those details often lag the identifier by days and are frequently reported inconsistently across secondary sources until the vendor's own pricing page is checked directly.

## Key quotes (fair use — short)
> "OpenAI launches GPT-6 Sol and Luna with 50% lower API costs" — ProPakistani, Sept 24 2026 (headline paraphrase of OpenAI's pricing claim)

## Applicability
- **fleet-eng** — any router/fallback logic that maps "cheapest OpenAI tier" to a GPT-5.6 Terra-equivalent identifier needs updating: GPT-6's cheapest callable tier is Luna, with no Terra successor.
- **synthex** — Luna's sub-$1 blended pricing makes it the natural default for high-volume, low-stakes content tasks (first-pass drafts, metadata extraction) where GPT-6 Sol or Astra would be overkill.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- [OpenAI launches GPT-6 Sol and Luna with 50% lower API costs — ProPakistani](https://propakistani.pk/2026/09/24/openai-launches-gpt-6-sol-and-luna-with-50-lower-api-costs/)
- [OpenAI launches GPT-6.1 Sol, near-Astra intelligence at one-fifth the price — AI Weekly](https://aiweekly.co/alerts/openai-launches-gpt-61-sol-near-astra-intelligence-at-one-fifth-the-price)
- Related: [[knowledge/ai-llm/openai-gpt-6-astra-launch]]
- Related: [[knowledge/ai-llm/anthropic-claude-5-5-family-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-sdk-orchestration-docs]]
