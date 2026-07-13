---
type: sketch
component: prove-it-gate
status: shaped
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

- **RESOLVED (founder GO 2026-07-08):** pilot = **`provider_router`**, not `pm-core`. Ground truth:
  `pm-core` is not in the Pi-Dev-Ops repo; `provider_router` is, is deterministic (clean code-checkable
  golden cases, no judge), and is Cap 1's own surface — so the eval doubles as Cap 1's regression guard.
  Slice 1 shipped: PR #525, 18 cases, CI-green non-blocking. Repo is Python/uv → DeepEval/pytest path.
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

## Grill resolution 2026-07-08 — online-eval section (Cap 5 slice 4)

Grilled and resolved in [[../Grills/08b-prove-it-gate-online-eval.md]]: 3-day appetite,
smallest safe version (flag-off redacted capture → human-gated synthetic-paraphrase
promotion CLI); NO-GO on client-derived text in git; judge-suggests/human-decides
labeling; feedback_loop only with a quantified widening trigger; existing blocking CI
gate is the drift response. The online-eval trace-store rabbit hole above is closed
(ADR-006 Board closure: in-repo, no platform). Next: /spm → build.
