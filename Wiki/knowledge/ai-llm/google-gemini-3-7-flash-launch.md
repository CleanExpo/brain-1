---
title: "Gemini 3.7 Flash Launch: Faster Coding/Agentic Benchmarks, Default Agentic Video, Halved Introductory Price"
slug: google-gemini-3-7-flash-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/"
published: 2026-08-13
retrieved: 2026-08-16
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [gemini-3.7-flash, google-deepmind, model-release, pricing, context-window, agentic-video, thinking-level]
status: verified
---

# Gemini 3.7 Flash Launch: Faster Coding/Agentic Benchmarks, Default Agentic Video, Halved Introductory Price

> **Source:** Google DeepMind · official product blog + Gemini Enterprise Agent Platform docs · [Introducing Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) · [model card](https://deepmind.google/models/model-cards/gemini-3-7-flash/) · [Gemini Enterprise Agent Platform model page](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash) · retrieved 2026-08-16
> **Evidence grade:** A2 — official first-party vendor blog, model card, and platform documentation; benchmark deltas are vendor-reported.

## Why this matters
Gemini 3.7 Flash GA'd just three weeks after the 3.6 Flash family (Jul 21) — the fastest Flash-tier refresh cadence Google has shipped this year — and cuts introductory pricing roughly in half while posting large coding/agentic-benchmark gains, keeping the Flash tier the most volatile part of any cross-vendor cost/latency comparison.

## Key claims
- **GA, Aug 13, 2026.** Model ID `gemini-3.7-flash`; available in the Gemini API (AI Studio, Android Studio), Google Antigravity, Gemini Enterprise Agent Platform, Gemini Enterprise app, and Gemini Spark (Gemini app for AI Pro/Ultra subscribers, 160+ countries) — Google, official blog, Aug 13 2026.
- **Context/output.** 1,048,576-token (1M) context window, 65,536-token (64K) max output — Gemini Enterprise Agent Platform model page.
- **Introductory pricing, time-boxed.** $0.75/1M input tokens, $3.75/1M output tokens through Dec 31, 2026 — roughly half of 3.6 Flash's launch price — reverting to $1.50/1M input, $7.50/1M output on Jan 1, 2027 — Google, official blog: "3.7 Flash is available through the end of the year at an introductory price of $0.75/1M input tokens and $3.75/1M output tokens."
- **Thinking-level constraint.** Supports tunable `thinking_level` (`medium`/`high`) but, unlike 3.6/3.5 Flash, does **not** support a `MINIMAL` thinking level — setting it returns a 400 error — Firebase AI Logic docs, cited via Gemini Enterprise Agent Platform model page.
- **Benchmark deltas vs. 3.6 Flash (vendor-reported).** DeepSWE v1.1: 49.0% → 65.3%; FrontierCode 1.1 Main: 34.4% → 43.6%; WebDev Arena Elo: 1538 → 1588; GDP.pdf (document understanding): 22.0% → 34.0%; AutomationBench: 17.0% → 30.4% — Google, official blog.
- **First model with agentic video processing on by default.** Gemini Enterprise Agent Platform release notes: "This model is our first model to enable agentic video processing enabled by default" — a capability distinct from the consumer blog post.
- **Capability surface.** Supports Thinking, system instructions, structured output, implicit + explicit context caching, Count Tokens, RAG Engine, chat completions, URL context; does **not** support the Gemini Live API or fine-tuning — Gemini Enterprise Agent Platform model page.
- **Gemini 3.5 Pro remains unshipped.** Independent reporting (Forbes, Aug 13 2026) describes Gemini 3.5 Pro as still delayed, citing "persistent coding and reliability problems, senior researcher departures, and a possible complete retraining from its foundational pre-training phase"; no `gemini-3.5-pro` entry exists in the official model list as of Aug 16, 2026 — the current top Pro-tier model remains `gemini-3.1-pro` (Preview).

## Durable principles (the teaching)
1. A three-week refresh cadence on a mid-tier model line (3.6 Flash → 3.7 Flash) shows vendors are now iterating Flash/efficiency tiers on a near-monthly rhythm — cost/latency routing tables need re-checking on a similar cadence, not per-quarter.
2. Time-boxed introductory pricing (here, expiring Jan 1, 2027) is now a standard launch lever — always record both the introductory and the reversion price/date so cost projections don't silently break at the expiry date.
3. A flagship-tier model (Gemini 3.5 Pro) can be persistently delayed while the efficiency tier ships on schedule — track flagship and Flash/Lite release cadences as independent timelines per vendor, not a single "latest Gemini" data point.

## Key quotes (fair use — short)
> "3.7 Flash is available through the end of the year at an introductory price of $0.75/1M input tokens and $3.75/1M output tokens." — Google DeepMind, official blog, Aug 13 2026
> "This model is our first model to enable agentic video processing enabled by default." — Gemini Enterprise Agent Platform release notes

## Applicability
- **fleet-eng** — a candidate cost/latency-tier swap-in wherever 3.6 Flash was being considered for routing; the time-boxed pricing means any cost model using 3.7 Flash must flag the Jan 1, 2027 price reversion.
- **synthex** — default-on agentic video processing is relevant to any content pipeline that touches video ingestion/analysis and currently routes that work to a different model or a bespoke video pipeline.

## Links & further reading
- [Introducing Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/)
- [Gemini 3.7 Flash — model card](https://deepmind.google/models/model-cards/gemini-3-7-flash/)
- [Gemini Enterprise Agent Platform — Gemini 3.7 Flash model page](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash)
- [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog)
- [Gemini 3.5 Pro delay reporting — Forbes, Aug 13 2026](https://www.forbes.com/sites/johnwerner/2026/08/13/gemini-35-pro-delay-continues/)
- Related: [[knowledge/ai-llm/google-gemini-3-6-flash-family-launch]]
- Related: [[knowledge/ai-llm/openai-gpt-5-6-launch]]
