---
title: "GPT-6.2 Astra & Sol: 20% Cheaper Astra, First 'High' Self-Improvement Threshold Model"
slug: openai-gpt-6-2-astra-sol-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-11-17
retrieved: 2026-11-22
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gpt-6-2-astra, gpt-6-2-sol, gpt-6-2-astra-law, openai, model-release, pricing, context-window, preparedness-framework]
status: verified
---

# GPT-6.2 Astra & Sol: 20% Cheaper Astra, First 'High' Self-Improvement Threshold Model

> **Source:** OpenAI · official SDK changelog (model identifiers, date) + official announcement page (quoted via search index, not directly fetchable from this environment this cycle) + independent reporting (pricing detail, reception) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · [Introducing GPT-6.2 Astra and Sol — OpenAI](https://openai.com/index/introducing-gpt-6-2-astra-sol) · [OpenAI launches GPT-6.2 Astra frontier model and GPT-6.2 Sol — Let's Data Science](https://letsdatascience.com/news/openai-launches-gpt-62-astra-frontier-model-and-gpt-62-sol-ccad09ba) · retrieved 2026-11-22
> **Evidence grade:** B2 — the `gpt-6.2-astra` and `gpt-6.2-sol` model identifiers and their Nov 17, 2026 ship date are A2-equivalent (direct-fetched official `openai-python` changelog, v3.53.0). `platform.openai.com`, `developers.openai.com`, `openai.com`, and `venturebeat.com` were all unreachable from this environment this cycle (DNS failure, the same egress pattern noted in prior weeks' entries); OpenAI's own announcement wording below is taken from a search-index snippet, not a direct fetch, and pricing/benchmark/reception detail rests on independent reporting only. Re-verify against OpenAI's own pages when reachable.

## Why this matters
OpenAI shipped its second GPT-6-generation point release in three weeks (6.1 Terra, Oct 26 → 6.2 Astra/Sol, Nov 17), cutting the flagship Astra tier's price 20% while holding Sol's price flat — continuing the step-wise price-and-capability cadence this Academy has tracked since GPT-6's launch, and attaching OpenAI's first external "High" Preparedness Framework self-improvement disclosure.

## Key claims
- **Model identifiers `gpt-6.2-astra`, `gpt-6.2-astra-law`, and `gpt-6.2-sol` added Nov 17, 2026**, per `openai-python` v3.53.0 ("Added the GPT-6.2 Astra model identifier" / "...Astra Law Responses model identifier" / "...Sol model identifier") — OpenAI, SDK changelog (A2-equivalent, direct-fetched). The same release also added 2-hour and 8-hour Responses background-processing windows.
- **Shipped day one in ChatGPT Work, Codex, and the API** for Plus/Pro/Enterprise/Edu users; Enterprise/Edu admins must enable the models in workspace settings, and this rollout does not add either model to regular ChatGPT Chat — OpenAI's own announcement per search-index snippet (B2, unconfirmed by direct fetch).
- **Astra API pricing cut 20%:** $8.00/MTok input, $40.00/MTok output (down from GPT-6 Astra's $10/$50), cached input ~$0.40/MTok — independent reporting, cross-confirmed across multiple outlets (B2). **Sol holds GPT-6.1 Sol's pricing** at $2.00/MTok input, $10.00/MTok output (B2).
- **Long-prompt surcharge:** requests above a 272K-token input threshold reportedly double input/cached rates and raise output pricing — independent reporting, consistent with the same threshold pattern seen on GPT-6.1 Terra (B2).
- **Background-mode discount:** per the official changelog's new 2-hour/8-hour Responses windows, independent reporting states token rates run 30% below Standard for the 2-hour window and 40% below for the 8-hour window — B2.
- **Context window ≈1.05M tokens** (reported as up to ~922K input), **max output 128K tokens** — independent reporting, not vendor-direct (B2).
- **First externally-deployed model OpenAI states meets the "High" threshold for AI Self-Improvement** under its Preparedness Framework; Sol is reported to remain below that threshold — OpenAI's own self-reported framing per independent reporting (B2, not independently audited).
- **OpenAI's own benchmark claims (self-reported, not independently replicated):** Astra scores ~6.2 points above GPT-6 Astra on OpenAI's internal evals while using ~22% fewer output tokens; Sol scores within 0.5 points of Astra on Cognition's FrontierCode 2.0 at roughly one-fifth the cost.
- **"Astra for Law" vertical configuration** (API id reported inconsistently as `gpt-6-astra-law` in an earlier Sept 2026 page vs. `gpt-6.2-astra-law` per the Nov 17 SDK changelog — naming ambiguity flagged, not resolved) pairs Astra with an expanded legal-research index; available to ChatGPT Enterprise customers via OpenAI's Trusted Access Program, including via the API — OpenAI's own claims, hallucination/benchmark figures self-reported and unverified (B2).
- **Reception:** at least one outlet (unreachable from this environment, cited via search snippet) reported a negative initial reaction from AI power users at launch — single-source, flagged UNVERIFIED as a broad consensus claim, not included as a durable fact.

## Durable principles (the teaching)
1. GPT-6's point-release cadence (6 → 6.1 → 6.2) keeps landing every 3–7 weeks with an incremental price cut on the flagship tier while the mid-tier (Sol) holds price — budget forecasting for the Astra tier should assume further step-downs rather than price stability.
2. A Preparedness Framework capability-threshold disclosure ("Critical" for cyber, now "High" for self-improvement) now accompanies frontier point releases as a matter of course — treat the disclosed threshold as a first-order capability signal, not just a safety footnote.
3. When a vendor's own docs/changelog domain is network-blocked, the SDK changelog's model-identifier-addition commit remains the most reliable "did this actually ship" signal — confirm existence there first, then treat pricing/benchmark specifics as provisional until the vendor's own pricing page is reachable.

## Key quotes (fair use — short)
> "Added the GPT-6.2 Astra model identifier." — `openai-python` CHANGELOG, v3.53.0, 2026-11-17
> "Added the GPT-6.2 Sol model identifier." — `openai-python` CHANGELOG, v3.53.0, 2026-11-17

## Applicability
- **fleet-eng** — if routing logic assumed GPT-6/6.1 Astra pricing, re-point cost models to the ~20%-cheaper `gpt-6.2-astra` rate; Sol's pricing is unchanged so no router change is needed there. Flag the 272K-token long-prompt surcharge and the new 2h/8h background-mode discount windows as router-relevant cost levers.
- **synthex** — Astra for Law is not directly relevant to general content workloads; if a legal-adjacent workflow exists, re-verify the model-id naming (`gpt-6-astra-law` vs `gpt-6.2-astra-law`) against OpenAI's own docs before integrating.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- [Introducing GPT-6.2 Astra and Sol — OpenAI](https://openai.com/index/introducing-gpt-6-2-astra-sol)
- [OpenAI launches GPT-6.2 Astra frontier model and GPT-6.2 Sol — Let's Data Science](https://letsdatascience.com/news/openai-launches-gpt-62-astra-frontier-model-and-gpt-62-sol-ccad09ba)
- [Astra for Law — OpenAI](https://openai.com/index/astra-for-law/)
- Related: [[knowledge/ai-llm/openai-gpt-6-1-terra-launch]]
- Related: [[knowledge/ai-llm/openai-gpt-6-astra-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-api-nov-2026-live-mcp-budget-controls-background-windows]]
