---
type: grill
component: prove-it-gate-online-eval
sketch: ../Sketches/08-prove-it-gate.md
status: resolved
created: 2026-07-08
---

# Grill transcript — Prove-It gate, online-eval section (Cap 5 slice 4)

Scope: the "online eval + self-healer = separate later appetite (L)" section of the
sketch, as redefined by the ADR-006 Board closure (Pi-Dev-Ops PR #537: in-repo, never a
platform, never raw prod traces). Preceded by a Judge Report (2026-07-08, 73/100 NOT
APPROVED) whose three gaps — appetite, privacy bar, labeling loop — set this grill's tree.

## Q1: What's the appetite for online eval — and does it start now?
**My recommendation:** 3 days at the next Pi-Dev build window, smallest safe version only
(env-flagged OFF-by-default redacted capture + human-gated promotion CLI); the full 2-week
slice isn't justified at a 0.944 baseline with no drift incident ever observed.
**Phill's answer:** default
**Resolution:** DECIDED — 3-day appetite, smallest safe version, next build window. Full
L-appetite slice (auto-diagnostics, Linear auto-file) stays shelved pending evidence.

## Q2: May redacted client-derived thread text ever be committed to git?
**My recommendation:** NO-GO — git history is permanent, pii_redactor's ≥95% precision is
unverified on real threads, and the CCW privacy invariant is locked. Promotion works by
human-approved synthetic paraphrase; real text never leaves gitignored `.harness/`.
**Phill's answer:** No-Go
**Resolution:** NO-GO — client-derived text (redacted or not) never enters git. ADR-006
wording tightens from "sampled JSONL in git" to "synthetic-equivalent JSONL in git".

## Q3: Does the calibrated judge pre-label candidates, or is labeling purely human?
**My recommendation:** judge-suggests, human-decides — the judge CLI pre-labels candidates
locally to sort the review queue; nothing is written to `evals/golden/` except by explicit
human accept, so the anti-gaming "humans-only edit datasets" NO-GO stays intact.
**Phill's answer:** Default
**Resolution:** DECIDED — judge-suggests, human-decides.

## Q4: Sampling scope for the 3-day slice — feedback_loop only, or more agents?
**My recommendation:** feedback_loop only — sole LLM-in-the-loop classifier with prod
traffic, an existing 36-case golden set to measure lift against, and a known input shape.
**Phill's answer:** default
**Resolution:** DECIDED — feedback_loop only. Widening trigger (quantified per contrarian
review): other agents earn capture hooks only after ≥10 promoted cases exist AND at least
one promoted case has caught a regression the synthetic set missed; reassessed at the next
appetite decision, not on a timeline.

## Q5: What does "drift detected" trigger in this slice?
**My recommendation:** nothing new — promoted cases join the blocking `evals/` CI gate,
which IS the drift response; ad-hoc check is re-running `scripts/eval_feedback_loop.py`.
Alert machinery stays in the shelved L appetite.
**Phill's answer:** default
**Resolution:** DECIDED — no new trigger machinery.

---

## Final state

**Decided:**
- Appetite: 3 days, next Pi-Dev build window; smallest safe version only.
- Mechanism: env-flagged (default OFF) fire-and-forget capture of pii_redactor-redacted
  feedback_loop inputs → gitignored `.harness/eval-candidates/*.jsonl` → promotion CLI
  shows candidate + judge-suggested label + LLM-drafted synthetic paraphrase → Phill
  edits/accepts/rejects → accept writes the synthetic case + his label to `evals/golden/`;
  reject archives locally, writing nothing. A dataset file is written exclusively by
  explicit human accept — the LLM's paraphrase is an on-screen proposal only.
- Labeling: judge-suggests, human-decides.
- Scope: feedback_loop only; quantified widening trigger (≥10 promoted + ≥1 real catch).
- Drift response: the existing blocking CI gate; no new machinery.
- Implementation details owned by the agent within these constraints: flag name, sampling
  rate, candidate cap/pruning, capture placed fire-and-forget on the fail-soft path.

**Rabbit holes (to be revisited):**
- ~~pii_redactor's measured precision on real Linear threads~~ **RESOLVED 2026-07-08**:
  evaluated against 8 real Linear comment threads (RA team, prod-shaped: joined +
  4000-char cap) at the exact capture config (strictness=high, claude-print tier-0
  classifier). Zero structured-PII residuals in redacted output (both modes, regex
  sweep); classifier correctly caught the one true location reference (client-job
  suburb); independent LLM residual sweep flagged zero remaining PII classes across
  all 8. Known gray zone: a person-name-as-record-reference ("<name> demo") passed
  two independent LLM judges as non-PII — mitigated structurally by human review +
  synthetic-paraphrase-only promotion. One redactor bug noted: its SELF-precision
  score miscounts classify-only hits as false positives (scored 0.0 on the correct
  location catch) — cosmetic for capture (over-flagging is the safe direction), worth
  a small fix ticket. Verdict: redactor bar MET for capture; flag flip cleared from
  the redactor side.
- Whether the judge (calibrated on intent_router) needs a feedback_loop-specific
  calibration pass before its label suggestions are trusted for queue sorting.

**No-gos (explicitly excluded):**
- Client-derived thread text in git history — ever, redacted or not (Phill, verbatim
  "No-Go", 2026-07-08).
- Any eval platform / raw prod-trace ingestion (inherited, ADR-006 Board closure).
- Auto-labeling, auto-commit, CI changes, alert/diagnostics machinery in this slice.
- Self-healing agents editing eval scripts or datasets (inherited sketch NO-GO).

**Appetite (Shape Up time budget):** 3d

**Next step:** promote to `Pitches/` is unnecessary at this size — go straight to
`/spm` on the decided mechanism, then build in the next Pi-Dev window.
