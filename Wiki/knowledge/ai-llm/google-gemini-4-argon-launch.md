---
title: "Gemini 4 Argon: Google's First New Flagship Since Gemini 3, Plus Gemini 3.8 Flash GA"
slug: google-gemini-4-argon-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://ai.google.dev/gemini-api/docs/models/gemini-4-argon"
published: 2026-10-13
retrieved: 2026-10-25
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gemini-4-argon, gemini-3-8-flash, gemini-3-5-pro, google-deepmind, model-release, pricing, context-window, cyber-defense]
status: verified
---

# Gemini 4 Argon: Google's First New Flagship Since Gemini 3, Plus Gemini 3.8 Flash GA

> **Source:** Google DeepMind · official Gemini API model docs (quoted via search index, not directly fetchable from this environment this cycle) + independent reporting · [Gemini 4 Argon model page](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon) · [Gemini 4 Argon Launches With an Introductory API Discount — LetsDataScience](https://letsdatascience.com/news/gemini-4-argon-undercuts-claude-on-price-73027210) · retrieved 2026-10-25
> **Evidence grade:** B2 — ai.google.dev, blog.google, and deepmind.google were all unreachable from this environment this cycle (DNS failure), consistent with the egress pattern noted in several prior weeks' log entries; the model-spec facts below were surfaced through a search index showing the Google doc's own text, and are cross-confirmed by multiple independent outlets converging on the same figures, but should be re-verified by a direct fetch of ai.google.dev once reachable before upgrading to A2.

## Why this matters
Gemini 4 Argon is Google's first new flagship model since Gemini 3 (Nov 2025) — a long-horizon reasoning model explicitly positioned for software engineering, enterprise knowledge work, and cyber defense, released into a frontier-model market where Anthropic (Claude 5.5 family) and OpenAI (GPT-6 Sol/Luna) both cut prices on their own tiers within weeks of Argon's launch.

## Key claims
- **Limited partner preview, Sept 30, 2026; broad GA, Oct 13, 2026.** Google first showed Gemini 4 Argon to a small group of cybersecurity partners via its "Fairwind Program" on Sept 30, then opened it to developers and enterprises worldwide on Oct 13 via the Gemini API, Google AI Studio, Vertex AI, Google Antigravity, and Android Studio; Google AI Pro/Ultra subscribers got in-app access the same day — independent reporting (B2), cross-confirmed across multiple outlets.
- **Context window 1,048,576 tokens; default output cap 65,536 tokens, rising to roughly 1M tokens via a "long decode" mode** — per the Google doc's own text as surfaced through search (B2, not directly fetched); some third-party model-metadata mirrors list a lower output cap (32,768), so treat the long-decode ceiling as the vendor's marketing figure pending direct confirmation.
- **Multimodal input, text-only output.** Input covers text, image, video, audio, and PDF; output is text only — Google doc text via search index (B2).
- **Introductory pricing: $2/MTok input, $10/MTok output through Nov 30, 2026**, stepping up to **$4/MTok input, $20/MTok output from Dec 1, 2026** — cross-confirmed across multiple independent outlets (LetsDataScience, eesel.ai, FourWeekMBA, each attributing the figures to Reuters/VentureBeat reporting they could not independently fetch), though one aggregator (OpenCode) lists $4/$20 as the current rate, so the exact promo end-date should be re-checked directly. Cached input reportedly carries a ~95% discount, putting cached input at roughly $0.10/MTok during the promo window — independent reporting (B2).
- **Positioning:** long-horizon reasoning for hard software-engineering, math, and science tasks, plus multi-step autonomous agents; Google frames it as built to resist indirect prompt injection — independent reporting (B2).
- **Google's own benchmark claims (self-reported, unverified independently):** wins or ties on 12 of 18 launch benchmarks against GPT-6 Astra and the Claude Fable/Opus lines — independent reporting notes at least one outlet (VentureBeat) flagged independent testing as more mixed than Google's selected comparisons — independent reporting (B2).
- **Gemini 3.5 Pro has still not shipped, and may be cancelled.** A SemiAnalysis report (dated Aug 11, 2026, predating this window but newly relevant context) claims Google quietly shelved Gemini 3.5 Pro — promised at I/O in May 2026, repeatedly delayed — and is pivoting engineering resources to the Gemini 4 line instead; Google's public position is that the model remains in partner testing, not cancelled, and a Google product lead reportedly called the SemiAnalysis report "superficial." Treat "cancelled" as an unconfirmed claim, not a fact — [Google Has Silently Canceled Gemini 3.5 Pro, Says Semi Analysis Report — OfficeChai](https://officechai.com/ai/google-has-silently-canceled-gemini-3-5-pro-says-semi-analysis-report/) (B2/rumor-grade).
- **Gemini 3.8 Flash reached GA around Sept 2, 2026** (predates this window's start but not previously logged). 1M-token context, 65,536 output tokens. Standard/introductory pricing $0.75/MTok input, $3.75/MTok output through Dec 31, 2026, rising to $1.50/$7.50 from Jan 1, 2027; cached input $0.075/MTok through end of 2026. A restricted "Gemini 3.8 Flash Cyber" variant launched alongside it, limited to trusted partners — independent reporting (B2, cross-confirmed on the pricing figures, though one source disputes GA status for the base model).
- **Gemini API deprecations (reported Oct 8, 2026):** `gemini-3.7-flash` deprecated with requests auto-routed to `gemini-3.8-flash`; `gemini-3.5-flash` deprecated, auto-routed to `gemini-3.6-flash`; `gemini-3.7-flash` removed from the AI Studio model picker — independent reporting (B2, unconfirmed against a primary release-notes fetch this cycle).

## Durable principles (the teaching)
1. A "flagship gap" (Gemini 3 → Gemini 4 Argon spans roughly 11 months, versus weeks-to-months for Anthropic/OpenAI tier refreshes in the same period) is itself a signal worth tracking per-vendor — it affects how much weight to put on a vendor's benchmark claims being "freshest," since a stale flagship competing against monthly-refreshed rivals is a different competitive position than a frontrunner.
2. Introductory/promotional pricing with a stated step-up date (here, $2/$10 → $4/$20 on Dec 1, 2026) is now a standard launch pattern across all three major vendors (compare Gemini 3.8 Flash's near-identical Dec 31/Jan 1 promo-to-standard transition) — any cost projection for a new flagship model should model the post-promo price from day one, not the headline launch price.
3. A partner-gated "cyber defense" preview tier preceding general availability (Argon's Fairwind Program, Sept 30 → Oct 13) mirrors the pattern already seen with OpenAI's Daybreak-gated cyber variants and Anthropic's restricted cybersecurity routing — restricted-access security previews ahead of GA are now a cross-vendor norm for frontier models with dual-use offensive-security capability, not an outlier.
4. When a vendor's own benchmark suite shows wins on "12 of 18" selected comparisons, treat the denominator as self-selected marketing framing — the absence of a published full comparison set (all benchmarks run, not just favorable ones) is itself informative about how much independent verification has or hasn't happened.

## Key quotes (fair use — short)
> "Gemini 4 Argon is now available to developers and enterprises through the Gemini API, AI Studio and the Gemini platform." — Google, Oct 13 2026, as paraphrased in independent reporting (no primary-source fetch this cycle; re-verify verbatim wording against blog.google when reachable)

## Applicability
- **fleet-eng** — if routing logic treats Gemini as a fallback/cheap-tier provider, Argon's promotional pricing window (through Nov 30, 2026) is a time-boxed cost opportunity worth capturing before the Dec 1 price step-up; the 3.7/3.5 Flash auto-routing deprecations mean any pinned Flash model ID should be checked against the new routing table.
- **synthex** — Gemini 3.8 Flash's sub-$1 blended pricing (through end of 2026) is the comparable low-cost tier to OpenAI's Luna and Anthropic's Haiku 5.5 for high-volume content tasks; re-cost any Flash-tier workload after Jan 1, 2027 when its price doubles.

## Links & further reading
- [Gemini 4 Argon model page](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon)
- [Gemini 4 Argon Launches With an Introductory API Discount — LetsDataScience](https://letsdatascience.com/news/gemini-4-argon-undercuts-claude-on-price-73027210)
- [Google Has Silently Canceled Gemini 3.5 Pro, Says Semi Analysis Report — OfficeChai](https://officechai.com/ai/google-has-silently-canceled-gemini-3-5-pro-says-semi-analysis-report/)
- Related: [[knowledge/ai-llm/google-gemini-3-7-flash-launch]]
- Related: [[knowledge/ai-llm/google-gemini-3-6-flash-family-launch]]
- Related: [[knowledge/ai-llm/anthropic-claude-5-5-family-launch]]
- Related: [[knowledge/ai-llm/openai-gpt-6-sol-luna-launch]]
