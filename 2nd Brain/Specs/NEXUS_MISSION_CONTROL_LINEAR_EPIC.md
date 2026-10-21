---
type: spec
component: nexus-mission-control
status: ready-to-open
appetite: 2w
sketch: ../Sketches/13-nexus-mission-control.md
grill: ../Grills/13-nexus-mission-control.md
pitch: ../Pitches/13-nexus-mission-control.md
linear_epic: TBD
created: 2026-07-27
---

# Linear epic spec — Nexus Mission Control

**This spec is not the epic.** It is the importable definition of one. The epic stays
deliberately unopened (sketch NO-GOS, pitch `## Linear`) until Phill opens it. Per vault
Hard rule 6 it maps 1:1 to `../Pitches/13-nexus-mission-control.md`, which is authoritative —
**no move below is reworded**; where this spec and the pitch differ, the pitch controls.

## Build status — updated 27/07/2026

Branch `feat/uni-mission-control-m1-source-resolver`, cut from a freshly fetched
`origin/main` (`d08eba889`) in an isolated worktree. **Nothing pushed; epic still unopened.**

| Issue | State | Evidence |
|---|---|---|
| M1 classifier consolidation | **DONE** | `8063459ad` — 14 tests; 5 copies retired; false-live fixed |
| M2 snapshot table | **PARTIAL — blocked** | `98c5b9ba0` + `c58465de0` — writer + guards done; **SQL never executed** |
| M3 adapter fan-out | **DONE (contract)** | `d7c14d8b5` — 10 tests; concrete adapter instances still to bind |
| M4 admission allowlist | **DONE** | `7c49b9637` — 16 tests incl. exhaustive 16-combination matrix |
| M5–M18 | not started | — |

Gates at the last run: `tsc --noEmit` exit 0 · `eslint src/` exit 0 ·
`vitest run` **3737/3737 passing**.

### The one real blocker

**M2's migration has never run.** `supabase/migrations/20260727020000_mission_control_snapshot.sql`
exists and its shape is guarded by tests, but its four CHECK constraints are **[UNCONFIRMED]** —
reasoned, not executed. Verified on this machine: no `brew`, no `postgres`/`pg_ctl`/`initdb`
binaries, Docker client present but **no daemon**, `psql` 17.4 is a standalone client with no
server reachable. A local Postgres cannot be started at all.

Validating it needs a **Supabase database branch** — billable infrastructure, founder-gated per
the constitution. Until that runs, M2 stays open and M3's concrete adapters stay unbound, since
they would persist into a table that does not exist.

### Deviations from the plan, and why

- **M1 grew** to absorb the classifier consolidation (founder-ratified). Five copies retired, not
  six — `CoachBriefs:77` carved out as a different problem class.
- **M3 shipped the contract, not the instances.** `runAdapter`/`fanOut` are complete and tested;
  binding `linearAdapter`/`githubAdapter`/`crmAdapter` to live credentials waits on M2.
- **A pre-existing bug was fixed en route** (`34bf873aa`): `listInProgressPRs` used
  `deps.token ?? process.env.GITHUB_TOKEN`, conflating "caller said nothing" with "caller
  explicitly passed no token". Its no-token test passed in CI and failed on any machine with the
  variable set. Not part of any move; fixed because it masked the suite's true state.
- **Correction to earlier recon:** `crm_opportunities`/`crm_leads` were reported absent from
  migrations. That came from a stale 21/07 checkout. Against fresh `origin/main` both exist
  (`20260612020000_crm_leads.sql`, `20260612021000_crm_contacts_opportunities.sql`).

### Verification discipline applied to every move

Each move's core guarantee was **mutation-tested** — the protection was deliberately broken to
prove the tests catch it, then restored:

| Move | Mutation injected | Tests that failed |
|---|---|---|
| M1 | reinstate the false-live (`!hasValue → fresh`) | 2 |
| M2 | add `DEFAULT now()` to `verified_at` | 1 |
| M3 | fall back to a seed on adapter failure | 4 |
| M4 | allowlist → default-allow (`v.length > 0`) | 4 |

A passing suite that was written alongside the code is not evidence until it has been shown it
can fail.

---

## Epic

**Title:** Nexus Mission Control — the founder-decision queue with receipts

**Description:** Empire state is scattered across 44 `/founder/*` destinations, Linear, GitHub,
Vercel, Supabase, the Second Brain vault and three machines. Mission Control has been built
surface-first three times and each time produced a status display — "no decision affordance;
every priority is a deep-link out to Linear." Phill still synthesises across five systems
himself, and that synthesis is the 60-second problem. This epic replaces the status display
with a decision queue that answers one question: **"What is blocked on me — and can I release
it in one governed action?"**

**Appetite:** 2 weeks, fixed. Slice 1 = issues M1–M14. Slice 2 = issues M15–M18. Anything that
does not fit is cut, not extended.

**Context reload:** `../Sketches/13-nexus-mission-control.md` ·
`../Grills/13-nexus-mission-control.md` · `../Pitches/13-nexus-mission-control.md`

**Binding rule on every issue below.** Every presented row and every confirm sheet binds to an
immutable snapshot / evidence version. Background refresh may never silently reorder or retarget
a row while Phill is acting on it. Immediately before any mutation the expected version is
revalidated; if it changed, the action aborts and requires refreshed confirmation. No issue that
renders a row or wires an action may be closed without this binding.

---

## Slice 1 — issues M1–M14

### M1 · Consolidate the source classifier + widen the honesty primitive
**Implements:** Q4 · **Depends on:** — · **Labels:** `slice-1` `substrate` `honesty`

> **Scope amended 27/07/2026 (founder-ratified).** The pitch describes M1 as a union widening.
> Read-only inspection found the mode *decision* reimplemented six times with no shared export and
> inconsistent argument order. Of those six: two are effectively identical duplicates, three carry
> real behavioural divergence, and one (`CoachBriefs:77`) solves a different problem and is
> **carved out**. All six share the disqualifying gap — none can express `stale`. M1 absorbs the
> consolidation of the five client-state copies — no M1a/M1b split, because an intermediate state
> with two coexisting classifiers is worse than either endpoint.
> Full analysis, including whether the divergence is intentional:
> [[NEXUS_MISSION_CONTROL_M1_M3_SUBSTRATE]].

`SourceBadge` `SourceMode` gains `stale` and `unavailable`; every state renders `checkedAt`,
while nullable `verifiedAt` renders its true age or **never verified**; `unavailable` renders no
current value. One shared resolver replaces the five client-state copies at `WorkPacketLane.tsx:79`,
`ProviderUsageCockpit.tsx:55`, `MeshFleetTile.tsx:46`, `LiveAgentOperationsMap.tsx:31` and
`PortfolioHealthTile.tsx:62`. `CoachBriefs.tsx:77` maps a server-declared source field, has no
timestamp dimension to migrate, and stays as-is.

*Acceptance:*
1. Unit tests cover fresh/stale/unavailable, never-verified and hard-expiry reasons; all 24
   existing call sites still compile.
2. Exactly one exported resolver exists — `grep -rn "function sourceMode"` returns one definition,
   in the shared module.
3. The five client-state copies are deleted, and each former call site resolves identically to the
   shared implementation under a common fixture matrix. `CoachBriefs.tsx:77` is untouched and a
   test asserts it still compiles against the widened union.
4. **The `WorkPacketLane.tsx:79` false-live is fixed inside M1** (founder-ratified, not a separate
   bug): `loaded && !data && !error` currently returns `'live'` over absent data. A regression test
   asserts `unavailable`.
5. Refetch-over-existing-value renders the retained value at its true age, not `loading` — this
   pins the behaviour change at `MeshFleetTile.tsx:46`, which today discards a good value on any
   refresh while `PortfolioHealthTile.tsx:62` retains it.
6. A fixture with `verified_at = NULL` renders **never verified** and cannot produce a timestamp.

### M2 · Snapshot store
**Implements:** Q4 · **Depends on:** — · **Labels:** `slice-1` `substrate` `migration`

Generalise the `dashboard_health` pattern into a Mission Control snapshot table with RLS,
immutable `snapshot_version`, required `checked_at`, and nullable `verified_at`. Collectors never
hold service-role; only the trusted server-side ingest/snapshot writer may use it after signed
machine authentication, never a browser, agent or local bridge. Sandbox-first per the Wave 3
guardrails.

*Acceptance:* migration applied in sandbox; a read returns
`{value, source, checkedAt, verifiedAt|null, version}`; a never-verified fixture cannot default
`verified_at` or `reported_at` to creation time.

### M3 · Reachable read adapters
**Implements:** Q4 · **Depends on:** M2 · **Labels:** `slice-1` `substrate` `adapters`

CRM, Linear, GitHub invoke-time fan-out, independently timeboxed, each returning
`{data | stale | unavailable, checkedAt, verifiedAt|null, citation}`.

*Acceptance:* adapter contract tests, including timeout → `unavailable` (never a seed).

### M4 · Admission resolver
**Implements:** Q2 · **Depends on:** M3 · **Labels:** `slice-1` `resolver`

Founder-authority allowlist turns reads into decision rows; every rejection writes a "why not
admitted" audit row.

*Acceptance:* fixture matrix admits/rejects exactly per the four allowlist conditions.

### M5 · Cost-of-waiting
**Implements:** Q5 · **Depends on:** M4 · **Labels:** `slice-1` `resolver`

`authority_class_weight × age_of_block × downstream_lane_count`, computed only from cited evidence
rows; the arithmetic string renders on the row.

*Acceptance:* golden tests reproduce every score from the evidence rows alone.

### M6 · Row + `⋯` menu + confirm sheet
**Implements:** Q4a · **Depends on:** M5 · **Labels:** `slice-1` `surface`

Reads fire immediately; every mutation opens the sheet showing EVIDENCE / SCOPE / ROLLBACK; a
mutation missing any field fails the build.

*Acceptance:* contract test plus a deliberately-incomplete fixture that fails compilation/lint.

### M7 · Snapshot binding
**Implements:** sequencing rule · **Depends on:** M6 · **Labels:** `slice-1` `surface` `safety`

Rows and sheets carry `snapshot_version`; refresh never reorders/retargets mid-action;
pre-mutation revalidation aborts on version drift.

*Acceptance:* forced-refresh race test — the mutation aborts and demands re-confirmation.

### M8 · Narrow execute
**Implements:** Q3 · **Depends on:** M7 · **Labels:** `slice-1` `action` `authority`

Exactly three in-app actions: Linear state change · approval-queue release · in-app feature flag.
Receipt row on every action (decided_by, timestamp, evidence, unblocked lanes).

*Acceptance:* each action leaves a receipt; the action registry contains exactly these three.

### M9 · Escorted handoff
**Implements:** Q3 · **Depends on:** M7 · **Labels:** `slice-1` `action` `authority`

Deep-link with context pre-filled per dangerous class (env-var page, PR merge, migration branch);
same confirm sheet; receipt on confirm.

*Acceptance:* link-target tests per class; proof no mutating network call fires in-app.

### M10 · CCW thinnest slice end-to-end
**Implements:** proof case · **Depends on:** M8, M9 · **Labels:** `slice-1` `proof` `gate:B1`

"CCW is blocked on me — release or accept the delay" from real CRM + Linear + GitHub reads, then
deliberately kill one source.

*Acceptance:* live decision row with cited evidence; killed source renders honest `unavailable`
with `checkedAt` and prior `verifiedAt` only if one exists — never a blank, never a guess or
manufactured timestamp.

### M11 · Replace the deck home
**Implements:** Q9 · **Depends on:** B1 · **Labels:** `slice-1` `placement`

The queue becomes `/founder/command-centre` in place; existing redirects intact.

*Acceptance:* route smoke test; diff introduces no new dashboard route (UNI-2306 precedent).

### M12 · Quarantine operator-gateway
**Implements:** Q8 · **Depends on:** B1 · **Labels:** `slice-1` `placement` `hygiene`

Flag off; removed from `FOUNDER_NAV_ITEMS`.

*Acceptance:* nav manifest has no entry; flagged-off route unreachable; deletion tracked as a
separate task, not in this epic.

### M13 · Honest unavailable for Brain + Pi-CEO
**Implements:** Q6 · **Depends on:** M3 · **Labels:** `slice-1` `honesty`

Both chips hard-wired `unavailable`, showing prior `verifiedAt` only if one exists, otherwise
**never verified**, plus `checkedAt`; no local-filesystem fallback imported.

*Acceptance:* static check — no `fs`/`execFile` imports in mission-control modules; chips render
the unavailable state.

### M14 · Daylight register
**Implements:** Q7 · **Depends on:** M11 · **Labels:** `slice-1` `placement` `design`

The queue ships on daylight tokens; no glassmorphism.

*Acceptance:* default-theme assertion plus visual review against the doctrine.

---

## Slice 2 — issues M15–M18 (the governed scout contract)

### M15 · Scout registry + deterministic collectors
**Implements:** Q12 · **Depends on:** B2 · **Labels:** `slice-2` `scout` `governance`

Per-rule charter rows (approved fields, source owner, steward=Margot, accountable=Phill, cadence,
retention, budget, expiry, removal condition); collectors ride signed webhooks / existing
`integration_*` tables; no model calls in collection.

*Acceptance:* registry rows exist for the launch rules; collector run log shows zero model
invocations; every rule names its source owner.

### M16 · Scout budget + pause
**Implements:** Q12 · **Depends on:** M15 · **Labels:** `slice-2` `scout` `cost` `safety`

AUD-cent ledgers reset daily at 00:00 Australia/Brisbane and monthly on day 1; throttle at
A$4/day or A$80/month and pause before the next call when either reaches A$5/day or A$100/month.
Reserve estimated cost before calls and reconcile delayed provider billing. Independent global and
per-source pause; auto-pause on budget, credential anomaly, or three verification failures;
snapshot preserved and readable within 60 seconds while paused.

*Acceptance:* simulated breach pauses collection, cancels queued analysis, and the pane still
reads from the preserved snapshot.

### M17 · Red thresholds + dedup + routing
**Implements:** Q12 · **Depends on:** M16 · **Labels:** `slice-2` `scout` `alerting`

Only the eight deterministic red rules (CCW P0/P1 · first response >30m · explicit churn risk ·
failed prod deploy · repeated prod-health failure · security/credential anomaly · budget
exhaustion · critical source unavailable two windows); fingerprint
source+entity_type+entity_id+rule_id+rule_version+threshold_window, enforced by uniqueness test;
one incident until reset, 6h cooldown, re-alert only on severity/material evidence change, one
resolution; red → Phill, Margot and source owner with source/time/evidence/scope/next action/deep
link; amber stays in the pane + 07:00 brief; unresolved red after 30m → Board.

*Acceptance:* fixture storm fires exactly once per incident; alert payload carries all six fields;
no alert path can reach an action route (**no alert grants execution authority**).

### M18 · Freshness + expiry enforcement
**Implements:** Q4, Q12 · **Depends on:** M15 · **Labels:** `slice-2` `scout` `honesty`

Windows 15m CCW/production · 1h delivery · 24h finance/wiki. Within SLO = `fresh`; past SLO =
`stale`; verified fetch failure or hard expiry 2h/24h/7d = `unavailable`. `checkedAt` is always
present; prior `verifiedAt` is retained only if it exists. `expired` is a reason, not a fourth
display state.

*Acceptance:* clock-controlled tests flip fresh → stale → unavailable at exact boundaries and
fetch-failure tests flip immediately, including a never-verified fixture.

---

## Gate issues — open these as blocking issues, not prose

### B1 · CCW proof gate (after M10)
Kill-one-source honesty proof green → proceed to placement (M11–M14). If it fails, **stop and fix
the substrate**; the surface does not expand on a dishonest base.
**Blocks:** M11, M12, M14

### B2 · Slice-1 gate (after M14)
All slice-1 acceptance gates green → scout build (M15–M18). Otherwise the remaining appetite goes
to hardening slice 1 and Q12 re-enters shaping. **Scout work never starts on an unproven pane.**
**Blocks:** M15, M16, M17, M18

### B3 · Q11 voice-path verification gate (any time in slice 1)
Prove the Margot ElevenLabs path against the live system first. Verified → the spoken top-three
(`[▶ read me the queue]`) enters slice-1 scope. Dead or mesh-only → Mission Control ships without
it and Q11 is re-costed as its own slice. **The feature never hardens into scope on an unverified
dependency.**

*Known state as at 27/07/2026, from a read-only check of `apps/web`:* ElevenLabs is wired (21
files, 8 env-var names) but every route is **ElevenLabs Conversational AI** —
`ELEVENLABS_MARGOT_AGENT_ID`, `/api/pi-ceo/margot-voice/signed-url`, `/api/agent/voice/signed-url`.
There is **no text-to-speech route in `apps/web`**: zero matches for `text-to-speech`,
`textToSpeech` or `/v1/text`. The only synthesis in the repo is
`apps/web/scripts/brand-video-worker.mjs:134`, a build script. So B3 opens against a known gap —
credentials and a voice ID are reusable, the read-out route is net-new.

---

## Definition of done — acceptance gates ①–⑦

① The CCW decision row renders in under 60 seconds from the latest verified snapshot. Every source
shows `checkedAt`; `verifiedAt` shows true age when present or **never verified**.
② Kill-one-source renders an honest `unavailable` chip with `checkedAt` and prior `verifiedAt`
only when one exists; never-verified is explicit — no seed, blank, fabricated value or timestamp.
③ Mutation path: the confirm sheet shows populated EVIDENCE / SCOPE / ROLLBACK, and the
forced-version-drift test aborts the action and demands refreshed confirmation.
④ A receipt row exists for every executed AND every escorted action.
⑤ In-app execution authority is exactly the ratified three actions; secrets, merge, migration,
deploy and spend are provably absent from the action registry.
⑥ Silent-on-clean holds: no outbound notification fires without a deterministic red rule; scout
spend stays under the caps in the breach-simulation harness; pause reads back <60s.
⑦ No surface or query represents "decided-but-not-done" from `cc_decisions` alone.

---

## Do NOT open as issues

### R1 · Write-then-confirm mutation pattern
Apply the mutation optimistically, verify post-action. **Kept out of the spine**: the spine ships
confirm-before-write with pre-mutation version revalidation only. Adopting R1 changes execution
semantics and **requires its own founder approval before any build.**

### R2 · Dead-man's switch on the scout layer
Auto-pause all sensing if steward attestation lapses. **Kept out of the spine**: the spine ships
only the explicit global / per-source / auto-pause triggers in M16. Adopting R2 adds a new
availability-affecting authority and **requires its own founder approval before any build.**

*(Process correction carried from the grill: earlier session notes treated these as spine
features; they are register entries pending separate approval.)*

---

## Data-model correction binding on M8, M9 and gate ⑦

`cc_decisions` records a **verdict, not execution state.** Verified read-only at
`apps/web/src/lib/command-centre/decisions.ts:90` — a single `.insert(...)` with no update path —
and the DDL at `apps/web/supabase/migrations/20260604010000_cc_command_centre_phase2.sql:89–99`,
whose columns are `verdict` / `rationale` / `personas` / `at` with no `executed_at` or status
field. Any "decided-but-not-done" view must join receipts / `cc_tasks` + `cc_task_events`; it may
never be derived from `cc_decisions` alone.

---

## Sizing flag (raised against B2, not a re-cut)

The pitch declares 2w with slice 1 = M1–M14 and slice 2 = M15–M18. Fourteen issues in week one
against four in week two is lopsided, and M1–M3 (honesty primitive, snapshot store, adapters) are
substrate that historically consumes more than a third of an appetite. **This spec does not re-cut
the slices — the pitch is ratified.** It records the risk so B2 is evaluated as a real gate rather
than a formality, and so a slice-1 overrun is recognised as an appetite decision rather than
absorbed silently.

---

## Rabbit holes (not epic scope)

- $2B trajectory model — separate shaping before any strip exists (Q10).
- Governed Brain/Pi-CEO bridge through the existing `signals/ingest` seam (Q6).
- Operator-gateway deletion + salvage review (Q8 follow-up task).
- Live voice path verification outcome and re-costing if negative (Q11 / B3).

## No-gos (binding on every issue)

No always-on telemetry outside the scout charter · no raw screens/private content/hours-worked
evidence · no local-FS or `execFile` from Vercel functions · no uncited claim or invented number ·
no new agent execution authority or side-effect flag flips · no fourth dashboard · no service-role
credential in collectors · no `apps/empire` work · no PII in Stripe/Xero aggregates · no in-app
secrets/merge/migration/deploy/spend.
