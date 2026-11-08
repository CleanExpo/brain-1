---
type: index
updated: 2026-10-21
---
# Developer docs digests

Sources: direct research 2026-10-21 (synthex-stack, claude-code-codex) and Unite-Group nexus-docs-watch @ c6e4fe36f2 (fetched 2026-10-17), 36 first-party sources, cumulative since baseline 2026-07-12.

- [[anthropic]] — Sonnet 5.5 and Haiku 5.5 launched (breaking param changes), Opus 5.5 fast mode GA, Claude Code 2.1.302, Sonnet 4.5 retires 2026-11-30
- [[openai]] — GPT-6 family (Sol, Luna, 6.1 Sol), GPT-4o/4.1 removed 2027-01-14, Codex pages unreadable in scout
- [[gemini]] — Gemini 4 Argon GA 2026-10-13; Deep Research preview shuts down 2026-10-23
- [[exa]] — Agent Ultra (`effort: "ultra"`, $20 default cap), Exa Connect partners, hosted MCP
- [[firecrawl]] — Universal Scrape and Alexandria providers through `/scrape`; enterprise controls
- [[apify]] — MCP via OAuth and agentic payments; new request-queue rate limits
- [[hermes]] — v0.22.2 (22.1 bad build), stream-json output, rate-limit-aware fallbacks, MoA billing
- [[synthex-stack]] — Synthex stack currency 21/10: sanitize-html 2.18.0 DoS (use 2.18.1), Next.js 16.4.1 security release vs 16.3.8, fal Kling/Seedance schemas, Meta Graph v26.0
- [[claude-code-codex]] — Claude Code 2.1.306 breaking changes (TaskOutput removed, hook validation, onFailure block), Opus 5.5 API 400s, Codex 0.163.0 defaults, model retirements
- [[deepseek]] — DeepSeek developer docs models and pricing: model IDs, context, caching, rate limits, changelog (new 22/10/2026)
- [[xai]] — xAI Grok developer docs models and pricing: model IDs, context, caching, batch, rate limits (new 22/10/2026)
- [[mistral]] — Mistral developer docs models and pricing: model IDs, Large 4, caching, batch, changelog (new 22/10/2026)

## Upcoming deadlines

Sorted by date. Past dates at fetch time are omitted.


Added 21/10 from direct research (see synthex-stack, claude-code-codex):
- 2026-10-23 — OpenAI `gpt-3.5-turbo`, `gpt-4`, GPT-4 Turbo, `gpt-4.1-nano`, `gpt-4o-2024-05-13`, `o1`/`o1-pro`, `o3-mini`, `o4-mini` shut down — [[vendor-docs/claude-code-codex]]
- 2026-11-17 — fal `fal-ai/veo3.1` endpoint deprecated (Synthex removed it, PR #1044) — [[vendor-docs/synthex-stack]]
- 2026-12-11 — OpenAI `gpt-5-2025-08-07` and `o3` shut down — [[vendor-docs/claude-code-codex]]
- 2027-04-30 — Node.js 22 end of life (Synthex engines 22.x) — [[vendor-docs/synthex-stack]]

- 2026-10-23 — Gemini `deep-research-pro-preview-12-2025` shut down (use `deep-research-preview-04-2026` or `deep-research-max-preview-04-2026`) — [[vendor-docs/gemini]]
- 2026-10-23 — OpenAI `gpt-image-1` removed (use `gpt-image-2.5-sunburst` or `gpt-image-2.5-flare`) — [[vendor-docs/openai]]
- 2026-11-17 — Gemini legacy Live and TTS preview models shut down (exact IDs unverified; move to `gemini-3.8-live*`, `gemini-3.8-flash-tts`) — [[vendor-docs/gemini]]
- 2026-11-30 — Anthropic `claude-sonnet-4-5-20250929` retired on the Claude API (use Sonnet 5.5) — [[vendor-docs/anthropic]]
- 2026-12-01 — OpenAI `gpt-image-1-mini`, `gpt-image-1.5`, `chatgpt-image-latest` removed — [[vendor-docs/openai]]
- 2026-12-14 — Standalone Claude Design (claude.ai/design) closes — [[vendor-docs/anthropic]]
- 2027-01-06 — OpenAI `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts-2025-03-20`, `gpt-4o-mini-tts-2025-12-15` removed (use `gpt-realtime-2.1-mini`) — [[vendor-docs/openai]]
- 2027-01-14 — OpenAI GPT-4o, GPT-4o mini, GPT-4.1, GPT-4.1 mini removed (use `gpt-6-luna`) — [[vendor-docs/openai]]
- 2027-02-26 — OpenAI `/v1/audio/translations` removed (use `v1/realtime/translations`) — [[vendor-docs/openai]]
- 2027-04-01 — OpenAI `gpt-5.3-codex`, `gpt-5.1`, `gpt-5.4-nano` removed (use `gpt-6-sol` / `gpt-6-luna`) — [[vendor-docs/openai]]
