---
title: "Gemini 4 Hydrogen: Google's Fast, Everyday Gemini 4 Tier, GA Nov 12 2026"
slug: google-gemini-4-hydrogen-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/"
published: 2026-11-12
retrieved: 2026-11-22
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gemini-4-hydrogen, gemini-4, google-deepmind, model-release, pricing, context-window, thinking-levels]
status: verified
---

# Gemini 4 Hydrogen: Google's Fast, Everyday Gemini 4 Tier, GA Nov 12 2026

> **Source:** Google DeepMind · official SDK changelog (model identifier, date) + official blog post (quoted via search index, not directly fetchable from this environment this cycle) + independent reporting (pricing, positioning) · [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) · [Introducing Gemini 4 Hydrogen — Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) · retrieved 2026-11-22
> **Evidence grade:** B2 — the `gemini-4-hydrogen` identifier and its Nov 12, 2026 SDK-enum addition are A2-equivalent (direct-fetched `python-genai` changelog, v3.3.0). `deepmind.google`, `blog.google`, and `ai.google.dev` were all unreachable from this environment this cycle (DNS failure, consistent with prior weeks' entries); pricing and positioning detail rest on independent reporting only.
>
> **Correction to last cycle's entry:** the 2026-11-08→15 Academy cycle logged `gemini-4-hydrogen` as "an unconfirmed Model-enum placeholder... no public launch found — flagged for next cycle, not treated as shipped." This cycle resolves that flag: Google's official blog post and broad cross-outlet coverage (9to5Google, Digital Trends, and others) confirm a real Nov 12, 2026 launch.

## Why this matters
Hydrogen is the fast/cheap, general-availability-for-everyone tier of the Gemini 4 family — distinct from Carbon's cybersecurity-flagship positioning (GA Nov 10) — and its SDK confirmation closes out a flag this Academy deliberately left open last cycle rather than guess at.

## Key claims
- **Model identifier `gemini-4-hydrogen` added to the `Model` enum Nov 12, 2026**, per `python-genai` v3.3.0 ("Added gemini-4-hydrogen to the Interactions `Model` enum") — Google DeepMind, SDK changelog (A2-equivalent, direct-fetched). The same release also added `XHIGH`/`xhigh` to `ThinkingLevel`.
- **Rolled out broadly across Google's surfaces**: Google AI Studio (all tiers), the Gemini API, Gemini for business, the Gemini app, Google Search, and Google AI Pro/Ultra subscribers in Google Antigravity — Google's own announcement per search-index snippet ("With Hydrogen, we're also bringing Gemini 4 to everyone") (B2, unconfirmed by direct fetch).
- **Positioned as the fast/everyday Gemini 4 tier**, reportedly replacing Gemini 3.8 Flash in that role, and sitting below Carbon (cyber/long-horizon flagship) and Neon (mid-tier frontier, GA Nov 18) in Google's three-model Gemini 4 lineup — independent reporting, cross-confirmed across several outlets (B2).
- **Powers Google Search** features/ranking for all users globally per independent reporting — B2.
- **Pricing reported by a single aggregator** at $1.50/MTok input, $7.50/MTok output, with a free tier — not cross-confirmed against a second independent source or Google's own pricing page; flagged UNVERIFIED, included here for tracking only.

## Durable principles (the teaching)
1. A vendor's SDK model-enum addition can land (and be real) before a reachable confirmation of the public announcement — last cycle's own "unconfirmed, flagged for next cycle" note on this exact model was itself provisional, not a dead end. Re-check deferred/unverified items every cycle rather than leaving them flagged indefinitely.
2. Google's Gemini 4 family is now an explicit three-tier shape: Carbon (cyber/long-horizon flagship) > Neon (mid, general frontier) > Hydrogen (fast/everyday) — route workloads by this shape rather than assuming a single "latest Gemini 4" default.
3. A thinking-level enum expansion (`XHIGH` added in the same SDK release that introduced Hydrogen) tends to accompany new Gemini-model SDK support — when a new Gemini model identifier lands, check the same release for thinking-level/parameter changes before assuming the API contract is unchanged.

## Key quotes (fair use — short)
> "Added gemini-4-hydrogen to the Interactions `Model` enum." — `python-genai` CHANGELOG, v3.3.0, 2026-11-12

## Applicability
- **fleet-eng** — `gemini-4-hydrogen` is now a confirmed, callable identifier (previously flagged UNVERIFIED); safe to reference in routing logic for low-latency/low-cost Gemini 4 workloads, pending direct pricing confirmation against Google's own page.
- **synthex** — insufficient confirmed detail yet to recommend as a content-generation default; re-check pricing/benchmarks next cycle once `ai.google.dev`/`blog.google` are reachable.

## Links & further reading
- [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- [Introducing Gemini 4 Hydrogen — Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)
- [Google's next-gen Gemini 4 Hydrogen AI model is here — Digital Trends](https://digitaltrends.com/cool-tech/googles-next-gen-gemini-4-hydrogen-ai-model-is-here-touting-faster-intelligence-for-all)
- Related: [[knowledge/ai-llm/google-gemini-4-carbon-launch]]
- Related: [[knowledge/ai-llm/google-gemini-4-neon-launch]]
- Related: [[knowledge/agent-engineering/google-genai-sdk-v3-nov-2026-breaking-changes]]
