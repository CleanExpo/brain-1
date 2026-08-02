---
title: "GPT Transcribe & GPT Live Transcribe: OpenAI's Whisper Successors"
slug: openai-gpt-transcribe-live-transcribe-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://developers.openai.com/api/docs/models/gpt-transcribe"
published: 2026-07-28
retrieved: 2026-08-02
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [gpt-transcribe, gpt-live-transcribe, openai, model-release, speech-to-text, transcription, realtime, whisper, pricing]
status: verified
---

# GPT Transcribe & GPT Live Transcribe: OpenAI's Whisper Successors

> **Source:** OpenAI · official model docs + migration cookbook · [GPT Transcribe model page](https://developers.openai.com/api/docs/models/gpt-transcribe) · [GPT Live Transcribe model page](https://developers.openai.com/api/docs/models/gpt-live-transcribe) · [migration cookbook](https://developers.openai.com/cookbook/examples/migrating_from_whisper_to_gpt_transcribe) · [realtime transcription guide](https://developers.openai.com/api/docs/guides/realtime-transcription) · [API pricing](https://developers.openai.com/api/docs/pricing) · retrieved 2026-08-02
> **Evidence grade:** A2 — official first-party OpenAI API documentation and migration guide; independent word-error-rate benchmark figures reported in this note are third-party (not yet graded A-tier) and flagged as such.

## Why this matters
OpenAI shipped two new speech-to-text models on July 28, 2026 — `gpt-transcribe` and `gpt-live-transcribe` — as the direct successors to Whisper (`whisper-1`), `gpt-4o-transcribe`, and `gpt-realtime-whisper`. Any fleet pipeline doing call/meeting transcription, voice-agent input, or audio ingestion (e.g. Synthex content intake, meeting-note capture) should evaluate these as a lower-cost, higher-accuracy default.

## Key claims
- **Two models, two workloads.** `gpt-transcribe` is for completed audio files, streamed file transcripts, and committed turns in Realtime sessions over WebSocket (higher accuracy, can wait for a full turn); `gpt-live-transcribe` is for continuously streaming, low-latency live transcription (tunable latency, transcript deltas as speech arrives) — OpenAI model docs, migration cookbook, Jul 28 2026.
- **Same API surface, richer context fields.** File requests still use `POST /v1/audio/transcriptions`; Realtime integrations still configure a transcription session. What changed: the legacy single `language` hint is replaced by a `languages` array (multiple expected input languages), a free-form `prompt` field carries unstructured context, and a `keywords` field carries literal terms expected in the audio (names, acronyms, product names) — migration cookbook.
- **`gpt-transcribe` returns detected-language output**; `gpt-live-transcribe` does not return language predictions — when `gpt-transcribe` can't make a reliable prediction, `languages` returns an empty array — realtime transcription guide.
- **Pricing (per-minute, official):** `gpt-transcribe` $0.0045/minute (vs $0.006/minute for the outgoing `gpt-4o-transcribe`, a 25% cut); `gpt-live-transcribe` $0.017/minute, matching `gpt-realtime-whisper`'s existing price — developers.openai.com/api/docs/pricing.
- **Migration mapping (official guidance):** recorded meetings/calls/uploaded audio → migrate `whisper-1` to `gpt-transcribe` on `POST /v1/audio/transcriptions`; live captions or continuously arriving microphone audio → migrate `gpt-realtime-whisper` to `gpt-live-transcribe` in a Realtime transcription session; higher-accuracy transcription after a manually committed audio turn → use `gpt-transcribe` inside a Realtime session over WebSocket — migration cookbook.
- **Third-party benchmark (not independently verified by this Academy):** on the Common Voice dataset across 22 languages, third-party reporting cites `gpt-transcribe` cutting word-error rate from roughly 40% (`whisper-1`) to roughly 19% — treat as directional only pending an official OpenAI benchmark page.

## Durable principles (the teaching)
1. When a vendor retires a widely-embedded legacy model (Whisper), check for an official migration cookbook before hand-rolling a port — OpenAI shipped one on day one here, with an explicit old-model → new-model → endpoint mapping per use case.
2. "Accuracy model" vs "latency model" is now a standard split for STT the same way "frontier" vs "fast/cheap" is standard for chat models (compare GPT-5.6 Sol/Terra/Luna, Gemini 3.6 Flash/3.5 Flash-Lite) — pick the transcription model by the same file-vs-stream axis, not by defaulting to whichever one launched most recently.
3. Structured context fields (`prompt` for free text, `keywords` for literal terms, `languages` for expected-language hints) consistently outperform stuffing everything into one hint string — apply the same decomposition when prompting any model that accepts contextual hints.

## Key quotes (fair use — short)
> "GPT-Transcribe (`gpt-transcribe`) is designed for accurate transcription of completed audio via uploaded files. GPT-Live-Transcribe (`gpt-live-transcribe`) is designed for low-latency, continuously streaming transcription." — OpenAI migration cookbook, Jul 28 2026.
> "When `gpt-transcribe` can't make a reliable language prediction, `languages` is an empty array. `gpt-live-transcribe` doesn't return detected-language predictions." — OpenAI realtime transcription guide.

## Applicability
- **fleet-eng** — direct candidate to replace any `whisper-1`/`gpt-4o-transcribe` call in ingestion pipelines (e.g. Plaud recording ingest) at a 25% lower per-minute cost, with `keywords`/`prompt` fields for domain terms (client names, product SKUs).
- **synthex** — `gpt-live-transcribe` is the reference low-latency streaming option for any live-captioning or voice-agent-input feature; `gpt-transcribe`'s committed-turn mode in a Realtime session is the accuracy-over-latency alternative for the same voice pipeline.

## Links & further reading
- [GPT Transcribe model page](https://developers.openai.com/api/docs/models/gpt-transcribe)
- [GPT Live Transcribe model page](https://developers.openai.com/api/docs/models/gpt-live-transcribe)
- [Migrate from Whisper to GPT-Transcribe and GPT-Live-Transcribe (cookbook)](https://developers.openai.com/cookbook/examples/migrating_from_whisper_to_gpt_transcribe)
- [Realtime transcription guide](https://developers.openai.com/api/docs/guides/realtime-transcription)
- [API pricing](https://developers.openai.com/api/docs/pricing)
- Related: [[knowledge/ai-llm/openai-gpt-5-6-launch]]
