---
type: pitch
component: nexus-mission-control
status: shaped
appetite: 2w
sketch: ../Sketches/13-nexus-mission-control.md
grill: ../Grills/13-nexus-mission-control.md
rabbit_holes: ["$2B trajectory model — separate shaping (Q10)", "governed Brain/Pi-CEO bridge via signals/ingest seam (Q6)", "operator-gateway deletion + salvage review (Q8)", "live voice path verification (Q11 gate)"]
no_gos: ["no in-app secrets/merge/migration/deploy/spend", "no sensing outside the scout charter", "no fabricated values — unavailable beats fallback", "no fourth dashboard", "no apps/empire work", "no auto-created Linear epic"]
linear_epic: TBD
created: 2026-07-27
---

# Pitch — Nexus Mission Control: the founder-decision queue with receipts

## Problem

Empire state is scattered across 44 `/founder/*` destinations, Linear, GitHub, Vercel, Supabase,
the Second Brain vault and three machines. Mission Control has been built surface-first three
times and each time produced a status display — "no decision affordance; every priority is a
deep-link out to Linear." Phill still synthesises across five systems himself; that synthesis is
the 60-second problem. Meanwhile the largest surface in the app (`hermes/operator-gateway`) is
static fiction, and honest-state primitives (`SourceBadge`) render a seed number on fetch failure —
the exact opposite of the founder's Q4 contract.

## Appetite

**2 weeks.** Slice 1 (week 1): honesty substrate + the CCW proof slice + placement. Slice 2
(week 2): the governed scout contract. Anything that does not fit is cut, not extended.

## Mandatory sequencing rule (binds every move below)

Every presented row and every confirm sheet **binds to an immutable snapshot / evidence
version**. Background refresh may never silently reorder or retarget a row while Phill is
acting on it. Immediately before any mutation, the expected version is revalidated; if it
changed, the action **aborts** and requires a refreshed confirmation. No move that renders a
row or wires an action is acceptable without this binding.

## The 18-move spine

Each move is concrete and carries its own verify. Slice 1 = moves 1–14; slice 2 = moves 15–18.

1. **Widen the honesty primitive.** `SourceBadge` `SourceMode` gains `stale` and `unavailable`;
   every state renders `checkedAt`, while nullable `verifiedAt` renders its true age or **never
   verified**; `unavailable` renders no current value.
   *Verify:* unit tests cover fresh/stale/unavailable, never-verified and hard-expiry reasons;
   all 24 existing call sites still compile.
2. **Snapshot store.** Generalise the `dashboard_health` pattern into a Mission Control snapshot
   table with RLS, immutable `snapshot_version`, required `checked_at`, and nullable
   `verified_at`. Collectors never hold service-role; only the trusted server-side ingest/snapshot
   writer may use it after signed machine authentication, never a browser, agent or local bridge.
   Sandbox-first per the Wave 3 guardrails.
   *Verify:* migration applied in sandbox; a read returns
   `{value, source, checkedAt, verifiedAt|null, version}`; a never-verified fixture cannot default
   `verified_at` or `reported_at` to creation time.
3. **Reachable read adapters.** CRM, Linear, GitHub invoke-time fan-out, independently
   timeboxed, each returning `{data | stale | unavailable, checkedAt, verifiedAt|null, citation}`.
   *Verify:* adapter contract tests, including timeout → `unavailable` (never a seed).
4. **Admission resolver (Q2).** Founder-authority allowlist turns reads into decision rows;
   every rejection writes a "why not admitted" audit row.
   *Verify:* fixture matrix admits/rejects exactly per the four allowlist conditions.
5. **Cost-of-waiting (Q5).** `authority_class_weight × age_of_block × downstream_lane_count`,
   computed only from cited evidence rows; the arithmetic string renders on the row.
   *Verify:* golden tests reproduce every score from the evidence rows alone.
6. **Row + `⋯` menu + confirm sheet (Q4a).** Reads fire immediately; every mutation opens the
   sheet showing EVIDENCE / SCOPE / ROLLBACK; a mutation missing any field fails the build.
   *Verify:* contract test plus a deliberately-incomplete fixture that fails compilation/lint.
7. **Snapshot binding (sequencing rule).** Rows and sheets carry `snapshot_version`; refresh
   never reorders/retargets mid-action; pre-mutation revalidation aborts on version drift.
   *Verify:* forced-refresh race test — the mutation aborts and demands re-confirmation.
8. **Narrow execute (Q3).** Exactly three in-app actions: Linear state change · approval-queue
   release · in-app feature flag. Receipt row on every action (decided_by, timestamp, evidence,
   unblocked lanes).
   *Verify:* each action leaves a receipt; the action registry contains exactly these three.
9. **Escorted handoff (Q3).** Deep-link with context pre-filled per dangerous class (env-var
   page, PR merge, migration branch); same confirm sheet; receipt on confirm.
   *Verify:* link-target tests per class; proof no mutating network call fires in-app.
10. **CCW thinnest slice end-to-end.** "CCW is blocked on me — release or accept the delay"
    from real CRM + Linear + GitHub reads, then deliberately kill one source.
    *Verify:* live decision row with cited evidence; killed source renders honest
    `unavailable` with `checkedAt` and prior `verifiedAt` only if one exists — never a blank,
    never a guess or manufactured timestamp.
11. **Replace the deck home (Q9).** The queue becomes `/founder/command-centre` in place;
    existing redirects intact.
    *Verify:* route smoke test; diff introduces no new dashboard route (UNI-2306 precedent).
12. **Quarantine operator-gateway (Q8).** Flag off; removed from `FOUNDER_NAV_ITEMS`.
    *Verify:* nav manifest has no entry; flagged-off route unreachable; deletion tracked as a
    separate task, not in this epic.
13. **Honest unavailable for Brain + Pi-CEO (Q6).** Both chips hard-wired `unavailable`, showing
    prior `verifiedAt` only if one exists, otherwise **never verified**, plus `checkedAt`; no
    local-filesystem fallback imported.
    *Verify:* static check — no `fs`/`execFile` imports in mission-control modules; chips
    render the unavailable state.
14. **Daylight register (Q7).** The queue ships on daylight tokens; no glassmorphism.
    *Verify:* default-theme assertion plus visual review against the doctrine.
15. **Scout registry + deterministic collectors (Q12).** Per-rule charter rows (approved
    fields, source owner, steward=Margot, accountable=Phill, cadence, retention, budget,
    expiry, removal condition); collectors ride signed webhooks / existing `integration_*`
    tables; no model calls in collection.
    *Verify:* registry rows exist for the launch rules; collector run log shows zero model
    invocations; every rule names its source owner.
16. **Scout budget + pause.** AUD-cent ledgers reset daily at 00:00 Australia/Brisbane and
    monthly on day 1; throttle at A$4/day or A$80/month and pause before the next call when
    either reaches A$5/day or A$100/month. Reserve estimated cost before calls and reconcile
    delayed provider billing. Independent global and per-source pause; auto-pause on budget,
    credential anomaly, or three verification failures; snapshot preserved and readable
    within 60 seconds while paused.
    *Verify:* simulated breach pauses collection, cancels queued analysis, and the pane
    still reads from the preserved snapshot.
17. **Red thresholds + dedup + routing.** Only the eight deterministic red rules (CCW P0/P1 ·
    first response >30m · explicit churn risk · failed prod deploy · repeated prod-health
    failure · security/credential anomaly · budget exhaustion · critical source unavailable
    two windows); fingerprint source+entity_type+entity_id+rule_id+rule_version+threshold_window,
    enforced by uniqueness test; one incident until reset, 6h cooldown, re-alert only on
    severity/material evidence change, one resolution; red →
    Phill, Margot and source owner with source/time/evidence/scope/next action/deep link;
    amber stays in the pane + 07:00 brief; unresolved red after 30m → Board.
    *Verify:* fixture storm fires exactly once per incident; alert payload carries all six
    fields; no alert path can reach an action route (**no alert grants execution authority**).
18. **Freshness + expiry enforcement.** Windows 15m CCW/production · 1h delivery · 24h
    finance/wiki. Within SLO = `fresh`; past SLO = `stale`; verified fetch failure or hard expiry
    2h/24h/7d = `unavailable`. `checkedAt` is always present; prior `verifiedAt` is retained only
    if it exists. `expired` is a reason, not a fourth display state.
    *Verify:* clock-controlled tests flip fresh → stale → unavailable at exact boundaries and
    fetch-failure tests flip immediately, including a never-verified fixture.

## Branch points

- **B1 — after move 10 (CCW proof).** Kill-one-source honesty proof green → proceed to
  placement (11–14). If it fails, stop and fix the substrate; the surface does not expand on
  a dishonest base.
- **B2 — after move 14 (slice-1 gates).** All slice-1 acceptance gates green → scout build
  (15–18). Otherwise the remaining appetite goes to hardening slice 1 and Q12 re-enters
  shaping. Scout work never starts on an unproven pane.
- **B3 — Q11 voice gate (any time in slice 1).** Prove the Margot ElevenLabs path against the
  live system first. Verified → the spoken top-three (`[▶ read me the queue]`) enters slice-1
  scope. Dead or mesh-only → Mission Control ships without it and Q11 is re-costed as its own
  slice. The feature never hardens into scope on an unverified dependency.

## Risk register (separate approval required — NOT spine commitments)

1. **R1 — write-then-confirm mutation pattern.** Apply the mutation optimistically, verify
   post-action. Kept out of the spine: the spine ships confirm-before-write with pre-mutation
   version revalidation only. Adopting R1 changes execution semantics and requires its own
   founder approval before any build.
2. **R2 — dead-man's switch on the scout layer.** Auto-pause all sensing if steward
   attestation lapses. Kept out of the spine: the spine ships only the explicit global /
   per-source / auto-pause triggers in move 16. Adopting R2 adds a new availability-affecting
   authority and requires its own founder approval before any build.

*(Process correction carried from the grill: earlier session notes treated these as spine
features; they are reclassified here as register entries pending separate approval.)*

## Data-model correction carried into the build

`cc_decisions` records a **verdict, not execution state**. Any "decided-but-not-done" view
must join receipts / `cc_tasks` + `cc_task_events`; it may never be derived from
`cc_decisions` alone. Acceptance gate ⑦ enforces this.

## Thinnest end-to-end slice — CCW proof case

One decision class, one client: **"CCW is blocked on me — release or accept the delay."**
CRM (account + opportunities) + Linear (CCW-tagged blocked issues) + GitHub (open CCW-CRM
PRs) → one decision row with cited evidence and rendered cost-of-waiting arithmetic → one
governed action → receipt. Then kill one source deliberately and prove the row renders an
honest `unavailable` chip with `checkedAt`; retain prior `verifiedAt` only when it exists,
otherwise render **never verified**.

## Acceptance gates

① The CCW decision row renders in under 60 seconds from the latest verified snapshot. Every
source shows `checkedAt`; `verifiedAt` shows true age when present or **never verified**.
② Kill-one-source renders an honest `unavailable` chip with `checkedAt` and prior `verifiedAt`
only when one exists; never-verified is explicit — no seed, blank, fabricated value or timestamp.
③ Mutation path: the confirm sheet shows populated EVIDENCE / SCOPE / ROLLBACK, and the
forced-version-drift test aborts the action and demands refreshed confirmation.
④ A receipt row exists for every executed AND every escorted action.
⑤ In-app execution authority is exactly the ratified three actions; secrets, merge,
migration, deploy and spend are provably absent from the action registry.
⑥ Silent-on-clean holds: no outbound notification fires without a deterministic red rule;
scout spend stays under the caps in the breach-simulation harness; pause reads back <60s.
⑦ No surface or query represents "decided-but-not-done" from `cc_decisions` alone.

## Rabbit holes

- $2B trajectory model — separate shaping before any strip exists (Q10).
- Governed Brain/Pi-CEO bridge through the existing `signals/ingest` seam (Q6).
- Operator-gateway deletion + salvage review (Q8 follow-up task).
- Live voice path verification outcome and re-costing if negative (Q11 / B3).

## No-gos

Per the sketch NO-GOS, binding on every move: no always-on telemetry outside the scout
charter · no raw screens/private content/hours-worked evidence · no local-FS or `execFile`
from Vercel functions · no uncited claim or invented number · no new agent execution
authority or side-effect flag flips · no fourth dashboard · no service-role credential in
collectors · no `apps/empire` work · no PII in Stripe/Xero aggregates.

## Linear

Epic: **TBD — deliberately not created in this pass.** When opened, it maps 1:1 to this
pitch (vault Hard rule 6) and carries the sketch/grill/pitch paths for context reload.

Importable epic definition: [[NEXUS_MISSION_CONTROL_LINEAR_EPIC]]
(`../Specs/NEXUS_MISSION_CONTROL_LINEAR_EPIC.md`) — the 18 moves as issues M1–M18, gate issues
B1–B3, gates ①–⑦ as definition of done, and R1/R2 marked do-not-open. This pitch stays
authoritative; the spec reproduces, never rewords.
