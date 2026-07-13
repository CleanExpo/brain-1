# Git-History Purge Runbook — 2026-07-12

**Status: PREP ONLY — not executed.** History rewrites are irreversible in practice, force-push every SHA, and break every open PR/branch/clone. Run only in a coordinated maintenance window, per-repo, following the shared procedure below. Highest blast-radius item in the fleet-hygiene audit.

## ⚠️ EVIDENCE CORRECTION 2026-07-13 (isolated-mirror pilot — estimates below were WRONG)

A safe isolated-mirror pilot (fetched standalone git-filter-repo v2.47.0, no system install; mirror-cloned from origin; filtered + measured; **never force-pushed**) proved the reclaim estimates in the table below are not evidence-based. The real driver is **served-vs-legacy**, not "media":

- **Disaster-Recovery**: piloted end-to-end. Stripping `places/3D`+`/3d` reclaimed only **~12M** (325M→still ~325M). Its 250M of `public/images/*` (places 90M, optimized 41M, generated 35M…) is **SERVED by the live site (present in HEAD)** — filter-repo deletes a path from HEAD too, so stripping breaks the site. **DR purge = not worth the force-push blast radius.**
- **Synthex** (.git 184M after gc): history is `.next/cache` 147M + `board-cron/video-assets` 111M + `tsconfig.tsbuildinfo` 54M + historical lockfiles — **all gone-from-HEAD legacy build-garbage, none served** → **~150M+ safely reclaimable. The one genuinely worthwhile target.** Caveats: 2026-07-11 force-push scar ([[synthex-main-forcepush-incident-2026-07-11]]), 5 worktrees, 0 open PRs.
- **RestoreAssist** (.git 598M): `remotion/output` 190M is legacy-strippable ✅, but the big prize `public/videos` 302M is **SERVED (in HEAD)** → needs CDN/bucket migration first. Also BLOCKED: 9 open PRs (rewrite orphans them) + 1219 dirty files.

**Rule learned:** before purging, split each heavy dir into SERVED (`git cat-file -e HEAD:<path>` succeeds → cannot strip, needs CDN migration first) vs LEGACY (gone from HEAD → safe to strip). Only strip LEGACY. Pilot in an isolated mirror and measure BEFORE force-pushing — the force-push is the only irreversible step and several "big" targets yield little.

**Synthex STAGED 2026-07-13 (isolated mirror, HEAD-tree-identical verified, NOT force-pushed — 0 tags on origin):** origin `.git` 322M → **281M = only 41M reclaim** by stripping the 3 confirmed-HEAD-absent legacy paths (`.next/`, `board-cron/video-assets/`, `tsconfig.tsbuildinfo`). HEAD tree hash `4dd8275f` unchanged before/after = zero served files touched (the definitive safety guard — assert this, not just size). **CAUGHT:** `package-lock.json` is IN origin HEAD (222M of accumulated revisions) — a prior LOCAL read wrongly said "gone from HEAD"; the per-path check on the ORIGIN mirror caught it before stripping would have deleted the live lockfile. 2nd LESSON beyond served-vs-legacy: **summed-blob-size ≠ packed reclaim** — git deltas/dedupes, so ~300M of summed `.next`/video/tsbuildinfo blobs packed down to a 41M actual reclaim. Everything else sizeable in Synthex history is SERVED (package-lock 222M, public/videos 154M, schema.prisma 31M) → not strippable. **Verdict: 41–55M is not worth a scarred-flagship force-push ([[synthex-main-forcepush-incident-2026-07-11]]) + 5-worktree coord + full-mesh re-clone. DO NOT fire.** **The purge only becomes worthwhile AFTER the CDN/bucket asset migration** moves served videos/images off git — i.e. the asset-policy decision is the true prerequisite for ALL repos, and the purge is a Phase-4 follow-on, not a standalone win.

**Open-PR gate (fetched 2026-07-13):** RA 9, DR-NRPG 1, CARSI 1 open PRs → those repos fail the "no open PRs at purge time" precondition right now. Only Synthex (0) + Disaster-Recovery (0) are eligible.

## Target repos (fresh `.git` sizes 2026-07-12) — SUPERSEDED by the correction above

| Repo | `.git` | What dominates history | Est. reclaim | Go-forward policy needed |
|---|---|---|---|---|
| **DR-NRPG** | 657M | `public/images/places/3D/` + `/3d/` PNGs (7.4M ea, many) | ~450–550M | yes — CDN/bucket or LFS for place images |
| **RestoreAssist** | 598M | `public/videos/*.mp4` (32.9M/23M/19.6M…) + `remotion/output/*.mp4` | ~400–500M | yes — LFS or CDN for help/marketing videos |
| **CARSI** | 502M | `public/images/enhanced/*.png` (6M ea, dated 2026-03-05) | ~350M | yes — enhanced images to bucket/LFS |
| **Disaster-Recovery** | 327M | `public/images/places/3D/` PNGs (7.4M ea) | ~200M | yes — same as DR-NRPG (shared pattern) |
| **Synthex** | 289M | `.next/cache/webpack/*.pack` (66M+52M+18M) + `board-cron/video-assets/renders/session-23-pilot.mp4` (5 dup revs) | ~200M | **`.next/cache` = pure build garbage, just gitignore.** ⚠️ EXTRA CAUTION — force-push incident 2026-07-11 (#744) |

Also pending (tied to security — do AFTER key rotation): **CCW-CRM** (auth JSONs + synthetic pg_dump), **ATO** (docs-backup + secrets). **Holiday Finder** ~30M App.tsx revisions — low priority, skip unless size becomes a problem. Total potential reclaim across the 5 above: **~1.5–1.8 GB**.

## Prerequisites (once)
- Install the tool: `brew install git-filter-repo` (preferred) or `pip install git-filter-repo`. (BFG is an alternative for blob-size-only strips.)
- Decide the **go-forward asset policy per repo FIRST** (LFS vs CDN/Supabase-Storage bucket) — otherwise the bloat recurs on the next video/image commit and the purge must be repeated.

## Shared per-repo procedure (do NOT skip a step)

```bash
REPO=RestoreAssist            # set per repo
cd ~/$REPO

# 0. Clean tree + on default branch, fully synced
git checkout main && git pull --ff-only
git status   # must be clean (stash/commit WIP first)

# 1. Merge or close ALL open PRs on this repo — a rewrite orphans them.
gh pr list --repo CleanExpo/$REPO   # confirm empty (or handle each)

# 2. PRESERVE the current history behind a tag (recoverable if anything goes wrong)
git push origin HEAD:refs/tags/archive-pre-rewrite-2026-07-12

# 3. Fresh mirror clone to operate on (filter-repo prefers a fresh clone)
cd /tmp && rm -rf $REPO-rewrite && git clone ~/$REPO $REPO-rewrite && cd $REPO-rewrite

# 4. Run filter-repo removing the target paths (see per-repo block below)
#    (filter-repo removes 'origin' by default as a safety measure)

# 5. Re-add origin + verify size dropped
git remote add origin https://github.com/CleanExpo/$REPO.git
du -sh .git   # confirm the reclaim
git log --oneline -3   # sanity: history still coherent

# 6. Force-push ALL branches + tags (the point of no return)
git push origin --force --all
git push origin --force --tags

# 7. EVERYONE re-clones. Delete every old local clone/worktree of this repo —
#    old clones will fight the new history on next fetch. Re-clone fresh.
```

## Per-repo filter-repo commands (step 4)

```bash
# RestoreAssist — videos
git filter-repo --path public/videos/ --path remotion/output/ --invert-paths
# then gitignore + LFS/CDN policy for public/videos going forward

# CARSI — enhanced images
git filter-repo --path public/images/enhanced/ --invert-paths

# DR-NRPG — place images (both cases)
git filter-repo --path public/images/places/3D/ --path public/images/places/3d/ --invert-paths

# Disaster-Recovery — place images (same pattern)
git filter-repo --path public/images/places/3D/ --path public/images/places/3d/ --invert-paths

# Synthex — build cache (pure garbage) + dup pilot video  ⚠️ extra caution
git filter-repo --path .next/ --path board-cron/video-assets/renders/ --invert-paths
# .next must ALSO be gitignored (it's build output — should never have been committed)
```

Alternative (size-based, if you'd rather strip by threshold than path):
`git filter-repo --strip-blobs-bigger-than 5M` — but path-based is safer (predictable, keeps small legit assets).

## Recommended sequence
1. **Synthex first** — its bulk is `.next/cache` build garbage that unambiguously should not exist; highest confidence. BUT it carries the 2026-07-11 force-push scar, so treat as the careful pilot: tag, small team heads-up, verify, re-clone. Proves the procedure.
2. **DR-NRPG + Disaster-Recovery** — same place-image pattern, do together; decide the shared image go-forward policy once.
3. **CARSI** — enhanced images; coordinate around its active deploy (DO App Platform + PRE_DEPLOY seeding).
4. **RestoreAssist** — videos; biggest per-asset, needs the LFS/CDN decision for help/marketing videos first (they're served from `public/`).
5. **CCW-CRM + ATO** — only AFTER the exposed keys are rotated (purge closes the barn door; rotation is the real fix). Include the tracked secret files + backups in their filter-repo `--path` list.

## Non-negotiables
- **Never run this on `~/<repo>` directly without the archive tag (step 2).** The tag is the only undo.
- **No open PRs at purge time** — they become unmergeable against rewritten history.
- **Decide the asset go-forward policy before purging** a video/image repo, or you repeat this in a month.
- **Synthex: extra sign-off + a re-clone checklist for anyone with a working copy** — the estate lost 30+ commits to a Synthex force-push on 2026-07-11.
