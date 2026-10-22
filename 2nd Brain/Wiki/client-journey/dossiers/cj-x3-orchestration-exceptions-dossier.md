---
title: "CJ-X3 dossier — Orchestration, state and exceptions"
type: dossier
stage: "X3"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-X3 dossier — Orchestration, state and exceptions

Links: framework [[cj-x3-orchestration-exceptions]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]
The framework note says *what* the engine must do. This dossier says *how to build and prove it* against the SFC v1 spec (`2nd Brain/Specs/sfc-v1-website-redesign/spec.md`, §9.1 and §11.1). It maps the spec's twelve `fulfilment.state` values onto a durable workflow engine, adds the transactional outbox, retry, timeout and idempotency rules, the exception queue with confidence thresholds, and binds every one of the five checkpoints (`admission`, `resume`, `handoff`, `verification`, `delivery`) to a red-first acceptance test. The framework note's longer state list (`intake → profile → … → closed`) is not a competing machine: those are service-specific sub-steps that run *inside* `handed_off` (Synthex production) and `draft_ready` (client review), recorded as workflow steps, never as new `fulfilment.state` values. Engine recommendation: **Vercel Workflow SDK** (Apache-2.0) as the orchestrator, Postgres (`cc_tasks`, `cc_task_events`) as the readable truth, Trigger.dev only for long renders that outgrow a Vercel Function. Dated pricing for alternatives already sits in [[wave1-L5-durable-agents]]; it is not repeated here. Engineers build from Requirements and Data contract; testers run Acceptance tests with the Test pack.

## Requirements

**State and engine**
- **R-X3-01** MUST hold `fulfilment.state` in `cc_tasks.metadata.fulfilment` as the only authoritative state; `cc_tasks.status` is derived per spec §9.1 and never read back as truth. Observable: a test that edits `status` alone produces no state change on the next checkpoint read.
- **R-X3-02** MUST allow only these edges: `requested → identity_confirmed → admitted → handed_off → draft_ready → verified → delivered`; any main state → `paused | failed | uncertain | stale | revoked`; `paused → <state it left>`; `uncertain → <prior state>` only after a reconcile read; `stale → admitted` only via founder re-admission. Any other edge returns `fulfilment_contract_route`. Observable: the transition table test lists every pair (12 × 12) and its verdict.
- **R-X3-03** MUST write every transition as a compare-and-set on `updated_at` plus `scope.revision`; zero rows updated means "lost race, re-check", never success (spec §11.1). Observable: concurrent-writer test leaves exactly one `cc_task_events` row per edge.
- **R-X3-04** MUST start exactly one durable workflow run per job, keyed on `external_ref` (`sfc:<service>:<submission_id>`). Observable: two `job.admitted` deliveries produce one run id.
- **R-X3-05** MUST never set a fulfilment job to `running` (runner capacity counts every running row, spec §9.1). Observable: grep-level test over status writers plus runtime assertion.
- **R-X3-06** Every side state MUST carry `{reason, owner, attempts, evidenceRefs, nextAction, restartCondition}`; a side state missing any field is rejected at write. Observable: schema validation error on write.

**Outbox, retries, timeouts, idempotency**
- **R-X3-07** MUST write each outbound message (`sfc.handoff.v1`, client notifications, `exception.opened`) to `fulfilment_outbox` in the same database transaction as the state CAS; a relay publishes afterwards. Observable: killing the process between commit and publish still results in exactly one delivered message after restart.
- **R-X3-08** Every external side effect MUST carry an idempotency key; for handoff it is `externalRef#scopeRevision` (spec §9.1); for other steps `externalRef#scopeRevision#<stepName>#<stepId>` where `stepId` comes from the engine's step metadata. Observable: replayed step sends the same key; the receiver records one effect.
- **R-X3-09** Consumers (Synthex intake, Nexus return endpoint) MUST dedupe on the idempotency key and return the original result for a repeat. Observable: second POST returns 200 with the first `executorRunId`.
- **R-X3-10** Transient errors (429, 5xx, timeout) MUST retry with exponential back-off, bounded by both a max-attempt count and a per-step wall-clock limit; attempts per job are bounded at 3 across revisions (spec §11.1). Observable: the fourth failure moves the job to `failed` with `attempts: 3`.
- **R-X3-11** Permanent errors (validation, `missing_fact`, real-images block, policy refusal) MUST be non-retryable and open an exception immediately. Observable: one attempt row, one exception row.
- **R-X3-12** An uncertain write (timeout after send) MUST move the job to `uncertain` and re-read by `external_ref` / provider receipt before any retry. Observable: no second effect; `uncertain` row with `nextAction: reconcile`.
- **R-X3-13** Every wait on a human MUST have a timeout that is handled explicitly: client wait reminder at 48 hours, `client_silent` exception at 5 days (framework note). Observable: timer-driven test with an injected clock.

**Checkpoints and exceptions**
- **R-X3-14** MUST call `checkFulfilment(store, {taskId, checkpoint, actor, action, now})` at each of `admission`, `resume`, `handoff`, `verification`, `delivery`, re-reading the database every time. Observable: a check with a stale in-memory copy still fails `stale_scope`.
- **R-X3-15** A `store_unavailable` result MUST stop the step without changing state ("retry; do not act"). Observable: state unchanged, no outbox row, event row best-effort.
- **R-X3-16** MUST route every human-needed situation to one exception table (`fulfilment_exceptions`) with kinds `stuck | low_confidence | authority | budget | client_silent | policy | client_request`. Observable: each kind has a fixture producing exactly one open row.
- **R-X3-17** Confidence gating MUST use per-action-class thresholds held in a versioned policy file: internal draft auto; client-visible preview needs QA-agent pass plus confidence ≥ threshold; anything published or sent in the client's name always needs approval. Observable: a confidence just below threshold opens `low_confidence`; publish actions open `authority` regardless of confidence.
- **R-X3-18** Loop detection MUST open a `stuck` exception when the same step fails with the same error code 3 times. Observable: third identical failure → exception, no fourth attempt.
- **R-X3-19** **Human checkpoint.** Admission, verification and delivery remain founder actions (spec §11.1 founder table); publishing in the client's name stays a client approval. The engine prepares and waits; it never acts on them. Observable: service actor attempting `verified` is refused.
- **R-X3-20** **Human checkpoint.** Spend above the per-job cap, cancellation and refunds are founder exceptions (`authority`/`budget`). Observable: exception `assigned_role = founder`.
- **R-X3-21** Exception cards MUST show what the job is, what was tried, the draft link, the exact question, 2–3 options and an SLA; a resolution resumes the run via one hook/token per exception. Observable: resolving the card resumes the run once; a second resolve is rejected.
- **R-X3-22** Status read by voice/chat/portal MUST come from `cc_tasks` + open exceptions, and a side state MUST read as "blocked, waiting on X", never "in progress". Observable: `get_job_status` output text for each side state.

**Non-functional**
- **R-X3-23** Engine overhead SHOULD stay below AUD 20/month at 50 jobs/month (assumed volume; Vercel Workflow events USD 0.02 per 1K, about three events per step). Observable: monthly usage export.
- **R-X3-24** State projection lag (engine step done → `cc_tasks` updated) SHOULD be under 5 s p95. Observable: `state_entered_at` minus step completion timestamp.
- **R-X3-25** Workflow inputs and step outputs MUST NOT contain class-N facts, email, phone or secrets (spec §12); only ids and hashes. Observable: allow-list test on serialised run inputs.
- **R-X3-26** Rollback: the engine sits behind `SFC_ADMISSION_ENABLED`; when off, starting a run returns 503 `FEATURE_NOT_PROVISIONED`. Observable: HTTP status with flag off.

## Acceptance tests

One per state and side state (AT-X3-01 to 12), then checkpoints, outbox and exceptions. The observable for every state test is the CAS write plus the deterministic `cc_task_events` id.

- **AT-X3-01 requested** (R-X3-01, R-X3-02) — Given a captured lead, When the capture is saved, Then `fulfilment.state = requested`, `cc_tasks.status` absent or `blocked`, and no workflow run exists.
- **AT-X3-02 identity_confirmed** (R-X3-02, R-X3-19) — Given `requested` with conflicting facts, When the founder confirms identity, Then the state stays `requested` with identity `review_needed` and HTTP 409; with clean facts, Then `identity_confirmed` and one event `fulfilment:transition:identity_confirmed:<rev>`.
- **AT-X3-03 admitted** (R-X3-04, R-X3-07, R-X3-14) — Given `identity_confirmed`, When `POST /api/crm/fulfilment/admit` runs twice with the same submission, Then one `cc_tasks` row, one signed admission, one outbox row `job.admitted`, one workflow run id, and status `[blocked]`.
- **AT-X3-04 handed_off** (R-X3-08, R-X3-09) — Given `admitted`, When the relay delivers `sfc.handoff.v1` and the network drops after Synthex accepts, Then the retry carries the same key `externalRef#scopeRevision`, Synthex returns the original `executorRunId`, and the job is `handed_off` exactly once.
- **AT-X3-05 draft_ready** (R-X3-13, R-X3-21) — Given `handed_off`, When `sfc.return.v1` arrives with `outcome: draft_ready`, Then state `draft_ready` `[awaiting_approval]`, one `client.action_requested` outbox row, and a wait with a 48 h reminder and 5-day `client_silent` deadline.
- **AT-X3-06 verified** (R-X3-19) — Given `draft_ready`, When a service actor attempts `verify`, Then HTTP 409 `action_not_allowed` and no state change; When the founder verifies with matching artifact hashes, Then `verified`.
- **AT-X3-07 delivered** (R-X3-14) — Given `verified`, When `checkFulfilment(…'delivery')` passes and the publish step returns a provider receipt, Then `delivered` `[done]`, receipt stored in `evidenceRefs`, `deliverable.published` emitted once.
- **AT-X3-08 paused** (R-X3-06) — Given `handed_off`, When the founder pauses, Then `paused` with all six side-state fields; When resumed, Then back to `handed_off` and the run continues from its last completed step (no repeated paid call: provider call count unchanged).
- **AT-X3-09 failed** (R-X3-10) — Given a step returning HTTP 503 four times, Then 3 attempts recorded, state `failed`, `attempts: 3`, a `stuck` exception, and portal text "Blocked: provider unavailable, a person is looking at it". Failure never shows as "in progress".
- **AT-X3-10 uncertain** (R-X3-12) — Given a publish call that times out after the provider created the post, When the step resumes, Then state `uncertain`, a reconcile read finds the receipt, and the job moves to the prior state's success edge without a second post.
- **AT-X3-11 stale** (R-X3-02) — Given `handed_off`, When a new scope revision is accepted, Then `stale` with `restartCondition: "founder re-admits"`, and no automatic re-dispatch (outbox row count unchanged).
- **AT-X3-12 revoked** (R-X3-14) — Given a job admitted under binding revision N, When revision N is revoked, Then the next `resume` checkpoint returns `binding_revoked`, the state becomes `revoked`, and the workflow run ends.
- **AT-X3-13 checkpoint admission** (R-X3-14) — Given a missing class-S required fact, Then `missing_fact` and HTTP 409 with `nextAction`.
- **AT-X3-14 checkpoint resume** (R-X3-14) — Given the signing key id rotated from `k1` to `k2`, Then `resign_required`, never `signature_invalid`.
- **AT-X3-15 checkpoint handoff** (R-X3-14, R-X3-15) — Given the store port returns an error, Then `store_unavailable`, state unchanged, zero outbox rows written.
- **AT-X3-16 checkpoint verification** (R-X3-14) — Given context `capturedAt` older than 30 days, Then `stale_context`.
- **AT-X3-17 checkpoint delivery** (R-X3-14) — Given `redactSubject(contactId)` has run, Then `subject_erased` and no delivery.
- **AT-X3-18 outbox crash** (R-X3-07) — Given the relay crashes after publishing but before marking sent, When it restarts, Then the consumer sees two deliveries with one key and records one effect.
- **AT-X3-19 low confidence** (R-X3-17) — Given a client-visible preview with confidence 0.01 below its threshold, Then one `low_confidence` exception; at threshold, Then no exception.
- **AT-X3-20 loop** (R-X3-18) — Given the same step error code three times, Then one `stuck` exception and no fourth attempt.
- **AT-X3-21 exception resolve** (R-X3-21) — Given an open exception, When the operator resolves it twice, Then the run resumes once and the second call returns HTTP 409 `already_resolved`.
- **AT-X3-22 client silence** (R-X3-13) — Given `draft_ready` and an injected clock at +48 h, Then one reminder outbox row; at +5 days, Then one `client_silent` exception and job state still `draft_ready` (the wait is not converted into a failure).
- **AT-X3-23 status truth** (R-X3-22) — For each side state, `get_job_status` text contains "blocked, waiting on" and the owner; it never contains "in progress".
- **AT-X3-24 flag off** (R-X3-26) — With `SFC_ADMISSION_ENABLED` off, admit returns 503 `FEATURE_NOT_PROVISIONED` and no run starts.

## Data contract

**Tables (Nexus Postgres, founder-scoped, RLS forced)**

| Field | Type | Req | Source | PII |
|---|---|---|---|---|
| `cc_tasks.id` | uuid | yes | system | no |
| `cc_tasks.external_ref` | text `sfc:<service>:<submission_id>` | yes | admission | no |
| `cc_tasks.metadata.fulfilment.state` | enum (12 values above) | yes | engine CAS | no |
| `…fulfilment.side` | `{reason, owner, attempts, evidenceRefs[], nextAction, restartCondition}` | when side state | engine | no (fixed text, ids) |
| `…fulfilment.workflowRunId` | text | after admitted | engine | no |
| `…fulfilment.scope.revision` / `sha256` | int / text | yes | admission | scope payload may hold class-S facts |
| `cc_task_events.id` | text deterministic, e.g. `fulfilment:<checkpoint>:<code>:<scopeRev>:<ctxRev>:<bindingRev>` | yes | `appendTaskEventOnce` | no |
| `fulfilment_outbox.id` | uuid | yes | same tx as CAS | no |
| `fulfilment_outbox.idempotency_key` | text unique | yes | rule R-X3-08 | no |
| `fulfilment_outbox.topic` / `payload` / `status` (`pending, sent, dead`) / `attempts` / `next_attempt_at` / `sent_at` | text / jsonb / enum / int / ts / ts | yes | relay | payload: ids and hashes only |
| `fulfilment_exceptions.id` | uuid | yes | engine | no |
| `…job_id, kind, severity, question, options[], draft_ref, assigned_role (operator, founder, client), confidence, policy_version, created_at, sla_at, hook_token, resolved_by, resolution, resolved_at` | mixed | yes except resolution fields | engine / resolver | `question` fixed text; no customer values |

**Events in**: `job.admitted` (Nexus admit route → engine), `sfc.return.v1` (Synthex → Nexus return endpoint; fields `externalRef, scopeRevision, contextRevision, outcome, artifacts[], executorRunId`, HMAC), `client.replied`, `client.uploaded_assets`, `exception.resolved` (operator/founder/client), `binding.revoked`, `scope.revision_accepted`, `schedule.tick`.
**Events out**: `sfc.handoff.v1` (Nexus → Synthex; admission minus founder/contact ids, minimised brief, key `externalRef#scopeRevision`), `job.state_changed`, `client.action_requested`, `exception.opened`, `deliverable.ready`, `deliverable.published`.

**Engine mapping (Vercel Workflow SDK)**: one `"use workflow"` function `fulfilmentRun(externalRef)`; each state transition is a `"use step"` that does CAS + outbox insert in one transaction; human waits are `createHook({ token: "exc:<exceptionId>" })` raced against `sleep("5d")`; transient errors throw ordinary errors (default retry), permanent ones throw `FatalError`; `getStepMetadata().stepId` feeds the idempotency key. Long renders call a Trigger.dev task with `idempotencyKey` scope `global` set to the same key.

**State transitions this stage owns**: all edges in R-X3-02. **Idempotency key**: `externalRef#scopeRevision` for the job and handoff; step keys as in R-X3-08.

## Vendor and API specifics

All vendor pages read 22/10/2026 unless a page date is shown. Hatchet is not adopted for v1 (a separate runtime with the same operating burden as Temporal; revisit if Vercel Workflow limits bite).

- **Hatchet (hatchet-dev/hatchet)** — MIT, 8,165 stars, last push 21/10/2026; Postgres-backed orchestration engine for background tasks, AI agents and durable workflows — https://github.com/hatchet-dev/hatchet [VERIFIED]
- **Vercel Workflow (hosted)** — billed as Workflow Events USD 0.02 per 1K, Data Written USD 0.50/GB, Data Retained USD 0.50/GB-month, plus Functions and Queues; Hobby includes 50,000 events; a normal step emits three events; limits 25,000 events and 10,000 steps per run, no maximum run or sleep duration, 50 MB max payload, hook token 255 bytes, 240 s max replay; page last updated 16/09/2026, read 22/10/2026. AU data location of run events is not stated on this page (open question before storing anything beyond ids) — https://vercel.com/docs/workflows/pricing [VERIFIED]
- **Workflow SDK errors** — steps retry on uncaught errors up to 3 times by default; `maxRetries` per step; `FatalError` skips retries; `RetryableError` takes `retryAfter`; `getStepMetadata()` exposes the attempt; docs tell you to make side-effecting calls idempotent — https://workflow-sdk.dev/docs/foundations/errors-and-retries [VERIFIED]
- **Workflow SDK hooks** — `createHook({ token })` with a deterministic token, `resumeHook(token, payload)` from a route; registration commits only when the run suspends; `getConflict()` reveals another run holding the token; tokens do not authenticate the sender, so verify (HMAC) before `resumeHook`; timeouts by racing one stored promise against `sleep()` — https://workflow-sdk.dev/docs/foundations/hooks [VERIFIED]
- **Trigger.dev idempotency** — keys dedupe triggers only (not code inside `run()`); scopes `run` (default), `attempt`, `global`; keys kept 30 days by default (`idempotencyKeyTTL`); failed runs clear their key — https://trigger.dev/docs/idempotency [VERIFIED]
- **Trigger.dev waitpoint tokens** — `wait.createToken({ timeout })`, `wait.forToken()` returns `ok:false` on timeout, completion via SDK, HTTP POST or a public access token; no timeout means the token never expires, so always set one — https://trigger.dev/docs/wait-for-token [VERIFIED]
- **Trigger.dev pricing** — Free USD 0/month with USD 5 credits, Hobby USD 10, Pro USD 50 with USD 50 credits; USD 0.000025 per run plus USD 0.0000338/s on the default small machine; dev runs free; read 22/10/2026 — https://trigger.dev/pricing [VERIFIED]
- **Temporal retry policy** — defaults: initial interval 1 s, coefficient 2.0, max interval 100 × initial, unlimited attempts; bound with Schedule-To-Close / Execution timeouts; non-retryable error types matched on the failure `type` — https://docs.temporal.io/encyclopedia/retry-policies [VERIFIED]
- **Transactional outbox (pattern)** — write the message in the same local transaction as the business change, a relay publishes later, the relay may publish twice, so consumers must dedupe — https://microservices.io/patterns/data/transactional-outbox.html [VERIFIED]
- **Temporal Cloud / Inngest / Upstash / Cloudflare pricing** — dated 16/10/2026 in the vault note; not re-checked this run — [[wave1-L5-durable-agents]] https://temporal.io/pricing [INFERENCE] (from the vault note, not re-fetched)

## Competitor teardowns

- **Intercom Fin (exception routing)** — (1) Fin answers; (2) default triggers escalate when the customer clearly asks for a human or is stuck repeating, and sometimes *offer* a handoff first, never two offers in a row; (3) data-driven Escalation Rules on attributes skip answering and hand off; (4) plain-language Escalation Guidance (up to 100 active) shapes when to escalate; (5) Workflows, not rules, decide the destination team; with no human route Fin ends with "get more help". Copy: separate *when to escalate* (rules) from *where it goes* (routing), exactly our `kind` vs `assigned_role`. Avoid: offering escalation as a text question only; our client card needs buttons. Pricing not read this run — https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules [VERIFIED]
- **Zapier Human in the Loop** — (1) a Zap pauses at a Request Approval or Collect Data step; (2) reviewer notified by email or Slack; (3) reviewer can edit the output before approving; (4) reject either stops the Zap or branches; (5) every pause appears in Zap history and approvals land in the account audit log; AI steps have an off-by-default "Require approval before running". Copy: the reviewer can edit the draft inside the approval, and every pause is in the history. Avoid: the article states no timeout or reminder behaviour; ours must. Pricing not stated on the page — https://zapier.com/blog/human-in-the-loop/ [VERIFIED]
- **Designjoy (productised queue)** — (1) client pays USD 4,995/month (discounted from 5,995); (2) gets their own Trello board within about an hour; (3) adds unlimited requests, delivered one at a time; (4) about 48-hour average turnaround, larger work split into 24–48 h parts; (5) unlimited revisions; pause keeps unused days of a 31-day cycle. Copy: one visible queue per client with one active item, which is what the `cc_tasks` projection plus portal should look like. Avoid: no exceptions or SLA visible to the client; "revise until satisfied" without a revision allowance would break our scope revisions — https://www.designjoy.co/ [VERIFIED]
- **ManyRequests (agency portal)** — (1) white-labelled client hub; (2) clients submit through forms with conditional rules; (3) requests auto-assign to team members and show as kanban, list or queue; (4) clients comment on design and video files and sign off in the portal; (5) Core USD 59/month (39 annual), Pro USD 99 (79 annual), Enterprise from USD 1,000; clients are not seats. Copy: client sign-off happens on the artifact itself, feeding `verified`. Avoid: request status workflow is not described publicly; status is staff-maintained rather than engine-derived — https://www.manyrequests.com/ [VERIFIED]

## Reference implementation

- **temporalio/samples-typescript** — MIT (LICENSE file; GitHub API reports NOASSERTION), 469 stars, pushed 21/10/2026. `expense/src/workflows.ts`: `timeoutOrUserAction(timeout)` sets handlers for `approveSignal`/`rejectSignal` and awaits `wf.condition(() => status !== TIMED_OUT, timeout)`, returning `TIMED_OUT` as an explicit value, then `expense()` only calls `payment` when `APPROVED`. That is our "wait with explicit timeout outcome" for `draft_ready`. `saga/src/workflows.ts`: `openAccount()` pushes a compensation onto a stack after each successful activity and unwinds on failure; model for reversing partial publishes. `sleep-for-days/src/workflows.ts`: `Promise.race([sleep('30 days'), condition(() => isComplete)])` for monthly reporting loops. Verdict: study only (we are not running a Temporal cluster) — https://github.com/temporalio/samples-typescript/blob/main/expense/src/workflows.ts [VERIFIED]
- **vercel/workflow** — Apache-2.0, 2,467 stars, pushed 21/10/2026. `packages/errors/src/index.ts` defines `FatalError` (with `FatalError.is()`) and `WorkflowWorldError` carrying `retryAfter`; `packages/core/src/create-hook.ts` defines the `token` hooks, `getConflict` and `dispose` for releasing a token; `packages/core/src/sleep.ts` exports `sleep(duration | Date | ms)`; `packages/core/src/step/get-step-metadata.ts` exposes `stepId` (its doc comment says use it "as part of an idempotency key") and `attempt`. `packages/world-postgres/` is a Postgres-backed world (queue, storage, retention), which is the self-host exit if Vercel's hosted world is ever unwanted. Verdict: adopt — https://github.com/vercel/workflow/blob/main/packages/core/src/step/get-step-metadata.ts [VERIFIED]
- **triggerdotdev/trigger.dev** — Apache-2.0, 16,592 stars, pushed 21/10/2026. `packages/core/src/v3/idempotencyKeys.ts`: `createIdempotencyKey(key, {scope})` defaults scope to `run` and hashes the key array plus injected scope; `makeIdempotencyKey` and `getIdempotencyKeyOptions` round-trip key and scope. `packages/trigger-sdk/src/v3/wait.ts`: `createToken` (serialises `timeout`), `retrieveToken`, `completeToken`, exported via `wait`. Verdict: adopt only for render/browser jobs that exceed Function limits; otherwise study — https://github.com/triggerdotdev/trigger.dev/blob/main/packages/core/src/v3/idempotencyKeys.ts [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| Duplicate `job.admitted` | unique `external_ref`; run-id lookup | nothing | second start returns existing run | engine |
| Crash between CAS and publish | outbox row `pending` older than 2 min | nothing (delay) | relay re-sends with same key | engine |
| Relay double-publish | consumer dedupe hit counter | nothing | consumer returns original result | Synthex intake |
| Provider 5xx/429 | step error class transient | "Waiting on provider, retrying, next update <time>" | back-off, then `failed` + `stuck` exception | engine → operator |
| Timeout after write | step timeout with side effect started | "Checking whether X went out" | `uncertain` → reconcile read → advance or retry once | engine |
| Scope changed mid-production | `scope.revision_accepted` while `handed_off` | "Paused: your change needs a re-check" | `stale` → founder re-admits | founder |
| Binding revoked | `resume` returns `binding_revoked` | "Stopped at your request" | `revoked`; nothing deleted | founder |
| Store unreadable | `store_unavailable` | "Status temporarily unavailable" (never a stale "on track") | retry read; do not act | engine |
| Agent loop | same error code ×3 | "A person is reviewing this" | `stuck` exception | operator |
| Low confidence | below policy threshold | nothing until resolved | `low_confidence` exception | operator |
| Client silent | wait deadline 5 days | reminder at 48 h | `client_silent` exception; call or close | operator |
| Hook resumed by forged request | HMAC verify fails before `resumeHook` | nothing | reject 401, alert | engine |
| Engine/vendor outage | health probe of workflow world | "Status temporarily unavailable" | runs resume from last step after recovery | operator |
| Workflow code changed mid-wait | replay divergence error | nothing | keep old deployment version until waits drain | operator |

## KPIs

| Metric | Definition | Target | Where measured |
|---|---|---|---|
| Silent stall rate | jobs in a main state past its SLA with no open exception ÷ active jobs | 0 (assumed) | nightly query on `cc_tasks` × `fulfilment_exceptions` |
| Duplicate side effects | effects with a repeated idempotency key that were executed twice | 0 | consumer dedupe log |
| Exception load | exceptions opened per job | ≤ 2 (assumed) | `fulfilment_exceptions` |
| Exception time-to-resolve | median `resolved_at − created_at` by role | operator < 4 business h; founder < 1 business day (assumed) | same |
| Admit-to-delivered lead time | `delivered` − `admitted` per service | website redesign ≤ 21 days (assumed) | `cc_task_events` |
| Low-confidence precision | share of `low_confidence` exceptions where the operator changed the draft | ≥ 50% (assumed; lower means thresholds too strict) | exception `resolution` |
| Client metric link | for CARSI/RestoreAssist jobs, days from `delivered` to first measured paid enrolment or trial sign-up attributed to the deliverable | candidate, not decided | [[cj-13-reporting-retention]] report |

## Australian legal specifics

- Orchestration itself creates records that may hold personal information (job events, exception cards, call ids). The Privacy Act 1988 and APPs apply as set out in [[cj-x4-privacy-consent-cost]] and its dossier; keep payloads to ids and hashes (R-X3-25). [INFERENCE] (from the linked CJ-X4 dossier's Privacy Act section)
- From 10/12/2026 APP 1 requires the privacy policy to describe automated decisions that significantly affect individuals. Confidence-threshold routing that only decides *whether a person reviews* is likely not such a decision; anything that auto-rejects a client's request could be. Flag for counsel: whether auto-routing to `cancelled` or auto-closing a silent client counts (see [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]). [UNCONFIRMED] (no source fetched this run; relies on the linked vault note)
- Client reminders and `client.action_requested` messages about an existing job are likely transactional rather than commercial under the Spam Act 2003; any reminder that promotes extra services is commercial and needs consent and unsubscribe. Needs counsel. [UNCONFIRMED] (no source cited or fetched this run)
- Australian Consumer Law: services must be supplied within a reasonable time; the `client_silent` and SLA timers are the evidence trail. Not legal advice. [UNCONFIRMED] (no source cited or fetched this run)
- Data location: Vercel Workflow stores run events in managed persistence; check region and retention before storing anything beyond ids (APP 8 if offshore). [UNCONFIRMED] (Vercel Workflow region and retention not read this run)

## Test pack

- **Environments**: Nexus preview deployment with `SFC_ADMISSION_ENABLED=on` and a separate Supabase branch database; Synthex preview with a stub intake endpoint that records idempotency keys; Vercel Workflow local world (`world-local`) for unit runs and the hosted world for one end-to-end run.
- **Injected clock** for all timers (48 h, 5 days, 30-day context) and a fault injector that can: fail a step N times with 503, kill the relay after publish, time out after a write, return `store_unavailable` from the port.
- **Seeded records**: one `crm_leads` row per persona; one active `nexus_service_bindings` row at revision 1 and a revoked revision 2 fixture; scope revisions 1 and 2; context captured 10 days and 31 days ago; signing key ids `k1` and `k2` (test-only values generated per run, never real keys).
- **Policy file fixture** with thresholds per action class, version `test-1`.
- **Synthetic personas (fictional)**: *Harbourline Carpet Care Pty Ltd* (test ABN from the ABR test range, website redesign, responsive client); *Mulga Ridge Training* (CARSI-like course provider, goes silent for 6 days); *Bluegum Restorations* (RestoreAssist-like, changes scope mid-production); *Test Founder* and *Test Operator* accounts on the founder allow-list.
- **Needs a human**: AT-X3-02 and AT-X3-06 (founder actions, run by a test founder account), AT-X3-21 (operator tapping resolve), and a one-off visual check that portal/voice status text for each side state reads truthfully.

## Sources

1. https://vercel.com/docs/workflows/pricing
2. https://workflow-sdk.dev/docs/foundations/errors-and-retries
3. https://workflow-sdk.dev/docs/foundations/hooks
4. https://trigger.dev/docs/idempotency
5. https://trigger.dev/docs/wait-for-token
6. https://trigger.dev/pricing
7. https://docs.temporal.io/encyclopedia/retry-policies
8. https://microservices.io/patterns/data/transactional-outbox.html
9. https://temporal.io/pricing (via [[wave1-L5-durable-agents]], not re-fetched)
10. https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules
11. https://zapier.com/blog/human-in-the-loop/
12. https://www.designjoy.co/
13. https://www.manyrequests.com/
14. https://github.com/temporalio/samples-typescript/blob/main/expense/src/workflows.ts
15. https://github.com/temporalio/samples-typescript/blob/main/saga/src/workflows.ts
16. https://github.com/temporalio/samples-typescript/blob/main/sleep-for-days/src/workflows.ts
17. https://github.com/vercel/workflow/blob/main/packages/core/src/step/get-step-metadata.ts
18. https://github.com/vercel/workflow/blob/main/packages/errors/src/index.ts
19. https://github.com/triggerdotdev/trigger.dev/blob/main/packages/core/src/v3/idempotencyKeys.ts
20. https://github.com/triggerdotdev/trigger.dev/blob/main/packages/trigger-sdk/src/v3/wait.ts
21. https://github.com/hatchet-dev/hatchet
