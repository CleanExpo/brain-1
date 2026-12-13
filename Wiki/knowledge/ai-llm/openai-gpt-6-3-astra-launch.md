---
title: "GPT-6.3 Astra Launch: Native Audio/Video Perception, 24-Hour Persistent Mode, Simultaneous Critical-Cyber/High-Self-Improvement Classification"
slug: openai-gpt-6-3-astra-launch
domain: ai-llm
subtopic: model-releases
source_type: documentation
institution: "OpenAI"
authors: ["OpenAI"]
url: "https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md"
published: 2026-12-11
retrieved: 2026-12-13
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [gpt-6-3-astra, openai, model-release, persistent-mode, audio, video, preparedness-framework, pricing]
status: verified
---

# GPT-6.3 Astra Launch: Native Audio/Video Perception, 24-Hour Persistent Mode, Simultaneous Critical-Cyber/High-Self-Improvement Classification

> **Source:** OpenAI · official SDK changelog (model identifier, date) + independent reporting (capabilities, pricing, safety classification, reception) · [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md) · [Fortune](https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/) · [VentureBeat](https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode) · [The New Stack](https://thenewstack.io/openai-gpt-6-3-astra) · retrieved 2026-12-13
> **Evidence grade:** B2 — the `gpt-6.3-astra` model identifier and its Dec 11, 2026 ship date are A2-equivalent (direct-fetched official `openai-python` changelog, v3.67.0: "Added GPT-6.3 Astra to Responses and Chat Completions"). `openai.com` and `platform.openai.com` were unreachable from this environment this cycle (DNS failure, the same recurring egress pattern noted in prior weeks' entries), so capability, pricing, benchmark and safety-classification detail rests on independent reporting only, cross-confirmed across multiple outlets.

## Why this matters
GPT-6.3 Astra is OpenAI's third GPT-6-generation Astra point release in under five weeks (6.1 Terra → 6.2 Astra/Sol, Nov 17 → 6.3 Astra, Dec 11) and the first OpenAI model reported to combine native audio-plus-on-screen-action perception with a persistent mode that can run a single request for over 24 hours — a materially different serving/inference shape (long-lived session, not single-turn request) than prior Astra releases, shipped same-day with a cluster of supporting Responses-API features (video reads, persistent reasoning/clock tools, text watermarking settings).

## Key claims
- **Model identifier `gpt-6.3-astra` added to Responses and Chat Completions on Dec 11, 2026**, per `openai-python` v3.67.0 ("Added GPT-6.3 Astra to Responses and Chat Completions") — OpenAI, SDK changelog (A2-equivalent, direct-fetched).
- **Same-day Responses API additions (v3.67.0, A2-equivalent):** hosted and client-side video reads; persistent reasoning and clock tools for Responses; three Healthcare models for Responses; organization- and project-level text watermarking settings; exposed image model IDs in responses.
- **Availability:** rolled out same-day in ChatGPT (Plus/Pro/Business) and Codex, and in the API as `gpt-6.3-astra` — independent reporting (B2).
- **API pricing holds at $8.00/MTok input, $40.00/MTok output below a 272K-token input threshold** — the same rate as GPT-6.2 Astra (no further price cut this release) — independent reporting (B2).
- **Persistent mode:** a single request can keep running for hours and, per one outlet, over 24 hours — independent reporting (B2), not yet confirmed against an OpenAI-direct pricing/limits page from this environment.
- **First OpenAI model reported with native audio input plus on-screen user-action perception** (distinct from prior Astra releases' text/image-only input) — independent reporting (B2).
- **Safety classification:** per one outlet, the first OpenAI model rated Critical for cybersecurity and High for both AI self-improvement and biological/chemical capability simultaneously under OpenAI's Preparedness Framework, alongside tightened default restrictions on higher-risk cybersecurity requests — self-reported framing via independent reporting (B2, not independently audited). This connects to the same-week `openai-python` v3.66.0 (Dec 7) addition of "cyber access programs on agent sessions," which plausibly implements the gating OpenAI describes for Astra's cyber-risk surface.
- **OpenAI's own benchmark claims (self-reported, not independently replicated):** leading on seven of nine published benchmarks, with Claude Fable 5.2 reported as leading on the remaining two — independent reporting (B2).
- **Reported 3x usage increase** for GPT-6.3 Astra vs. GPT-6.2 Astra among ChatGPT Plus/Pro/Business users, per OpenAI — independent reporting, unverified (B2).
- **Context:** followed GPT-6.2 Astra by under a month; one outlet reports Sam Altman acknowledging GPT-6.2 Astra's reception was poor — independent reporting (B2).

## Durable principles (the teaching)
1. A point-release Astra model can now ship a qualitatively different serving shape (hours-to-24h persistent sessions, native audio+on-screen-action input) rather than only an incremental price/benchmark bump — treat "Astra" point releases as a capability-shape watch, not just a pricing watch.
2. Simultaneous multi-category Preparedness Framework disclosure (Critical cyber + High self-improvement + High bio/chem on one model) is a stronger signal than any single-category threshold seen in earlier Astra releases (6.2 Astra disclosed only "High" self-improvement) — track the full disclosed category set per release, not just whichever threshold changed.
3. A same-day SDK changelog entry naming a new access-control primitive ("cyber access programs on agent sessions") alongside a model's cyber-risk classification is a reliable signal that the two are linked; cross-check adjacent same-week changelog entries before writing up a model launch in isolation.
4. When a vendor's own docs/pricing domain is network-blocked, the SDK changelog's model-identifier-addition commit remains the most reliable "did this actually ship" signal; a flat/unchanged price relative to the prior point release (here, $8/$40 held from 6.2 Astra) should itself be treated as a checkable claim, not assumed from the pattern of prior cuts.

## Key quotes (fair use — short)
> "Added GPT-6.3 Astra to Responses and Chat Completions." — `openai-python` CHANGELOG, v3.67.0, 2026-12-11

## Applicability
- **fleet-eng** — if a router pins to `gpt-6.2-astra` for a workload that would benefit from a 24-hour persistent session (long-running agent tasks, not single-turn), evaluate `gpt-6.3-astra` as a drop-in since pricing is unchanged; no cost-model change is needed for existing Astra routing. Flag the new "cyber access programs on agent sessions" primitive (v3.66.0) for any workload that touches cybersecurity-adjacent tool use, since it is the likely gate for Astra's Critical-cyber classification.
- **synthex** — native audio + on-screen-action perception is only relevant if a product surface needs to read live user screen state; otherwise this release is a drop-in model swap, not an integration change.

## Links & further reading
- [openai-python CHANGELOG](https://raw.githubusercontent.com/openai/openai-python/main/CHANGELOG.md)
- [OpenAI launches new frontier model GPT-6.3 — Fortune](https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/)
- [OpenAI launches GPT-6.3 Astra with native audio/video perception and 24-hour persistent mode — VentureBeat](https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode)
- [OpenAI Unveils GPT-6.3 Astra — SD Times](https://sdtimes.com/ai/openai-unveils-gpt-6-3-astra-a-faster-smarter-ai-partner-for-complex-work/)
- [OpenAI GPT-6.3 Astra — The New Stack](https://thenewstack.io/openai-gpt-6-3-astra)
- Related: [[knowledge/ai-llm/openai-gpt-6-2-astra-sol-launch]]
- Related: [[knowledge/agent-engineering/openai-agents-api-dec-2026-responses-healthcare-watermarking-cyber-access]]
