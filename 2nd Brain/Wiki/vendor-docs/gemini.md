---
type: wiki
updated: 2026-10-21
source: Unite-Group nexus-docs-watch, branch automation/nexus-docs-intelligence @ c6e4fe36f2 (fetched 2026-10-17)
baseline: 2026-07-12 (changes are cumulative since then)
---

# Gemini — developer docs digest

## API changelog
Source: https://ai.google.dev/gemini-api/docs/changelog
- Oct 13: Gemini 4 Argon (`gemini-4-argon`) generally available: flagship reasoning model, unified 1M context, decodes up to 1M tokens; aimed at complex coding, agentic, math and science.
- Oct 8: `gemini-3.7-flash` deprecated; requests auto-route to `gemini-3.8-flash`; no longer selectable in AI Studio.
- Oct 8: `gemini-3.5-flash` deprecated; requests auto-route to `gemini-3.6-flash` (or move to `gemini-3.8-flash`).
- Oct 8: Deep Research agent `deep-research-pro-preview-12-2025` deprecated; shut down October 23, 2026. Replacements: `deep-research-preview-04-2026` (speed, streamable to a UI) or `deep-research-max-preview-04-2026` (maximum comprehensiveness). Change the `agent` parameter in `interactions.create`.
- Oct 6: Nano Banana 2.1 (`gemini-nano-banana-2.1`) generally available (image generation and editing).

## Deprecations
Source: https://ai.google.dev/gemini-api/docs/deprecations
- Page now also covers managed agents (not just models).
- `gemini-3.7-flash` and `gemini-3.5-flash`: endpoints are not shutting down; they route to `gemini-3.8-flash` / `gemini-3.6-flash`.
- `gemini-2.5-computer-use-preview-10-2025` shows a July 28, 2026 shutdown (already past).
- Legacy Live API and TTS preview models: November 17, 2026 appears as the shutdown date; migrate to `gemini-3.8-live` / `gemini-3.8-live-extended-thinking` and `gemini-3.8-flash-tts` / `gemini-3.8-flash-lite-tts`. The scout diff flattened the table, so the exact legacy model IDs are not recoverable; verify on the page.
- Table also shows Sept 15 (Live) and Sept 22 (TTS) 2026 dates next to the 3.8 models; context lost, treat as UNPROVEN.

## Models
Source: https://ai.google.dev/gemini-api/docs/models
- Gemini 4 Argon is the new flagship (`gemini-4-argon`).
- New: `gemini-3.8-live` (default low-latency voice agent model), `gemini-3.8-live-extended-thinking` (higher reasoning), `gemini-3.8-flash-tts` (130 languages), `gemini-3.8-flash-lite-tts` (101 languages), `gemini-nano-banana-2.1`.
- Older Live and TTS previews are labelled legacy.

## Rate limits and tokens
Sources: https://ai.google.dev/gemini-api/docs/rate-limits ; https://ai.google.dev/gemini-api/docs/tokens
- Rate limits: Gemini 4 Argon rows added; limits evaluated on a rolling 10-minute window; tier upgrades take effect within 10 minutes of meeting criteria; page last updated 2026-10-15 UTC. Numeric limits were not retained by the scout.
- Tokens page: code samples now use `gemini-3.8-flash` and the Interactions API (`previous_interaction_id`, `usage.total_tokens`); Java and Go count-tokens examples added.

## Watch next
- 2026-10-23: `deep-research-pro-preview-12-2025` shut down.
- 2026-11-17: legacy Live and TTS preview models shut down (model IDs unverified).
