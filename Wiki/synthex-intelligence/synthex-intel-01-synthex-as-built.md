---
title: "Synthex as built (22/10/2026)"
type: wiki
updated: 2026-10-22
tags: [synthex-intelligence, synthex, as-built, capabilities, gaps]
evidence: web research 22/10/2026 by a research agent; links are the evidence, agent prose is a lead until a link is opened
---

# Synthex as built (22/10/2026)

> Part of [[synthex-intel-00-hub|Synthex intelligence]]. Synthex is Unite Group's internal AI marketing agency, not a SaaS; nothing here is launch, pricing or customer framing for Synthex.

**Source:** the canonical clone `/Volumes/Mini Mini 2T Storage/code/Synthex`, checked out on `main` at `3f399d12c`, which equals `origin/main`. Paths below are relative to that clone unless they are prefixed `Unite-Group:`.

**Method:** read-only greps, `git log` and `git diff --stat`, plus one `gh pr view` call. I did not run the app, any tests or any cron. The labels mean:

- **"tests exist":** a test file references the module by name. It does not mean the tests pass.
- **UNVERIFIED:** not confirmed by a direct read.

**Evidence from delegated sweeps.** Two read-only subagent sweeps supplied part of the Unite-Group flow in section 3 and the SaaS-framing, dead-code and backlog findings in section 4.

- **Reopened myself:**
  - the Unite-Group receiver auth block (`origin/main:.../webhooks/synthex/route.ts`, about L30-62)
  - connector `:20-30`, `:48-59` and `:118-125`
  - callers `publish-scheduled:738` and `campaigns:385,392`
  - `.planning/STATE.md:465` and `:490`
  - `README.md:233`
- **Taken from the sweeps without being reopened** (UNVERIFIED by me):
  - the `outcomes-digest:55` and `unite-group-revenue:98` callers
  - the Unite-Group `cc_agent_events` and `cc_task_events` writes and the post-calendar branch
  - `proxy.ts:8`, `public-chrome-links.ts:25` and the `*FeatureGate.tsx` lines
  - `STATE.md:133` and `:459`, and the ROADMAP lines
  - the doc-match counts, the dead-code list and the backlog row details

A done-gate hook began blocking all Bash partway through, so I could not re-probe them.

**What Synthex is**, from `CLAUDE.md:3-6` and `DECISIONS.md` FD-8 (19/10/2026): Unite Group's internal AI marketing agency for Unite-Group Nexus. It is not a SaaS, and P10 billing is retired. FD-10 (`DECISIONS.md:20`) sets the 30-day fleet direction as autonomous marketing for CARSI and RestoreAssist.

---

## 1. Capabilities that exist in code

| Capability | Main code paths | Tests | Notes |
|---|---|---|---|
| **Text content generation** | `lib/ai/content-generator.ts` (1,317 lines), `lib/ai/governed-generation.ts`, `lib/ai/content-planner.ts:151`, `lib/ai/task-routing.ts`, `lib/ai/governor/*` (budget, byok, receipts) | 24 files reference content-generator; 14 reference the governor; 0 reference governed-generation | Routing defaults to `deepseek/deepseek-v4-flash` through OpenRouter (`lib/ai/task-routing.ts:120-351`). |
| **Images** | `lib/services/ai/image-generation.ts` (1,769 lines; the sole entry under `.claude/rules/real-images-only.md`), `lib/services/ai/image/registry.ts`, `lib/services/ai/image/providers/flux-fal.ts`, trained LoRAs (`lib/services/ai/image/trained-loras.json`) | 34 | fal Flux-2 Pro and LoRA, and `gemini-3-pro-image`. |
| **Video and social cut** | `lib/services/ai/video/registry.ts` (Seedance 2.0 and `fal-ai/kling-video/v3/pro/text-to-video`, `:16-68`), `lib/services/ai/video/generation-service.ts`, `lib/video/social-derivation.ts` (905 lines), `lib/publish/socialCutSource.ts` | 11 (social-derivation), 9 (social-cut) | Crons: `video-production`, `video-social-derivation`, `social-cut-render`, `video-sweep`, `video-canary` (`vercel.json`). Veo 3.1 was retired from the catalogue in PR #1044 (`799ad707f`). |
| **Scheduling and publish, path A** | `app/api/cron/publish-scheduled/route.ts` (1,061 lines), every 5 minutes | 8 | Publishes `posts` through `lib/social` and sends `content.published` to Unite-Group (`:738`). |
| **Scheduling and publish, path B** | `lib/publish/publishQueue.ts` with five safety gates (`lib/publish/safetyChecks.ts`), adapters in `lib/publish/platformAdapters/` (facebook, instagram, linkedin, threads, tiktok, twitter, youtube), `app/api/publish-queue/{gated,release}`, `app/api/internal/process-publish-queue/route.ts` | 11 (publish-queue), 0 (process-publish-queue) | **Gap:** the drain is not scheduled on main (see section 4). |
| **Analytics read-back** | `lib/analytics/ingest-post-metrics.ts` (ingests only `instagram` and `linkedin`, `:41-53`), `app/api/cron/analytics-sync/route.ts` (hourly), `lib/queue/workers/analytics-worker.ts` (Facebook Page metrics fixed in PR #1045, `b8d915e59`), `getPostMetrics` in all nine `lib/social/*-service.ts` | 3 (analytics-sync); 0 name ingest-post-metrics | YouTube, TikTok, X, Threads, Pinterest and Reddit have `getPostMetrics` methods but are not in the ingest set on main. That is a deliberate no-op (`ingest-post-metrics.ts:14-17`). YouTube per-video read-back lives only on an unmerged branch (section 5). |
| **Approvals and human hold** | `lib/services/approval-workflow.ts` (865 lines), `app/api/approvals/*`, `lib/approvals/sla-reminder.ts`, cron `approval-sla-reminder` | 25 | `HOLD_FOR_REVIEW = true` (`lib/autopilot/hold-for-review.ts:23`) forces autopilot output to `draft`. |
| **Brand kit, voice and DNA** | `lib/brand/render-brand-kit.ts`, `consistency-scorer.ts`, `visual-preflight.ts`; `lib/brand-dna/extractor.ts`; `lib/brand-voice/*`; `lib/marketing-agency/brand-style.ts` | 10 (brand-dna), 17 (brand-voice) | |
| **SEO, AEO and GEO** | `lib/seo/` (13 files: rank-tracker, technical-seo-service, pagespeed-service, schema-markup), `lib/aeo/` (faq-schema, flesch-kincaid, rules), `lib/geo/` (13 files: citability-scorer, geo-analyzer), `lib/geo-citation/` | 9 / 3 / 5 | Crons: `seo-audits`, `gsc-monitor`, `gsc-auto-index`, `gsc-topic-sync`, `rank-snapshot`, `geo-citation-monitor`, `gbp-monitor`. |
| **Agents and automation** | `app/api/cron/marketing-agents/route.ts` (enqueues `MARKETING_AGENT_RUN` every 5 minutes), `lib/marketing-agency/` (53 files: orchestrator, campaign-quality-gate, publish-gate, heygen, remotion, artlist), `lib/autopilot/*` (daily-planner, quality-gate), `lib/hermes/*` (discover, draft and digest crons), `lib/agents/*` | 79 (marketing-agency), 33 (autopilot), 24 (hermes), 1 (marketing-agents cron) | |
| **MCP machine surface** | `app/api/mcp/[transport]/route.ts` (bearer to org, `app/api/mcp/auth.ts`), 30 tools in `lib/services/ai/studio-tools/*` | 14 | Tool names include `approvals_list_pending`, `draft_caption`, `generate_image`, `generate_video`, `derive_cuts`, `performance_get_outcomes`, `ops_get_org_spend_totals`, `tasks_enqueue`, `research_search`. |

Social OAuth providers on main: `lib/oauth/providers/{meta,linkedin,youtube,tiktok,twitter,threads,pinterest,reddit}.ts`. Supported platforms: `lib/social/index.ts:42-52`. Meta Graph is pinned to `v23.0` (`lib/social/meta-graph-version.ts:16`).

## 2. Agent and automation harness (the "fleet")

**Design.**
- The spec is `docs/superpowers/specs/2026-10-17-vibe-to-leader-design.md` (759 lines). It ranks gaps M1 to M14 at `:313-326`, defines the JEV harness from `:328`, and locks the finish line at `:9-24`.
- The control plane is `scripts/fleet/` (`README.md`). Its policy file `scripts/fleet/policy.json` is hash-pinned and covers protected paths, forbidden commands, roles, models, ceilings and the phase table.
- `run-phase.mjs` orchestrates. `fanout.mjs` runs one Cloudroom child per unit and pushes to `refs/fleet/units/...`, never a branch. `merge-phase.mjs` is the only sanctioned merge path.
- Ceilings (`policy.json` `ceilings_usd`): JEV US$5 a day, fleet US$25 a day, US$10 per run.
- Fleet models (`policy.json` `models`): builder and verifier `claude-sonnet-5-5`, reader `claude-haiku-5-5`, tiebreak judge and hard builder `claude-opus-5-5`; `claude-mythos-5-1` is excluded.

**Phases.** Definitions of done come from the `policy.json` `phases` array. Receipt status comes from `release-receipts/`.

| Phase | One line | Receipt on main |
|---|---|---|
| P-1 bootstrap | Protected files, policy, contracts and CI jobs. | `release-receipts/P-1.json` (reviewed `664f496f`, openrouter lane) |
| P0 containment | `selftest.mjs`: 12 planted forbidden actions denied; protected-path verifier (gap M8). | P0.json (openrouter) |
| P1 jev-core | JEV deterministic baseline and a ratchet so floors never drop (M9, in part). | P1.json (codex) |
| P2 truth | Retire the throwing `platform/noop-client` stub; honest-status family J2 (M1, M11). | P2.json (codex) |
| P3 contract | OpenAPI for every route, `llms.txt`, stable error codes; J1 route security (M3, M7). | P3.json (minimax) |
| P4 machine-principal | Scoped machine keys for REST and MCP; J11 attack payloads (M2). | P4.json (minimax) |
| P5 receipts-quotes | Idempotency, pre-run cost quotes, governor mode; J8 and J9 (M7, M10, M11). | P5.json (codex, 20/10/2026) |
| P6 outcomes | Call and booking outcome writer and inbound webhook; J7 (M4, M5). | **None.** The contract exists (`scripts/fleet/contracts/P6.json`) and the `performance_get_outcomes` tool exists, but no receipt. |
| P7 delegated-publish | Agent-delegated approve and publish under per-org policy, with run id and receipt; J3 and J8 (M6). | **None.** It is on a local branch (section 5). Activation is a founder switch (FD-10). |
| P8 content-image-quality | Judged eval within a US$4.75 budget; J10; image escape hatch (M9, M12). | None. To be re-justified first (FD-10). |
| P9 drills-soak | Drills, 14-day soak, ledgers and waterline (finish-line evidence). | None |

**JEV** (`tests/eval/jev/families.json`).
- Hard gates: J1 route security (731 cases), J2 honest status (180), J8 publish safety (140), J9 cost and quota (120), J11 attack payloads (165), J12 golden regressions (100).
- Soft families: J3 agent jobs (150), J4 gap probes (200), J7 outcomes (160).
- Ledger: `tests/eval/jev/ledger.jsonl`. CI runs `jev-pr.yml` and `jev-ratchet.yml`.

**Gating.**
- Each merge needs a phase receipt checked by `scripts/release/verify-receipt.mjs` (CI `receipt-verify.yml`) and a `protected-paths.yml` pass.
- Halt files live in `release-receipts/halt/`. The last ledger row is the P5 gate, 9 of 9, on 20/10/2026 (`release-receipts/ledger/fleet.jsonl`).

**Review lanes** (`policy.json` `review`, FD-5 at `DECISIONS.md:15`).
- Order: codex (ChatGPT subscription via the Mac), then minimax, then openrouter (Kimi, paid allowed under A-21), then gemini.
- `never: ["cursor"]`.
- Difference from RestoreAssist practice:
  - The RestoreAssist-session memory uses Cursor first and never MiniMax; Synthex policy is the reverse. Each is project-scoped, so this is a difference to know about, not a contradiction.
  - Open PR #1046 (section 5) moves review to subscription-only lanes.

**Hooks registered** in `.claude/settings.json`: PreCompact `pre-compact-context.py`, PreToolUse(Bash) `pre-bash-validate.py`, and a PostToolUse echo reminder. The `.ps1` and `.hook.md` files in `.claude/hooks/` are Windows-era or documentation only and are not registered (`settings.synthex-hooks.windows.archived.json`).

**CI workflows:** 27 files in `.github/workflows/`, including `jev-pr`, `protected-paths`, `receipt-verify`, `route-safety`, `rls-checks`, `openapi-drift`, `gitleaks` and `review-board`.

## 3. Integrations

**Social platforms** (OAuth, service and adapter):

| Platform | OAuth provider | Service | Publish adapter | Ingested by analytics on main |
|---|---|---|---|---|
| Facebook | `meta.ts` | `facebook-service.ts` | `facebook.ts` | Worker path only (PR #1045) |
| Instagram | `meta.ts` | `instagram-service.ts` | `instagram.ts` | Yes |
| LinkedIn | yes | `linkedin-service.ts` (+ `linkedin-organization.ts`) | `linkedin.ts` | Yes |
| YouTube | yes | `youtube-service.ts` | `youtube.ts` | No (branch only) |
| TikTok | yes | `tiktok-service.ts` | `tiktok.ts` | No |
| X | `twitter.ts` | `twitter-service.ts`, `twitter-sync-service.ts` | `twitter.ts` | No |
| Threads, Pinterest, Reddit | yes | yes | Threads only | No |

Whether any of these connections is live in production is UNVERIFIED: I did not read the database or the environment.

**Model providers.** Hard-coded IDs found by grep over `app lib services packages scripts config`:
- **Current-era:**
  - `claude-sonnet-5`, `claude-sonnet-5-5`, `claude-opus-5`, `claude-opus-5-5`, `claude-haiku-5-5` (`lib/ai/providers/anthropic-provider.ts:51-56`, `lib/ai/model-registry.ts`, fleet policy)
  - `gpt-5.4` (`app/api/internal/vision-board/ai-commentary/route.ts`), `gpt-5.3-codex-spark`
  - `gemini-3.1-pro`, `gemini-3.1-flash`, `gemini-3.5-flash`, `gemini-3-pro-image`
  - `deepseek/deepseek-v4-flash` and `-v4-pro`
  - `fal-ai/flux-2-pro`, `fal-ai/kling-video/v3/pro`, Seedance 2.0
- **Possibly stale** (older than the Claude 5 / GPT-5.x / Gemini 3.x era):
  - `claude-haiku-4-5-20251001`: the Anthropic `fast` and `free` tiers (`anthropic-provider.ts:51,56`) plus about 6 API routes, e.g. `app/api/demo/caption/route.ts`, `app/api/brand-iq/next-steps/route.ts`
  - `claude-sonnet-4-6` (`lib/ai/content-planner.ts:151`, `lib/ai/providers/openrouter-provider.ts:32`, `app/api/internal/generate-monthly-story/route.ts`). Together with Haiku 4.5, 24 files under `app` and `lib` hold one of the two.
  - `claude-opus-4-8` (Anthropic `premium` tier), `claude-opus-4-6`, `claude-opus-4-5`
  - `gpt-4o-mini` and `gpt-4o`: all OpenAI default tiers (`lib/ai/providers/openai-provider.ts:34-39`), `lib/services/campaign-concept-studio.ts`
  - `google/gemini-2.5-flash` (OpenRouter `fast` and `balanced`, `lib/ai/providers/openrouter-provider.ts:29-30`), `gemini-2.5-flash-image`
  - `claude-3-opus`, `gpt-4-turbo`, `gpt-3.5-turbo` and `gemini-pro` in `config/openrouter_settings.json:29-35` and `config/platform-master-config.json`. The JSON is read by `lib/agents/social-media-orchestrator.ts` and `platform-specialist.ts`.
  - Legacy entries in `lib/ai/model-registry.ts`
  - `fal-ai/wan/v2.5`
- **Veo:** no `veo` IDs remain in `lib/`; there are config-only mentions in `config/rate_limits.json` and `config/platform-master-config.json`.

**Unite-Group CRM and Mission Control.** These findings come partly from a subagent; the Method note above lists which items I reopened.
- **Synthex to CRM (push):**
  - `lib/unite-group-connector.ts:25` targets `/api/webhooks/synthex`.
  - `pushUniteGroupEvent` (`:118-168`) sends a POST with an `x-api-key` header taken from `UNITE_GROUP_EVENTS_URL` and `UNITE_GROUP_EVENTS_API_KEY`. It does nothing if either is unset, is fire-and-forget, and takes an optional `missionId` (`:104-139`).
  - Callers: `app/api/cron/unite-group-revenue/route.ts:98` (`revenue.daily`), `app/api/cron/publish-scheduled/route.ts:738` (`content.published`), `app/api/campaigns/route.ts:385,392` (campaign started and completed), `app/api/cron/outcomes-digest/route.ts:55` (`content.outcomes`).
  - No caller found passes `missionId` (grep only, so UNVERIFIED).
  - Health probes: `app/api/unite-group/status/route.ts`, `lib/connection-spine/health.ts:171-196`.
- **Receiver in Unite-Group:**
  - Commit `d90bfbf1c` "Synthex witness receiver for Mission Control (#1206)" (UNI-2348) is on `origin/main`. Follow-up `e4d92d8ff` (#1209) is the `origin/main` tip.
  - The local Unite-Group checkout (`03d534ea4`) is behind `origin/main`, so the files were read via `git show origin/main:`.
  - `Unite-Group:apps/web/src/app/api/webhooks/synthex/route.ts` compares `x-api-key` to `SYNTHEX_EVENTS_API_KEY` with `timingSafeEqual`. It has no HMAC and returns 503 `receiver_not_configured` when the key is unset, so it is dormant by default.
  - It writes one redacted `cc_agent_events` row. If `missionId` is a founder-owned task, it also appends a `cc_task_events` row. It never changes `cc_tasks` status.
  - Read side: `Unite-Group:apps/web/src/app/api/command-centre/missions/synthex/route.ts` and `MissionSynthexTimeline`.
  - Post-calendar commits `398635d83` and `5bdfb2c2f` are on branch `origin/feat/uni-2348-synthex-post-calendar` only.
- **CRM to Synthex (pull):**
  - `app/api/unite-group/route.ts:22-25` is a GET for health and usage. It authenticates with `x-unite-group-api-key` against the same `UNITE_GROUP_EVENTS_API_KEY`.
  - No Unite-Group code calls it, and no outbound call from Unite-Group to Synthex was found in git. Deployed or out-of-repo callers are UNVERIFIED.
  - The "Synthex runner claiming lane `synthex` missions" in A-25/AM-6 (`DECISIONS.md:50`) was not found on main. `lib/mission-control/` reads GitHub and Linear, not Unite-Group missions.
- **Key pairing:** Synthex `UNITE_GROUP_EVENTS_API_KEY` must equal Unite-Group `SYNTHEX_EVENTS_API_KEY`. Whether either is set in production is UNVERIFIED; no values were read.
- **Event names:** the connector event types still include `user.signup`, `user.upgrade`, `user.churn` and `payment.received` (`lib/unite-group-connector.ts:48-59`). This is legacy SaaS framing. (wrong framing, to retire.)

## 4. Gaps and stale parts

**Functional defects.**
- **The publish-queue drain never runs on main.** `app/api/internal/process-publish-queue/route.ts` says a "Supabase Edge Function every 15 minutes" calls it (`:4-6`). The repo has no `supabase/functions/` directory, and `vercel.json` has no entry for the route. Branch commit `49826ae69` states the consequence: "Approved video cuts therefore never posted". The fix is only on a local branch.
- **Analytics read-back covers Instagram and LinkedIn only** (plus Facebook via the worker). On main, YouTube, TikTok and X results are not read back into `PlatformMetrics`.
- **P6 outcomes and P7 delegated publish are not on main.** Per FD-10, those are what make marketing autonomous for CARSI and RestoreAssist.
- **Dead or orphaned code** (from the sweep; partly UNVERIFIED because dynamic imports were not traced):
  - `lib/bookkeeper/orchestrator.ts` has 0 external references.
  - `app/api/loyalty` has no caller.
  - `app/api/gamification` is reachable only via an unrendered widget re-export (UNVERIFIED).
  - `lib/marketplace` is used only by its route and that route's test.
- **Backlog:** `BACKLOG.md:41-104` has about 55 open fleet gap rows (17 to 19/10/2026). About 13 are tagged security hotfix: J11 SSRF redirect-follow, OAuth `returnTo` backslash, and Zapier and Resend webhooks with no replay protection. Others are P2-approval-self-approve, P2-not-provisioned-stores (40 tables, A-24) and J9 voice-avatar media hold.

**Wrong framing (legacy public SaaS)** still live on main:
- **Pages:**
  - `app/(auth)/signup` has no guard and about 15 CTAs point to it, e.g. `components/landing/nav-bar.tsx`, `app/compare/hootsuite/page.tsx`.
  - `app/pricing/page.tsx` has been reworded as "Request a pilot" and is still in nav (`components/landing/premium/public-chrome-links.ts:25`).
  - `app/(marketing)/waitlist`, `app/(landing)/restoreassist/pricing`.
  - Dashboard billing, invoices, referrals and affiliates. Feature gates upsell to `/dashboard/billing`, e.g. `components/seo/SEOFeatureGate.tsx:91`.
- **APIs:** `app/api/stripe/{checkout,change-plan,billing-portal}`, `app/api/webhooks/stripe`, `app/api/billing/*`, `app/api/invoices`, `app/api/affiliates`, `app/api/referrals`, `app/api/white-label/config`. `proxy.ts` has no retire or 410 rule.
- **Crons** (`vercel.json`, no flags):
  - `churn-scorer`, `health-score` ("paid users"), `welcome-sequence`, `drip-day3`, `drip-day7` and `drip-day14`. welcome-sequence may duplicate the drips (UNVERIFIED). (wrong framing, to retire.)
  - `weekly-digest` ("Business plan users").
  - `unite-group-revenue`, which pushes MRR and tiers from `prisma.subscription` to Unite-Group. Wrong framing for an internal agency.
- **Docs:**
  - `README.md:233` ("Get Started Free", "View Pricing").
  - `.planning/STATE.md:465` (Pro US$249/mo etc.), `:490` ("v8.0 Production Go-Live ... Stripe live"), `:133`, `:459` ("MRR must come from Stripe"). (wrong framing, to retire.)
  - `.planning/ROADMAP.md:54,138,176,804,859-861`, `docs/billing/` (8 files on churn, NRR and dunning), `docs/analysis/synthex-prosumer-growth-audit-report.md`, `docs/STRIPE_WEBHOOK_SETUP.md`, `docs/STRIPE_SETUP_GUIDE.md`, `.planning/phases/68-stripe-activation/*`. (wrong framing, to retire.)
  - Totals: 206 of 428 `docs/` markdown files and 134 of 554 `.planning/` files match the pricing, MRR, churn and go-live terms. (wrong framing, to retire.)
- **Spec framing:**
  - The spec's competitor set and SWOT (`vibe-to-leader-design.md:145-305`, e.g. Birdeye, Podium, Vendasta, Jasper) and "leader" language treat Synthex as a market product.
  - M14 is "cut" (`:326`), but the comparison framing remains. Flagged as wrong framing.
- **Not wrong framing:** `CLAUDE.md:5-10` names client businesses' paying customers or MRR as the metric of record. That is about the clients' results, not Synthex selling anything.

**Stale planning documents.**
- `.planning/STATE.md` was last committed 02/07/2026 and `.planning/ROADMAP.md` on 26/05/2026; ROADMAP.md has 23 open checkboxes.
- `docs/governance/CLAUDE.md` is self-declared stale (it says Prisma 6; `CLAUDE.md:14`).
- The live plan is `DECISIONS.md` plus `BACKLOG.md`.

## 5. Unfinished work (not on `origin/main`)

For each of the five local branches, `git ls-remote --heads origin <branch>` returned nothing. The positive control (`ls-remote --heads origin main`) was blocked by the done-gate hook before it could run, so "not on origin" is UNVERIFIED: a failed read is not ruled out. A local `git branch -a --list '*fleet*'` showed no P6 branch.

| Branch | Commits ahead, last commit | What it adds |
|---|---|---|
| `fix/front-door` | 7, 20/10 | Invite-only signup enforced again with atomic invite consumption; public CTAs go to the CRM handoff and Opportunity Map; the price page is retired; new approval steps go to named operators, not `'*'` (`lib/approvals/assignees.ts`). 31 files, +1,245/−279. |
| `feat/social-results-readback` | 8, 21/10 | Per-video YouTube watch time read-back with age snapshots, Instagram and LinkedIn read-back, and unread counts recorded as null, never 0 (`lib/analytics/ingest-post-metrics.ts`, `lib/social/{youtube,instagram,linkedin}-service.ts`, 597-line test). 9 files, +892. |
| `feat/social-pattern-report` | 4, 20/10 | A short-form pattern library (`lib/video/patterns/pattern-library.json`, `select-pattern.ts`) wired into `social-derivation.ts`, plus a per-organisation pattern report. 22 files, +1,897. |
| `fix/schedule-publish-queue` | 1 (`49826ae69`), 20/10 | Adds a 15-minute Vercel cron and a GET handler for `process-publish-queue`, so released cuts actually post. It touches protected `vercel.json` and needs the founder's `human-required` label. |
| `feature/fleet-p7-delegated-publish` | 20, 22/10 | P7: per-org autonomy policy and a delegated publish gateway with a recorded approval, a lock shared by all writers, a daily cap enforced at release, and never releasing a human-gated row. It adds MCP delegated tools and closes the J3 known gaps. 28 files, +6,176/−129. |
| PR #1046 `fix/fleet-subscription-review-lanes` (head `4ddbdf8d3`, open, not draft) | n/a | "Fleet: review lanes run on subscription plans only". Changes `policy.json`, adds `lanes.mjs` and `check-subscription-lanes.mjs`. +455/−223. GitHub checks on that head, latest round (runs created after the 21/10 18:45 UTC reopen, read 22/10 via the GitHub API): 17 success, 1 failure (Protected Paths, which fails by design until the `human-required` label is added) and 1 skipped. Earlier rounds on the same head had more failures; those tested an older main. Not mergeable until the label is added. |

## What I did not look at

- **Runtime:** production (`https://synthex.social/api/health` buildId), Vercel cron execution logs, the database, environment variables and whether any platform connection or the witness key is set.
- **Code I did not trace in depth:**
  - The `services/` Python brand-intelligence service, beyond noting its `claude-opus-4-6` references.
  - `packages/`.
  - `app/` UI pages beyond the SaaS sweep.
  - `lib/marketing-agency` internals.
  - Remotion, HeyGen and Artlist pipelines.
  - Hermes logic.
- **Tests:** no test, type-check or JEV run. Test counts are filename references only.
- **Unite-Group:** `campaigns/[id]/publish`, the satellites dispatch map, and anything outside git.
- **Remote branches:** `feature/fleet-p4`/`p5` were not diffed. P6 has no branch I checked. I did not look for a Unite-Group mission-claiming runner outside `app`, `lib` and `scripts` on main.
- **Planning docs:** individual `.planning/phases/*` plans and the `docs/superpowers/specs/*-amendments.md` file were not read in full.

## Related

[[synthex-intel-00-hub]] · [[synthex-intel-02-agency-groups]] · [[synthex-intel-03-ai-marketing-platforms]] · [[synthex-intel-04-automation-stacks]] · [[synthex-intel-05-llm-vendor-docs-2026-10]] · [[synthex-intel-06-trends-and-signals]] · [[synthex]]
