---
type: grill
component: control-panel-shell
sketch: ../Sketches/12-control-panel-shell.md
status: resolved
created: 2026-07-09
---

# Grill transcript — Control Panel shell (UNI-2339)

Run mode: estate-as-answerer (founder directive 2026-07-09 — "use grill-me/spm to
provide the answers"). Questions answerable by evidence were answered from it (grill
rule 7); genuine taste calls carry the recommendation as the working answer, flagged
**[override open]** for Phill.

## Q1: Replace /founder/command-centre in place, or build a parallel route with cutover?
**Recommendation:** in place, progressively — shell + hero first, existing sections migrate inside it.
**Answer (evidence):** UNI-2306/#639 retired duplicate dashboards to ONE canonical deck; the estate's anti-duplicate-surface precedent is ratified.
**Resolution:** DECIDED — in-place progressive reshell.

## Q2: Which register wins where canvas and current deck conflict?
**Answer (evidence):** #708–#710 reconciled the canvas to canonical Nexus tokens (Syne + JetBrains Mono, #0e1014 ground, --surface-1..5, Candy Red signal-only) — merged, thrice-reviewed. Canvas register wins.
**Resolution:** DECIDED.

## Q3: Revive PipelineBoard (currently dead code) as the Pipeline section?
**Recommendation:** yes, read-only in phase 1.
**Answer (evidence):** the component exists (spun from canvas); UNI-140 audit proved crm_opportunities has NO write routes — stage-dragging needs routes that don't exist.
**Resolution:** DECIDED — read-only board phase 1; opportunity write routes are their own future slice.

## Q4: Approval queue affordances — act or recommend?
**Answer (evidence):** UNI-2234 — safeToAutoExecute hardcoded false at 9 sites, founder sign-off required. Canvas already drew "recommendation-only approvals".
**Resolution:** DECIDED — recommendation-only until UNI-2234's matrix is signed.

## Q5: Hero band "today's priorities" data source?
**Answer (evidence):** founder-workboard.ts shipped 2026-07-09 — Linear top-5 assigned-by-priority IS today's priorities. Zero new plumbing.
**Resolution:** DECIDED.

## Q6: Glassmorphic backdrop-filter across ~30 tiles — perf risk?
**Recommendation:** measure in slice 1 (Lighthouse + a low-end profile); auto-degrade to solid surfaces if main-thread jank.
**Resolution:** RABBIT HOLE — perf budget check inside slice 1, not a blocker.

## Q7: 30+ custom hexagon marks (canvas bans icon libraries) vs lucide already in nav?
**Recommendation [override open]:** lucide stays for phase 1 (nav manifest already ships it); custom marks land as a polish fast-follow. Rationale: marks are pure polish; blocking the shell on 30 bespoke SVGs inverts value order.
**Resolution:** DECIDED (recommendation) — flagged for founder override.

## Q8: Voice summaries / 3D visualisations (UNI-2133 vision)?
**Resolution:** NO-GO for this pitch — UNI-2133 remains its own future epic; this pitch is the 2D shell only.

## Q9: Touch the apps/empire canvas copies?
**Resolution:** NO-GO — reference-only app, per root CLAUDE.md.

## Q10: Appetite?
**Recommendation:** 1w — slice 1 (shell + hero + Priorities + Evidence sections) ≈ 3d; slice 2 (Pipeline read-only + Approvals + Agent fleet + polish) ≈ rest.
**Resolution:** DECIDED (recommendation) — 1w appetite, two slices.

---

## Final state

**Decided:** in-place progressive reshell · canvas token register wins · PipelineBoard read-only · approvals recommendation-only (UNI-2234 gate) · hero = founder-workboard top-5 · lucide phase 1 [override open] · 1w appetite.

**Rabbit holes:** glassmorphic perf budget (measured inside slice 1).

**No-gos:** voice/3D (UNI-2133 stays separate) · apps/empire copies.

**Appetite:** 1w

**Next step:** promoted to Pitches via the /spm spec (docs/specs on the repo + UNI-2339).
