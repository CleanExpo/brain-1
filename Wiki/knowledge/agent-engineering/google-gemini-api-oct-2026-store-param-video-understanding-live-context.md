---
title: "Gemini API SDK, Oct 21–29 2026: Default Request Storage for New Paid Projects, Video Understanding, Live In-Session Context Updates"
slug: google-gemini-api-oct-2026-store-param-video-understanding-live-context
domain: agent-engineering
subtopic: api-serving
source_type: documentation
institution: "Google DeepMind"
authors: ["Google"]
url: "https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md"
published: 2026-10-29
retrieved: 2026-11-01
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [gemini, gemini-api, google-genai, data-retention, video-understanding, live-api, generatecontentconfig]
status: verified
---

# Gemini API SDK, Oct 21–29 2026: Default Request Storage for New Paid Projects, Video Understanding, Live In-Session Context Updates

> **Source:** Google · official `google-genai` Python SDK changelog, direct-fetched · [googleapis/python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) (versions 2.32.0–2.34.0) · corroborating: [Gemini API Updates by Google — Releasebot](https://releasebot.io/updates/google/gemini-api) · retrieved 2026-11-01
> **Evidence grade:** A2 for the SDK-level facts (direct-fetched official changelog); B2 for the data-retention/default-storage framing, which rests on a secondary aggregator (Releasebot) since `ai.google.dev` and `developers.google.com` were unreachable from this environment (DNS failure) and could not be checked directly this week.

## Why this matters
The most compliance-relevant item here is a `store` parameter added to `GenerateContentConfig` for the Gemini Developer API, which a secondary source frames as Google defaulting to **storing** Generate Content API requests for new paid-tier projects (with opt-out). That is a data-governance change fleet-eng/synthex should flag for any Gemini-backed pipeline handling sensitive content, independent of the other, more routine SDK features shipped the same week.

## Key claims
- **v2.32.0 (2026-10-21):** added Live API in-session context updates (`send_context_update`) across the GenAI SDKs, and a `generation_output_config` field on `GenerateContentConfig` — Google, `python-genai` changelog, Features.
- **v2.33.0 (2026-10-22):** added a `store` field to `GenerateContentConfig`, scoped to the **Gemini Developer API only** (not Vertex AI); also added `labels` to `LiveConnectConfig`, httpx2 transport support via `GOOGLE_GENAI_HTTP_CLIENT`, and multimodal (`AudioContent`, `DocumentContent`, `VideoContent`) support in `FunctionResultSubContent` — Google, `python-genai` changelog, Features.
- **Secondary framing of the `store` field (B2, not independently confirmed against Google's own docs):** new paid-tier Gemini API projects created after this change have Generate Content API requests stored by default, with an opt-out available at the request level or in the console — Releasebot.
- **v2.34.0 (2026-10-29):** added video understanding support in the Gemini Developer API, a `continuation_token`/`requires_continuation` status for async interactions, a video-upscale task parameter, and Python 3.15 support (dropping Python 3.10) — Google, `python-genai` changelog, Features.

## Durable principles (the teaching)
1. A per-request `store` boolean added quietly to an SDK config object is exactly the kind of change that needs checking against the vendor's actual default behavior and data-processing terms, not inferred from the SDK diff alone — the field's existence is A2-confirmed, but what it defaults to for a given project tier is not, until checked on Google's own docs.
2. Capability support frequently lands on the Developer API after it's been available via Vertex AI (or vice versa) — "video understanding support in the Gemini Developer API" implies the capability existed in at least one other surface first; don't assume a feature is brand-new to Gemini as a whole just because it is new to one API surface.
3. SDK-level platform support changes (Python 3.15 added, 3.10 dropped) are a reliable leading indicator of a runtime-support deadline fleet-eng should track for any pinned Python version running the Gemini SDK.

## Key quotes (fair use — short)
> "feat: Add `store` to `GenerateContentConfig` (Gemini Developer API only)" — `python-genai` CHANGELOG, v2.33.0, 2026-10-22

> "feat: Add video understanding support in the Gemini Developer API" — `python-genai` CHANGELOG, v2.34.0, 2026-10-29

## Applicability
- **fleet-eng** — before routing sensitive content through a newly-created Gemini Developer API project, explicitly set the `store` field (or its console equivalent) rather than relying on an assumed default, until Google's own data-retention docs are checked directly.
- **synthex** — video understanding landing on the Developer API (rather than Vertex-only) is relevant to any content pipeline that wanted direct-API video analysis without a Vertex AI account.

## Links & further reading
- [googleapis/python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- [Gemini API Updates by Google — Releasebot](https://releasebot.io/updates/google/gemini-api)
- Related: [[knowledge/ai-llm/google-gemini-4-argon-launch]]
- Related: [[knowledge/ai-llm/google-gemini-3-7-flash-launch]]
