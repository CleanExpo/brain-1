---
type: grill
component: prove-it-gate
sketch: ../Sketches/08-prove-it-gate.md
status: resolved
created: 2026-07-08
---

# Grill transcript — Prove-It Gate (Cap 5, RA-7014)

## Q0: Pilot target
**My recommendation:** `provider_router` — in-repo, deterministic, doubles as Cap 1's regression guard.
**Phill's answer:** GO (2026-07-08).
**Resolution:** DECIDED — slice 1 shipped (PR #525, 18 cases, CI-green non-blocking).

## Q1: Build on the existing `session_evaluator` / `TAO_EVALUATOR`, or stand parallel?
**Context (explored):** the repo already has `app/server/session_evaluator.py` — a Sonnet-tier LLM
judge that **scores build sessions `OVERALL: n/10`** against `TAO_EVALUATOR_THRESHOLD=8`, provider-routed,
with retries + low-confidence alerts. That's a *live-session quality* judge, and it's *score*-based —
which tensions with Prove-It's *binary* + *golden-dataset regression* doctrine.
**My recommendation:** **Distinct gate role, shared infra.** Keep `session_evaluator` as the
live-session quality judge; Prove-It is the *pre-merge golden-dataset regression* gate (already in
`evals/` + its own workflow). Reuse the infra it proved out — `provider_router` for judge routing,
the alert plumbing — but Prove-It's judge is **binary pass/fail**, not the 8/10 score. Two gates,
one evaluator toolkit, no rewrite.
**Phill's answer:** default (accept recommendation).
**Resolution:** DECIDED — distinct gate role (pre-merge golden-dataset regression, binary), shared
infra with `session_evaluator` (provider_router routing + alerting). No rewrite of the live-session
score judge.

## Q2: Judge model + when it's allowed to gate?
**Context:** slice 1 needs no judge (deterministic). The judge enters at slice 2, on a
non-deterministic agent. The doctrine bar: **binary pass/fail**, calibrated to <20% disagreement vs
an expert-labelled set before it may gate.
**My recommendation:** **Sonnet-tier judge (`claude-sonnet-5`), reused from `session_evaluator`'s
`TAO_EVALUATOR_MODEL`** — cheap enough to run every PR, and calibration (not raw model strength) is
what earns trust. Escalate a *specific* rubric to Opus only if that rubric fails the <20% bar after
two prompt iterations. Never Fable (cost, and overkill for pass/fail). Judge routes through
`provider_router` role `evaluator` (already mid/Sonnet).
**Phill's answer:** Sonnet-tier judge (`claude-sonnet-5`).
**Resolution:** DECIDED — judge = `claude-sonnet-5` via `provider_router` role `evaluator` (verified
`mid` tier, `config.py:234` `EVALUATOR_MODEL="sonnet"`). Must clear <20% calibration bar before it
gates; Opus escalation only per-rubric after 2 failed iterations. Never Fable.

## Q3: How does the blocking gate compose with the existing L6 quality gate + judge/opus-adversary?
**Context:** the estate already runs an **L6 quality gate** (the review-panel that vetoes emits) and
`judge`/`opus-adversary` (design/adversarial gates). If Prove-It also becomes a *blocking* gate,
three gates could pile up — risk of double-blocking, contradiction, or gate-fatigue.
**My recommendation:** **Prove-It is the empirical/regression gate; keep it orthogonal, not stacked.**
Division of labour: `judge`/`opus-adversary` gate *design* (pre-build, is-this-the-right-approach);
L6 gates *communication/emit quality* (is-this-report-true-and-clear); Prove-It gates *behavioural
regression* (does-the-agent-still-pass-its-golden-cases). They fire at different lifecycle points
(pre-build / at-emit / pre-merge) so they don't double-block. Prove-It's blocking verdict is scoped
to golden-dataset pass/fail **only** — it never re-litigates design or prose. One-line rule for the
pitch: "each gate owns one question; Prove-It owns 'did behaviour regress?'"
**Phill's answer:** orthogonal.
**Resolution:** DECIDED — three orthogonal gates, one question each, different lifecycle points:
`judge`/`opus-adversary` = design (pre-build); L6 = emit quality (at-emit); Prove-It = behavioural
regression (pre-merge). Prove-It's blocking verdict is scoped to golden pass/fail only; never
re-litigates design or prose.

## Q4: Online-eval trace store — Langfuse self-host vs Braintrust (managed)?
**Context:** only matters at slice 4 (online eval on sampled prod traces → new golden cases). Not
needed for slices 1–3.
**My recommendation:** **Langfuse self-hosted on Railway** — the estate already runs Railway, it's
no-vendor-lock (matches the no-Sentry / self-host posture), and trace data stays in our own infra
(CCW privacy invariant). Accept the extra ops cost. Provisional: revisit only if Railway trace
volume/cost proves painful, then reconsider Braintrust.
**Phill's answer:** Langfuse self-hosted on Railway.
**Resolution:** DECIDED — Langfuse self-hosted on Railway (no vendor lock, traces stay in our infra).
Slice-4 concern only; provisional (revisit for Braintrust if Railway trace cost proves painful).

## Q5: Self-healer autonomy leash — how far unattended before a human gate?
**Context:** slice-5 `eval-healer` (branch-per-hypothesis, keep-on-improve/rollback-on-regress). The
anti-gaming guardrails are already NO-GOs (SHA-256 read-only eval+dataset, 5-revert restore,
humans-only edit datasets). Undecided: the leash.
**My recommendation:** autonomy-ladder — run unattended at L1 to a bounded budget, then open a PR
(never auto-merge; merge = L3/irreversible).
**Phill's answer:** autonomy-ladder — keep testing until all tests are 100% green.
**Resolution:** DECIDED — the healer loops **autonomously until the golden suite is 100% green**,
then **stops and opens a PR** (never auto-merges — merging a self-modified agent is L3/irreversible,
human-approved). Bounded by the locked guardrails so "until green" can't become gaming or runaway:
(a) eval script + golden dataset are SHA-256 **read-only** to the healer — it cannot reach green by
editing its own scorer; (b) **5 consecutive reverts → restore best snapshot + escalate to human**
(green unreachable, don't loop forever). Green means the *unmodifiable* golden cases pass, not a
moved goalpost.

---

## Final state

**Decided:**
- **Q0 Pilot:** `provider_router` (in-repo, deterministic, doubles as Cap 1 regression guard). Slice 1 shipped — PR #525, 18 cases, CI-green non-blocking.
- **Q1 Gate role:** distinct pre-merge golden-dataset regression gate, binary; shares infra with `session_evaluator` (no rewrite of the live-session score judge).
- **Q2 Judge:** `claude-sonnet-5` via `provider_router` role `evaluator`; must clear <20% calibration bar before gating; Opus escalation per-rubric only.
- **Q3 Composition:** three orthogonal gates — `judge`/`opus-adversary` (design, pre-build) · L6 (emit quality, at-emit) · Prove-It (behavioural regression, pre-merge). No stacking.
- **Q4 Trace store:** Langfuse self-hosted on Railway (slice-4; provisional).
- **Q5 Self-healer leash:** loops autonomously until golden suite 100% green → opens PR (never auto-merges); bounded by read-only eval/dataset + 5-revert-restore-and-escalate.

**Rabbit holes (to be revisited):**
- Braintrust vs Langfuse — only if Railway trace cost proves painful (Q4 provisional).

**No-gos (explicitly excluded):**
- Self-healer editing its own eval script or golden dataset (gaming). Ever.
- Gating all agents day one — one pilot, prove, widen.
- Bespoke eval framework — wire promptfoo/DeepEval, don't build.
- No Sentry — telemetry via lib/observability.
- Flipping to blocking before the judge clears the <20% calibration bar.
- Auto-merging a self-modified agent (merge stays human-gated / L3).

**Appetite (Shape Up):** slice 1 done (~½d actual). Remaining offline blocking gate on one agent = **1w**. Online eval + self-healer = separate later appetite (**2w**, do not bundle).

**Next step:** promote to `Pitches/08-prove-it-gate.md` — offline blocking gate (slices 2–3) as the shaped 1w cycle; online+self-healer (slices 4–5) as a follow-on pitch.
_(accumulates as questions resolve)_
