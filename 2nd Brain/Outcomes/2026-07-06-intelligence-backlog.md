---
type: outcome
component: nightly-autonomous-run
status: delivered
created: 2026-07-06
---

# Morning Intelligence Backlog — first pass (2026-07-06)

Read-only intelligence run (safe substitute for the blocked unattended runner) across
the estate's 5 local repos — all 5 complete. Every item is a proposal for the morning
human shift — nothing was changed in any repo.

## Cross-cutting themes (hit ≥3 projects — highest leverage, match Phill's "cleaner/faster/fewer-tokens")

1. **CI is uncached and slow on ALL FIVE repos** — the single biggest estate-wide win.
   RestoreAssist (~20m gate, no pnpm-store cache), Unite-Group (zero caching, cold
   `pnpm install` every job), CARSI (no `.next/cache`, 5–6m builds), CCW + Synthex
   (cold `--legacy-peer-deps` installs). → Add `actions/setup-node` `cache: pnpm` +
   Turbo/`.next` caching everywhere. Zero-risk, directly cuts CI minutes/cost/wait.
2. **Observability is absent or half-wired** on 3 of 4. CCW: zero logging/tracing deps
   despite a `SENTRY-CONFIGURATION.md` that assumes it exists (doc↔code drift). CARSI:
   `@sentry/node` server-only, no client capture. Unite-Group: `@opentelemetry/*`
   installed but **0 usages** (dead deps). → Standardise on `@sentry/nextjs` + a
   structured logger (`pino`); wire or delete the dead OTel stack.
3. **No automated dependency/CVE flow** while everyone runs bleeding-edge (Next 16 /
   React 19 / Prisma 7). Unite-Group has no Dependabot/Renovate. → Add Renovate/Dependabot
   estate-wide — this is the recurring security upgrade you wanted, done safely by PR.
4. **Quality gates gutted or missing.** Synthex CI **overrides its own 60% coverage floor
   down to 5%** (`ci.yml:63`) — the gate is written but disabled. CARSI + RestoreAssist
   have no coverage floor despite 366 / 709 test files. CCW's type-check only passes with
   a DB secret present. → Re-enable / add gates.
5. **Stale-Prisma-client local typecheck footgun** on RestoreAssist, CARSI, and CCW: local
   `tsc` fails on models that exist in schema but not in the un-regenerated client; CI
   passes because it runs `prisma generate` first. → Add a `pretype-check: prisma generate`
   script (a genuine dev-experience 1%).
6. **Branch sprawl** on all: RestoreAssist 81, Unite-Group 43/36, CARSI 39, CCW 11
   (9 unmerged), Synthex behind. → Prune merged/stale branches (reversible cleanup).

## Per-project headline (full scout reports in session task outputs)

- **Unite-Group** — healthy, high-velocity (116 merges/7d), 803 test files, gitleaks +
  CODEOWNERS. Gaps are ops-hygiene: CI cache, Dependabot, node-version fragmentation
  (6 conflicting `engines` ranges), dead OTel. Top 1%: CI caching + Dependabot.
- **CCW-CRM** — real auth/tenant isolation but thin test ratio (42 files vs 368 routes +
  179 pages); type-check green depends on `DATABASE_URL` at install; staging deploy RED
  since 2026-05-22 (missing `STAGING_SSH_*`, UNI-2106); no observability. Top 1%:
  deterministic CI type-check + Sentry + prune/containerise staging.
- **CARSI** — healthiest: green multi-stage CI, 366 fast tests, hardened non-root
  Dockerfile, Trivy security. Gaps: no `.next` cache, Sentry node-only, no coverage gate,
  no Docker `HEALTHCHECK`, no SCORM/xAPI LMS interop, verify Cloudinary video access
  control. Top 1%: `.next` cache + `@sentry/nextjs` + coverage gate.
- **Synthex** (read-only, shared) — deep test corpus (~516 files) + mature 17-workflow CI,
  but the **coverage floor is disabled in CI** (5% override), `--legacy-peer-deps` masks
  conflicts, `@unite-group/control-module` pinned to a **moving GitHub tag**
  (supply-chain/reproducibility risk), doc/reality version drift. Top 1%: delete the
  coverage override (instant quality wall), pin dep to a SHA.

- **RestoreAssist** — the strongest CI gate in the estate (real Postgres+pgvector tests,
  migration-drift, standards-citation + copyright guards, static auth/AI audits), clean
  tree, low churn. Gaps: no CI dep caching (~20m gate), `--max-warnings 851` ESLint
  ceiling normalising drift, no README for humans, no coverage floor / bundle-size budget
  despite the tooling being present, 81 stale branches. Top 1%: `pretype-check` prisma
  generate + pnpm caching + ratchet the warning ceiling down.

- **ITR-Button** (Dimitri ITR Platform) — clean linear history (zero reverts in 100
  commits), strict TS, fail-closed guard/boundary tests on the regulated posture. Gaps:
  **lint is a no-op** (`package.json:15` = `echo lint:skipped`), no coverage gate, 24 API
  routes vs 10 test files, no observability/logger, README describes a pnpm/Python monorepo
  that doesn't match the actual single npm Next.js app. **Security flag:** a live
  `LINEAR_API_KEY` sits in untracked `.env.local` — one `git add -f` from a leak. Top 1%:
  fix the README drift, wire a real eslint + coverage step into CI `verify`, add Dependabot
  for the Stripe/Prisma/pg surface.

## Note on the unattended runner
This backlog was produced attended + read-only because the 0%-HITL code-push runner is
safety-blocked (see `../Specs/nightly-autonomous-run/SAFETY-REVIEW.md`). These findings
are the input the *safe* recurring run will act on once server-side guards exist.
