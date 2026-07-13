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
    "strict": true,
    "checks": [
      { "context": "Quality Checks" }
    ]
  },
  "enforce_admins": false,
  "required_pull_request_reviews": {
    "required_approving_review_count": 1,
    "dismiss_stale_reviews": true
  },
  "restrictions": null,
  "required_linear_history": false,
  "allow_force_pushes": false,
  "allow_deletions": false
}
JSON
```

## What each setting does
- **`required_status_checks.checks = ["Quality Checks"]`** — the 4,899-test gate MUST be green to merge. This is the core fix — no more red merges. (Confirm the exact check name in the repo's Branch-protection UI dropdown; observed as `Quality Checks` on PR #1922/#1931. Add `Route Safety Scan` / `Validate .claude/DESIGN.md` to the array if you want those blocking too.)
- **`strict: true`** — a PR must be **up-to-date with main** before merging → kills the "merged while behind → conflict lands on main" problem. Trade-off: PRs need a rebase/update before merge.
- **`required_approving_review_count: 1`** — one approval required. Set to `0` if you'd rather gate on CI alone (agent/Dependabot PRs then merge on green without a human approve).
- **`enforce_admins: false`** — admins can still bypass in a real emergency. Set `true` for the strictest posture.

## After enabling
- The 6 open Dependabot **major** PRs (#1924–#1930) can be closed — the `dependabot.yml` change in #1931 stops new majors; security advisories still come through.
- Any future red PR simply **cannot** merge — which is exactly the guarantee that's missing today.

## To verify it took
```bash
gh api repos/CleanExpo/RestoreAssist/branches/main/protection \
  --jq '{required_checks: .required_status_checks.checks, strict: .required_status_checks.strict, reviews: .required_pull_request_reviews.required_approving_review_count}'
```
