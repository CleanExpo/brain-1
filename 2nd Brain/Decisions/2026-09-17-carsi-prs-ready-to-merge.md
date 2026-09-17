---
type: decision
component: carsi-prs-ready-to-merge
status: resolved
created: 2026-09-17
queue: AQ-016
---

# Three CARSI pull requests are ready for your merge

> **Resolved 17/09/2026:** Phill merged #817 (03:25Z), #819 (03:32Z) and #821 (03:32Z), as the
> GitHub PR records show.

**Recommendation: merge #817 first, then #819, then #821.**

- **Why only you:** merging `main` deploys to carsi.com.au.
- **What each has already passed:** the release gate, tied to its exact final commit. Tests,
  checks and an independent Cursor review all passed.

| PR | What it does | Gate receipt | CI on 17/09 | Follow-ups |
|---|---|---|---|---|
| [#817](https://github.com/CleanExpo/CARSI/pull/817) | The IICRC listing's dead `/restoration-courses` link now redirects to `/courses` | PASS @ `9b287677` | 13 passed, 5 skipped | none |
| [#819](https://github.com/CleanExpo/CARSI/pull/819) | Emails yearly and Teams members before their plan renews | PASS @ `28229e5e` | 12 passed, 5 skipped, **1 failed (see note)** | #818 |
| [#821](https://github.com/CleanExpo/CARSI/pull/821) | Reticle browser checks for local development; no production change | PASS @ `db6016ae` | still running when written | #820 |

**Note on the one failure:** it is `github-advanced-security`, and the log says "You are not
licensed to use Copilot". It is a missing GitHub Copilot licence, not a problem in the code, and
it is not a required check. Fix it by adding the licence, or by turning off that workflow.

## #819 needs Stripe settings before it does anything (Test mode first)

1. Settings → Billing: turn on upcoming renewal events. Use 30 days for yearly plans, and at least 7.
2. Tick `invoice.upcoming` on the webhook endpoint.
3. Customer portal: allow cancelling at the end of the billing period.

## How to answer

1. Mark each PR "Ready for review" and merge it on GitHub, **or** reply `AQ-016: merge all` and
   do the clicks yourself.
2. After each merge, an agent checks the live site (the redirect, the pricing page).
