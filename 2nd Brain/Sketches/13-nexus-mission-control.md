---
type: sketch
component: nexus-mission-control
status: shaped
created: 2026-07-27
---

# Fat-marker sketch — Nexus Mission Control (rev 3, grill-closed)

Persisted 2026-07-27 from the plan-mode session state
(`~/.claude/plans/build-out-the-unite-group-clever-bunny.md`). Rev 2 lived only in that plan
file; this rev 3 folds in the closed grill — all of Q1–Q12 decided, transcript at
`../Grills/13-nexus-mission-control.md`.

## The reframe (Q1)

Mission Control is not a dashboard. It is a **founder-decision queue with receipts.**
Three surface-first builds produced status displays that answer "what is happening";
Phill still synthesised across five systems himself. The queue answers one question in
under 60 seconds: **"What is blocked on me — and can I release it in one governed action?"**

```
  INVOKE    Phill opens it. Nothing runs otherwise.
     │
  READ      render the latest VERIFIED SNAPSHOT immediately (<60s, no network in path)
     │      refresh fans out behind; sources: CRM · Linear · GitHub · Brain · Pi-CEO
  RESOLVE   founder-authority allowlist turns reads into DECISIONS, not tiles
     │      no decision exists without ≥1 cited evidence row
  PRESENT   one pane, rows ranked by cost of waiting, every claim footnoted
     │
  ACT       one governed action per row — execute narrow, escort the dangerous
```

## The row

```
+------------------------------------------------------------------+
| DECIDE   <the question, in Phill's words>                  [ ⋯ ]  |
|          why it's mine · cost of waiting (arithmetic shown)       |
|          evidence: [CRM ·2m] [Linear UNI-2299 ·14m] [GH #812 ·1h] |
+------------------------------------------------------------------+
```

- The `⋯` menu (Q4a): read-only actions fire immediately; any mutation opens a short
  confirm sheet showing EVIDENCE, SCOPE, ROLLBACK — all three populated or the action
  is not wired.
- Above the rows: one **source bar** — five chips, each `fresh | stale | unavailable`
  with `checkedAt` always present. `verifiedAt` is nullable: a source that has never verified
  renders **never verified**, not a timestamp manufactured from row creation. Second Brain and
  Pi-CEO stay honestly `unavailable` until a governed bridge exists (Q6). No trajectory strip
  (Q10 — no cited model exists yet).

## Snapshot honesty (Q4 — founder contract, verbatim in the grill)

1. Check time is unconditional — every source renders `checkedAt`; `verifiedAt` renders when one
   exists, otherwise the source says **never verified**.
2. `stale` is a first-class state — a real value with an honest age, distinct from failed.
3. `unavailable` beats a fallback — no seed number may occupy the slot of a live value.
4. State machine is closed: within SLO = `fresh`; past SLO = `stale`; a verified fetch failure or
   hard expiry = `unavailable`. `expired` is a reason, never a fourth display state.

## Snapshot binding (mandatory sequencing rule)

- Every presented row and every confirm sheet binds to an **immutable snapshot /
  evidence version**.
- Background refresh may never silently reorder or retarget a row while Phill is acting.
- Immediately before any mutation, revalidate the expected version; if it changed,
  **abort** and require a refreshed confirmation.

## Admission (Q2 — positive founder-authority allowlist)

ADMITTED only if ALL hold: (1) unblocker is founder-authority class — credential/secret,
merge & prod deploy, DB migration, spend, external/client commitment, autonomy-flag flip,
licence-critical approval; (2) ≥1 cited evidence row (source + age + link); (3) exactly one
governed action Phill can take now; (4) currently stalled — no agent-actionable next step.
Everything else rejected silently, with a "why not admitted" audit row.

## Action (Q3 — narrow execute + escorted handoff)

- **Executes in-app** (ratified, reversible): Linear state change · in-app approval-queue
  release · in-app feature flag.
- **Escorts** everything dangerous: deep-link to the exact destination, context pre-filled.
- Receipt written either way: `decided_by=phill`, timestamp, evidence, unblocked lanes.
- NEVER in-app: secrets · merge · migration · deploy · spend.

## Ranking (Q5 — computed, auditable)

`cost_of_waiting = authority_class_weight × age_of_block × downstream_lane_count`
Every input already sits in the cited evidence rows; the arithmetic renders on the row.

## Sensing (Q12 — governed scout contract, fat marker)

The pane is operator-invoked; the only outbound voice is **critical threshold pings under
the chartered scout contract** (full text: grill Q12; enforcement moves: pitch).

- WHY: sensing only for a chartered founder decision, client/revenue outcome, material risk.
- WHAT: six approved scopes only — CRM client/ticket/decision/health allowlist · Linear
  identity/state/priority/owner/blocker/timestamps · GitHub PR/check/release metadata ·
  infra deployment/health metadata · Stripe/Xero aggregates (no PII) · approved Brain/Pi-CEO
  page IDs and Board outputs.
- HOW: signed webhooks / existing integration tables preferred; local sources cross a
  one-way signed allowlisted bridge or stay `unavailable`; never local exec or raw screens.
  Collectors never hold service-role credentials. Only the trusted server-side ingest/snapshot
  writer may use service-role after signed machine authentication; the key never reaches a
  collector, browser, agent, or local bridge.
- WHEN: event-driven + 15m CCW/production · hourly delivery · daily 07:00 AEST
  finance/strategy. Freshness windows 15m/1h/24h; hard expiries 2h/24h/7d. A verified
  fetch failure flips to `unavailable` immediately, retaining prior `verifiedAt` only if one
  exists and always recording `checkedAt`; hard expiry uses the same display state.
- COST: deterministic collection, no model; only changed, deduped critical candidates may
  use low-cost reasoning. An AUD-cent ledger resets daily at 00:00 Australia/Brisbane and
  monthly on day 1; throttle at A$4/day or A$80/month and pause before the next call when
  either ledger reaches A$5/day or A$100/month. Reserve estimated cost before a call and
  reconcile delayed provider billing into the same ledgers.
- WHO: Phill accountable · Margot steward · every adapter/rule names a source owner.
- PAUSE: independent global and per-source pause — stops collection/events/model calls,
  cancels queued analysis, preserves the snapshot, reads back within 60s; auto-pause on
  budget, credential anomaly, or three verification failures.
- SPEAK: deterministic red thresholds only (CCW P0/P1 · first response >30m · explicit
  churn risk · failed prod deploy · repeated prod-health failure · security/credential
  anomaly · budget exhaustion · critical source unavailable two windows). Dedup on
  source+entity_type+entity_id+rule_id+rule_version+threshold_window, one incident until
  reset, 6h cooldown. Red → Phill, Margot,
  source owner with source/time/evidence/scope/next action/deep link; amber stays in the
  pane and the 07:00 brief; unresolved red after 30m → Board. **No alert grants execution
  authority.**

## Placement

- Replaces the deck home **in place** on `/founder/command-centre` (Q9, UNI-2306 precedent).
- **Daylight register stays** (Q7). No glassmorphism, no new register.
- Static `hermes/operator-gateway` quarantined behind a flag and removed from nav (Q8);
  deletion is a separate task.
- Spoken top-three (Q11) enters slice 1 **only after the live voice path is verified** —
  verification is the gate, not a parallel task.

## Thinnest end-to-end slice — CCW proof case

One decision class, one client: **"CCW is blocked on me — release or accept the delay."**
CRM + Linear + GitHub → one decision row, cited evidence, cost-of-waiting arithmetic →
one governed action → receipt. Then deliberately kill one source and prove the row renders
an honest `unavailable` chip with `checkedAt`; prior `verifiedAt` appears only when one exists,
otherwise **never verified** — never a blank, guess or manufactured timestamp.

## RABBIT HOLES:

- $2B trajectory model — no cited model exists; separate shaping job before any strip (Q10).
- Governed bridge for Second Brain + Pi-CEO — separate shaping through the existing
  `signals/ingest` seam; until then both chips stay `unavailable` (Q6).
- Operator-gateway salvage review — what of the 15 API handlers plus page route / ~11k lib lines is worth keeping
  before deletion (Q8 follow-up, own task).
- Live voice path — Margot ElevenLabs route asserted from memory, unverified; Q11 hangs on it.

## NO-GOS:

- NO always-on telemetry, presence, or productivity scoring outside the chartered scout rules.
- NO raw screens, messages, private content, or "hours worked" as evidence.
- NO local-filesystem reads or `execFile` from a Vercel function.
- NO blank panel — every source renders `fresh | stale | unavailable` with age and citation.
- NO uncited claim, NO invented number, NO fabricated "current" value.
- NO new agent execution authority; no flag flipped as a side effect of this build.
- NO fourth parallel dashboard — in place on `/founder/command-centre`.
- NO service-role credential in any collector or long-lived local process.
- NO new work in `apps/empire`.
- NO PII in Stripe/Xero scout aggregates.
- NO Linear epic auto-created — epic stays TBD until deliberately opened.
