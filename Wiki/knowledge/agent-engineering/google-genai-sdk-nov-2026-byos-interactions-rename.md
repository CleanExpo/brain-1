---
title: "Google python-genai SDK, Nov 16-18 2026: Self-Hosted BYOS Mode, 'Interactions' Naming Migration, Tool Search/Retrieval"
slug: google-genai-sdk-nov-2026-byos-interactions-rename
domain: agent-engineering
subtopic: inference-and-serving
source_type: documentation
institution: "Google DeepMind"
authors: ["Google DeepMind"]
url: "https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md"
published: 2026-11-18
retrieved: 2026-11-22
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [google-genai-sdk, python-genai, byos, interactions-api, tool-search, live-api, sdk-changelog]
status: verified
---

# Google python-genai SDK, Nov 16-18 2026: Self-Hosted BYOS Mode, 'Interactions' Naming Migration, Tool Search/Retrieval

> **Source:** Google DeepMind · official `python-genai` SDK changelog, direct-fetched · [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) · retrieved 2026-11-22
> **Evidence grade:** A2 — direct-fetched from the official SDK changelog on GitHub (`ai.google.dev`/`blog.google`/`deepmind.google` were unreachable from this environment this cycle, DNS failure, consistent with prior weeks; this page relies only on the changelog text itself, not third-party interpretation).

## Why this matters
In the same week as the Gemini 4 Neon launch, Google's `python-genai` SDK shipped a self-hosted "bring your own stack" (BYOS) mode and continued renaming its agentic surface toward "Interactions" terminology — both are integration-shape changes that matter more to a fleet-eng SDK consumer than the headline model launch itself.

## Key claims
- **v3.3.0 (2026-11-12):** added `XHIGH`/`xhigh` to `ThinkingLevel`, added missing `FinishReason`/`ReinforcementTuningThinkingLevel` values, added `gemini-4-hydrogen` to the `Model` enum (covered in [[knowledge/ai-llm/google-gemini-4-hydrogen-launch]]), and added an `interactions-eap` packaging flavor — Google DeepMind, SDK changelog (A2).
- **v3.4.0 (2026-11-16):** added tool search types to the Interactions SDKs; **deprecated non-Interactions names** in `google.genai.interactions`; exposed static file processing options for Interactions; added batch inputs and usage metadata for Gemini embedding models on the Gemini Enterprise API — Google DeepMind, SDK changelog (A2). The deprecation of non-Interactions names signals Google is actively migrating its agentic-tooling surface onto "Interactions" naming; code written against the older naming should expect a removal window, not just a silent alias.
- **v3.5.0 (2026-11-18):** added **self-hosted BYOS (bring-your-own-stack) mode** — `system_instruction`, `custom_config`, and `environment_key` parameters — to the SDKs and CLI, letting a caller point the client at a self-hosted inference endpoint rather than Google's own hosted Gemini API; also added Live Interactions types and an auth-token client for the public SDKs, plus experimental Live Interactions SDK support over WebSocket and WebRTC — Google DeepMind, SDK changelog (A2). Documentation in this release also states the Live API and caches are not available on the default v1 API version (consistent with the v3.0.0 Nov 6 breaking change already logged in [[knowledge/agent-engineering/google-genai-sdk-v3-nov-2026-breaking-changes]]).
- **v3.6.0 (2026-11-18):** added tool retrieval and function-result schemas to the public SDK, alongside bug fixes for `google.auth` `TransportError` retry handling, derived-field exclusion on reparsed merged continuation responses, and oversized-integer handling in parsed JSON — Google DeepMind, SDK changelog (A2).
- **v3.6.1 (2026-11-18):** a bug-fix release updating the SDK's `Model` enum — Google DeepMind, SDK changelog (A2). `gemini-4-neon` was **not** present in this enum update (see [[knowledge/ai-llm/google-gemini-4-neon-launch]] for the resulting confidence caveat on that model's own page).

## Durable principles (the teaching)
1. Self-hosted BYOS mode is a materially different integration shape from calling Google's hosted Gemini API — any fleet-eng evaluation of "can we self-host/air-gap a Gemini-compatible endpoint" should start from this SDK version (v3.5.0) rather than assuming it requires an unsupported workaround.
2. A library's own deprecation of its pre-rename naming (here, "non-Interactions names") is a concrete, dated signal to migrate call sites proactively — waiting for a hard removal is strictly worse than migrating at the deprecation commit.
3. SDK bug-fix releases (v3.6.1) are a cheap place to check which model identifiers a vendor's `Model` enum does *not* yet contain — the absence of `gemini-4-neon` here is exactly the kind of negative evidence this Academy uses to grade a model-launch page's confidence down from A2 to B2/C3.

## Key quotes (fair use — short)
> "Added self-hosted BYOS mode." — `python-genai` CHANGELOG, v3.5.0, 2026-11-18
> "Deprecated non-interactions names in `google.genai.interactions`." — `python-genai` CHANGELOG, v3.4.0, 2026-11-16

## Applicability
- **fleet-eng** — evaluate BYOS mode (v3.5.0) if any requirement exists for a self-hosted or data-residency-constrained Gemini-compatible endpoint; begin migrating any call sites still using pre-"Interactions" naming ahead of its eventual removal.
- **synthex** — tool search/retrieval schema additions are directly relevant if building Gemini-backed tool-use agents; the Live Interactions WebSocket/WebRTC support (experimental) is worth a pilot before committing to it in production.

## Links & further reading
- [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- Related: [[knowledge/agent-engineering/google-genai-sdk-v3-nov-2026-breaking-changes]]
- Related: [[knowledge/ai-llm/google-gemini-4-hydrogen-launch]]
- Related: [[knowledge/ai-llm/google-gemini-4-neon-launch]]
