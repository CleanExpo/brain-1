---
type: pitch
component: prove-it-gate
status: shaped
appetite: 1w
sketch: ../Sketches/08-prove-it-gate.md
grill: ../Grills/08-prove-it-gate.md
linear_epic: RA-7014
created: 2026-07-08
owner: tao-loop
---

# Pitch — Prove-It Gate (offline blocking gate)

## Problem
The estate wants to ship agent changes autonomously (Caps 1–4). Today nothing empirically proves an
agent still *behaves* correctly after a change — `session_evaluator` scores live build sessions, but
there is no pre-merge regression gate. "Ship agentically" without one means shipping unproven agent
behaviour on faith. Slice 1 (PR #525) proved the pattern on `provider_router` non-blocking; this
pitch shapes the move to a **calibrated, blocking** gate on one non-deterministic agent.

## Appetite
**1 week.** (Slice 1 already done, ~½d. Online eval + self-healer are a *separate* 2w follow-on
pitch — explicitly out of this appetite.)

## Solution (shaped from the grill)
A pre-merge, binary, golden-dataset regression gate — orthogonal to the design gate
(`judge`/`opus-adversary`) and the emit-quality gate (L6). Three slices inside the 1w:

1. **Slice 2 — golden dataset + binary rubric for one non-deterministic agent.** Reuse the
   `evals/` convention from slice 1. Judge = `claude-sonnet-5` via `provider_router` role `evaluator`
   (existing infra). Rubric returns **PASS/FAIL**, not a score. ≥15 cases, SME-reviewed.
2. **Slice 3a — judge-calibration harness.** 30–50 expert-labelled cases; measure judge↔expert
   disagreement + run-to-run variance. The gate may **not** go blocking until disagreement <20%.
3. **Slice 3b — flip to a blocking tao-loop termination gate.** Remove `continue-on-error` from
   `prove_it_evals.yml`; a red golden suite blocks merge. Verify a deliberately-bad PR is blocked.

## Rabbit holes
- Which non-deterministic agent is the slice-2 pilot (needs a clear PASS/FAIL surface) — pick at
  slice-2 start, not now.
- Braintrust vs Langfuse — deferred to the follow-on (online) pitch.

## No-gos
- Not flipping to blocking before the <20% calibration bar is cleared.
- Not gating all agents — one pilot, prove, then widen.
- No bespoke eval framework — DeepEval/pytest + promptfoo only.
- No Sentry — telemetry via lib/observability.
- Online eval + self-healer (slices 4–5) are NOT in this appetite — separate pitch.

## Follow-on (separate 2w pitch, not this cycle)
Slice 4 (Langfuse self-host on Railway → prod traces become golden cases) + Slice 5 (`eval-healer`:
loops autonomously until the golden suite is 100% green, then opens a PR — never auto-merges;
bounded by SHA-256 read-only eval+dataset and 5-revert-restore-and-escalate).

## Linear
Epic [[RA-7009]] → RA-7014. Slice 1 shipped (PR #525). Slices 2–3 = this pitch.
