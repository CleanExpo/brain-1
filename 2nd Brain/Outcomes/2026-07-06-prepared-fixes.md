---
type: outcome
component: nightly-autonomous-run
status: ready-to-apply
created: 2026-07-06
---

# Prepared fixes — turnkey for the morning (or the runner once the token can write)

Push is blocked tonight (scoped token is read-only — see ARMING-RUNBOOK Step 2 fix), and
a live session can't run unattended till dawn. So instead of leaving nothing, here are
the top wins pre-worked to exact, mechanical changes. Each is a feature-branch PR the
moment writes are enabled — none merges (branch protection holds).

## #1 — CI dependency caching (the estate-wide win; verified uncached)

Uniform change: add `cache: 'pnpm'` to every `actions/setup-node` step's `with:` block
(keyed on the lockfile automatically). Zero-risk; cuts cold `pnpm install` on every job.

**Unite-Group — biggest single win:** `.github/workflows/ci.yml` has **5** `setup-node`
steps, **0** cached. Add `cache: 'pnpm'` to all 5 → 5 jobs stop reinstalling cold.
```yaml
      - uses: actions/setup-node@v6
        with:
          node-version: 24        # (existing)
          cache: 'pnpm'           # <-- add (pnpm/action-setup must run BEFORE this step)
```

**RestoreAssist — main gate + 7 uncached workflows:** add `cache: 'pnpm'` under
`node-version-file: ".nvmrc"` in `pr-checks.yml:51` (the ~20-min gate), then the same in
`pilot-canary.yml` (2 steps), `route-safety.yml`, `supabase-advisor-gate.yml`,
`release-gate.yml`, `sketch-e2e.yml`, `android-build-cet-app.yml`. (`ios-release.yml`,
`android-release.yml`, `android-build-field-app.yml` already cache — leave.)

Branch `chore/ci-pnpm-cache`, one PR per repo, watch the gate go green, leave as draft.

## #2 — Stale-Prisma-client local typecheck footgun (RestoreAssist, CARSI, CCW)
Add a `pretype-check` script so local `tsc` stops failing on an un-regenerated client:
```json
"pretype-check": "prisma generate"
```
(RestoreAssist `package.json`; mirror for CARSI/CCW.) Pure DX, no CI impact.

## #3 — Automated dependency/CVE flow (all repos, none have it)
Add `.github/dependabot.yml` (npm ecosystem, weekly, grouped minor/patch). This is the
recurring "security upgrade" phase — delivered safely as reviewable PRs, no auto-apply.

## #4 — Re-enable Synthex's disabled coverage gate
`.github/workflows/ci.yml:63` overrides its own 60% floor to `statements:5`. Delete the
`--coverageThreshold='{"global":{"statements":5}}'` argument → the written gate activates.
(Synthex is shared/others'-WIP — flag to its owners, don't push unilaterally.)

## Status
These are prepared, not applied — no repo was written. When the token gets Contents:write
(1-min fix) the runner (or the morning human) turns #1–#3 into green draft PRs on the two
protected repos in minutes. Full backlog: [[2026-07-06-intelligence-backlog]].
