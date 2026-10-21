---
title: "GPT-6 Astra: OpenAI's First Model to Cross the Preparedness Framework's Critical Cybersecurity Threshold"
slug: openai-gpt-6-astra-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://openai.com/index/gpt-6-astra/"
published: 2026-09-03
retrieved: 2026-09-06
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gpt-6-astra, openai, model-release, cybersecurity, preparedness-framework, daybreak, pricing, context-window, computer-use]
status: verified
---

# GPT-6 Astra: OpenAI's First Model to Cross the Preparedness Framework's Critical Cybersecurity Threshold

> **Source:** OpenAI · official model announcement (blog post title/URL and API model ID corroborated, page not independently re-fetched this cycle) · [GPT-6 Astra announcement](https://openai.com/index/gpt-6-astra/) · [openai-python SDK CHANGELOG](https://github.com/openai/openai-python/blob/main/CHANGELOG.md) v3.8.0 (Sep 3 2026, "add gpt-6-astra and related features" — direct fetch, confirms API availability) · retrieved 2026-09-06 (this session's egress policy blocked direct WebFetch to openai.com, platform.openai.com, developers.openai.com, and every news-outlet domain tried — same broader domain-blocking pattern as the two prior weekly cycles; facts below are cross-corroborated via WebSearch snippets against multiple independent outlets: MarkTechPost, The Hacker News, Business Standard, AlphaSignal, CNBC, Axios, Al Jazeera, all dated Sep 3-5 2026, plus the direct-fetched openai-python CHANGELOG entry)
> **Evidence grade:** B2 — official vendor launch not independently re-verified by direct fetch this cycle (egress-blocked); model-ID/date confirmed via a direct-fetched official open-source SDK changelog, and specs/claims cross-confirmed by multiple independent technology-press outlets citing the same OpenAI announcement and system card.

## Why this matters
GPT-6 Astra (Sep 3, 2026) is OpenAI's first model designated "Critical" on the cybersecurity axis of its Preparedness Framework — a distinct, higher-stakes classification than the already-gated `gpt-5.6-cyber`/Daybreak tier (logged Aug 16, 2026) — and it ships as a mainline API model rather than a fully separate gated variant, with Critical-tier offensive capability restricted behind access controls instead of a wholly separate model ID. Any fleet reasoning about frontier-model capability trajectories or dual-use gating precedent needs this as the current high-water mark.

## Key claims
- **Model and rollout.** `gpt-6-astra` launched Sep 3, 2026, rolling out across ChatGPT Plus/Pro/Business/Enterprise plans and the OpenAI API, with Amazon Bedrock access "in the coming days"; confirmed shipped in the official `openai-python` SDK v3.8.0 (Sep 3, 2026: "add gpt-6-astra and related features") — direct-fetched GitHub changelog.
- **Specs and pricing.** 1.05M-token context window, up to 128,000 completion tokens; standard API pricing $10/MTok input, $50/MTok output (separate cache read/write rates); Fast mode runs up to 2.5x standard speed at 2x price; requests spanning more than 272K input tokens bill the full request at 2x input/cache rates and 1.5x output rate — independently corroborated (DataCamp, CloudZero, MarkTechPost, llm-stats.com).
- **First model to cross the Preparedness Framework's "Critical" cybersecurity threshold.** OpenAI states Astra can, with the right tools and access, discover previously unknown vulnerabilities and develop novel exploits across well-protected systems without step-by-step human guidance; during testing it found and is disclosing two previously unknown zero-day vulnerabilities in Google's V8 browser engine — reported by MarkTechPost, The Hacker News, Business Standard, citing OpenAI's system card, Sep 3-4 2026.
- **Access gating for the Critical-tier capability.** General-access Astra refuses to produce proof-of-concept exploits; the model's Critical-tier offensive-security capability is restricted to vetted partners through OpenAI's existing Daybreak Blue program (the same gated-access system used for `gpt-5.6-cyber`, logged Aug 16 2026) — for API developers, a cybersecurity safety check reportedly stops a flagged task outright rather than pausing for approval.
- **Benchmarks (OpenAI-reported, independently repeated by multiple outlets, not independently re-run).** 99.9% on ARC-AGI-3; 97.6% on FrontierMath Tier 4 v2; 100% on ExploitBench — reported by AlphaSignal, Vellum, MarkTechPost, Sep 3-4 2026.
- **Deployment context.** OpenAI reportedly delayed this release to add safeguards following a prior (Jul 2026) security incident; the launch reopened public "AGI" debate after OpenAI co-founder framing, met with scrutiny from outside commentators on monitoring robustness — Axios, Al Jazeera, TechTimes, Sep 3-5 2026 (framing/opinion content, not a technical claim).

## Durable principles (the teaching)
1. "Critical" cybersecurity classification under a vendor's own preparedness/responsible-scaling framework is now a real, cited deployment gate (not just a policy document) — expect the next capability jump from any frontier vendor to trigger the same access-tier split (general model refuses; a vetted-partner program unlocks the gated capability) rather than either full open access or full withholding.
2. A model can ship as the mainline, generally-available API model while still carrying a Critical-tier capability restricted by access control rather than by a separate model ID — don't assume "gated capability" implies "separate model" going forward; check the access-control layer per capability, not per model name.
3. Zero-day discovery-and-disclosure during a vendor's own pre-release safety testing (here, two V8 vulnerabilities) is becoming a citable, disclosed data point in launch coverage — treat it as a capability signal about the model class, not a security incident affecting fleet systems, unless a fleet-used component is named.

## Key quotes (fair use — short)
> "With the right tools and access, GPT-6 Astra can find previously unknown security flaws and develop new ways to exploit them across many well-protected systems without a person guiding each step." — OpenAI, system card, as quoted by multiple outlets (Business Standard, MarkTechPost), Sep 3-4 2026.

## Applicability
- **fleet-eng** — no direct integration action (the fleet does not use gpt-6-astra or Daybreak); tracked as the current reference point for frontier dual-use capability gating and Preparedness-Framework precedent, relevant if the fleet ever evaluates or reasons about frontier-model risk tiers.
- **synthex** — out of scope; noted for competitive/landscape awareness of OpenAI's flagship-model cadence and pricing (2.5x GPT-5.6 Sol's rate) alongside the existing GPT-5.6 launch page.

## Links & further reading
- [GPT-6 Astra announcement](https://openai.com/index/gpt-6-astra/)
- [openai-python SDK CHANGELOG](https://github.com/openai/openai-python/blob/main/CHANGELOG.md)
- [OpenAI Deployment Safety Hub — GPT-6 Astra system card](https://deploymentsafety.openai.com/gpt-6-astra)
- Related: [[knowledge/ai-llm/openai-gpt-5-6-cyber-daybreak-launch]]
- Related: [[knowledge/ai-llm/openai-gpt-5-6-launch]]
- Related: [[knowledge/ai-llm/anthropic-claude-fable-5-1-mythos-5-1-launch]]
