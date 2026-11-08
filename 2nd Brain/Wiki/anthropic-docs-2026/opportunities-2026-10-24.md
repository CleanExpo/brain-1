---
type: wiki
updated: 2026-10-24
sources: [https://platform.claude.com/docs/en/release-notes/overview, https://platform.claude.com/docs/en/about-claude/pricing, https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5, https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md]
---

# Claude features we are not yet using: ranked opportunities (2026-10-24)

Scope searched: `~/.claude/settings.json`, `~/.claude/CLAUDE.md`, `claude --version` (2.1.310), MEMORY.md, and non-test source in `/Users/phillmcgurk/Unite-Group/apps/web/src`, `/Users/phillmcgurk/Pi-Dev-Ops/app/server` and `swarm`, `/Users/phillmcgurk/CARSI/src` and `packages`. Test files, node_modules and worktree copies (`Pi-Dev-Ops/app/workspaces/*`) were excluded. One grep of Pi-Dev-Ops `app/server/config.py` was blocked by the secrets gate, so its line number is taken from an earlier printed excerpt. Anything not directly seen is marked UNVERIFIED. Context: [[api-release-notes]], [[claude-code-changelog]], [[models-and-pricing]].

What is already good: Claude Code runs the latest version, on Opus 5.5 at medium effort (`settings.json` model and `effortLevel`), auto mode is the default, `autoCompactWindow` is 400000, a PreModelSwitch hook exists, and many skills are set to name-only. Unite-Group already uses adaptive thinking (`lib/ai/router.ts:177`), citations, a batch helper (`lib/ai/features/batch.ts`) and a usage recorder. Pi-Dev-Ops already uses `output_config.effort` low for PII classification (`swarm/pii_classify.py:162`).

## Top 5

### 1. Move API calls off the 4.x/early-5 models, starting with Haiku 4.5 to Haiku 5.5
- Feature: Claude Haiku 5.5, 2026-10-07, $0.10/$0.50 per MTok for prompts under 100k (Haiku 4.5 is $1/$5). https://www.anthropic.com/claude-haiku-5-5
- Today: Haiku 4.5 is the pinned small model: Unite-Group `apps/web/src/lib/anthropic/models.ts:30-31` (33 call-site references), Pi-Dev-Ops `app/server/model_registry.py:32` and `swarm/pii_classify.py:191`, CARSI `packages/news-worker/src/aiProcessor.ts:64`. Opus is still 4.8 in Unite-Group (`models.ts:20-21`); Pi-Dev-Ops pins Opus 5 and Sonnet 5 (`model_registry.py:30-31`). Opus 5.5 and Sonnet 5.5 are not found in any of these repos.
- Benefit: roughly 10 times cheaper on the cheap, high-volume jobs (classification, news processing, PII), Opus 5.5 is about 20% cheaper than Opus 5 and near Fable 5.1 quality, Sonnet 5.5 cache reads are half the price of Sonnet 5.
- Effort: M. Haiku 5.5 rejects `temperature`, `top_p`, `top_k`, prefill and manual `budget_tokens` (400 errors), and `models.ts:28-29` says temperature is accepted on Haiku, so every Haiku call site must be checked first.
- Change: edit the one constants file per repo (`models.ts`, `model_registry.py`, CARSI `src/ai/model-registry/index.ts:40-56`), add the new IDs to Unite-Group `lib/ai/pricing.ts:63-74` (no 5.5 or Fable 5.1 entries today, so cost tracking would miss them), run each repo's tests, roll Haiku first, then Sonnet 5.5, then Opus 5.5.

### 2. Remove forced tool choice before upgrading (it breaks on every 5.5 model)
- Feature: Opus 5.5 / Sonnet 5.5 / Fable 5.1 return 400 for `tool_choice` of type `tool` or `any`; use `auto` plus strict tool use or structured outputs. 2026-09-22 and 2026-09-28 release notes.
- Today: Unite-Group forces a tool at `apps/web/src/lib/ai/router.ts:191` (all structured-output capabilities) and `lib/campaigns/copy-generator.ts:71`. Other tool_choice uses in `router.ts:407` and `features/batch.ts:19-77` not inspected (UNVERIFIED).
- Benefit: reliability. Without this change, step 1 breaks structured output across Unite-Group the moment the model ID changes.
- Effort: S to M.
- Change: set `tool_choice: {type:'auto'}`, add `strict: true` to the generated tool schema in `router.ts` near line 186-191 and in `copy-generator.ts`, say in the prompt when to call the tool, then add a test that the request contains no `any`/`tool` choice.

### 3. Prompt caching is almost off, and cache reads are now 5% of input price
- Feature: cache reads cost 0.05x on Opus 5.5 / Sonnet 5.5 (Sonnet cut to $0.10 on 2026-10-07), 0.025x on Fable 5.1; cache diagnostics out of beta 2026-09-23. https://platform.claude.com/docs/en/about-claude/pricing
- Today: Unite-Group has no `cache_control` in non-test source (grep of `apps/web/src`, 0 hits); `lib/ai/router.ts:308-318` only records cache tokens. Pi-Dev-Ops has one `cache_control` site (`app/server/agents/board_meeting.py:603`) and a global switch `ENABLE_PROMPT_CACHING_1H` that defaults off (`app/server/config.py` around line 302). The shared `messages.create` calls in `session_evaluator`, `pi_seo_monitor.py:566`, `routes/delegate.py:120`, `swarm/pii_classify.py:158` show no cache_control (UNVERIFIED for the first and third as only the call line was read).
- Benefit: repeated system prompts and board/coach/briefing prompts re-read at about one twentieth of the price and faster.
- Effort: M.
- Change: in Unite-Group `router.ts` build `system` as a block list with `cache_control: {type:'ephemeral'}` on the static capability prompt (keep per-call data after it); in Pi-Dev-Ops turn on `ENABLE_PROMPT_CACHING_1H=1` in Railway after checking cost; add the `diagnostics` object to a few requests to see why any miss happens. Measure cache_read tokens in `usage-recorder` before and after.

### 4. Claude Code: install the missing cost and safety settings
- Features: `fallbackModel` (2.1.166, 2026-06-06); `/skill-doctor` (2.1.261, 09-04); `/doctor prompt-audit` (2.1.283, 09-25); `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL` (2.1.296, 10-09); Agent tool `effort` (2.1.292, 10-06); `maxEffortLevel` (2.1.267, 09-09); `/claude-api cost-optimize` (2.1.247, 08-26); `onFailure: "block"` on hooks (2.1.295, 10-08); idle compaction (2.1.299, 10-14, on by default in terminal, UNVERIFIED whether it applies here).
- Today: `settings.json` has no `fallbackModel` (0 matches), no `env` block, no `maxEffortLevel`; `modelSettings` only sets Opus 5.5 effort medium. MEMORY.md records that a session starts at about 113K tokens with 349 skill dirs and that 8 sessions are 36% of spend. Whether `/skill-doctor` or `prompt-audit` was ever run: not found in the scope searched (UNVERIFIED).
- Benefit: fewer stalls when a model is overloaded, lower start-up context, cheaper sub-agents and workflows, hooks that fail closed.
- Effort: S.
- Change (the lead applies; I changed nothing): run `/skill-doctor` and `/doctor prompt-audit` and prune what they list; add `"fallbackModel": ["claude-sonnet-5-5"]` and `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL=claude-sonnet-5-5` (or Haiku 5.5) in `~/.claude/settings.json`; set `onFailure: "block"` on the safety hooks (`cloud_secrets_gate`, release gate) so a crashed hook cannot silently allow. Needs the founder's Bash permission rule per the CLAUDE.md hook-install rule.

### 5. Batch API for work that can wait (50% off, stacks with caching)
- Feature: Message Batches, 50% discount, up to 300k output with a beta header on 5.x models. https://platform.claude.com/docs/en/build-with-claude/batch-processing
- Today: Unite-Group has a batch helper (`apps/web/src/lib/ai/features/batch.ts`); how many capabilities use it is not verified (UNVERIFIED). Pi-Dev-Ops `app/server` and `swarm`: no batch calls found. Nightly or non-interactive jobs run synchronously: `lib/ceo-board/daily-briefing.ts:142`, `lib/campaigns/seo-enricher.ts:138`, `swarm/meta_curator.py:393`, `app/server/agents/pi_seo_monitor.py:566`.
- Benefit: half price on jobs nobody is waiting for.
- Effort: M.
- Change: route those four through the batch path with a poll step (Unite-Group already has `pollBatchUntilDone`); keep interactive routes synchronous.

## Further items

6. Sonnet 4.5 retires 2026-11-30 and Opus 4.5 not before 2026-11-24 (https://platform.claude.com/docs/en/about-claude/model-deprecations). Today only a CARSI doc comment (`src/lib/tools/index.ts:437`) and tests reference them; no live production call found in the scope. Haiku 4.5's earlier "not sooner than 2026-10-15" date has already passed. S: re-grep after step 1 and keep it in the model-ID check.
7. SDK majors on 2026-10-21 (https://platform.claude.com/docs/en/api/migration-2026-10-21): Unite-Group `@anthropic-ai/sdk` is `^0.123.0`; another repo pins `^0.24.0` (which file is which: UNVERIFIED). TypeScript SDK 1.0.0 and Python 2.0.0 have breaking changes. M. Do after step 1 using `/claude-api api-version` in Claude Code.
8. API credits now included with Max and Team plans (2026-10-07, https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers). Possible free budget for the metered lanes. S, but a spend or account decision, so founder-gated; the claim steps were not read.
9. Server-side fallback `fallbacks: "default"` (beta, 2026-07-24). Pi-Dev-Ops already passes a fallback via `extra_body` at `swarm/pii_classify.py:152` (path through OpenRouter is UNVERIFIED); Unite-Group has none. Matters because Fable 5.1 / Opus 5.5 safety classifiers can refuse benign cyber-like coding requests. M.
10. Claude apps gateway spend limits and OpenTelemetry export (2.1.284, API 2026-10-14) for per-developer and per-session cost visibility. Not found in scope. M.
11. Managed Agents: scheduled deployments, session budgets, `auto` permission policy, dynamic workflows, `ant apply` (2026-06 to 2026-10). Wiki has only the July overview (see [[claude-managed-agents-overview-2026-07-15-ingest]]); no use in the three repos found by `grep` for managed-agents (not run exhaustively). `ant` CLI is not installed (`which ant`). L, and a strategy decision; evaluate against Pi-Dev-Ops' own runner before committing.
12. Compaction on demand (2026-09-14) and per-message effort (2026-09-01) for long agent sessions in Pi-Dev-Ops. Not found. L; only if long-running API sessions (not Claude Code) become common.
13. Cross-session `SendMessage` (2.1.224) and `claude agents` background sessions to replace some of the file-based lane claims (`LANE-CLAIMS.md` in MEMORY.md). Not verified how the lanes work today. M, UNVERIFIED benefit.
14. From the source-control article ([[source-control-redesign]]): give agents sparse access and use API queries for history. We already use worktrees; consider `gh api` over clones in scripts. S, low value.
15. Memory tool and tool search on the API: Unite-Group has `lib/ai/features/memory-store.ts` but whether it uses Anthropic's memory tool or its own store is UNVERIFIED; tool search appears in 37 Pi-Dev-Ops files, mostly not API calls (UNVERIFIED).

## Caveats

Greps counted file matches broadly (many hits were tests, docs or worktree copies); only the call sites listed above were read. Price and model facts come from the live Anthropic pages fetched on 2026-10-24; the Claude Code changelog shows Sonnet 5.5 cache reads at $0.20, the API notes and pricing page show $0.10 after the 2026-10-07 cut (the pricing page is taken as current).
