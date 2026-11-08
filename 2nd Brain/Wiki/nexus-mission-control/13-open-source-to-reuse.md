---
type: research
name: Open source to reuse for a connected Mission Control
description: Permissively licensed open-source code (with file paths) that already solves the five Mission Control connection gaps — live agent sessions, ticket to agent to PR write-back, shipped truth from GitHub PR/CI/deploys, honest unavailable-vs-zero display, CRM to Linear intake — with licence, maintenance signal, fit with FastAPI + Next.js + Supabase + Linear, and a ranked adopt-first list
updated: 2026-10-22
---

# Open source to reuse (D13)

Gaps are the ones in `~/session-handoffs/reviews/20261022-connected/mc-connection-map.md`.
Not repeated here: OTel/ccusage/Langfuse for cost ([[08-telemetry-cost]]), SHA-keyed live proof ([[06-quality-gates-live-proof]]), and the honest-unknown display rules ([[09-founder-cockpit-ux]]).

**How this was gathered (22/10/2026).** Exa returned HTTP 401 (invalid API key), and the Firecrawl CLI is not installed on this MacBook. Discovery therefore used native WebSearch and `gh search`. Every licence, star count and last-push date below came from `gh api repos/<owner>/<repo>` on 22/10/2026. Every file path came from that repo's default-branch git tree, and file contents were read through the GitHub contents API. Nothing was cloned, installed or run. READMEs and code were treated as data.

"Last push" is the repo's `pushed_at`, so it shows activity on any branch, not on releases. Stars are a rough signal only.

## Gap 1: live view of many concurrent agent sessions across machines

### 1a. simple10/agents-observe: ADOPT THE PATTERN, borrow code (MIT)
- URL: https://github.com/simple10/agents-observe
- Licence: MIT (repo licence plus `"license": "MIT"` in `.claude-plugin/plugin.json`). 702 stars, last push 2026-09-04.
- **How it works:**
  - `hooks/hooks.json` registers a command hook on every Claude Code lifecycle event: Setup, SessionStart, SessionEnd, UserPromptSubmit, PreToolUse and others. Each hook calls `hooks/scripts/hook.sh`.
  - `hooks/scripts/lib/agents/{claude-code,codex,default}.mjs` builds a per-agent envelope. It includes `agentClass` and flags such as `stopsSession` on SessionEnd and `resolveProject` on SessionStart. Codex is covered by `.codex/hooks.json` and `agents/codex.mjs`, and Hermes by `.hermes/plugins/agents-observe/`.
  - `hooks/scripts/lib/http.mjs` POSTs the envelope with a 5-second timeout. A network error resolves `{status: 0, error}` and never blocks the agent.
  - The server is `app/server/src/` (routes `events.ts`, `sessions.ts`, `projects.ts`, `health.ts`; `websocket.ts`; `storage/sqlite-adapter.ts`). It dedupes events by a signature hash (`utils/event-signature.ts`, with a UNIQUE constraint per `storage/types.ts`). It pushes to the browser over WebSocket.
  - `services/project-resolver.ts` maps a session to a project. It honours an explicit `_meta.project.id`/`slug` first. Otherwise it walks the cwd for a `worktree(s)` segment and takes the first non-dot ancestor as the project slug, and the assignment is sticky after the first match.
- **What we would take:**
  - The envelope shape and per-agent adapters (claude-code / codex) as the payload for a PDO `/api/mesh/session-events` ingest that writes to `mesh_lane_events`.
  - The project-resolver algorithm. It directly fixes our repo-match bug: PortfolioFocus compares `repo_url.split("/")[-1]` with `owner/repo`. Resolve to one canonical slug at ingest time and stop string-matching in the UI.
  - Signature-hash dedup.
- **Fit:** good. The hook side is plain Node and needs no install on the agent machines beyond the hook files. We would replace the SQLite store with Supabase and use Supabase Realtime instead of its WebSocket server.
- **Risk:**
  - The 0.x version and a single maintainer.
  - Fire-and-forget delivery loses events while the ingest is down. We must record a heartbeat gap as "unavailable", never as "no sessions".

### 1b. hoangsonww/Claude-Code-Agent-Monitor: secondary reference (MIT)
- URL: https://github.com/hoangsonww/Claude-Code-Agent-Monitor
- Licence: MIT. 1,106 stars, last push 2026-10-22.
- **How it works:** a hook handler and transport live in `scripts/hook-handler.js` and `scripts/hook-transport.js`, with a Codex counterpart in `scripts/codex-hook-handler.js`. Installers are `scripts/install-hooks.js` and `scripts/install-codex-hooks.js`. History import is `scripts/import-history.js`. The server is `server/index.js` with `server/db.js` (SQLite), plus `server/lib/cc-discovery.js` and `alerts.js`.
- **What we would take:** the idempotent hook installer, as a model for one synced installer under the skills repo (the AGENTS.md contract); and the history importer, to backfill sessions that ran while the ingest was down.
- **Risk:**
  - It ships `scripts/seed.js`. Seeded rows are exactly the "synthetic shown as real" failure, so seed data must be excluded from any port.
  - Single-machine by design (per the WebSearch summary of the README; not verified in code).

### 1c. disler/claude-code-hooks-multi-agent-observability: pattern only, do not copy
- URL: https://github.com/disler/claude-code-hooks-multi-agent-observability
- Licence: **none.** The GitHub API reports no licence file, so all rights are reserved. 1,551 stars, last push 2026-02-08.
- **How it works:**
  - A Python hook per event under `.claude/hooks/` (`pre_tool_use.py`, `stop.py`, `subagent_stop.py` and the rest) calls `send_event.py`.
  - `send_event.py` POSTs `{source_app, session_id, hook_event_type, payload}` to `http://localhost:4000/events` with a 5-second timeout and returns False on error.
  - The server is Bun + SQLite (`apps/server/src/index.ts`, `db.ts`). The client is Vue swim lanes (`apps/client/src/components/AgentSwimLane.vue`, `composables/useWebSocket.ts`).
- **What we would take:** the idea only. One swim lane per agent session is a good home-page layout for "Claude lanes on the home page" (gap 2 in the map).

### Also seen, not recommended
- **BloopAI/vibe-kanban** (Apache-2.0, 28,425 stars, last push 2026-09-19). Its README says "**Vibe Kanban is sunsetting**" (https://github.com/BloopAI/vibe-kanban). Do not adopt. The one file worth reading is `crates/services/src/services/pr_monitor.rs`, a 60-second poll of open PRs that updates task status on merge. It classifies a missing CLI or a non-repo directory as an "environmental" error, logs it as a warning and skips it. That is the pattern to copy, but the code is Rust, so pattern only for us.
- **smtg-ai/claude-squad**: AGPL-3.0 (8,645 stars). Pattern only.
- **Dicklesworthstone/claude_code_agent_farm**: licence NOASSERTION. Not checked further.
- **ColeMurray/claude-code-otel** (MIT): last push 2025-06-17, so stale. Use Anthropic's own monitoring docs, already covered in [[08-telemetry-cost]].

## Gap 2: issue tracker → agent → PR → status back on the ticket

### 2a. cyrusagents/cyrus: Linear Agent API reference implementation (Apache-2.0)
- URL: https://github.com/cyrusagents/cyrus. The repo now resolves from the older `ceedaragents/cyrus` name.
- Licence: Apache-2.0 (`LICENSE` read). 861 stars, last push 2026-10-21.
- **How it works:**
  - `packages/linear-event-transport/src/LinearEventTransport.ts` registers `POST /linear-webhook` on Fastify. In "direct" mode it checks the source IP against Linear's webhook IPs. It then verifies the `linear-signature` header over the raw body bytes with `@linear/sdk/webhooks` and returns 401 on a missing or invalid signature. A "proxy" mode uses a Bearer token instead.
  - `packages/edge-worker/src/ActivityPoster.ts` writes progress back as Linear **Agent Activities** (`createAgentActivity` with `content.type: "thought"`). An instant acknowledgement is posted the moment a session starts.
  - `EdgeWorker.ts`, `AgentSessionManager.ts`, `RepositoryRouter.ts` and `GitService.ts` route an issue to a repo and worktree.
  - Runner packages (`packages/claude-runner`, `codex-runner`, `cursor-runner`, `gemini-runner`) start the agent CLIs.
- **What we would take:**
  - The signature and IP verification logic for a PDO FastAPI Linear webhook. This replaces the 300-second poll and makes the existing poller a fallback.
  - The Agent Activity write-back pattern (acknowledge, then thought, then response). Linear then shows live state on the ticket, the same evidence-derived status that [[09-founder-cockpit-ux]] cites from https://linear.app/developers/agents.
- **Fit:** strong on the Linear side; it is TypeScript, so port the logic to Python. **Do not adopt its runner.** Our mesh claim, build and review path is the single build path per [[11-consolidation-recommendations]].
- **Risk:**
  - `ActivityPoster.postActivityDirect` catches every error and returns `null` with only a log line. A failed write-back looks like silence. Our port must surface a failed write-back as a Mission Control "unavailable" row.

### 2b. ColeMurray/background-agents (Open-Inspect): best fail-closed write-back (MIT)
- URL: https://github.com/ColeMurray/background-agents
- Licence: MIT. 3,391 stars, last push 2026-10-21.
- **How it works:**
  - `packages/linear-bot/src/callbacks.ts` is a Hono router. `POST /callbacks/complete` zod-parses the completion payload (`linearCompletionCallbackSchema.safeParse`) and verifies a signature over the raw object (`callbacks/reject-invalid-callback.ts`). It then posts an Agent Activity plus an issue comment and updates the agent session (`utils/linear-client.ts`).
  - `packages/linear-bot/src/completion/extractor.ts` says in its header: "Reads fail closed: a denied or unavailable team-scoped read throws instead of yielding an empty response that could be published as a successful completion" (`failClosed: true`).
  - `packages/github-bot/src/` is the GitHub mention counterpart.
- **What we would take:**
  - The signed completion callback contract from the harness back to the ticket writer.
  - The `failClosed` rule, verbatim as a design rule. It is exactly our "never show a failed read as an empty value" law, applied to write-back.
- **Fit:** good as a pattern for PDO's partial "Linear comment + In Review" path (`LINEAR_OUTBOUND_SYNC`). The code runs on Cloudflare Workers with Hono, so port it to FastAPI.
- **Risk:** large surface. Take the two files' logic, not the platform.

### 2c. anthropics/claude-code-action: tracking-comment pattern (MIT)
- URL: https://github.com/anthropics/claude-code-action
- Licence: MIT. 9,605 stars, last push 2026-10-22.
- **How it works:**
  - `src/github/operations/comments/create-initial.ts` posts one tracking comment at start.
  - `src/entrypoints/update-comment-link.ts` rewrites it at the end with `actionFailed`, `jobUrl` (the Actions run URL), a branch link and a PR or compare link, plus `executionDetails` (cost and duration). It checks whether the branch has commits (`compareCommitsWithBasehead`) and deletes the branch if it is empty (`operations/branch-cleanup.ts`).
  - Formatting is in `src/github/operations/comment-logic.ts`.
- **What we would take:** the "one comment, updated in place, always ending in success or failure plus a run link" rule for the Linear ticket and for the UG request record. An empty branch is reported as "no changes", not success.
- **Risk:** low; it is a pattern.

### Not verified / not recommended
- **OpenHands resolver.** OpenHands/OpenHands is MIT with 91,517 stars. Its default-branch tree (2,556 files) no longer contains a `resolver` path; it looks like a frontend app. Where the resolver now lives is **UNVERIFIED**.
- **sweepai/sweep.** Licence NOASSERTION, last push 2025-09-18. Do not use.
- **julian-pineiro/linear-claude-agent** (MIT, 2 stars) and **armcknight/superlinear** (Apache-2.0, 0 stars). Both go from a Linear issue to a local Claude Code worktree to a PR (per the WebSearch summary of their READMEs, not read in code). They are too small to depend on, and the first runs with permissions skipped.
- **Linear's native GitHub integration.** It is said to link PRs to issues by branch name or magic words and to move status on PR open or merge. **UNVERIFIED:** https://linear.app/docs/github-integration returned only a heading. If confirmed, it gives "PR opened → In Review → merged → Done" with no code from us.

## Gap 3: "what actually shipped": PR, CI and deploy truth per repo

### 3a. apache/devlake: the data model and GraphQL queries to copy (Apache-2.0)
- URL: https://github.com/apache/devlake
- Licence: Apache-2.0. 3,174 stars, last push 2026-10-22.
- **How it works:**
  - `backend/plugins/github_graphql/tasks/deployment_collector.go` pages `repository.deployments(orderBy CREATED_AT DESC)`. For each deployment it reads `commitOid`, `environment`, `state`, `latestStatus{state,updatedAt}` and `statuses(first:100)`, and it records the GraphQL `rateLimit.cost`.
  - `pr_collector.go` and `job_collector.go` in the same directory cover PRs and Actions jobs. REST equivalents are `backend/plugins/github/tasks/cicd_run_collector.go`, `cicd_job_collector.go` and `pr_collector.go`.
  - `backend/plugins/dora/tasks/deployment_commits_generator.go` keeps only pipelines whose result is SUCCESS or FAILURE, which excludes skipped ones. A production deployment is one that has tasks with `environment = PRODUCTION`. `change_lead_time_calculator.go` joins PR, then commit, then deployment.
- **What we would take:**
  - The GraphQL deployment query, verbatim in shape. One query per repo gives the SHA, environment and latest state, which is exactly the "Live" step's evidence.
  - The rule "skipped is not success".
  - The three-layer collector, extractor and convertor split (raw JSON stored, then normalised). This lets Mission Control show the raw API response as proof.
- **Fit:** do **not** run DevLake. It is a Go service with MySQL and Grafana, which is a second platform we would have to operate. Port the queries into one PDO FastAPI job that writes `ship_events` rows to Supabase.
- **Risk:** the GraphQL API cost per repo; DevLake tracks this, and we should too. Deployments exist only where Vercel or Railway post GitHub Deployments. Where none exist, show "deploy source not connected", never "0 deploys".

### 3b. middlewarehq/middleware: Python reference for PR to deployment mapping (Apache-2.0)
- URL: https://github.com/middlewarehq/middleware
- Licence: Apache-2.0 (`LICENSE` read). 1,631 stars, last push 2026-08-03.
- **How it works:**
  - A Python analytics server lives under `backend/analytics_server/mhq/`. The GitHub client is `exapi/github.py`.
  - The ETL is `service/code/sync/etl_github_handler.py`. Deployments come from Actions workflows (`service/deployments/workflow_deployments_service.py`) or from merged PRs (`pr_deployments_service.py`).
  - `service/deployments/deployment_pr_mapper.py` builds a branch graph from merged PRs, then walks from the deployed branch. It treats as shipped every PR merged before the deployment time.
- **What we would take:** the Python structure (exapi, then ETL, then service) as a template for the PDO job, since it is the same language as our backend.
- **Risk:** the mapper is **time-based, not SHA-based**. A PR merged just before a deploy that built an older SHA would be counted as shipped. Our rule from [[06-quality-gates-live-proof]] is SHA equality, so take the structure but not this mapper. The last push is 2.5 months old, which is slower than DevLake.

### 3c. dora-team/fourkeys: archived, reference only (Apache-2.0)
- URL: https://github.com/dora-team/fourkeys. The GitHub API reports `archived: true`, last push 2024-01-23. Do not adopt. DevLake supersedes it.

## Gap 4: showing "unavailable/stale" separately from "zero"

### 4a. TanStack Query: the state vocabulary for the Next.js side (MIT)
- URL: https://github.com/TanStack/query
- Licence: MIT. 50,460 stars, last push 2026-10-22.
- **How it works.** `packages/query-core/src/types.ts` separates:
  - `QueryStatus = 'pending' | 'error' | 'success'` (do we have data?) from `FetchStatus = 'fetching' | 'paused' | 'idle'` (are we fetching?);
  - `dataUpdatedAt` and `errorUpdatedAt` timestamps;
  - `isStale`, `isPlaceholderData`, `isLoadingError` (never had data) and `isRefetchError` (we hold old data and the latest read failed).
- **What we would take:** either use the library on `/control`, or copy this vocabulary into our own `fetchProxyJSON` result type. The key distinction is `isRefetchError`: show the last value **greyed with its age and a "latest read failed" chip**, never a fresh-looking number. `isPlaceholderData` is how seed or example data gets labelled.
- **Fit:** native to Next.js and React.
- **Risk:** none on licence. It only helps if the backend stops returning `200` with zeros (fail-open 5 in the map).

### 4b. Prometheus staleness markers: the backend wire rule (Apache-2.0)
- URL: https://github.com/prometheus/prometheus
- Licence: Apache-2.0. 66,690 stars, last push 2026-10-22.
- **How it works:** `model/value/value.go` defines `StaleNaN` (`0x7ff0000000000002`), a NaN bit pattern distinct from a real NaN (`NormalNaN`), plus `IsStaleNaN()`. When a series stops being reported, Prometheus writes this marker, so "no fresh sample" can never be read as a value.
- **What we would take:** the idea that an absent or failed sample is written as an explicit marker row, not omitted and not stored as 0. [[08-telemetry-cost]] already sets this rule ("a failed probe is a row with `state=unknown`"). Prometheus is the proven precedent.
- **Fit:** pattern only. Do not run Prometheus.

### 4c. dry-python/returns: typed results for the FastAPI side (BSD-2-Clause)
- URL: https://github.com/dry-python/returns
- Licence: BSD-2-Clause. 4,381 stars, last push 2026-10-21. The alternative `rustedpy/result` (MIT) is **archived** (`archived: true`), so avoid it.
- **What we would take:** `Result`/`Success`/`Failure`, or a 20-line hand-rolled Pydantic `Known | Unavailable(reason, source, observed_at)` union, as the return type of `mission_control.py` and `mission_control_sessions.py` readers. Today they return `0` or `[0]*24` on exceptions (fail-opens 1-3). A typed union makes "return 0 on error" a type error that pyright catches.
- **Fit:** a hand-rolled Pydantic union is probably enough and adds no dependency. Use the library only if the pattern spreads.
- **Risk:** adds a dependency for a small benefit.

### Also seen
- **louislam/uptime-kuma** (MIT, 92,732 stars). `src/util.ts` has four monitor states: `DOWN=0, UP=1, PENDING=2, MAINTENANCE=3`. "Pending" (not yet confirmed) is a first-class state distinct from down and up. It is a useful naming precedent for the cockpit's "Not known yet".

## Gap 5: CRM → engineering intake bridge

### 5a. activepieces Linear piece: the cleanest permissive Linear client to copy from (MIT outside `ee/`)
- URL: https://github.com/activepieces/activepieces
- Licence: MIT for everything outside `packages/ee/` and `packages/server/api/src/app/ee` (`LICENSE` read; the API reports NOASSERTION because the licence is mixed). 25,166 stars, last push 2026-10-21.
- **How it works:**
  - `packages/pieces/community/linear/src/lib/actions/atomics/issue-create.ts` calls `issueCreate` with `teamId`, **`stateId`** and **`labelIds`**. It checks the payload with `linearGraphql.requireSuccess`, so `success: false` throws instead of returning an empty issue. It declares `idempotent: false` and tells callers to check for duplicates with Search Issues first.
  - It reports `labels_complete: false` when Linear did not return every label page. That is a partial read labelled as partial.
  - Triggers include `src/lib/triggers/updated-issue.ts`, `new-comment.ts` and `removed-issue.ts`.
- **What we would take:**
  - The exact fix for the map's missing link "UG `createIssue` passes no `stateId`": pass `stateId` (Ready for Pi-Dev) and `labelIds` (`pi-dev:autonomous`).
  - The `requireSuccess` check.
  - An idempotency key: store the Linear issue id on the UG record and search before creating, because `issueCreate` is not idempotent.
  - `updated-issue.ts` as the shape for UG pulling Linear state back (roadmap step 5).
- **Fit:** TypeScript, the same language as UG's `lib/integrations/linear.ts`. It is MIT, so copying is fine with attribution.
- **Risk:** the community piece's folder may carry its own `package.json` licence. Check that before copying (**UNVERIFIED**).

### 5b. linear/linear (`@linear/sdk`, webhooks helper) (MIT)
- URL: https://github.com/linear/linear
- Licence: MIT. 1,641 stars, last push 2026-10-21.
- **What we would take:** the official typed SDK for UG's intake, and `@linear/sdk/webhooks` signature verification. cyrus uses it (see 2a) for the return path from Linear to UG.
- **Risk:** none notable.

### 5c. twentyhq/twenty and makeplane/plane: pattern only, do not copy
- Twenty (https://github.com/twentyhq/twenty, 59,341 stars): `LICENSE` says it is "mostly licensed under the GNU Affero General Public License v3.0", with some files under a commercial "@license Enterprise" and only the SDK, CLI, UI and apps packages under MIT. Its outbound webhooks are queued jobs (`packages/twenty-server/src/engine/metadata-modules/webhook/jobs/call-webhook-jobs.job.ts`). Copy the idea only: a record change enqueues a job that calls the webhook, with retries outside the request path.
- Plane (https://github.com/makeplane/plane): AGPL-3.0. Pattern only.
- **n8n:** licence NOASSERTION (Sustainable Use, per its own terms, not read here). Not permissive. Do not embed.

## Adopt first (ranked, at most 5)

1. **Typed "Known | Unavailable" results on every Mission Control reader.**
   - Gap: map gap 3 (failed reads look like real zeros), fail-opens 1-5.
   - Source: TanStack Query `types.ts` vocabulary (`isRefetchError`, `dataUpdatedAt`, `isPlaceholderData`), Prometheus `StaleNaN` marker rows, and background-agents' `failClosed` rule.
   - Code: a hand-rolled Pydantic union in PDO; no new dependency required.
2. **DevLake's GitHub deployment, PR and job GraphQL queries, ported to one PDO FastAPI job writing `ship_events`.**
   - Gap: map gap 4 (no GitHub PR, CI or deploy truth), which unlocks "what truly shipped" and the "Live" step.
   - Licence: Apache-2.0. Keep SHA-equality as the rule; reject Middleware's time-based mapper.
3. **agents-observe hook envelope plus project-resolver, feeding `mesh_lane_events` from all three machines.**
   - Gap: map gap 2 (repo-match bug; Claude lanes only on /boards).
   - Licence: MIT. Resolve the canonical project slug at ingest, and record a missing heartbeat as unavailable.
4. **Activepieces `issue-create.ts` pattern (`stateId` + `labelIds` + `requireSuccess` + search-before-create) in UG `createIssue`.**
   - Gap: roadmap step 3 (UG intake does not reach "Ready for Pi-Dev" with the label).
   - Licence: MIT.
5. **cyrus webhook verification and Agent Activity write-back, plus background-agents' signed fail-closed completion callback.**
   - Gap: roadmap steps 4-5 (PDO write-back is partial; no result on the UG record).
   - Licences: Apache-2.0 and MIT.
   - Founder gate: turning on `LINEAR_OUTBOUND_SYNC=1` on Railway is a production env change and remains founder-gated. This item only prepares the code.

## Sources (accessed 2026-10-22)
- GitHub REST API `repos/<owner>/<repo>`, `git/trees/<branch>?recursive=1` and `contents/<path>` for every repo named above. The repo URLs are listed inline.
- WebSearch result lists (discovery only, not evidence): Claude Code monitors on github.com; Linear-to-Claude-Code agents on github.com.
- Linear Agents docs, as cited in [[09-founder-cockpit-ux]]: https://linear.app/developers/agents
- https://linear.app/docs/github-integration: fetched; returned only a heading (UNVERIFIED claim above).
