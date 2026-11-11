---
type: engineering-requirements
spec: ./spec.md
spec_sha256: 75c01b0c69ab54d4eea78fb94b4a42046efa081609b80dabdf019c1111d5a16a
reviewer: bench
review_round: 1
seated: [boris, eng-failure, eng-observability, eng-test, eng-ai, eng-release]
contributed: [eng-ai]
reviewed_at: 2026-10-26T10:50:35+10:00
status: PASS
categories:
  data_model:         {state: DEFERRED, reason: "controls.json mixes synced definitions with per-machine runtime state; harmless until a second machine runs registry_check, which must not happen before the file is split into a synced definition file plus an untracked state file", by: boris}
  invariants:         {state: DECIDED, ref: "#invariants", by: boris}
  failure_modes:      {state: DECIDED, ref: "#failure-modes", by: eng-failure}
  interface_contract: {state: DECIDED, ref: "#interface-contract", by: boris}
  concurrency:        {state: DEFERRED, reason: "the only live race is the unlocked jobs.json read-modify-write, filed under failure_modes as AC-7b; drill-runner locking becomes real only when the Stage 2 drill runner file exists", by: boris}
  migration:          {state: DECIDED, ref: "#migration", by: eng-release}
  rollback:           {state: DECIDED, ref: "#rollback", by: eng-release}
  observability:      {state: DECIDED, ref: "#observability", by: eng-observability}
  budget:             {state: PRESCRIBED, ref: "#budget", by: eng-failure, blocking: false}
  test_oracle:        {state: DECIDED, ref: "#test-oracle", by: eng-test}
disagreements:
  - "rollback: eng-release PRESCRIBED a kill switch plus a tag-scoped uninstaller now. boris DEFERRED rollback until before the Stage 3 settings entry exists. The two are compatible: the prescription is written into the spec now, which meets boris's condition early. Merged as DECIDED."
  - "grade: the first draft defined a new FAIL/C/B/A/AA/AAA ladder. boris ruled it contradicts operating-procedures.md:17-19 and gauntlet-ship rung meanings. Spec amended to Ladder-S unchanged. No seat argued for the new ladder."
  - "scope: boris (principle 1) said the simple fail-open fixes were never compared with the full build. Spec amended so Stage 1 is the simple version plus measurement, and the registry is conditional. The other seats reviewed the full design and their prescriptions stay as the Stage 2 design."
---

# Engineering requirements: Proof Loop

**Process note.** The six seats ran cold, in parallel, on the first draft of the spec (round 1). Every blocking prescription was then written into the spec as amendment 1, so the spec now answers it, and those categories are DECIDED with the quote below. The spec author did that folding, not a seat. The one independent plan-review round in spec §17 (Cursor or OpenRouter swarm) confirms the folding is faithful. Until that round returns, this artifact is the bench's word plus the author's merge.

**What the bench found that the spec did not contain:**
- eng-failure found the spec's headline evidence was wrong. The write gate is already wired, and `donectl doctor` cannot see it.
- eng-observability found the ops board renders none of the watchers' alerts.
- eng-release found an unowned 283-line uncommitted donectl.py diff that would break the rollout.
- boris found three things: the gate keys on the session's folder, not the folder being written; there is a simpler version nobody had weighed; and the grade invented a ladder that clashes with doctrine.
- eng-test found the lock-time red can only ever be an absence red.
- eng-ai found the Jev ranker is an unevaluated, injectable control on a floating model alias.

## Invariants
boris (identity) and eng-ai (Stop-block lifetime).
> I1. Preflight resolves identity from the target path
> I2. A LOCKED contract allows writes only inside its own git root.
> It uses a per-session, per-HEAD block counter with a small N
Testable by the I1-I4 drills (Stage 1 row of §17) and AC-8.

## Failure modes
eng-failure, eng-observability and eng-ai. The gate is live and fails closed. The rollback must not pass through it. Alerts are not recorded as sent unless a real send happened. Every check has three states. Model-backed controls get injection drills.
> A Phill-run Terminal `.command` is the rollback path that does not pass through the gate.
> Every check is OK, FAIL or UNKNOWN
> Guardian, jev-cap, the digest and pc-board must all take `jobs.json.lock`.
> One planted-injection drill per model-backed control
Proved by AC-5, AC-7b and AC-7c.

## Interface contract
boris. There is no new ladder: Ladder-S unchanged, with one status-line interface that reaches the surfaces Phill reads.
> So there is no new ladder.
> `grade.py --claim <ref>` prints one status line.
Proved by AC-6.

## Migration
eng-release and boris. There are three roots and three version states. The watchers must become versioned before they are fixed. An applied-state ledger records each machine.
> Before Stage 1, the owner of the uncommitted donectl.py diff commits it to a branch or drops it.
> An applied-state ledger per host records
> **Three changes, three contracts (boris).**
Proved by AC-0 and AC-9.

## Rollback
eng-release and eng-failure.
> the per-machine kill switch `~/.claude/state/proof-loop.disabled` goes first
> Tested while the gate is denying (AC-10).
Proved by AC-10 on each machine.

## Observability
eng-observability, eng-failure and eng-release. A deadman outside the failure domain, a push alert, a staleness threshold per row, and a doctor that reads parsed hooks.
> STALE is a failure.
> A pull reader such as "ops board" counts as declared, not wired, until a drill proves the board renders the row.
> `doctor` reads parsed hook entries
Proved by AC-7, AC-7a and AC-8.

## Budget
eng-failure (prescribed, non-blocking). An unreadable, locked or renamed-column ledger makes the day's total UNKNOWN, with its own alert. The total is reported as a lower bound naming the failing ledger. Jev gets a per-run spend ceiling. The cap period conflict ($20/day in code, /week in doctrine, /month in a memory slug) is resolved in Stage 0 from the founder's record. The Stop-check latency budget (under 200 ms) binds at Stage 3.

## Test oracle
eng-test, eng-ai and eng-observability.
> At `verify`, before PASS, run `proof-discipline/mutate-assert.py --expect-fail` on a mutation of the changed lines.
> A drill is a true positive only when the expected finding is delivered
> The Jev golden-set drill fails when the score model is replaced by a constant.
Proved by AC-2, AC-4 and AC-7c.

## Independent plan review (round 1 of max 2)
- **Lane:** Gemini free lane, model gemini-3.8-flash (alias resolved), 26/10/2026. Codex was unavailable (401, per the lead brief). The reviewer had no part in writing this spec.
- **Brief:** Tier 2. Block only for security exposure, data loss, a broken build, an AC that cannot fail, or a rollback that cannot run.
- **Positive control:** the same model, run on a copy of the spec with AC-10 replaced by "restore the whole settings.json from the newest .bak; success is the restore exiting 0". It returned FAIL with exactly that AC as its P1 (plan-review-r1-planted-control.json).
- **Real spec:** PASS, 0 P1, 2 P2 (plan-review-r1-gemini.json). Both P2s were already recorded in the spec: the cost-cap period is resolved in Stage 0, and the ops board needs its own version control (left to its owner).
- **Result:** the folding of the bench prescriptions into amendment 1 was reviewed as faithful. No P1 needed fixing, so no round 2.
- **After the review** (spec hash d02467e7… to 579f75d2…), consistency edits only, from the lead's advisor check. Each brings the spec in line with what the bench already prescribed:
  - Stage 1 now puts the kill switch and selftest-before-reachable ahead of the identity fix to the live gate (eng-failure).
  - The §13 smoke line now matches AC-8 (eng-release).
  - Deduction D8 records the corrected headline.
  - Decision 2 now asks Phill to confirm the already-live write gate (eng-failure).
  - No category answer changed.
- **Re-hash 579f75d2… to 75c01b0c…**: two append-only additions, the founder's answers and the Stage 1 progress log (build state, the before-baseline, the kill-switch residual). No requirement changed.
