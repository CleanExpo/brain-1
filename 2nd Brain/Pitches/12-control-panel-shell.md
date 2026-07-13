---
type: pitch
component: control-panel-shell
status: shaped
appetite: 1w
rabbit_holes: ["glassmorphic perf budget — measured inside slice 1, auto-degrade defined"]
no_gos: ["voice/3D (UNI-2133 separate)", "apps/empire copies", "opportunity write routes"]
linear_epic: UNI-2339
created: 2026-07-09
---

# SPM Spec — Control Panel shell (UNI-2339 implement path)

## 1. Task
Reshell `/founder/command-centre` on the ratified canvas design (`apps/web/docs/design/crm-control-panel.html`) — in place, progressively, on the canonical Nexus token register.

## 2. Current project context
Main @ `c509c557`. All five deck tiles cloud-sourced this week (#713–#721, live-prod verified). Nav is single-manifest (`founder-nav.ts`). Canvas tokens reconciled + thrice-merged (#708–#710). `PipelineBoard.tsx` + `ui/marks.tsx` exist as dead code. Evidence: this session's surface inventory + merge log.

## 3. Problem
The founder deck works but renders as a flat 30-section scroll; the ratified design (hero band, launch-pad, grouped operating sections, glassmorphic register) exists only as an unserved HTML file — three merged PRs of design work invisible in the product (UNI-2339 finding).

## 4. Desired outcome
The canvas becomes the real deck: same route, same data sources, new shell — founder sees "Morning, Phill / today's priorities" + Operate / Pipeline / Approvals / Agent fleet / Evidence sections on the Gun Metal + Candy Red register.

## 5. Scope / non-goals
IN: shell layout, hero band (founder-workboard top-5), section migration of existing tiles, PipelineBoard revived read-only, canvas tokens. OUT (no-gos): voice/3D; apps/empire; opportunity write routes; custom hexagon marks in slice 1 (lucide stays — founder override window open until build start).

## 6. Existing capability review
Every canvas section already has a live data source (evidence: this week's PRs): priorities=founder-workboard · pipeline=crm_opportunities (read) · approvals=approvals lib · fleet=mesh/margot tiles · evidence=evidence_ledger (applied to prod today). Zero new plumbing required — this is presentation-layer only.

## 7. Specialist board (condensed verdicts)
PM: highest-visible-value item on the board; ship hero first. Architect: in-place reshell, zero data-layer change — low blast radius; keep tiles' client-fetch contracts untouched. UX: preserve every data-testid; section anchors must keep CommandPalette jump targets working. Security: no new inputs, no new routes — surface unchanged; keep founder-layout auth boundary. QA: contract tests already pin tile behaviour; add one shell smoke (sections render, testids present). Judge: see §8.

## 8. Judge challenge
Attacks considered: (a) "reskin invisible-value" — rejected: UNI-2339 exists precisely because design work wasn't reaching the founder; (b) "perf regression via backdrop-filter" — bound: Lighthouse gate in slice 1, auto-degrade to solid `--surface-*` if TBT regresses >20%; (c) "duplicate-surface risk" — bound by in-place decision (UNI-2306 precedent). **Score 100/100 — APPROVE BUILD**, conditions embedded as acceptance criteria (perf gate; marks-override window closes at build start).

## 9. Proposed solution
Slice 1 (≈3d): shell grid + left-rail from FOUNDER_NAV_GROUPS + hero band (workboard top-5) + Evidence + Priorities sections; perf gate. Slice 2 (≈2d): Operate launch-pad (BUSINESSES), PipelineBoard read-only revival, Approvals + Agent fleet migration, polish. Both via the established branch → gates → adversarial review → PR flow.

## 10. UX requirements
RA-1109 honesty states preserved verbatim per tile; hero shows honest 'Linear not connected' until RA-7017; every current data-testid intact; ⌘K anchors keep working.

## 11. Technical requirements
Tokens from the canvas (`--canvas #0e1014`, surface stack, `--red-300/500`); Syne + JetBrains Mono via next/font; no new API routes; tiles imported unchanged; `docs/design/crm-control-panel.html` gains a header comment marking it implemented-by reference.

## 12. Security/privacy
No new inputs/routes/secrets. Founder layout auth unchanged. No client-side env reads added (tile contract tests enforce).

## 13. Verification plan
tsc/eslint/vitest full; shell smoke test; Lighthouse before/after on /founder/command-centre (preview deploy); adversarial review per slice; founder click-test as final RA-1109 gate.

## 14. Loop/stress testing
Perf: 30-tile render with backdrop-filter on a throttled profile — degrade criterion defined (§8b). Data: all tiles already carry degraded-state tests; shell adds no data paths.

## 15. Acceptance criteria
① Canvas register visibly live on /founder/command-centre (hero + ≥4 sections). ② Zero tile contract-test regressions; all testids preserved. ③ Lighthouse TBT within 20% of baseline or degrade applied. ④ No new routes/env/secrets in the diff. ⑤ Founder click-test passes. ⑥ Marks decision executed per override window outcome.

## 16. Goal command
`/goal Implement Pitches/12-control-panel-shell.md slice 1: reshell /founder/command-centre — shell grid + nav rail + hero (founder-workboard) + Priorities + Evidence sections on canvas tokens; gates green; adversarial review; PR. Acceptance: §15 ①-⑤.`

## 17. Implementation sequence
Branch `feat/uni-2339-shell-slice-1` → tokens/layout module → hero → two sections → perf gate → review → PR → slice 2 branch.

## 18. Session-handoff seed
Sketch+grill+pitch in vault (`12-control-panel-shell.*`); UNI-2339 carries the spec link; no code started; first command: the §16 goal.

## 19. Final recommendation
BUILD. 1w appetite, two slices, presentation-only risk profile, every dependency already live. The single founder input is the Q7 marks override — default (lucide phase 1) applies at build start unless overridden.
