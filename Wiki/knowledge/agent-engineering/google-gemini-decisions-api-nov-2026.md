---
title: "Gemini Decisions API & Gemini Decision 1: Calibrated Multi-Choice Scoring at $0.10/MTok Input, Free Output"
slug: google-gemini-decisions-api-nov-2026
domain: agent-engineering
subtopic: inference-serving
source_type: documentation
institution: "Google DeepMind"
authors: ["Google"]
url: "https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md"
published: 2026-11-11
retrieved: 2026-11-15
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gemini-decisions-api, gemini-decision-1, google-deepmind, classification, inference-serving, pricing, latency, decisions-api]
status: verified
---

# Gemini Decisions API & Gemini Decision 1: Calibrated Multi-Choice Scoring at $0.10/MTok Input, Free Output

> **Source:** Google DeepMind · official `python-genai` SDK changelog (direct-fetched, confirms existence/date) + Google blog and independent reporting (not directly fetchable from this environment this cycle) · [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) (v3.2.0) · [Google Gemini Decisions API blog post](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) · retrieved 2026-11-15
> **Evidence grade:** B2 — the API's existence and Nov 11, 2026 ship date are confirmed directly from the official `python-genai` CHANGELOG (`client.decisions.create` added in v3.2.0, A2-equivalent). `blog.google` and `ai.google.dev` were unreachable this cycle (DNS failure, same pattern as numerous prior weeks), so pricing, latency and model-naming detail below rest on cross-confirmed independent reporting (MarkTechPost, Interesting Engineering, aiweekly.co, Lindy.ai, datastudios.org, explainx.ai) rather than a direct fetch of Google's own announcement.

## Why this matters
Google has shipped its own answer to the "typed decision, not free-text generation" API pattern already seen from OpenAI (Decisions API public beta, Oct 6 2026) and Anthropic's structured-output/strict-tool-use controls — a dedicated model (`gemini-decision-1`) that scores a fixed menu of possible answers and returns calibrated probabilities instead of generating prose, at a price point (free output tokens) that makes it structurally cheaper than routing the same classification task through a general-purpose chat model.

## Key claims
- **Shipped Nov 11, 2026** via `client.decisions.create` in the `python-genai` SDK v3.2.0 — Google, `python-genai` CHANGELOG, direct-fetched (A2-equivalent).
- **Model: `gemini-decision-1`.** Scores a fixed set of options per request rather than generating open-ended text, and returns calibrated probabilities over those options — independent reporting (B2), cross-confirmed across multiple outlets.
- **Pricing: $0.10 per million input tokens; output tokens are free ($0/MTok).** A free tier is available for prototyping in Google AI Studio. Developers reportedly pay once for shared input context regardless of how many questions are evaluated against it — independent reporting (B2), cross-confirmed across multiple outlets, though one source notes Google's own pricing page did not yet show a dedicated entry for the model on launch day — flag for re-verification.
- **Scale and latency.** Reported to score up to 1,000 bounded questions in a single forward pass, with end-to-end latency in the 150–250ms range — independent reporting (B2), not independently benchmarked by this Academy.
- **Multimodal input.** Accepts text, image, audio, video, and PDF inputs against the fixed-menu questions — independent reporting (B2).
- **Cost claim (self-reported by Google, no accuracy figures published):** "nearly 5x cheaper across a shared benchmark suite" than running the same task through Gemini 3.5 Flash-Lite via the Interactions API — independent reporting (B2), self-reported comparison, treat as marketing framing pending independent benchmarking.
- **SDK requirement:** `python-genai` v3.2.0 or later — Google, `python-genai` CHANGELOG, direct-fetched (A2-equivalent).
- **Hosting model:** Google-hosted API only (Gemini Developer API); no open weights, no self-hosting of the model itself — independent reporting (B2).

## Durable principles (the teaching)
1. A dedicated "typed decision" API (fixed menu of options → calibrated probability, not free-text generation) is now a feature at all three major vendors in some form — OpenAI's Decisions API (Oct 6 2026, over Luna via Responses), Anthropic's strict-tool-use/structured-output controls, and now Google's Decisions API/Decision 1. Treat this as a converged product category worth a standing comparison, not a one-vendor novelty: when a task genuinely is "pick one of N known options," a classification-shaped API is very likely cheaper and faster than a general chat completion, regardless of vendor.
2. Pricing a typed-decision API with free output tokens (rather than a small fixed output price) is a structurally different cost model from chat completion pricing — any cost comparison against a general-purpose model must account for this, not just compare per-token input rates.
3. Self-reported "Nx cheaper than our own general model" comparisons without published accuracy figures are a recurring marketing pattern at launch (seen here and in several prior Gemini/GPT/Claude launches logged in this Academy) — the durable lesson is to treat the cost claim as a floor on investigation, not a verified fact, until independent benchmarking exists.

## Key quotes (fair use — short)
> "Nearly 5x cheaper across the shared benchmark suite than Gemini 3.5 Flash-Lite with the Interactions API." — Google, paraphrased via independent reporting, Nov 11 2026 (re-verify verbatim wording against blog.google when reachable).

## Applicability
- **fleet-eng** — any fleet workflow currently routing a bounded-choice decision (classification, triage, approve/reject gating) through a general-purpose chat model is a direct candidate to benchmark against `gemini-decision-1`'s cost/latency profile once pricing is independently re-verified; compare against the existing OpenAI Decisions API entry (see related page) for a cross-vendor cost table.
- **synthex** — content-pipeline gating decisions (e.g. "does this item need human review," "which of these N categories") are the shape of task this API targets; worth a pilot once `ai.google.dev` pricing is directly confirmed.

## Links & further reading
- [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- [Gemini Decisions API blog post](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)
- [Google Launches Gemini Decisions API at $0.10 per 1M Tokens — aiweekly.co](https://aiweekly.co/alerts/google-launches-gemini-decisions-api-at-010-per-1m-tokens)
- Related: [[knowledge/agent-engineering/openai-agents-sdk-orchestration-docs]]
- Related: [[knowledge/agent-engineering/google-genai-sdk-v3-nov-2026-breaking-changes]]
- Related: [[knowledge/ai-llm/google-gemini-4-carbon-launch]]
