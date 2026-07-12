---
title: "ElevenLabs Text to Speech Documentation"
slug: elevenlabs-text-to-speech-documentation
domain: video-editing
subtopic: voice-synthesis
source_type: documentation
institution: "ElevenLabs"
authors: ["ElevenLabs"]
url: "https://elevenlabs.io/docs/overview/capabilities/text-to-speech"
published: 2026
retrieved: 2026-07-12
evidence_grade: B3
grounds: [synthex, nexus]
tags: [ai-voice, text-to-speech, voice-cloning, elevenlabs, voice-synthesis, tts-models]
status: verified
---

# ElevenLabs Text to Speech Documentation

> **Source:** ElevenLabs · documentation · [link](https://elevenlabs.io/docs/overview/capabilities/text-to-speech) · retrieved 2026-07-12
> **Evidence grade:** B3 — usually reliable but self-interested vendor documentation for a commercial product; technical claims (latency, character limits, language counts) are first-party and not independently audited, so treat performance numbers as vendor-reported.

## Why this matters
ElevenLabs is the AI voice-synthesis engine already standardised on in the Remotion/Synthex video pipeline (per the "one single Synthex ElevenLabs voice" rule); this documentation is the authoritative first-party reference for model selection, latency, and character-limit constraints that directly shape production-line design decisions.

## Key claims
- Multiple TTS models are offered with different trade-offs: **Flash v2.5** (~75ms latency, up to 40,000 characters/request, 32 languages) for real-time/voice-agent use; **Turbo v2.5** (~250–300ms) balancing quality and speed; **Multilingual v2** (29 languages, up to 10,000 characters) for high-quality long-form content; **Eleven v3** for maximum expressiveness/emotional range.
- The voice library includes 10,000+ voices, with 3,000+ community-contributed voices, plus Instant Voice Cloning from ~1 minute of sample audio (paid plans) and professional cloning options.
- Eleven v3 supports inline audio tags (e.g., `[whispers]`, `[laughs]`, `[excited]`, `[sighs]`) to direct emotional delivery within the generated speech.
- Output is nondeterministic by default; a seed parameter can be supplied to improve consistency across regenerations.
- Long-form content should be chunked with previous/next-text context parameters to preserve natural prosody across segment boundaries — a single giant text block is not the recommended pattern.
- Multiple output audio formats are supported (MP3 at various sample rates/bitrates, PCM, μ-law, A-law, Opus 48kHz).

## Durable principles (the teaching)
1. Model choice is a latency/quality trade-off, not a single "best" model — real-time voice agents and long-form narration need different ElevenLabs models.
2. Voice-cloned output is nondeterministic unless explicitly seeded — pipelines requiring reproducible output (e.g., re-rendering a video with identical narration) must pin a seed.
3. Prosody continuity across long-form content requires deliberate chunking with context carried between segments, not naive text-splitting.

## Applicability
- **Synthex** — Directly governs model selection (Flash for interactive/preview, Multilingual v2 or v3 for final narration renders) and confirms the seed-parameter mechanism needed for reproducible re-renders in the Remotion pipeline.
- **Nexus** — Supports any client-facing claim about AI-narrated training/marketing video capability (languages supported, voice-cloning consent requirements) with a first-party, verifiable technical reference rather than assumed capability.

## Links & further reading
- [ElevenLabs Text to Speech overview](https://elevenlabs.io/docs/overview/capabilities/text-to-speech)
- [ElevenLabs Text to Speech best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
- [ElevenLabs Create Speech API reference](https://elevenlabs.io/docs/api-reference/text-to-speech/convert)
