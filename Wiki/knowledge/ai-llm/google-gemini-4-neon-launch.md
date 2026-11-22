---
title: "Gemini 4 Neon: Google's Mid-Tier Frontier Model for Coding & Science, GA Nov 18 2026"
slug: google-gemini-4-neon-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/"
published: 2026-11-18
retrieved: 2026-11-22
evidence_grade: C3
grounds: [fleet-eng, synthex]
tags: [gemini-4-neon, gemini-4, google-deepmind, model-release, pricing, context-window, thinking-levels, fairwind-program]
status: draft
---

# Gemini 4 Neon: Google's Mid-Tier Frontier Model for Coding & Science, GA Nov 18 2026

> **Source:** Google DeepMind · official blog post (quoted via search index, not directly fetchable from this environment this cycle) + independent reporting (pricing, benchmarks, API-behaviour claims) · [Introducing Gemini 4 Neon — Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) · [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) · retrieved 2026-11-22
> **Evidence grade: C3 — weaker than this Academy's usual Gemini 4 launch pages.** Unlike Carbon and Hydrogen, `gemini-4-neon` was **not found in the `python-genai` CHANGELOG** as of this cycle's direct fetch (newest entry checked: v3.6.1, 2026-11-18 — no mention of Neon). `deepmind.google`, `blog.google`, and `ai.google.dev` were all unreachable (DNS failure). The launch date and existence rest solely on Google's own blog wording (via search-index snippet) cross-confirmed by multiple independent outlets (9to5Google, Digital Trends, and others) — credible, but with no A2-equivalent SDK confirmation this cycle. **Re-run the SDK changelog check next cycle** before upgrading this page's identifier/date claim to B2+, and treat every API-behaviour claim below (sampling params, caching, thinking-level default) as single-source and UNVERIFIED.

## Why this matters
Neon fills the middle slot of Google's new three-tier Gemini 4 lineup (Carbon/Neon/Hydrogen, all launched within six weeks of each other), targeted at complex software engineering, knowledge work, and science. Several reported API-contract changes (no sampling params, no explicit caching) would be breaking changes for any integration built against earlier Gemini models — worth flagging even at lower confidence, precisely because this Academy's job is to catch dated breaking changes before they cause a silent failure.

## Key claims
- **No SDK-changelog confirmation yet.** `gemini-4-neon` does not appear anywhere in the `python-genai` CHANGELOG through v3.6.1 (2026-11-18), the newest entry found this cycle — flagged explicitly rather than silently assumed confirmed.
- **Launch date Nov 18, 2026**, per Google's own blog post ("Today, we're introducing Gemini 4 Neon") cross-confirmed across multiple independent outlets — B2 for the date/existence claim, not A2.
- **Positioning:** frontier-level intelligence for complex software engineering, knowledge work, and science workflows; sits between Carbon (hardest/long-horizon tasks) and Hydrogen (fast/everyday) in Google's Gemini 4 lineup — independent reporting (B2).
- **Availability:** Gemini API via Google AI Studio, Gemini for business, and Google AI Pro/Ultra subscribers in Google Antigravity — per a search-index snippet of a regional Google blog variant (B2, unconfirmed by direct fetch).
- **A gated "Gemini 4 Neon for cyber" configuration** is reported rolling out to trusted defenders via the Fairwind Program — the same gating mechanism used for Gemini 4 Carbon and Gemini 4 Argon before it — independent reporting (B2).
- **Pricing reported (not cross-confirmed against an official source):** $3.00/MTok input, $15.00/MTok output, cached input ~95% discount (≈$0.15/MTok) — flagged UNVERIFIED.
- **Context window reported at 1,048,576 tokens**, shared across input/thinking/output; default synchronous output capped around 64K tokens, with a "background" long-decode mode enabling output up to ~1M tokens — cross-confirmed across several independent aggregators but not vendor-direct (C3).
- **Four thinking levels reported**, consistent with the `XHIGH`/`xhigh` `ThinkingLevel` enum value added to `python-genai` in the Nov 10–12 releases (v3.1.0/v3.3.0, covered in this Academy's Hydrogen/Carbon pages). One developer-guide source (single-sourced, UNVERIFIED) additionally claims: sampling parameters are ignored, explicit/named context caching is removed in favour of implicit caching only, "high" becomes the default thinking level, and long outputs require background mode. **None of this is SDK-confirmed this cycle — do not treat as a settled API contract.**
- **Benchmark claim (vendor/third-party reported, not independently verified):** ranked #3 overall on the Artificial Analysis Intelligence Index at `xhigh` thinking, reported score ≈61.
- **Administrative/migration note (independent reporting, dated, worth separate tracking):** Google's Gemini API deprecations schedule reportedly retires several preview Live/TTS models (e.g. `gemini-3.1-flash-tts-preview`) on Nov 17, 2026, and a broader change auto-routes Gemini 2.5 Pro/Flash requests to newer Gemini 3.x models starting **Dec 1, 2026** — this is a concrete, dated migration risk for any pinned-model routing logic and should be re-checked directly against `ai.google.dev` before that date.

## Durable principles (the teaching)
1. Not every model identifier a vendor announces publicly shows up in the SDK changelog by the time of a weekly check — Neon is this cycle's example. Track the gap explicitly (as here) rather than either silently assuming confirmation or silently dropping a real, press-confirmed launch from the record.
2. Google shipped three distinct Gemini 4 variants (Carbon, Hydrogen, Neon) inside six weeks, each with its own Fairwind-Program-gated security configuration — the one-flagship-at-a-time release model is gone for this vendor; expect further parallel variant launches.
3. A hard, dated auto-routing cutover (Gemini 2.5 → 3.x, Dec 1, 2026) is exactly the class of fact this Academy exists to surface before it silently changes behaviour for pinned-model callers — flag dated deprecation/migration cutovers as their own durable-principle item even when found only via independent reporting.

## Key quotes (fair use — short)
> "Today, we're introducing Gemini 4 Neon" — Google, "Introducing Gemini 4 Neon" (paraphrased from a search-index snippet; verbatim wording not directly fetchable this cycle, re-verify against `blog.google` when reachable).

## Applicability
- **fleet-eng** — do **not** hard-code `gemini-4-neon` into routing logic until the SDK changelog confirms the identifier (re-check next cycle); separately, audit any pinned Gemini 2.5 Pro/Flash calls against the Dec 1, 2026 auto-routing cutover now, ahead of the deadline.
- **synthex** — the reported sampling-parameter/explicit-caching removal, if confirmed, would be a breaking change for any Neon integration built on patterns that work for earlier Gemini models; do not integrate against Neon until SDK-level confirmation lands.

## Links & further reading
- [Introducing Gemini 4 Neon — Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- [Gemini 4 Neon — 9to5Google](https://9to5google.com/2026/11/18/gemini-4-neon/)
- Related: [[knowledge/ai-llm/google-gemini-4-carbon-launch]]
- Related: [[knowledge/ai-llm/google-gemini-4-hydrogen-launch]]
- Related: [[knowledge/agent-engineering/google-genai-sdk-v3-nov-2026-breaking-changes]]
