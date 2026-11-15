---
title: "Google python-genai SDK v3.0.0 (Nov 6 2026): Default API Version Switches to v1, httpx2 Becomes Default HTTP Client"
slug: google-genai-sdk-v3-nov-2026-breaking-changes
domain: agent-engineering
subtopic: sdk-release
source_type: documentation
institution: "Google DeepMind"
authors: ["Google"]
url: "https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md"
published: 2026-11-06
retrieved: 2026-11-15
evidence_grade: A2
grounds: [fleet-eng, synthex]
tags: [google, gemini, python-genai, sdk, breaking-change, api-version, httpx2, transcription, decisions-api, byos, thinking-level]
status: verified
---

# Google python-genai SDK v3.0.0 (Nov 6 2026): Default API Version Switches to v1, httpx2 Becomes Default HTTP Client

> **Source:** Google · official `python-genai` SDK changelog, direct-fetched · [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md) (v3.0.0) · retrieved 2026-11-08
> **Evidence grade:** A2 — direct-fetched official SDK changelog. `ai.google.dev` was unreachable from this environment (DNS failure, the same pattern noted in several prior weeks' entries), so the Gemini Developer API's own changelog/docs prose could not be cross-checked this cycle; the two breaking changes below are confirmed directly from the SDK's own release notes.

## Why this matters
A major-version SDK bump ships two breaking changes that affect every `python-genai` caller using default settings: the Gemini Developer API's default version moves from `v1beta` to `v1`, and the default HTTP client switches from `httpx` to `httpx2` (with `httpx` no longer installed by default). Any fleet-eng code pinned to `python-genai` without pinning the API version or HTTP client explicitly should be checked against this release before upgrading.

## Key claims
- **Default Gemini Developer API version is now `v1`** (previously `v1beta`); Vertex AI / Enterprise clients are unaffected and still default to `v1beta1`. The previous default can be restored by setting `GOOGLE_GENAI_API_VERSION=beta`; an explicit `api_version` in `HttpOptions` takes precedence over the environment variable — Google, `python-genai` CHANGELOG, v3.0.0, Nov 6 2026.
- **Default HTTP client is now `httpx2`** (previously `httpx`), and `httpx` is no longer installed by default. To keep using `httpx`, install `google-genai[httpx]` and set `GOOGLE_GENAI_HTTP_CLIENT=httpx`; in most cases, migrating existing code requires only `import httpx2 as httpx`. `httpx2` also uses the OS certificate trust store by default (a behaviour change for any environment relying on a custom CA bundle configured for `httpx`) — Google, `python-genai` CHANGELOG, v3.0.0, Nov 6 2026.
- **CLI `transcribe` command now defaults to `gemini-3.5-transcribe`** — Google, `python-genai` CHANGELOG, v3.0.0.
- **`GenerateVideos` disabled for the Gemini (Developer) API** in this SDK version — a capability restriction, not an addition; scope (temporary vs permanent) is not stated in the changelog entry itself — Google, `python-genai` CHANGELOG, v3.0.0. Flagged as UNVERIFIED pending Gemini API docs confirmation, since `ai.google.dev` was unreachable this cycle.
- **Smaller additions:** `source_text` added to `AudioTranscriptionConfig`/`SmartTranscriptionMode`; `MALFORMED_RESPONSE` added to `FinishReason`; Office and OpenDocument MIME types added to Interactions; `CodeExecutionResultStep.result` in Interactions now supports multimodal content — Google, `python-genai` CHANGELOG, v3.0.0.
- **Documentation migration signal:** embedding examples now use `gemini-embedding-2` instead of `gemini-embedding-2-preview`, and documentation links were updated from `ai.google.dev` to `aistudio.google.com` — Google, `python-genai` CHANGELOG, v3.0.0.

## Durable principles (the teaching)
1. A default API-version bump (`v1beta` → `v1`) inside a client SDK is a breaking change even when no application code changes — any caller not pinning `api_version` explicitly inherits new default behaviour on upgrade. This is the same class of risk logged for Anthropic's `2026-10-21` API version (simultaneous major-version SDK bump across all official SDKs) — treat vendor SDK major-version releases as requiring a changelog read before upgrading in production, not just a routine `pip install -U`.
2. Default HTTP client changes (here `httpx`→`httpx2`) can silently alter TLS/certificate-trust behaviour (OS trust store vs a previously configured custom CA bundle) — a change invisible at the Python-API level but capable of breaking connectivity in environments with custom proxy/CA setups.
3. The documentation-link migration (`ai.google.dev` → `aistudio.google.com`) inside the SDK's own changelog is a leading indicator worth tracking: if Google is moving canonical doc links in its SDK notes, upcoming weeks may show the same shift on the live docs site, which would explain this and prior weeks' `ai.google.dev` unreachability from this environment as a possible redirect/migration rather than purely an egress block — worth re-checking `aistudio.google.com` directly next cycle.
4. A capability *removal* (`GenerateVideos` disabled for the Gemini API) inside a routine SDK release deserves the same "material change" treatment as an addition — don't only scan changelogs for new features; scan for removed/disabled ones too, since those break existing integrations silently on upgrade.

## Key quotes (fair use — short)
> "Default Gemini Developer API version is now `v1` (previously `v1beta`)." / "Default HTTP client is now `httpx2` (previously `httpx`), and `httpx` is no longer installed by default." — `python-genai` CHANGELOG, v3.0.0, 2026-11-06

## Applicability
- **fleet-eng** — before upgrading any Gemini integration to `python-genai` v3.0.0, pin `api_version` explicitly if behaviour depends on `v1beta`-specific fields, and verify TLS/proxy connectivity under `httpx2`'s OS-trust-store default before relying on a previously working custom CA setup.
- **synthex** — the `GenerateVideos`-disabled change should be checked against any workflow that generates video via the Gemini Developer API before upgrading; re-verify against `aistudio.google.com`/`ai.google.dev` once reachable, since this is currently UNVERIFIED as to scope/permanence.

## Update — v3.1.0–v3.3.0 (Nov 10–12, 2026)
Three further point releases shipped the following week, direct-fetched from the same official `python-genai` CHANGELOG (A2):
- **Decisions API (v3.2.0, Nov 11).** `client.decisions.create` added to the GenAI SDKs — see the dedicated page for this capability ([[knowledge/agent-engineering/google-gemini-decisions-api-nov-2026]]).
- **Self-hosted BYOS mode for environments (v3.2.0, Nov 11).** SDKs and CLI gain a "bring your own stack" self-hosted mode for environments, plus `system_instruction`, `custom_config`, and `environment_key` — Google, `python-genai` CHANGELOG, v3.2.0.
- **`gemini-4-carbon` added to the Interactions `Model` enum (v3.1.0, Nov 10)** — confirms the Nov 10 GA date for Gemini 4 Carbon; see [[knowledge/ai-llm/google-gemini-4-carbon-launch]].
- **`gemini-omni-1.2-flash` made the default `gemini-api video` model (v3.1.0, Nov 10)**, plus `xhigh` added to `ThinkingLevel` (v3.1.0, extended across all SDKs/CLI in v3.3.0) and to Interactions `ThinkingLevel` — a new, more expensive reasoning-effort tier above the existing ladder — Google, `python-genai` CHANGELOG, v3.1.0/v3.3.0.
- **Documentation links continue migrating from `ai.google.dev` to `aistudio.google.com`** (v3.1.0) — reinforcing the migration signal already flagged in this page's original entry.
- Not written up separately: `--flavor=interactions-eap` packaging (v3.3.0) and assorted `FinishReason`/enum additions — internal packaging/housekeeping, non-material.

## Links & further reading
- [python-genai CHANGELOG](https://raw.githubusercontent.com/googleapis/python-genai/main/CHANGELOG.md)
- Related: [[knowledge/agent-engineering/anthropic-api-version-2026-10-21-sdk-v2]]
- Related: [[knowledge/agent-engineering/google-gemini-api-oct-2026-store-param-video-understanding-live-context]]
- Related: [[knowledge/agent-engineering/google-gemini-decisions-api-nov-2026]]
- Related: [[knowledge/ai-llm/google-gemini-4-carbon-launch]]
