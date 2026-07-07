---
type: sketch
component: prove-it-gate
status: draft
created: 2026-07-08
---

# Sketch 08 — Prove-It Gate (Cap 5, RA-7014)

## Why this first

It's the **only** capability not blocked by provisioning (OSS + Anthropic, both in hand), and it's
the trust foundation: without it, "ship Caps 1–4 agentically" means shipping unproven agent changes
into production on faith. Get this right once and every other capability inherits a real gate.
Full spec: [[capability-library-2026-07-08]] §5. Grounds: [[agentic-ai-engineer-mutagent-2026-07-08-ingest]],
[[agents-building-agents-graziano-2026-07-08-ingest]].

## The shape (fat marker)

```
  agent change ─► [ OFFLINE GATE ]  green? ─► ship   |  red? ─► block (tao-loop won't exit)
                    promptfoo/DeepEval
                    golden dataset + BINARY judge
                         ▲                         PROD ─► [ ONLINE EVAL ] sampled traces
                         │  new failure case              Langfuse → cluster → triage
                         └──────────────────────────────────────────┘
                    [ SELF-HEALER ]  branch-per-hypothesis, keep-on-improve/rollback-on-regress
                                     (eval script + dataset are READ-ONLY to the agent)
```

Four moving parts: **golden dataset** (input→expected, incl. tool-chain), **binary judge**
(pass/fail, calibrated <20% expert-disagreement), **blocking gate** (tao-loop termination criterion),
**self-healer** (optimizes the agent, never the scorer).

## Thinnest end-to-end slice (ship this first)

promptfoo + **one** golden dataset for **pm-core** (≥15 cases), wired as a **non-blocking** CI check
that posts a score artifact. No judge calibration, no blocking, no self-healer yet. Proves the loop
end-to-end on real CI before it can hurt anything.

## Appetite (rough — firm up in the pitch)

Thin slice ~3d. Full offline blocking gate on one agent ~1–2w. Online eval + self-healer = separate
later appetite (L) — do NOT bundle.

## RABBIT HOLES (grill these — don't fake-answer)

- **RABBIT HOLE:** which pilot agent — `pm-core` (my assumption) or a cheaper/narrower one with a
  clearer pass/fail? The pilot sets the dataset conventions everything copies.
- **RABBIT HOLE:** judge model — a calibrated Sonnet-tier judge from the registry, or Opus for the
  gate? Cost vs stability trade; needs the calibration harness before it can gate.
- **RABBIT HOLE:** online-eval trace store — self-host Langfuse on Railway (no vendor lock, more ops)
  vs Braintrust (managed, faster, external). Only matters at the online-eval stage, not the slice.
- **RABBIT HOLE:** self-healer autonomy — how far does branch-per-hypothesis run unattended before a
  human gate? Ties to [[autonomy-ladder]]; the anti-gaming guardrails (SHA-256 read-only eval +
  dataset, 5-revert restore) are non-negotiable but the loop's leash length isn't decided.
- **RABBIT HOLE:** relationship to the existing **L6 quality gate** + `judge`/`opus-adversary` —
  Prove-It is the *empirical* gate; those are the *design/adversarial* gate. Confirm they compose and
  don't double-block or contradict.

## NO-GOS (explicit)

- NO self-healing agent that can edit its own eval script or golden dataset (gaming). Ever.
- NOT gating all agents on day one — one pilot, prove it, then widen.
- NO bespoke eval framework — wire promptfoo/DeepEval, don't build.
- NO Sentry (estate rule) — telemetry via lib/observability.
- NOT flipping the gate to blocking until the judge clears the <20% calibration bar.

## Next gate

Grill this sketch (one question at a time, founder answers the rabbit holes) → Pitch with firm
appetite → RA-7014 build slice 1. No code before the grill (Hard Rule 1).
