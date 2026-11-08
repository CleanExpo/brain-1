---
title: RestoreAssist AI SDKs, model IDs and dev tooling — latest versions, deprecations and gaps (21/10/2026)
type: source
status: working-interpretation
project: restoreassist
retrieved: 2026-10-21
created: 2026-10-21
repo_checked: /Volumes/Mini Mini 2T Storage/worktrees/RestoreAssist/ra-8043b (read-only; installed versions from package-lock.json)
sources:
  - https://registry.npmjs.org (npm view <pkg> version / dist-tags / time, run 21/10/2026)
  - https://platform.claude.com/docs/en/about-claude/model-deprecations
  - https://platform.claude.com/docs/en/about-claude/models/overview (served as /docs/en/models/overview)
  - https://github.com/anthropics/anthropic-sdk-typescript/releases (gh api; sdk-v0.136.0, sdk-v0.137.0)
  - https://developers.openai.com/api/docs/deprecations (redirect target of platform.openai.com/docs/deprecations)
  - https://github.com/openai/openai-node/releases/tag/v7.0.0 (gh api)
  - https://ai.google.dev/gemini-api/docs/deprecations
  - https://ai.google.dev/gemini-api/docs/models
  - https://openrouter.ai/api/v1/models (live JSON, 468 ids)
  - https://ai-sdk.dev/docs/migration-guides/migration-guide-7-0
  - https://github.com/vercel/ai/releases (gh api; ai@7.0.148, ai@6.0.312)
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
  - https://github.com/openai/codex/releases (gh api; rust-v0.163.0 latest stable)
  - https://vitest.dev/guide/migration
  - https://github.com/microsoft/playwright/releases (gh api; v1.64.0, v1.64.1)
---

# RestoreAssist AI SDKs, model IDs and dev tooling (21/10/2026)

Evidence classes: **READ_PRIMARY** = page or API read this session (raw via `gh api`/`curl`/`npm view`, or via the WebFetch summariser where marked *(ws)*); **SNIPPET_ONLY** = search snippet; **UNVERIFIED** = model memory or inference not reopened. Nothing was installed or upgraded.

## Version table

| tool/package | installed | latest | gap |
|---|---|---|---|
| @anthropic-ai/sdk | 0.135.0 | 0.137.0 (20/10/2026) | 2 minors, no breaking notes |
| openai (node) | 6.49.0 | 7.39.0 (v7.0.0 27/07/2026) | major: Node 22 required |
| ai (Vercel AI SDK) | 6.0.308 (root) | 7.0.148 latest; 6.0.312 on `ai-v6` tag | v6 patch +4; v7 is a major |
| @ai-sdk/anthropic | 3.0.132 | 4.0.85 (v7 line); 3.0.135 (v6 line) | v6-line patch +3 |
| @ai-sdk/openai | 3.0.129 (exact pin) | 4.0.99 (v7 line); 3.0.131 (v6 line) | v6-line patch +2 |
| @ai-sdk/react | 4.0.146 (**v7 line**) | 4.0.152; `ai-v6` tag = 3.0.315 | mismatched major, see §3 |
| vitest | 4.1.12 | 5.0.5 (5.0.0 03/09/2026); `V4` tag = 4.1.12 | major; v4 line current |
| @playwright/test | 1.64.1 | 1.64.1 (`next` 1.65.0-alpha) | none |
| Claude Code | 2.1.305 | 2.1.306 `latest`/`next`; `stable` = 2.1.304 | 1 patch |
| Codex CLI | 0.163.0 | 0.163.0 stable (15/10/2026); 0.164.0-alpha.8 | none |

All rows READ_PRIMARY (npm registry + lockfile + `claude --version` / `codex --version`).

## 1. Anthropic SDK and Claude model IDs

**Changes that matter (READ_PRIMARY, gh api releases):** 0.136.0 makes User Profiles GA, adds Admin API workspace rate-limit updates, yields SSE events with unrecognised names, tool helpers accept every tool-definition field; fixes `x-amz-security-token` treated as sensitive and memory-tool `str_replace` `$` handling. 0.137.0 adds org webhook endpoints. No breaking changes listed.

**Current lineup (READ_PRIMARY, models overview):** `claude-fable-5-1`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`. Legacy but available: Fable 5, Opus 5, Opus 4.8/4.7/4.6/4.5, Sonnet 5, Sonnet 4.6, Haiku 4.5. Extended thinking (`budget_tokens`) "deprecated on Claude Opus 4.6 and Claude Sonnet 4.6 and not accepted on later models". `temperature`/`top_p`/`top_k` return 400 at non-default values on Claude 4.7+.

**Model status from deprecations page (READ_PRIMARY), against repo use (repo grep, READ_PRIMARY):**

| repo ID | page status | where (non-test) | risk |
|---|---|---|---|
| `claude-sonnet-4-5` / `claude-sonnet-4.5` | `claude-sonnet-4-5-20250929` **Deprecated** 30/09/2026, retires **30/11/2026**, replace `claude-sonnet-5-5` | lib/usage/log-usage.ts:111 (pricing table); app/api/ai/auto-classify-photo/[photoId]/route.ts:5 (doc comment, dotted form is not a valid API ID) | low: no live call found |
| `claude-opus-4-5` | Active, "Not sooner than November 24, 2026" | lib/usage/log-usage.ts:110 (pricing table) | low |
| `claude-haiku-4-5-20251001` / `claude-haiku-4-5` | Active, "Not sooner than October 15, 2026" (that date has passed) | lib/anthropic-models.ts:61 fallback chain, model-router.ts:321, many others (54 hits) | **medium**: retirement window open; 60-day notice rule applies |
| `claude-opus-4-6` | Active, not sooner than 05/02/2027 | app/api/ai/vision/route.ts:39, app/api/inspections/[id]/generate-scope/route.ts:13, lib/cron/board-meeting.ts:213, lib/ai/byok-client.ts:16, lib/ai/byok-vision-client.ts:214-215, mobile/constants/byok.ts:9 | low; extended thinking deprecated on it |
| `claude-opus-4-7` | Active, not sooner than 16/04/2027 | lib/live-teacher/claude-cloud.ts:328, lib/ai/auto-classify.ts:237 | low |
| `claude-sonnet-4-6` | Active, not sooner than 17/02/2027 | lib/ai/auto-classify.ts:185 + 55 hits | low |
| `claude-sonnet-5`, `claude-opus-4-8` | Active (legacy), not sooner than 30/06/2027 and 28/05/2027 | lib/anthropic-models.ts:59-60, model-router.ts:319-320, byok-client.ts:18-19 | low |
| `anthropic/claude-opus-4.1` (OpenRouter) | `claude-opus-4-1-20250805` **Retired** 05/08/2026 on Claude API; OpenRouter still lists the id | tests only | none in prod path found |

Temperature guard: lib/anthropic-models.ts:113-128 strips sampling params for 4.7+/Sonnet 5 (`modelRejectsSamplingParams`); lib/anthropic.ts:49 passes `temperature: 0.7` through that guard. READ_PRIMARY (code read); whether the guard list covers every 4.7+ ID was not checked.

**Features worth adopting:** none newer than 5.5 generation required; repo's newest tier is Sonnet 5 / Opus 4.8 (legacy). Prompt-cache reads are 5% of input on Opus/Sonnet 5.5 (READ_PRIMARY, overview footnote).

**Recommended action:** bump SDK to 0.137.0 (no breaking notes). Plan Haiku 4.5 → `claude-haiku-5-5` before a retirement notice lands. Remove `claude-sonnet-4-5` pricing row after 30/11/2026 and fix the dotted ID in the route doc comment. Evaluate Sonnet 5.5 / Opus 5.5 on real RestoreAssist cases before changing the tier doctrine.

## 2. OpenAI node SDK and OpenAI model IDs

**Changes that matter (READ_PRIMARY, v7.0.0 release):** the only breaking change listed is "require Node.js 22 and codify version support". Repo `engines.node` is `"20.x || 22.x"` and `.nvmrc` is 22.22.3 (READ_PRIMARY), so v7 conflicts with the declared 20.x support.

**Deprecations page (READ_PRIMARY *(ws)*):**

| repo ID | page status | where | risk |
|---|---|---|---|
| `gpt-4-turbo-preview` | raw HTML: "2026‑03‑26 gpt-4-0125-preview (including gpt-4-turbo-preview ... which point to this snapshot) gpt-5 or gpt-4.1*" — **shut down**, READ_PRIMARY raw | **lib/ai-provider.ts:378** live `openai.chat.completions.create` call | **high: this call path fails today** |
| `gpt-4o`, `gpt-4o-mini` | alias not listed; snapshots `gpt-4o-2024-08-06/11-20` and `gpt-4o-mini-2024-07-18` shut down 14/01/2027 → `gpt-6-luna` (announced 14/10/2026) | lib/usage/log-usage.ts:121-122 (pricing table) | low |
| `o1`, `o3` | `o1` shuts down 23/10/2026; `o3-2025-04-16` 11/12/2026 | test fixtures only (29 `"o1"` hits are test ids, e.g. contractors/profile route.test.ts:210) | none |
| `gpt-5.4`, `gpt-5.4-mini` | not listed (only `gpt-5.4-nano` and `gpt-5.4-cyber` are) | app/api/ai/vision/route.ts:43-44, lib/ai/byok-vision-client.ts:259, lib/ai/workspace-byok-dispatch.ts:296, model-router.ts:324-325, mobile/constants/byok.ts:15-16 | low; current-model status UNVERIFIED (models page not read) |

**Recommended action:** replace `gpt-4-turbo-preview` at lib/ai-provider.ts:378 (and its 4096-token cap comment) with a current model. Stay on openai 6.x until the repo drops Node 20 from `engines`; then v7 is low-effort.

## 3. Vercel AI SDK

**Finding (READ_PRIMARY, lockfile + node_modules):** root `ai` is 6.0.308, but `@ai-sdk/react` 4.0.146 is a v7-line package that depends on `ai` 7.0.142, installed nested at node_modules/@ai-sdk/react/node_modules/ai. Two `ai` majors ship together. Effect on `useChat` message/part types against server-side v6 streams is UNVERIFIED (not tested).

**v7 breaking changes (READ_PRIMARY *(ws)*, migration guide):** Node 22+ (18/20 dropped), ESM-only; `system` → `instructions`; system messages in `messages` rejected by default; `stepCountIs` → `isStepCount`; `onFinish`/`onStepFinish` → `onEnd`/`onStepEnd`; `usage` now sums all steps (`finalStep.usage` for old value); `cachedInputTokens`/`reasoningTokens` removed from usage; OpenTelemetry moved to `@ai-sdk/otel`, `experimental_telemetry` → `telemetry`; `fullStream` → `stream`; `providerMetadata.anthropic.cacheCreationInputTokens` removed; MCP transport `redirect` default now `'error'`. Codemod: `npx @ai-sdk/codemod v7`.

Repo files using v7-affected APIs (grep for `experimental_telemetry|stepCountIs|onStepFinish|cachedInputTokens|maxSteps`): app/api/margot/chat/route.ts, components/ai-elements/context.tsx. READ_PRIMARY (grep hit only; not read in detail).

**Recommended action:** align the AI SDK family on one major. Lowest-risk: pin `@ai-sdk/react` to the `ai-v6` line (3.0.315) and patch `ai`/`@ai-sdk/anthropic`/`@ai-sdk/openai` within v6. Move to v7 only together with the Node 22 engines change and the codemod.

## 4. Other providers found in repo

- **Gemini (READ_PRIMARY *(ws)*):** `gemini-3.1-flash-image-preview` deprecated 26/02/2026, **shut down 25/06/2026**, replacement `gemini-nano-banana-2.1` (confirmed in raw HTML, READ_PRIMARY raw) → used live at **lib/margot-image-gen.ts:17**. `gemini-3.1-pro` and `gemini-3.1-flash` are not model codes on the models page (only `gemini-3.1-pro-preview`, `gemini-3.1-flash-lite`, `gemini-3.1-flash-image`, etc.) → sent as API model names at **lib/ai/byok-vision-client.ts:302-304**. `gemini-3.1-pro-preview-customtools` not listed (app/api/margot/chat/route.ts:130). `gemini-pro` at lib/ai-provider.ts:440 is not on the models page. `gemini-2.0-flash` shut down 01/06/2026 (log-usage.ts:127, pricing only). Whether the API still answers these names was not probed (no key used).
- **OpenRouter (READ_PRIMARY, live /api/v1/models):** `deepseek/deepseek-chat` present (lib/ai-provider.ts:22,295,402; lib/workspace/provider-connections.ts:49). `deepseek/deepseek-v4` and `meta-llama/llama-4` are not live ids; they appear only in tests (lib/workspace/__tests__/openrouter-catalogue.test.ts:43-59).

## 5. Claude Code (2.1.305 → 2.1.306)

**Changes since installed (READ_PRIMARY, CHANGELOG.md):** 2.1.306 has two fixes only: `claude -p` in cloud sessions reporting "Not logged in", and an API error being replaced by "prompt is too long" plus an unneeded compaction in sessions with many MCP tools (relevant here: this Mac runs many MCP servers). npm `stable` tag is 2.1.304.

**Already installed and worth using (2.1.304/2.1.305, READ_PRIMARY):** `/auto-mode-setup`; mod `tool.check` answer `decider: "person"` (only a human dialog can approve) and `e.isReadOnly` on the event, both useful for hook-style release gates; `CLAUDE_CODE_RETRY_WATCHDOG_USAGE_LIMIT_RECHECK_MS` for unattended runs; fix for unchanged subagent worktrees not being cleaned up; `allowedMcpServers` behaviour change for `managed-mcp.json` stdio servers (use `deniedMcpServers` to keep one off).

**Recommended action:** take 2.1.306 when convenient (patch). Consider `decider: "person"` for founder-only gates. No skills/subagents/plugins feature changes since 2.1.305.

## 6. Codex CLI (0.163.0)

Installed = latest stable `rust-v0.163.0` (15/10/2026). Its notes (READ_PRIMARY): `/config` search, steer while responding, `/keymap` leader key, `/daemon` restart, parallel read-only tools incl. skill and memory lookups, Daybreak on by default for eligible accounts, network-proxy hardening, bundled guidance for GPT-6 family migration. Only 0.164.0-alpha.8 is newer. **Action:** none.

## 7. Vitest and Playwright

**Vitest 5 (READ_PRIMARY *(ws)*, migration guide):** needs Vite ≥ 6.4.0 (repo has 8.2.1) and Node ≥ 22.12.0 (conflicts with `engines` 20.x). Breaking items most likely to bite here: `clearMocks` default `true`; nested `vi.mock`/`vi.hoisted` throw; unawaited `resolves`/`rejects` fail the test; `toThrow("")` matches anything; `expect.poll` rejects on timeout; `test.sequential`/`describe.sequential` removed; `toHaveTextContent` strict equality; coverage include/exclude match project-relative paths; reports move to `.vitest/`; config not looked up from parent dirs; removed entrypoints `vitest/coverage`, `vitest/reporters`, etc. **Action:** stay on 4.1.12 (current on `V4` tag); plan v5 with the Node 22 move, run on a branch and expect test changes.

**Playwright (READ_PRIMARY):** installed 1.64.1 is latest. 1.64.0 added `page.webmcp`, custom video fps; 1.64.1 fixed a Chromium 155+ regression where a preflighted cross-origin redirect aborts when any route is registered. **Action:** none.

## Summary of recommended actions (priority order)

1. Fix live calls to models with a published shutdown date: lib/ai-provider.ts:378 `gpt-4-turbo-preview` (26/03/2026); lib/margot-image-gen.ts:17 `gemini-3.1-flash-image-preview` (25/06/2026). Then check names that are not listed model codes (API not probed): lib/ai/byok-vision-client.ts:302-304 `gemini-3.1-pro`/`gemini-3.1-flash`; lib/ai-provider.ts:440 `gemini-pro`; app/api/margot/chat/route.ts:130 `gemini-3.1-pro-preview-customtools`.
2. Resolve the mixed `ai` 6/7 install caused by `@ai-sdk/react` 4.x.
3. Plan Haiku 4.5 replacement; clean Sonnet 4.5 references before 30/11/2026.
4. Decide Node 20 vs 22 in `engines`; that one decision unblocks openai 7, AI SDK 7 and Vitest 5.
5. Patch bumps: @anthropic-ai/sdk 0.137.0, AI SDK v6-line patches, Claude Code 2.1.306.

## Not checked

- OpenAI models page (current status of `gpt-5.4`, `gpt-5.4-mini`, `gpt-5`, `gpt-4.1`): UNVERIFIED.
- Whether Gemini/OpenAI APIs still answer the flagged names (no live API call with a key).
- Which flagged code paths are reachable in production (feature flags, BYOK only, dead code).
- `modelRejectsSamplingParams` coverage of every 4.7+ ID; `useChat` behaviour with the nested `ai` v7.
- Full openai-node 7.x changelog after 7.0.0; full Anthropic SDK changelog between 0.135 and 0.136.
- Amazon Bedrock / Google Cloud Claude lifecycle dates (page says they differ).
- `mobile/` app separately (only grep hits recorded); vendored docs/tooling/vendor-opensrc ignored.
- Pages read via WebFetch *(ws)* were summarised by a smaller model; quotes there are near-verbatim, not byte-verified.
- No search snippets were used, so no SNIPPET_ONLY claims.
