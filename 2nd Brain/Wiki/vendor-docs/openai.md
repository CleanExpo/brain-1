---
type: wiki
updated: 2026-10-21
source: Unite-Group nexus-docs-watch, branch automation/nexus-docs-intelligence @ c6e4fe36f2 (fetched 2026-10-17)
baseline: 2026-07-12 (changes are cumulative since then)
---

# OpenAI (including Codex) — developer docs digest

Codex sources moved to learn.chatgpt.com; the scout diff for all three Codex pages captured only site navigation (the real content was truncated), so no Codex model, limit or plan facts are recorded here. UNPROVEN: re-read those pages directly before relying on them.

## API changelog
Source: https://developers.openai.com/api/docs/changelog
- Sep 22: GPT-6 Sol (`gpt-6-sol`) and GPT-6 Luna (`gpt-6-luna`) released (text+image in, text out; Responses and Chat Completions). Per 1M tokens up to 272K input: Sol $2 input / $0.20 cached / $10 output; Luna $0.10 / $0.01 / $0.50.
- Sep 25: Fixed an image-encoding bug that degraded image understanding in GPT-6 Sol and Luna (API and Codex, including computer use); rerun image evals.
- Sep 29: GPT-6.1 Sol (`gpt-6.1-sol`) released: $2 input / $0.10 cached / $2.50 cache write / $10 output (up to 272K input); Multi-agent in beta on Responses.
- Sep 29: Ultrafast mode for `gpt-6-astra` (`service_tier: "ultrafast"`); global processing, US residency only (no EU).
- Oct 8: Ultrafast mode for `gpt-6.1-sol`, available to all API users, global processing with US and EU data residency.
- Sep 29: Computer use added to the Agents API (OpenAI-hosted browser; sign-in and site approvals handled by your app).
- Oct 7: Decisions API in beta with `gpt-6-luna` (`v1/decisions`): typed answers, stated 10x faster than Responses.
- Oct 7: API usage tiers simplified from five to three: Build, Launch, Grow; upgrades automatic by cumulative credit purchases.
- Oct 7: `chat-latest` snapshot updated (tracks latest ChatGPT model); GPT-6 family recommended for production.
- Oct 5: In-product HIPAA/BAA acceptance in API Organization settings > General.
- Oct 15: GPT-Live (`gpt-live-1`) native Decisions integration; October also added nine GPT-Live natural voices and prompt-to-voice custom voices (`v1/audio/voices`, `v1/live/sessions`).

## API deprecations
Source: https://developers.openai.com/api/docs/deprecations
- `GET /v1/models` now exposes an optional `shutdown_date` (`YYYY-MM-DD` or `null`) per model; use it to monitor shutdowns programmatically.
- 2026-10-14 notice: GPT-4o (`gpt-4o-2024-08-06`, `gpt-4o-2024-11-20`), `gpt-4o-mini-2024-07-18`, `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14` removed January 14, 2027; replacement `gpt-6-luna`. Fine-tunes follow their base model.
- 2026-10-01 notice: `gpt-5.3-codex`, `gpt-5.1` (replacement `gpt-6-sol`) and `gpt-5.4-nano` (replacement `gpt-6-luna`) removed April 1, 2027.
- 2026-10-01 notice: `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts-2025-03-20`, `gpt-4o-mini-tts-2025-12-15` removed January 6, 2027; replacement `gpt-realtime-2.1-mini`.
- `/v1/audio/translations` removed February 26, 2027; replacement `v1/realtime/translations`.
- `gpt-image-1-mini`, `gpt-image-1.5`, `chatgpt-image-latest` removed December 1, 2026; replacement `gpt-image-2.5-sunburst` or `gpt-image-2.5-flare`.
- `gpt-image-1` removed October 23, 2026 (same replacements).
- `gpt-5.4-cyber` removed October 1, 2026 (already past at fetch time).

## Evals, models, token counting
Sources: https://developers.openai.com/api/docs/guides/evals ; https://developers.openai.com/api/docs/models/all ; https://developers.openai.com/api/docs/guides/token-counting
- Evals guide: only code samples changed (Java/Ruby examples); no behaviour change recorded.
- Models page diff is navigation only; new top-level docs sections: Using GPT-6, Decisions API, Agents API (sessions, sandboxes, vaults, tracing), GPT-Live, Realtime API, Custom voices.
- Token counting: the Responses-style input token count endpoint (`responses/input_tokens/count`) takes tools, conversations and PDF files (`file_id`, `file_url`, `file_data`).

## Codex
Sources: https://learn.chatgpt.com/docs/changelog ; https://learn.chatgpt.com/docs/models ; https://learn.chatgpt.com/docs/pricing
- All three pages show "changed" but the retained diff is navigation only (sections seen: Codex cloud, Codex Security cloud, Workload identity federation Codex setup).
- Related API-side fact: `gpt-5.3-codex` is deprecated, removal April 1, 2027 (replacement `gpt-6-sol`); Sep 25 image-encoding fix applied to Codex.
- Plan limits and default Codex model: not captured by the scout; do not infer.

## Watch next
- 2026-10-23: `gpt-image-1` removed.
- 2026-12-01: `gpt-image-1-mini`, `gpt-image-1.5`, `chatgpt-image-latest` removed.
- 2027-01-06: `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts-*` snapshots removed.
- 2027-01-14: GPT-4o, GPT-4o mini, GPT-4.1, GPT-4.1 mini removed.
- 2027-02-26: `/v1/audio/translations` removed.
- 2027-04-01: `gpt-5.3-codex`, `gpt-5.1`, `gpt-5.4-nano` removed.
