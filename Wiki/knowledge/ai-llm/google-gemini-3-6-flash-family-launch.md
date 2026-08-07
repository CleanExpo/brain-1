---
title: "Gemini 3.6 Flash, 3.5 Flash-Lite & 3.5 Flash Cyber: Token-Efficient Flash Tier for Agentic Workloads"
slug: google-gemini-3-6-flash-family-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/"
published: 2026-07-21
retrieved: 2026-07-26
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [gemini-3.6-flash, gemini-3.5-flash-lite, gemini-3.5-flash-cyber, google-deepmind, model-release, pricing, context-window, token-efficiency, agentic]
status: verified
---

# Gemini 3.6 Flash, 3.5 Flash-Lite & 3.5 Flash Cyber: Token-Efficient Flash Tier for Agentic Workloads

> **Source:** Google DeepMind · official product blog + Gemini API docs · [Introducing Gemini 3.6 Flash, 3.5 Flash-Lite, and 3.5 Flash Cyber](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/) · [Gemini 3.6 Flash model page](https://ai.google.dev/gemini-api/docs/models/gemini-3.6-flash) · retrieved 2026-07-26
> **Evidence grade:** A2 — official first-party vendor blog and API model reference; benchmark deltas (Artificial Analysis Index, DeepSWE) are third-party benchmarks cited by the vendor, not independently re-run.

## Why this matters
Google shipped a full refresh of its cost/latency-optimised Flash tier (three models: a general workhorse, a cheap high-throughput variant, and a restricted cybersecurity variant) one week before this note, explicitly targeting per-task token efficiency and agentic multi-step workflows rather than raw benchmark scores — the same axis OpenAI's GPT-5.6 and Anthropic's Opus 5 effort ladder are competing on, making this a three-way efficiency race worth tracking for model-routing decisions.

## Key claims
- **Three new models, GA July 21, 2026 (Cyber restricted).** Gemini 3.6 Flash (workhorse) and Gemini 3.5 Flash-Lite (high-throughput/low-latency) are generally available day-one in the Gemini API via Google AI Studio and Android Studio; Gemini 3.5 Flash Cyber is limited to a pilot for governments and trusted partners, paired with the CodeMender code-security agent — Google, official blog.
- **3.6 Flash token efficiency.** Reduces output token usage by 17% vs. 3.5 Flash per the Artificial Analysis Index, with up to 65% reduction observed on some benchmarks (e.g. DeepSWE by Datacurve) — Google, official blog.
- **3.6 Flash pricing.** $1.50/million input tokens, $7.50/million output tokens (down from $9.00 on 3.5 Flash), with a 1M-token context window — Google DeepMind / third-party pricing trackers corroborating the official announcement.
- **3.5 Flash-Lite.** Positioned for high-volume agentic search, translation, and document processing; delivers 350 output tokens/second per the Artificial Analysis Index; priced at $0.30/million input and $2.50/million output tokens, 1,048,576-token context window, 65,536 max output tokens — Google, official blog + Gemini API model page.
- **3.5 Flash Cyber.** A fine-tuned cybersecurity model paired with CodeMender, aimed at helping defenders find and fix vulnerabilities before exploitation; not available to the general public — Google, official blog.
- **No Gemini 3.5 Pro this cycle.** This release did not include the flagship Gemini 3.5 Pro (reported separately as a from-scratch architectural rebuild); the Flash-tier refresh shipped independently of the Pro-tier timeline — Google DeepMind / contemporaneous reporting.

## Durable principles (the teaching)
1. Vendors are now shipping efficiency-tier refreshes (lower tokens-per-task, not just lower $/token) as a distinct release category from flagship-tier launches — evaluate a "cheaper" model release on tokens-to-completion for a representative agentic task, not list price alone.
2. A restricted-access variant of a general model (here, Flash Cyber gated to governments/partners) signals the vendor is treating a specific capability class (offensive/defensive cybersecurity) as needing distribution controls distinct from the rest of the model family — worth tracking as a precedent when reasoning about future restricted-capability releases.
3. Cross-vendor Flash/Lite-tier pricing and context-window specs (here vs. GPT-5.6 Luna, Opus 5 fast mode) are the most volatile part of any model card — re-check current pricing pages before using any cross-vendor cost comparison for routing logic, since Flash-tier pricing moves faster than flagship-tier pricing.

## Key quotes (fair use — short)
> "[3.6 Flash] reduces output token usage by 17% compared to 3.5 Flash according to the Artificial Analysis Index." — Google DeepMind, official blog
> "[Flash Cyber gives] frontline defenders a head start in finding and fixing critical vulnerabilities before they can be exploited." — Google DeepMind, official blog

## Applicability
- **fleet-eng** — 3.5 Flash-Lite's throughput/price point is a candidate low-cost tier for high-volume, low-complexity fleet tasks in any cross-vendor routing/fallback design; the Cyber-model access restriction is a data point for how a vendor might gate a future high-risk-capability model.
- **synthex** — the token-efficiency framing (tokens-to-completion, not just $/token) is a durable evaluation axis to add alongside existing cost/latency benchmarks when comparing Flash-tier models for content-pipeline work.

## Links & further reading
- [Introducing Gemini 3.6 Flash, 3.5 Flash-Lite, and 3.5 Flash Cyber](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/)
- [Gemini 3.6 Flash — model page](https://ai.google.dev/gemini-api/docs/models/gemini-3.6-flash)
- [Gemini API release notes / changelog](https://ai.google.dev/gemini-api/docs/changelog)
- Related: [[knowledge/ai-llm/anthropic-claude-opus-5-launch]]
- Related: [[knowledge/ai-llm/openai-gpt-5-6-launch]]
- Related: [[knowledge/agent-engineering/frugalgpt-llm-cascade-routing]]
