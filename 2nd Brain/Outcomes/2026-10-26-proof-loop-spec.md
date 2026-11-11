---
type: outcome
component: proof-loop
status: shaped
created: 2026-10-26
---

# Outcome: Proof Loop spec (replace the false-positive system), 26/10/2026

**What was done:** a spec-only /spm run for LEAD-BRIEF-20261026-1015 item 4, on the Mini (session phill-mac-4a).
- Spec: `Wiki/ops/false-positive-controls-2026-10-26/spec.md`.
- Engineering requirements: a six-seat bench (boris, eng-failure, eng-observability, eng-test, eng-ai, eng-release) wrote `engineering.md`.
- Plan review: one round on the free Gemini lane, with a planted-defect control.

**Evidence:**
- `engineering_gate.py --spec` printed ENGINEERING_GATE_PASS (exit 0). A one-byte-changed copy of the spec was BLOCKED, proving the gate is not vacuous.
- Gemini plan review: real spec PASS with 0 P1 (`plan-review-r1-gemini.json`); planted AC-10 copy FAIL naming that AC (`plan-review-r1-planted-control.json`).
- Board job `M-PROOF-LOOP-SPEC` added to `/Volumes/Mini Mini 2T Storage/ops/jobs.json`, with a backup at `jobs.json.bak-20261026-proofloop`.

**What the bench found that the first draft missed:**
- The write gate (`done_mutation_gate.py`) is already wired on the Mini, while `donectl doctor` says it is not.
- The ops board renders none of the watchers' alerts.
- There is an unowned 283-line uncommitted donectl.py diff.
- The gate keys on the session folder, not the target.
- The draft invented a new grade ladder, which clashes with doctrine.

**Still missing:**
- Phill's verbatim request (only a paraphrase exists).
- The 12-rung Waterline table.
- Which cost-cap period is law ($20 per day, per week or per month).
- Owner of the donectl.py diff.

**Next action:** Phill answers three yes/no questions (spec §19). On yes to 1, Stage 1 is about a day of fail-open fixes plus two weeks of measurement, run in a `~/.claude` worktree under its own locked Done contract.

**Approval required:** Stage 3 (the Stop-hook install) is founder-gated. No build was started.
