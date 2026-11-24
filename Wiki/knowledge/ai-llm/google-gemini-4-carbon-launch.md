---
title: "Gemini 4 Carbon: Google's Cybersecurity-Focused Flagship, GA Nov 10 2026"
slug: google-gemini-4-carbon-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://deepmind.google/models/model-cards/gemini-4-carbon/"
published: 2026-11-10
retrieved: 2026-11-15
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gemini-4-carbon, gemini-4-argon, google-deepmind, model-release, pricing, context-window, cyber-defense, fairwind-program]
status: verified
---

# Gemini 4 Carbon: Google's Cybersecurity-Focused Flagship, GA Nov 10 2026

> **Source:** Google DeepMind · official model card + Google blog (quoted via search index, not directly fetchable from this environment this cycle) + independent reporting (9to5Google) · [Gemini 4 Carbon model card](https://deepmind.google/models/model-cards/gemini-4-carbon/) · [Gemini 4 Carbon rolling out to Gemini app — 9to5Google](https://9to5google.com/2026/11/10/gemini-app-4-carbon/) · retrieved 2026-11-15
> **Evidence grade:** B2 — `deepmind.google`, `blog.google`, and `ai.google.dev` were all unreachable from this environment this cycle (DNS failure), the same egress pattern noted in numerous prior weeks' entries in this Academy. The existence and Nov 10 GA date are corroborated by the official `python-genai` SDK changelog (direct-fetched, A2-equivalent — v3.1.0 added `gemini-4-carbon` to the `Model` enum on Nov 10, 2026), but pricing, benchmark, and positioning detail below rest on cross-confirmed independent reporting. Re-verify against `deepmind.google`/`ai.google.dev` once reachable before upgrading to A2.

## Why this matters
Gemini 4 Carbon is Google's second new-generation flagship in under a month (following Gemini 4 Argon, GA Oct 13), explicitly positioned for cybersecurity-defender workloads and long-horizon agentic tasks — continuing the cross-vendor pattern of a partner-gated security preview ahead of broad GA already seen with OpenAI's Daybreak program and Anthropic's restricted cyber-variant routing.

## Key claims
- **Staged rollout: Fairwind Program preview Oct 28, 2026; broad GA Nov 10, 2026.** Google first gave Gemini 4 Carbon to a set of cybersecurity defenders via its Fairwind Program (the same gated-preview mechanism used for Gemini 4 Argon), then opened paid API access and began a Gemini app rollout (Google AI Ultra subscribers) on Nov 10 — independent reporting (9to5Google, B2), corroborated by the Nov 10 SDK Model-enum addition (A2-equivalent).
- **Shares Argon's 1,048,576-token context window.** Multiple independent sources describe Carbon as sharing the same unified ~1M-token context window as Gemini 4 Argon — independent reporting (B2).
- **Introductory pricing $2/MTok input, $10/MTok output through Nov 30, 2026**, stepping to $4/MTok input, $20/MTok output from Dec 1, 2026 — the identical promo shape and step-up date used for Gemini 4 Argon's own launch — independent reporting cross-confirmed across multiple outlets (B2). Caching behaviour is disputed across sources: one aggregator lists $0.10/MTok cached input, another states Carbon supports only implicit (not explicit) caching — flagged UNVERIFIED pending a direct fetch.
- **Positioning: "strongest model with frontier performance in cybersecurity capabilities and long-horizon agentic workflows"** — paraphrased from Google's own framing per independent reporting (B2); Argon remains available alongside Carbon rather than being retired.
- **Availability channels:** Gemini App, Gemini API, Google AI Studio, Vertex AI, and other enterprise channels per the model card — independent reporting (B2).
- **A separate, more-permissive cyber-defender variant is referenced by at least one low-quality aggregator** (naming something like a "cyber-permissive" access tier) but could not be corroborated elsewhere — flagged UNVERIFIED, not included as a claim.

## Durable principles (the teaching)
1. A sub-one-month gap between two new-generation flagships from the same vendor (Argon Oct 13 → Carbon Nov 10) is now itself a data point on how fast the frontier-model cadence can compress when a vendor is specifically targeting a capability niche (here, cyber defense) rather than a general-purpose successor — track launch cadence per-vendor, not just per-model-family.
2. The Fairwind-Program-preview-then-GA shape, reused identically for Carbon after Argon, confirms this is Google's standing release mechanism for dual-use/security-sensitive capability, not a one-off — expect the same staged pattern for future Gemini flagships with offensive/defensive security framing.
3. Identical introductory-pricing shape and step-up date across two consecutive flagship launches (Argon and Carbon both $2/$10 → $4/$20, both ~7-week promo windows) suggests this is now Google's standard commercial launch template — useful for forecasting the cost of the *next* flagship before its own pricing page is published.

## Key quotes (fair use — short)
> "[Carbon is] our model with frontier performance in long-horizon agentic workflows," paraphrased from Google's model card framing per independent reporting — Google DeepMind model card, Nov 2026 (re-verify verbatim wording against deepmind.google when reachable).

## Applicability
- **fleet-eng** — if any routing logic treats Gemini as a cheap/fallback tier, Carbon's promotional pricing window (through Nov 30, 2026) is a time-boxed opportunity identical in shape to Argon's; confirm explicit-vs-implicit caching support directly before relying on a cached-input cost assumption.
- **synthex** — Carbon's cybersecurity positioning is not directly relevant to content workloads; Argon remains the more general-purpose Gemini 4 reference point for non-security tasks.

## Links & further reading
- [Gemini 4 Carbon model card](https://deepmind.google/models/model-cards/gemini-4-carbon/)
- [Gemini 4 Carbon rolling out to Gemini app for AI Ultra, Argon remains — 9to5Google](https://9to5google.com/2026/11/10/gemini-app-4-carbon/)
- [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- Related: [[knowledge/ai-llm/google-gemini-4-argon-launch]]
- Related: [[knowledge/agent-engineering/google-genai-sdk-v3-nov-2026-breaking-changes]]
