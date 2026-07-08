---
updated: 2026-07-08
type: competitor-intelligence
source: internal QA — Recommendations & Remediation Report (3 of 20 planned runs, 18 issues logged)
---

# SerpentSpore Mould Assessment Form — Competitor QA Findings (2026-07-08)

Sam's "SerpentSpore" Mould Assessment Report is a Zoho Forms five-page linear wizard for mould/water damage inspections: (1) client/job intake, (2) site identification + building history, (3) external psychrometrics, (4) repeatable room-by-room assessment block (materials, HVAC, contents, psychrometrics, mould/ATP testing, water categorisation, photos; chains up to six rooms), (5) recommendations, remediation scope, sign-off, terms, glossary. Goal: a defensible, insurance-ready report from one submission.

## What they got right (bar to match or beat)

- Field design references IICRC S500/S520 with correct water category / mould condition classifications.
- Glossary + reference sections in the report itself — most competitor tools skip this.
- Searchable material dropdowns (ceiling/wall/floor) with realistic construction terms including asbestos-risk materials — real domain expertise.
- Conditional logic correct at the highest-stakes points: "Preliminary Advice only" hides external testing; Room 2 toggle hides/shows its whole field set.

## Where they failed (the transferable defect catalogue)

1. **CRITICAL — silent numeric corruption.** Every decimal/negative-accepting field (temperature, humidity, dimensions) silently mangles input instead of rejecting or rounding: `8.25 → 85`, `-2.3 → 2`. Psychrometrics are the evidentiary core of the report; every generated report is silently wrong. Liability-grade defect for insurance/legal reliance.
2. Room-chain conditional logic inconsistent — rooms 3–6 nav questions ignore earlier "No" answers.
3. The two "no report" options on the close-out page behave differently from each other.
4. "Mandatory" fields not enforced (site photos, site address) — submit reachable with major gaps.
5. Yes/No questions built as checkboxes → contradictory multi-select answers possible.
6. Single-line text fields for narrative answers.
7. Author-to-self notes and typos left in user-facing help text.
8. No auto-calculated room area — relies on a manually-typed formula hint.
9. Weak validation on dates and alphanumeric record numbers.

## The meta-lesson

Domain content was strong; the product still fails at the **data-integrity layer**. A defensible report tool lives or dies on: input validation that rejects loudly (never silently transforms), mutually-exclusive controls for mutually-exclusive answers, enforcement of anything labelled mandatory (especially photo evidence), derived values computed not typed, and submit gated on completeness. "Silently wrong environmental readings" is the exact failure class that destroys credibility in an insurance dispute.

## Estate actions

- **RestoreAssist reporting model:** verify each defect class has a guard (Linear ticket in RestoreAssist project — see [[restoreassist-product-facts]] context; RA's inspection/psychrometric inputs must prove decimals + negatives round-trip exactly).
- **CARSI training models:** the defect catalogue doubles as course material — digital documentation integrity for [[iicrc-content-initiative]]-aligned CEC content: why silently-transformed readings void defensibility, photo-evidence enforcement, S500/S520 classification correctness in digital tools.
- Competitive positioning: SerpentSpore is pre-launch quality; the moat claim for RestoreAssist reporting is *verified data integrity*, not field count.
