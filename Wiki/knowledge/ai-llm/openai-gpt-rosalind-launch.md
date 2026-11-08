---
title: "GPT-Rosalind: OpenAI's Gated Life-Sciences Reasoning Model Built on GPT-6 Astra"
slug: openai-gpt-rosalind-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-11-05
retrieved: 2026-11-08
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gpt-rosalind, gpt-6, openai, model-release, life-sciences, biosecurity, gated-access]
status: verified
---

# GPT-Rosalind: OpenAI's Gated Life-Sciences Reasoning Model Built on GPT-6 Astra

> **Source:** OpenAI · official SDK changelog (model identifier, date) + independent reporting (positioning, access, safety framing) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · [OpenAI launches GPT-Rosalind, a specialised AI model for drug discovery and life sciences research — TheNextWeb](https://thenextweb.com/news/openai-gpt-rosalind-life-sciences-drug-discovery-ai-model) · [OpenAI launches GPT-Rosalind, a reasoning model built for life sciences research — the-decoder](https://the-decoder.com/openai-launches-gpt-rosalind-a-reasoning-model-built-for-life-sciences-research/) · retrieved 2026-11-08
> **Evidence grade:** B2 — the `gpt-6-rosalind` model identifier and its Nov 5, 2026 ship date are A2-equivalent (direct-fetched official `openai-python` changelog, v3.46.0, PR #4243). Access tier, architecture relationship to GPT-6 Astra, safety classification, benchmark figures, and pricing rest on independent reporting only: `openai.com`, `platform.openai.com`, `developers.openai.com`, and `help.openai.com` were all unreachable from this environment (DNS failure, the same pattern noted in prior weeks' entries) — re-verify against OpenAI's own model/system-card page when reachable.

## Why this matters
This is OpenAI's first domain-gated reasoning model built specifically for a scientific vertical (life sciences / drug discovery) rather than a general-purpose or coding-focused tier. If the reported architecture detail holds — reused GPT-6 Astra weights with adjusted refusal calibration rather than a separately trained model — it is a template for how a frontier lab can ship a specialised, access-gated product without a full retrain, which matters for any fleet-eng evaluation of "is this a new model or a new policy wrapper."

## Key claims
- **Model identifier `gpt-6-rosalind` added Nov 5, 2026**, per `openai-python` v3.46.0 changelog (PR #4243, "Added GPT-6 Rosalind to the model catalog") — OpenAI, SDK changelog (A2-equivalent, direct-fetched).
- **Positioning (secondary-sourced):** marketed as a reasoning model for life-sciences research — biology, scientific evidence, data, and tool use for drug discovery and research workflows — independent reporting (B2).
- **Architecture (secondary-sourced, single report, unconfirmed):** reportedly uses the same weights as GPT-6 Astra with no additional training; the life-sciences behaviour is attributed to adjusted refusal calibration rather than a separate training run — independent reporting (B2, unconfirmed against an official system card).
- **Access (secondary-sourced, sources disagree on scope):** reported as restricted to approved Enterprise customers and a limited set of approved research organisations, available in ChatGPT Work and Codex but not the regular Chat tab; API access requires separate approval — independent reporting (B2).
- **Safety classification (secondary-sourced):** reportedly rated by OpenAI as "High" capability in the Biological and Chemical risk category under its Preparedness Framework — below the "Critical" threshold that GPT-6 Astra itself crossed for cybersecurity (see the existing Academy page on GPT-6 Astra) — with biosecurity red-teaming described as ongoing — independent reporting (B2).
- **Benchmarks (secondary-sourced, single aggregator, unconfirmed):** reported average scores of 61.3% for GPT-Rosalind vs 44.0% for a GPT-Rosalind-5.5 predecessor on "LifeSciBench Gold" (94 problems) — independent reporting (B2, benchmark provenance and existence of a 5.5 predecessor not independently confirmed).
- **Pricing (secondary-sourced, aggregator-only):** reported at roughly $15.00 per million input tokens / $75.00 per million output tokens — independent reporting (B2, could not cross-confirm against an official pricing page).

## Durable principles (the teaching)
1. A frontier lab can ship a domain-gated "new model" that is reportedly the same base weights as an existing flagship with adjusted refusal/behaviour calibration — don't assume a new model name implies a new training run; check the system card for an explicit statement before treating capability claims as independent of the parent model's.
2. Vertical-specific reasoning models for regulated/dual-use domains (life sciences here, cybersecurity with GPT-5.6-Cyber/Daybreak previously) are consistently shipped behind gated access tiers (Enterprise/approved-org only) rather than general availability — a recurring access pattern worth tracking separately from the model's raw capability.
3. As with other recent OpenAI launches, the model identifier and ship date are confirmable directly from the official SDK changelog within hours of release; everything else (safety tier, pricing, benchmark claims) lags and should be treated as provisional until an official system card or pricing page is reachable.

## Key quotes (fair use — short)
> "Added GPT-6 Rosalind to the model catalog" — `openai-python` CHANGELOG, v3.46.0, 2026-11-05 (PR #4243)

## Applicability
- **fleet-eng** — if any life-sciences/biotech-adjacent workload is ever routed through OpenAI, note that `gpt-6-rosalind` access is reported as gated/approval-only; do not assume it is callable like a standard model tier without first confirming organisation-level approval.
- **synthex** — the "same weights, adjusted refusal calibration" pattern (if confirmed) is a useful reference point for any internal discussion of how to ship a domain-restricted model variant without a separate training pipeline.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- [OpenAI launches GPT-Rosalind, a specialised AI model for drug discovery and life sciences research — TheNextWeb](https://thenextweb.com/news/openai-gpt-rosalind-life-sciences-drug-discovery-ai-model)
- [OpenAI launches GPT-Rosalind, a reasoning model built for life sciences research — the-decoder](https://the-decoder.com/openai-launches-gpt-rosalind-a-reasoning-model-built-for-life-sciences-research/)
- Related: [[knowledge/ai-llm/openai-gpt-6-astra-launch]]
- Related: [[knowledge/ai-llm/openai-gpt-5-6-cyber-daybreak-launch]]
