# Consolidated Decision Queue — 13-Repo Hygiene Audit
Generated 2026-07-12 from AUDIT-*.md reports in this scratchpad. No secret values reproduced anywhere below — refer to `ato-gitleaks.json` (path noted inline) for the raw gitleaks findings, and to individual AUDIT-*.md files for full detail.

---

## 1. Portfolio health table

Sorted worst-health first.

| Repo | Health /10 | Worst issue |
|---|---|---|
| DR-NRPG | 4 | `.git` is 657MB of 929MB total, dominated by committed map/logo/screenshot PNGs never purged from history |
| CCW-CRM | 4 | **Public repo** — live-looking Supabase service-role-key + JWT tracked in 3 working-tree JSON files; `main` CI is red |
| RestoreAssist | 6 | `.git` is 598MB from repeatedly re-committed help/marketing videos; lucide-react "ban" is not actually enforced (355 files) |
| CARSI | 6 | 7.3GB of `.claude/worktrees/` — all merged but never cleaned up; untracked 529MB scratch video project not gitignored |
| Synthex | 6 | `.claude/worktrees/` = 7.8GB, 60% of the repo's 13GB — 19 agent worktrees, 18 already merged |
| ITR-Button | 6 | 3,305 untracked cron-state files (14MB, growing daily) + confirmed hardcoded `/Users/phillmcgurk` path in a workflow script |
| DIY-Home-Loan | 6 | Default branch (`master`) does not contain the actual site — it's only on an unmerged feature branch |
| Pi-Dev-Ops | 6.5 | Hardcoded stale machine path (`/Users/phill-mac/...`) silently breaks worktree create/remove hooks on this Mac |
| Disaster-Recovery | 6.5 | CI build job swallows its own failure (`\|\| echo`) yet `auto-merge.yml` treats it as a required check — broken builds can auto-merge |
| ATO | 6.5 | 68 gitleaks findings across git history, including live-looking secrets in **currently-tracked** docs (Xero client secret, Google AI API key patterns) |
| pi-ceo-operator-mcp | 6.5 | `engines.node >=24.14.1` vs this Mac's Node 22.22.3 — build/install blocked until Node is upgraded |
| Unite-Group | 7 | `apps/empire` and `apps/autopilot-runner` have zero CI/dependabot coverage despite active recent commits |
| synthex-mcp-app | 7 | Same Node-version blocker as pi-ceo-operator-mcp, plus unverified localhost fallback in client code |
| Holiday Finder | 7.5 | No PR-gating CI at all — only gate is Vercel's build-time type-check |
| NEXUS | 8 | Repo's own "canonical" au-english tooling exists only uncommitted on this laptop |

---

## 2. 🔴 URGENT / security (do first)

### 2.1 CCW-CRM — live-looking credentials tracked in a PUBLIC repo
**What:** `scripts/new-auth.json`, `scripts/login-test-response.json`, `scripts/auth-response.json` are currently tracked in the working tree and match gitleaks' `supabase-service-role-key` + `jwt` rules. A 4th (`token.json`) was removed from the tree but remains in history at commit `84baca69`. File contents (captured login/auth API responses) look like real session output, not placeholders. Repo is **public on GitHub**.
**Why urgent:** public repo = anyone can read these right now, not just insiders.
- **(a) FOUNDER-must-do:** Confirm whether the captured tokens are real or synthetic test fixtures. If real: rotate the Supabase service-role key and invalidate the session **immediately**, independent of any git cleanup (the exposure already happened the moment it was pushed public).
- **(b) agent-can-do:** Once founder confirms rotation is done (or confirms synthetic), `git rm` the 3 files from current HEAD, add the filenames/pattern to `.gitignore`, open a PR. Full history purge (`git filter-repo`/BFG) of these files + `token.json` is a separate founder-gated step (see §4a) — removing from HEAD does not scrub history on a public repo, so treat rotation as non-negotiable regardless of git action taken.

### 2.2 ATO — secrets in git history, including currently-tracked files
**What:** `gitleaks detect` against full history (213 commits) returned 68 findings (34 `jwt`, 24 `generic-api-key`, 8 `gcp-api-key`, 2 `curl-auth-header`). Full JSON at `/private/tmp/claude-501/-Users-phillmcgurk/eca0d330-3422-4e9b-8a51-6a1188f4bd35/scratchpad/ato-gitleaks.json`. Findings include **currently-tracked** files: `docs/archive/ACTION_REQUIRED.md` (literal `XERO_CLIENT_SECRET=` / `GOOGLE_AI_API_KEY=` lines with values), `docs/archive/FINAL_STATUS.md`, `docs/archive/VERCEL_PROJECT_FIX.md`, plus duplicates inside `docs-backup-20260213-150302/`, plus several `scripts/*.mjs` one-off dev scripts with hardcoded keys/JWTs.
**Why urgent:** these aren't buried in old commits — they're readable today by anyone with repo access.
- **(a) FOUNDER-must-do:** Triage the 68 findings (agent deliberately did not read/print values). Confirm which are live vs. already-dead sandbox keys. Rotate any live Xero client secret, Google AI API key, or other credentials found in `docs/archive/*` and `scripts/*.mjs`.
- **(b) agent-can-do:** After founder confirms disposition, `git rm` the affected `docs/archive/*` files and `docs-backup-20260213-150302/` (813 files, 9.5MB dead-weight duplicate of `docs/`) from HEAD, add a real gitleaks CI job. History-level purge is a separate founder-gated call (see §4a) since it requires force-push.

### 2.3 Disaster-Recovery — broken build gate lets red PRs auto-merge
**What:** `ci.yml`'s `ci / build` job runs `npm run build || echo "::warning::..."` — this always exits 0. `auto-merge.yml` lists `ci / build` as a required check, so it can never actually block a merge. Effective auto-merge gate today is lint+typecheck only.
**Why urgent:** matches the fleet's known "auto-merge lands RED PRs → poisons main" hazard — a broken Next.js build can currently reach `main` unnoticed.
- **(a) FOUNDER-must-do:** One-line heads-up/ack before merging the fix, since it changes merge behavior for the repo going forward.
- **(b) agent-can-do:** Remove the `|| echo` swallow (or split into a non-gating informational step) in `.github/workflows/ci.yml`, verify `auto-merge.yml`'s required-check name still matches, open a PR.

### 2.4 CCW-CRM — `main` branch is red on CI
**What:** Remote `main` HEAD (`92b4eb5e`): `CI` and `CCW Boardroom CI` jobs both failing; `rollback.yml` fails at 0s on every push (looks like a broken trigger, not a real rollback failure).
**Why urgent:** a broken CI gate on `main` is exactly the kind of gap that let §2.1 ship in the first place — deploys (Vercel staging) are green so this has gone unnoticed.
- **(a) FOUNDER-must-do:** Someone with repo write access needs to look at the actual job logs (not verifiable read-only) — needs a live `gh` session, not a filesystem-only audit.
- **(b) agent-can-do:** Once cause is known, fix + PR. Also: wire up the already-present-but-inactive `.githooks/pre-commit` gitleaks hook (`git config core.hooksPath .githooks`) and add a gitleaks CI job — closes the gap that let §2.1 land.

---

## 3. 🟢 SAFE-AUTONOMOUS lane

Grouped by repo. All items below are mechanical, no founder decision required to execute (though PRs still route through the standing merge-gate skill before merge).

### Pi-Dev-Ops
| File | Fix | Effort |
|---|---|---|
| `.claude/settings.json` | Replace hardcoded `/Users/phill-mac/Pi-CEO/Pi-Dev-Ops` with `/Users/phillmcgurk/Pi-Dev-Ops` in `WorktreeCreate`/`WorktreeRemove` hooks | S |
| `pyproject.toml` | Add `testpaths = ["tests", "swarm"]` under `[tool.pytest.ini_options]` so bare `pytest` doesn't crash | S |
| `app/requirements.txt` | Bump `anthropic` floor from `>=0.40` to `>=0.90` to match `pyproject.toml` | S |
| `app/server/app_factory.py:225`, `app/server/routes/telegram_intake.py:230` | Migrate `@app.on_event(...)` to FastAPI lifespan handlers | S |
| `railway.toml` + `railway.json` | Consolidate the two duplicate-but-consistent configs into one | S |

### RestoreAssist
| File | Fix | Effort |
|---|---|---|
| `app/dashboard/mission-control/page.tsx:189` | Remove/fix dead `unite-hub.vercel.app` link (Unite-Hub decommissioned 2026-06-20) | S |
| `package.json` | Add `pnpm test`/`pnpm test:unit` script aliasing `vitest run` (currently no first-class no-DB test entrypoint) | S |

### CARSI
| File | Fix | Effort |
|---|---|---|
| `.gitignore` | Add `.video-work/` (529MB untracked scratch project currently uncovered) | S |
| `.claude/worktrees/*` | Remove the 8 worktrees confirmed MERGED via `gh pr view` (`git worktree remove`, not `rm -rf`) + `git worktree prune` the 4 already-`prunable` external entries | S |
| `scripts/check-secrets.mjs` | Widen regex to also catch `ghp_`, `github_pat_`, `AKIA[0-9A-Z]{16}`, `lin_api_`, dash-style `sk-...` | S-M |

### Synthex
| File | Fix | Effort |
|---|---|---|
| `.claude/worktrees/*` | Remove 18 of 19 worktrees confirmed merged (leave `wiki-water-damage-carpet-images-1f20a9`, still active) | S |
| local disk | Delete `.next/` (2.8G), `coverage/` (27M), `.artifacts/browser-audit/chrome-profile/` — all gitignored/regenerable | S |
| repo root | Verify/gitignore `tsconfig.tsbuildinfo` (6.2M) | S |
| `.github/workflows/security.yml` | Turn Snyk `continue-on-error: true` into a real blocking check, or remove it (currently dead weight) | S |

### Unite-Group
| File | Fix | Effort |
|---|---|---|
| `.claude/worktrees/agent-*` | Remove 10 dirs, all confirmed squash-merged (PRs #473–#483) | S |
| local branches | Prune 90 stale local branches with `[origin/x: gone]` | S |
| `.github/workflows/` | Relocate gitleaks workflow from `apps/workspace/.github/workflows/security.yml` (never runs — wrong path) to root `.github/workflows/` | S |
| `AGENTS.md:36-38` | Correct stale claim that Unite-Hub is still live (wound down 2026-06-20) | S |
| `.github/dependabot.yml` | Add `apps/empire`, `apps/autopilot-runner`, `packages/unite-control-module` | S |

### Disaster-Recovery
| File | Fix | Effort |
|---|---|---|
| `config/mcp/complete.json` | Delete — dead Windows `D:\...` MCP server paths, unreferenced by any live tooling | S |
| `.claude/config/compliance_config.json`, `.claude/scripts/enhance_prompt.py` | Delete or move to `_archive/` — not wired to any hook | S |
| `prisma/prisma/dev.db-journal` | Untrack + add `*.db-journal` to `.gitignore` | S |
| `.github/workflows/` | Add gitleaks/trufflehog secret-scanning step | S |

### DR-NRPG
| File | Fix | Effort |
|---|---|---|
| `.gitignore` | Add `.playwright-mcp/` and `*.backup.jpg`; remove the 25 already-tracked screenshots + backup images via normal commit (not history rewrite) | S |
| local disk | Delete `apps/web/.vercel/output/` and `apps/web/tsconfig.tsbuildinfo` (gitignored, regenerable) | XS |
| root `.md` files | Archive the 146 root-level session-report files (`PHASE_*`, `MILESTONE_*`, `SESSION_SUMMARY_*` etc.) into `docs/archive/2026-Q1-session-logs/` after confirming nothing references them | M |

### CCW-CRM
| File | Fix | Effort |
|---|---|---|
| git config | `git config core.hooksPath .githooks` — wires up the existing-but-inactive gitleaks pre-commit hook | XS |
| `.github/workflows/security.yml` | Add a gitleaks CI job (report-only to start) | S |
| local disk | Delete `coverage/` (94MB, gitignored) | XS |
| worktrees/branches | Prune 4 stale local worktrees for merged/abandoned `codex/*` branches | S |
| `.github/workflows/rollback.yml` | Fix the broken trigger causing 0s failure on every push | S |

### NEXUS
| File | Fix | Effort |
|---|---|---|
| `tools/au-english/*.mjs`, `docs/session-handoffs/handoff-20260710-1910.md` | Commit (repo's own docstring calls the tool "canonical" — currently only exists on this laptop) | S |
| `package.json` | Fix or remove the broken root `"lint"` script (`ERR_PNPM_RECURSIVE_RUN_NO_SCRIPT`) | S |
| `.github/workflows/ci.yml` | Add gitleaks step | S |
| `.github/workflows/ci.yml` | Add `pnpm audit` step | S |
| repo root | Add Dependabot/Renovate config | S |

### ITR-Button
| File | Fix | Effort |
|---|---|---|
| `.gitignore` | Add `.cron-state/`, `.hermes/`, `.hermes-cron-state/`, `.hermes-state/`, `.planning/cron-state/` (3,305 untracked files, growing daily) | S |
| `.claude/workflows/dimitri-deep-job-report.js:11` | Fix hardcoded `/Users/phillmcgurk/ITR Dimitri` → `process.cwd()`/env var (note: file lives under gitignored `.claude/`, confirm it should be tracked at all) | S |
| `apps/api/tests/` | Wire the 31 existing Python tests into a CI job (`uv sync` + `pytest`) | S |
| `package.json` | Restore a real `lint` script and add to CI (currently `echo lint:skipped`) | S-M |
| `.github/workflows/ci.yml` | Add a secret-scan step | S |

### ATO
| File | Fix | Effort |
|---|---|---|
| `reports/` | `git rm --cached` the generated PDFs/tar/zip/JSON dumps + gitignore going forward | S |
| `package.json` | Normalize `next`/`eslint-config-next` version pinning style to match rest of file | XS |
| local `main` | `git pull` — 3 commits behind, clean fast-forward | XS |

### Holiday Finder
| File | Fix | Effort |
|---|---|---|
| `.gitignore` | Add `.superpowers/` (1.6M untracked AI-workflow scratch, currently uncovered) | S |
| remote branches | Delete 21 already-merged `feat/*`/`fix/*`/`feature/*` branches | S |
| local checkout | Retire `fix/celebrity-deal-links-404` branch (PR #26 already merged, 4 behind main) | S |
| `server/index.ts` | Remove stray `console.log` | XS |
| `package.json` | Add `engines` field pinning Node version (local 22 vs CI's 24 currently undocumented) | XS |

### DIY-Home-Loan / pi-ceo-operator-mcp / synthex-mcp-app
| Repo | File | Fix | Effort |
|---|---|---|---|
| DIY-Home-Loan | repo root | Add root `README.md` | XS |
| DIY-Home-Loan | `.github/workflows/` | Add minimal CI running `npm run verify` on PR | S |
| pi-ceo-operator-mcp | local | `git pull` (1 behind, clean FF) | XS |
| pi-ceo-operator-mcp | `SPEC.md:52` | Replace hardcoded `/Users/phillmcgurk/.local/bin/gh` with generic reference | XS |
| synthex-mcp-app | local | `git pull` (1 behind, clean FF) | XS |
| synthex-mcp-app | `src/synthex-client.ts:6,20` | Confirm `localhost` references are dev-only fallbacks properly overridden by `SYNTHEX_BASE_URL` in all deployed envs | XS (check) |

---

## 4. 🟡 FOUNDER-GATED lane

Grouped by theme, each a tickable checklist item.

### (a) Git-history / large-binary bloat purges (filter-repo/BFG — irreversible, force-push required)
- [ ] **RestoreAssist** — `.git` 598M (dozens of re-committed `.mp4` help/marketing videos, some duplicated 2-3× at different sizes). Needs a go-forward policy decision (LFS/CDN/Supabase Storage) *before* any history rewrite, per the audit's own sequencing recommendation.
- [ ] **CARSI** — `.git` 504M, 382M of it from superseded `public/images/enhanced/*.png` (5-6MB each, no longer at that size in working tree). Same class as the prior `archive-pre-rewrite-2026-07-08` precedent — preserve a SHA via tag first.
- [ ] **Synthex** — `.git` 302M, ~272M dead history (`.next` webpack packs, 5× duplicate `session-23-pilot.mp4`, an ironic 14M `tools/bfg.jar`). **High caution flag**: this estate already had a main force-push incident on Synthex 2026-07-11 (30+ commits wiped, restored via PR #744) — any further history rewrite here needs explicit sign-off and a coordinated re-clone window.
- [ ] **Disaster-Recovery** — `.git` 327M, driven by unoptimized "3D" PNG renders up to 7.4MB each in `public/images`. Founder must also choose between (a) CDN/object-store migration, (b) image optimization only, or (c) history rewrite.
- [ ] **DR-NRPG** — `.git` 657M of 929M total, map/logo/screenshot PNGs across history. Founder should also first confirm the repo's oddly-shallow-looking history (first/last commit both 2026-06-18) isn't itself evidence of a prior undocumented rewrite, before authorizing another one.
- [ ] **CCW-CRM** — tied to §2.1: history-level purge of `scripts/new-auth.json`/`login-test-response.json`/`auth-response.json`/`token.json` and the 6.4MB synthetic `docs/archive/database-backup-snapshots/` pg_dump. Must happen only after rotation is confirmed done; will invalidate the 4 active worktrees on this repo.
- [ ] **ATO** — tied to §2.2: history-level purge of `docs-backup-20260213-150302/` (9.5M, 813 files) only needed if founder confirms the credentials inside were ever live (path (b) in the audit vs. simple `git rm` if already-dead).
- [ ] **Holiday Finder** — optional/low-priority: ~30M of historical `App.tsx` revisions (230-250KB × ~15 versions) inflate `.git` to 33M of 38M total repo. Audit explicitly flags this as low-priority — only worth doing if size becomes a stated problem.

### (b) Big deletions (foreign copies, nested clones, stale doc snapshots)
- [ ] **Pi-Dev-Ops** — delete `.harness/artefacts/synthex/sandbox/_consolidated_scattered/` (83M, 5,842 files — an accidentally-committed foreign Synthex sandbox copy, static since commit `debf20b8`).
- [ ] **Pi-Dev-Ops** — move the 8 committed `.harness/scan-results/<project>/2026-04-10-security.json` dumps (~11M) + `swarm/graphify-out/graph.{json,html}` (3.2M) out of git to an artifact store.
- [ ] **CCW-CRM** — resolve the nested `CCW-CRM/CCW-CRM/` gitlink (31MB duplicate clone, mode 160000, no `.gitmodules` — likely an accidental `git clone` run inside the repo). Confirm intent before removing; `vitest.config.ts` already excludes it as a workaround.
- [ ] **ATO** — retire `docs-backup-20260213-150302/` (9.5M, 813 files, 5+ months stale, full duplicate of `docs/`) — decision tied to (a) above on whether history purge is also needed.
- [ ] **ATO** — deduplicate 3 copies of `Forensic_Tax_Audit_Report.pdf` (root, `reports/`, `docs-backup/`) once docs-backup disposition is settled.
- [ ] **RestoreAssist** — decide fate of committed video/audio assets (`public/videos/` 138M, `remotion/assets/narration/` 31M): keep + move future adds to LFS/CDN, or prune stale cuts too.
- [ ] **RestoreAssist** — untrack `mobile/dist/` (43 files, 3.9M Capacitor build output) — first confirm `android-build-*.yml`/`ios-release.yml` don't read the committed copy rather than regenerating it.
- [ ] **DR-NRPG** — resolve the live 124-file uncommitted diff sitting on `fix/nrpg-recruitment-dry-run-import` (touches `.github/workflows/backup.yml` + `.claude/STAGE-6-*.md`, scope far broader than the branch name suggests).
- [ ] **CARSI** — remove stray `public/2 Day CARSI - CCW Course-....zip` (1.8M) — confirm it isn't linked from a live page first (it's inside a web-servable `public/`).

### (c) Architecture calls
- [ ] **RestoreAssist** — resolve the lucide-react premise: `lucide-react` is a live dependency imported in 355 files with **no CI enforcement**, despite being treated elsewhere as banned. Decide: (a) build the real CI gate (eslint `no-restricted-imports`) if the ban is intended, or (b) formally retire the "banned" assumption. If (a), migrating 355 files to the existing `RAIcon`/`[ra:*]` system is a separate L-effort project.
- [ ] **Pi-Dev-Ops** — collapse the triplicated skills dirs (`skills/` 146 dirs canonical vs `.agents/skills/` and `.claude/skills/` — 5 real, non-symlinked copies each of `judge`, `readiness-architect`, `resume-from-handoff`, `session-handoff`, `spm`). Needs tracing which agents actually read which path before collapsing.
- [ ] **CARSI** — clarify which deploy target is authoritative: DigitalOcean App Platform (`app.yaml`, PRE_DEPLOY migrate) vs. Vercel (`vercel.json`) — both are fully configured in the same repo.
- [ ] **ITR-Button** — same class of ambiguity: `vercel.json`+`docs/deploy/ACCESS.md` vs. `docs/deploy/DIGITAL-OCEAN.md`, both fully documented with no doc stating which is live prod (untracked `.vercel/project.json` suggests Vercel, but unconfirmed).
- [ ] **RestoreAssist** — re-scope `vendor/opensrc/` (82 files, 936K, own lockfile/postinstall) — should this be a normal dependency instead of a vendored copy?
- [ ] **Disaster-Recovery** — decide which of the two differently-spelled `public/images/optimized/` (59M) vs `optimised/` (16M) pipelines is canonical before consolidating (not exact duplicates — data-loss risk if wrong one is picked).
- [ ] **Unite-Group** — wiring CI for `apps/empire`/`apps/autopilot-runner` isn't purely mechanical: needs a decision on secret placeholders for empire's live-integration cron pollers, and confirmation `autopilot-runner`'s test suite has no live-write side effects before it's safe to run in a PR gate.
- [ ] **CCW-CRM** — verify Vercel plan tier against the 16-cron, several-sub-hourly schedule in `vercel.json` — if on Hobby tier, sub-hourly crons (health-check, SLA breach, token refresh) may silently not be running at configured frequency.

### (d) Uncommitted working-tree diffs sitting in checkouts
- [ ] **CARSI** — `data/seed/courses-catalog.json` has a 7,806-line uncommitted diff (4,040 ins/3,767 del), plus untracked `docs/session-handoffs/`, `docs/specs/`, `data/seed/assessment-drafts/`, `data/seed/audio-overview/`, `data/seed/slides/`, `docs/courses/`, `public/infographics/` (~7 scratch dirs). Real un-landed work, real loss risk.
- [ ] **RestoreAssist** — 1,217 modified + 2 untracked files (mass Prettier/formatting pass + a `+6,485`-line `vendor/opensrc/pnpm-lock.yaml` regen). Touches governance docs (`.claude/RULES.md`, `.claude/STANDARDS.md`) — must be founder-reviewed before any auto-commit.
- [ ] **Unite-Group** — 14 changed paths / `+855/-5823` lines on branch `margot/opportunities-no-store-cfo-local-20260703` (dominated by a `pnpm-lock.yaml` shrink), plus 3 new untracked files under `src/lib/dependency-checks/` and `src/lib/security/`. Real in-flight work — commit or stash deliberately.
- [ ] **DR-NRPG** — see §4b — 124-file diff on a mis-scoped branch, includes a CI workflow file.
- [ ] **ITR-Button** — 22 modified tracked files (README, CLAUDE.md, docs/ARCHITECTURE.md, app/layout.tsx, etc.) + 18 untracked paths, while local HEAD is at least 1 commit behind `origin/main`. Review before any pull/rebase.

### (e) Branch/worktree drift + local-behind-remote
- [ ] **CCW-CRM** — local `main` is 181 commits behind / 9 ahead of `origin/main` (local dated 18 Jun vs. remote 12 Jul). Needs a rebase/merge decision (the 9 local-ahead commits must be checked before any reset), not a blind pull.
- [ ] **Unite-Group** — local `main` is 137 commits behind `origin/main` — cosmetic (work is on a different branch) but do a `git fetch` before anyone next checks out local `main`.
- [ ] **DIY-Home-Loan** — default branch `master` doesn't contain the actual site at all; it only exists on `codex/home-loan-essentials-site` (1 commit ahead of master, clean fast-forward available). Needs a decision on merge vs. repointing the deploy target.
- [ ] **ITR-Button** — see §4d, tied to the dirty-tree item; local HEAD behind `origin/main` blocks a clean pull until the 22-file diff is resolved.
- [ ] **Synthex** — 3 external sibling worktrees outside `~/Synthex` (`~/Synthex-manifest-wt`, `~/synthex-pr-584-resolve`, `~/synthex-productivity-green`, ~472M combined) — not merge-status-checked in this audit; don't auto-remove.

---

## 5. Recommended sequence

1. **Security first (§2), in order:**
   a. CCW-CRM — get founder confirmation on `scripts/*.json` credentials; rotate if live (this is the only *public-repo* exposure found across all 13 repos — highest real-world risk).
   b. ATO — founder triages the 68 gitleaks findings, rotates any live Xero/Google keys found in currently-tracked `docs/archive/*` and `scripts/*.mjs`.
   c. Disaster-Recovery — fix the swallowed-exit-code build gate so auto-merge can't land a broken build (quick founder heads-up, then agent PR).
   d. CCW-CRM — diagnose why `main` CI is red; wire up the dormant gitleaks pre-commit hook + add a CI gitleaks job while in there.

2. **Safe-autonomous sweep (§3):** run this as one batched pass across all 13 repos — worktree/branch pruning, `.gitignore` additions, dead-link/dead-config removal, hardcoded-path fixes, missing CI steps and scripts. Nothing here needs a founder decision; it's the highest-leverage disk/hygiene reclaim in the audit (CARSI + Synthex + Unite-Group + RestoreAssist worktree pruning alone reclaims an estimated 17-18GB across the fleet). Batch by repo, one PR per repo, through the standing merge-gate skill.

3. **Founder-gated decisions, in priority order:**
   a. Uncommitted working-tree diffs (§4d) — resolve these *before* anything else touches those checkouts; they're real work at real risk of loss, and several (CARSI's courses-catalog.json, DR-NRPG's mis-scoped 124-file diff) block other cleanup from proceeding safely.
   b. Big deletions and nested-clone/stale-snapshot calls (§4b) — mostly low-risk once intent is confirmed; do alongside or right after (a).
   c. Architecture calls (§4c) — lucide-react premise, dual deploy targets (CARSI, ITR-Button), triplicated skills — these block future automation from making correct assumptions, so resolve before leaning harder on autonomous agents in those repos.
   d. Branch/worktree drift (§4e) — routine but decide DIY-Home-Loan's default-branch gap soon, since it means the "live" product is currently invisible to anyone cloning master.
   e. Git-history rewrites (§4a) — lowest priority *by sequence* (nothing else depends on them) but highest blast-radius; batch as a single coordinated maintenance window across RestoreAssist/CARSI/Synthex/Disaster-Recovery/DR-NRPG/CCW-CRM/ATO once each repo's go-forward asset-storage policy (LFS/CDN/object-store) is decided, rather than doing repo-by-repo ad hoc. Synthex specifically carries extra caution given the 2026-07-11 force-push incident already on record.
