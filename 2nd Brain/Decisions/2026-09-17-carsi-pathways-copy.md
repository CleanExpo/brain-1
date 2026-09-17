---
type: decision
component: carsi-pathways-copy
status: pending-founder
created: 2026-09-17
queue: AQ-011
---

# CARSI pathways page: read the rewritten copy

**Recommendation: approve the rewrite.** It removes claims that could cost CARSI its IICRC CEC
provider licence. It changes only wording, not how anything works.

## Why

- **The problem:** the old pathways FAQ said each CARSI pathway "maps directly to an IICRC
  discipline" (WRT, AMRT, CCT). It also said "every course you complete contributes towards
  certification". CARSI is a CEC provider, not an IICRC school, so both claims are banned
  ([[carsi-designations-not-iicrc]]).
- **Where the fix is:** branch `fix/iicrc-guard-gaps-20260917`, which also makes the CARSI
  compliance checks stricter.

## The changes

| Where | Before | After |
|---|---|---|
| Pathways FAQ, "What is a learning pathway?" | "CARSI's pathways align with IICRC certification requirements … maps directly to an IICRC discipline such as WRT, AMRT, CCT … contributes towards certification" | "each one leads to a CARSI Southern Hemisphere Restoration Designation in a subject area such as water restoration, mould remediation or carpet cleaning. Only where the IICRC has approved a course does it also earn CECs." |
| `pathways/page.tsx` lines 82–84 | "CARSI's CEC-approved courses let you accumulate credits within a structured pathway" | "CARSI's pathways give a structured sequence of courses rather than ad-hoc training; only where the IICRC has approved a course does it earn CECs." *(done in `497ae906`)* |
| Line 81 | uses the ASD acronym next to CARSI | reworded so no IICRC acronym names a CARSI offering *(done in `497ae906`)* |
| Line 87 | "target certification for each" | "the CARSI designation each leads to" *(done in `497ae906`)* |

About 20 other files also say "IICRC certification" now, instead of a bare "certification"
next to CARSI.

## Status

- **Compliance check reviews:** the independent review failed rounds 1–4. The misses got smaller
  each round, and round 4 found two false alarms plus one missed wording
  ("accreditation from CARSI"). Fixed in `497ae906`; the compliance check now also blocks "CARSI … CEC-approved", including when it is split across lines.
- **Round 5 (`88a47405`): FAIL, 2 P1s.** The check is now too strict. It blocks true wording
  like "track your CEC accumulation towards certification renewal" and "park accreditation
  bodies" near CARSI. Fixed in `0ccb5d8a`. The check now blocks only wording that credits
  CARSI with the certification. The latest `main` was merged in as `57384d68`, and every
  offline check passed (1,504 tests).
- **Round 6 (`57384d68`): FAIL, 6 P1s.** The round-5 fix went too far the other way.
  Banned claims like "CARSI training leads to certification" and "you're certified" got
  through. The builder is now switching the check to block by default and allow only
  known-safe wording. Round 7 follows.
- **Round 7 (`7241de89`): FAIL, 2 P1s, same root cause.** Everything else passed.
  "Renewal/status" counts as safe wording even with no IICRC or CEC context, so claims like
  "Certification renewal is free with every CARSI course" still pass. The builder is narrowing
  that safe wording. Round 8 follows.
- **Round 8 (`c928014c`): FAIL, 2 P1s.** Adding "your" still got claims through, e.g. "Your
  certification renewal is free with every CARSI course". Safe wording is now an exact list of
  approved phrases, and any "free / included / through / managed by CARSI" wording blocks.
  Round 9 follows.
- **Round 9 (`145d9710`): FAIL, 2 P1s.** Approved phrases could still wrap a claim, e.g. "keep your
  IICRC certification current, issued by CARSI".
  - **Checked on today's `main` (`79b4d21b`):** main blocks none of those lines, and not even
    "Get certified by CARSI", so the branch is strictly better than what is live now.
  - **Found on both main and the branch:** "CARSI courses are IICRC certified" passes, because
    the word "IICRC" excuses the claim.
  - **Round 10 design:** near CARSI, every certification word blocks, IICRC or not. The only
    exceptions are exact, whole approved sentences already in the site copy.
- **In CARSI's own queue:** row 24 of `DECISIONS.md` on this branch.
- **Merging:** only you can merge. Merging `main` deploys to carsi.com.au.

**To answer:** reply `AQ-011: yes`, or name the lines you want changed.
