---
title: "GPT-5.6-Cyber & Daybreak: OpenAI's Gated Dual-Use Cybersecurity Model"
slug: openai-gpt-5-6-cyber-daybreak-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/"
published: 2026-08-10
retrieved: 2026-08-16
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [gpt-5.6-cyber, daybreak, openai, model-release, cybersecurity, dual-use, access-tier, pricing]
status: verified
---

# GPT-5.6-Cyber & Daybreak: OpenAI's Gated Dual-Use Cybersecurity Model

> **Source:** OpenAI · official product announcement + API model reference · [Expanding Daybreak as the cyber defense window narrows](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/) · [model reference](https://developers.openai.com/api/docs/models/gpt-5.6-cyber) · [API changelog](https://developers.openai.com/api/docs/changelog) · retrieved 2026-08-16
> **Evidence grade:** A2 — official first-party vendor announcement and API reference documentation.

## Why this matters
OpenAI shipped a new fine-tuned model variant (`gpt-5.6-cyber`) with deliberately reduced refusals for offensive-security tasks, distributed through a new two-tier gated access system ("Daybreak") rather than the open API — a distinct distribution pattern from GPT-5.6's general release, worth tracking as a precedent for how vendors gate dual-use capability classes.

## Key claims
- **New model, gated release.** `gpt-5.6-cyber` is fine-tuned from GPT-5.6 Sol for vulnerability research and exploit development, with refusals reduced for authorized dual-use cybersecurity tasks; the API changelog dates the model-ID rollout Aug 7, 2026, with public blog/press disclosure Aug 10, 2026 — OpenAI, API changelog + official announcement.
- **Two-tier "Daybreak" access system.** Daybreak Blue grants gated access to GPT-5.6 Sol for general defensive work; Daybreak Red grants gated access to GPT-5.6-Cyber for offensive/vulnerability-research work — both require enrollment/approval, not open API access — OpenAI, official announcement.
- **Vendor-reported task-completion delta.** "GPT‑5.6‑Cyber completes 95.0% of these requests, compared with just 1.5% for GPT‑5.6 Sol" (on the cyber-task benchmark OpenAI evaluated internally) — OpenAI, official announcement, Aug 10 2026.
- **Pricing and specs.** Input $12.50/1M tokens, cached input $1.25/1M tokens, output $75.00/1M tokens; 400,000-token context window, 128,000-token max output; Feb 16, 2026 knowledge cutoff; supports Chat Completions, Responses, Realtime, and Batch — developers.openai.com model reference.
- **Cloud availability.** Daybreak Blue and Red became available on Amazon Bedrock Aug 11, 2026, via the Bedrock console or the Responses API using a `bedrock-mantle` endpoint, initially limited to US East (N. Virginia); requires prior Daybreak enrollment — OpenAI, official announcement + AWS corroboration.

## Durable principles (the teaching)
1. A dual-use capability class (offensive-security task completion) is now being distributed through a separate gated-tier system layered on top of the base model, rather than through refusal behavior alone in the open API — evaluate future "restricted variant" launches (cf. Gemini 3.5 Flash Cyber) against this same access-tier pattern rather than assuming uniform API availability across a model family.
2. Vendor-reported "task completion rate" deltas between a general model and a purpose-tuned restricted variant should be treated as directional marketing signal (own benchmark, own eval set) and graded no higher than the source's own evidence grade.
3. Cloud-hosting availability (here, Bedrock) for a gated model tier still requires the same enrollment/approval step as the vendor's own API — hosting on a third-party cloud does not bypass the access-control layer.

## Key quotes (fair use — short)
> "GPT‑5.6‑Cyber completes 95.0% of these requests, compared with just 1.5% for GPT‑5.6 Sol." — OpenAI, official announcement, Aug 10 2026
> "Once approved, you can access the model through the Amazon Bedrock console or the Responses API using the bedrock-mantle endpoint." — OpenAI, official announcement, Aug 11 2026

## Applicability
- **fleet-eng** — a reference point for how a gated, higher-risk model tier is provisioned (separate access approval, separate model ID, separate pricing) if the fleet ever needs to reason about vendor-side capability gating for security-adjacent agent work; not a model the fleet has access to or a basis for building offensive tooling.
- **synthex** — out of scope; noted only for competitive/landscape awareness of OpenAI's model family structure.

## Links & further reading
- [Expanding Daybreak as the cyber defense window narrows](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/)
- [GPT-5.6-Cyber — model reference](https://developers.openai.com/api/docs/models/gpt-5.6-cyber)
- [Daybreak models now available on AWS](https://openai.com/index/daybreak-models-are-now-available-on-aws/)
- [OpenAI API changelog](https://developers.openai.com/api/docs/changelog)
- Related: [[knowledge/ai-llm/openai-gpt-5-6-launch]]
- Related: [[knowledge/ai-llm/google-gemini-3-6-flash-family-launch]]
