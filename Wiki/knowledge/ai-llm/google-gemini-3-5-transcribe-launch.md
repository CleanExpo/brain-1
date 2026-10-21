---
title: "Gemini 3.5 Transcribe: Google's Dedicated Speech-to-Text Model Pair"
slug: google-gemini-3-5-transcribe-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://ai.google.dev/gemini-api/docs/models/gemini-3.5-transcribe"
published: 2026-08-26
retrieved: 2026-09-06
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gemini, google-deepmind, model-release, speech-to-text, transcription, live-api, pricing, general-availability]
status: verified
---

# Gemini 3.5 Transcribe: Google's Dedicated Speech-to-Text Model Pair

> **Source:** Google DeepMind · Gemini API model docs + official blog · [Gemini 3.5 Transcribe model page](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-transcribe) · [launch post](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe/) · retrieved 2026-09-06 (direct fetch of ai.google.dev/blog.google blocked by this session's egress policy, same as the prior two cycles; content corroborated via WebSearch snippets and independent reporting)
> **Evidence grade:** B2 — official vendor announcement (not independently re-verified by direct fetch this cycle), facts confirmed usable/probably true by multiple independent outlets citing the same launch.

## Update (retrieved 2026-09-06): now reported GA
Both `gemini-3.5-transcribe` and `gemini-3.5-transcribe-live` now appear on the Gemini API's own changelog listing (per WebSearch-retrieved snippets) as generally available, rather than public preview as reported at the Aug 26 launch — Google DeepMind, Gemini API changelog, snippet retrieved Sep 6 2026. No independently reported date for the specific preview-to-GA transition was found this cycle; treat the transition as having occurred sometime between Aug 30 and Sep 6, 2026, and re-confirm the exact date via direct fetch once ai.google.dev is reachable again.

## Why this matters
Google shipped a dedicated speech-to-text model family on Aug 26, 2026 — its first standalone ASR play since folding transcription into general Gemini multimodal input — directly comparable to OpenAI's `gpt-transcribe`/`gpt-live-transcribe` pair (logged Jul 28 2026). Any fleet pipeline doing call/meeting transcription or voice-agent input now has a second frontier-vendor option to benchmark against the existing OpenAI default.

## Key claims
- **Two endpoints, file vs. live.** `gemini-3.5-transcribe` (via the Interactions API) targets pre-recorded audio — meetings, call logs — with speaker attribution (up to three speakers) and word-level timestamps; `gemini-3.5-transcribe-live` (via the Live API) targets real-time streaming for interactive voice apps — Google DeepMind, Gemini API model docs, Aug 26 2026.
- **Launched in public preview, not GA (status changed since — see Update above).** Multiple independent reports (Softonic, 9to5Google) describe the Aug 26 release as a public-preview launch in Google AI Studio and the Gemini Enterprise Agent Platform, not general availability at launch; both models are now reported GA as of the Sep 6 2026 retrieval — treat as GA for production planning, subject to the direct-fetch re-confirmation noted above.
- **Accuracy and latency.** Google reports an average word error rate of 2.6% for the non-streaming (file) model and 4.0% for the streaming (live) model, across 85+ languages with automatic language detection and regional-accent/dialect handling; time-to-finished-transcript is reported ~70% shorter than its predecessor — Google DeepMind launch post, Aug 26 2026.
- **Feature set.** Utterance-based language detection, speaker diarization, word-level timestamps, custom-vocabulary/keyword biasing, and background-noise/filler-word ("um", "ah") cleanup — Google DeepMind, Gemini API model docs.
- **Pricing (third-party-computed from published per-token rates, not yet independently confirmed against an official pricing page fetch):** file model ≈$0.005/minute (from $2.00/MTok audio input, $12.00/MTok text output); live model ≈$0.009/minute (from $3.50/MTok audio input, $21.00/MTok text output) — both carry a free tier.
- **Product surface.** Already integrated into the Gemini app on macOS and Gboard (Android "Rambler" dictation), with Chrome integration announced as coming soon — independent reporting (9to5Google), Aug 26 2026.

## Durable principles (the teaching)
1. Speech-to-text has settled into the same "accuracy model vs. latency model" split across every frontier vendor now shipping dedicated STT (compare OpenAI's `gpt-transcribe`/`gpt-live-transcribe`, Jul 28 2026) — pick by the file-vs-stream axis, then compare WER/price/language coverage across vendors for that axis specifically, rather than defaulting to one vendor's STT model because its chat models are already in use.
2. A frontier lab's own launch-day framing ("generally available") is not a reliable evidence-grade signal on its own — cross-check independent press for preview-vs-GA language, since dedicated-model launches frequently open in public preview even when a vendor's own copy reads as a full release.
3. When per-minute pricing isn't published directly, computing it from a model's published per-token audio/text rates is a reasonable estimate but should be flagged as derived, not quoted, until confirmed against an official pricing page.

## Key quotes (fair use — short)
> "Gemini 3.5 Transcribe... reporting 2.6% average WER across 85+ languages." — MarkTechPost, Aug 27 2026, characterising the Google DeepMind launch post.

## Applicability
- **fleet-eng** — second vendor option (alongside `gpt-transcribe`) to benchmark for call/meeting transcription ingest pipelines; the file/live split maps directly onto existing accuracy-vs-latency decision points already documented for the OpenAI pair.
- **synthex** — `gemini-3.5-transcribe-live` is a candidate for any live-captioning or voice-agent-input feature currently built only against OpenAI's Realtime transcription; worth a side-by-side WER/latency/cost trial before committing.

## Links & further reading
- [Gemini 3.5 Transcribe model page](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-transcribe)
- [Google DeepMind launch post](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe/)
- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- Related: [[knowledge/ai-llm/openai-gpt-transcribe-live-transcribe-launch]]
- Related: [[knowledge/ai-llm/google-gemini-3-7-flash-launch]]
