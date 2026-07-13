# RestoreAssist — enable the merge gate (branch protection) — 2026-07-13

**Problem this fixes:** `main` currently has NO required status checks and NO required reviews → red/untested/behind PRs can merge (proven: PR #1922 merged with `Quality Checks: fail`, which then cascaded red onto later PRs). See PR #1931 for the code fix that turns `main` green first.

## ⚠️ ORDER MATTERS
1. **Merge PR #1931 first** (greens the S520 guard + tames Dependabot).
2. Confirm `main`'s `Quality Checks` is green.
3. **Then** run the command below. Enabling a required check while `main` is red would block ALL merges.

## The command (run as the repo admin)
```bash
gh api -X PUT repos/CleanExpo/RestoreAssist/branches/main/protection --input - <<'JSON'
{
  "required_status_checks": {
    "strict": false,
    "checks": [
      { "context": "Quality Checks" },
      { "context": "Route Safety Scan" },
      { "context": "Validate .claude/DESIGN.md" }
    ]
  },
  "enforce_admins": true,
  "required_pull_request_reviews": null,
  "restrictions": null,
  "required_conversation_resolution": true,
  "required_linear_history": false,
  "allow_force_pushes": false,
  "allow_deletions": false
}
JSON
```

> **This restores the proven-good config that existed on 2026-07-12** (per memory `restoreassist-ci-merge-gates`) — protection has since drifted to `null` (all checks off), which is exactly why PR #1922 merged red. This is a **restore + re-arm**, not a new invention.

## What each setting does
- **`required_status_checks.checks`** — the 3 real gates (`Quality Checks` = the ~4,899-test suite, `Route Safety Scan`, `Validate .claude/DESIGN.md`) MUST be green to merge. No more red merges. (Confirm exact names in the Branch-protection UI dropdown; observed on #1922/#1931.)
- **`required_pull_request_reviews: null` (reviews = 0) — DO NOT set this to 1.** Hard-won lesson: `CleanExpo` is the sole account and authors every PR, so it cannot self-approve, and CodeRabbit posts a *check* not an approving *review* (and rate-limits). A 1-review rule **dead-ends every green PR** on `REVIEW_REQUIRED` — the recurring merge-block the founder already fought off. CI is the gate.
- **`strict: false`** — matches the prior working state (avoids forcing a rebase on every PR). Optionally set `true` to also require up-to-date-with-main (kills conflict-on-merge) if you're willing to rebase PRs before merge.
- **`enforce_admins: true`** — strict posture; fine because reviews=0 means the owner isn't locked out (the 07-12 lock-out was the reviews=1 + enforce_admins combo).
- **`required_conversation_resolution: true`** — all threads resolved before merge.

## After enabling
- The 6 open Dependabot **major** PRs (#1924–#1930) can be closed — the `dependabot.yml` change in #1931 stops new majors; security advisories still come through.
- Any future red PR simply **cannot** merge — which is exactly the guarantee that's missing today.

## To verify it took
```bash
gh api repos/CleanExpo/RestoreAssist/branches/main/protection \
  --jq '{required_checks: .required_status_checks.checks, strict: .required_status_checks.strict, reviews: .required_pull_request_reviews.required_approving_review_count}'
```
