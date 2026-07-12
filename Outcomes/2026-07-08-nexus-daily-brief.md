# Nexus Daily Operating Brief
**Date:** 2026-07-08  
**Profile:** nexus-cfo (CFO brain)

---

## Top 5 Actions (Ranked by ROI × Urgency)

| # | Action | Project | Rationale |
|---|--------|---------|-----------|
| 1 | **Merge PRs #526 and #525** in Pi-Dev-Ops | Pi-Dev-Ops | Both are CLEAN, all CI passing, mergeable now. Prove-It Gate slices 1 & 2 unblock RA-7014 evaluation framework. |
| 2 | **Review and commit/drop local dirty files** in Unite-Group (8 files) | Unite-Group | Local branch `margot/opportunities-no-store-cfo-local-20260703` has uncommitted changes — determine if they're work-in-progress or abandoned. |
| 3 | **Clear RestoreAssist dirty file** (1 file) | RestoreAssist | Branch `fix/ra7006-completeness-hardening` has 1 uncommitted file — either commit as follow-up or discard. |
| 4 | **Unite-Hub merge queue** — last 24h had 10 commits merged to main | Unite-Hub | High velocity — verify no regression in merged deps/fixes; all checks passed on #704. |
| 5 | **Android release blocker** — Google developer account verification | RestoreAssist | Non-code blocker documented in ANDROID_REMEDIATION_SPEC.md — account-level, not technical. |

---

## Blockers Requiring Operator Action

| Blocker | Project | Signal Source |
|---------|---------|----------------|
| **Local dirty files (8) — uncommitted work** | Unite-Group | `git status --porcelain` shows 8 modified files on branch `margot/opportunities-no-store-cfo-local-20260703` |
| **Local dirty file (1)** | RestoreAssist | `git status --porcelain` shows 1 modified file on branch `fix/ra7006-completeness-hardening` |
| **Google Play developer account verification** | RestoreAssist | ANDROID_REMEDIATION_SPEC.md — "contact-phone verification blocked" — account-level, blocks Android release |
| **Pi-Dev-Ops has 2 ready-to-merge PRs** | Pi-Dev-Ops | PRs #526 and #525 both CLEAN + all CI green — operator decision to merge |

---

## What to Ignore Today

- **Synthex** — clean branch (main), no open PRs, no dirty files. Last activity was 3+ days ago (PRs merged 2026-07-04/05). Low-priority lane.
- **Pi-Dev-Ops new feature work** — PRs #526 and #525 are about evaluation framework (RA-7014). Once merged, next work can proceed. Don't build new features until current PRs land.
- **Unite-Hub dependency bumps** — PR #704 already merged; all dependency cleanup complete. No action needed.
- **RestoreAssist PR activity** — last 24h had 10+ merges; focus is on cleanup of local dirty state, not new PRs.

---

## Biggest Leverage Action

**Merge PRs #526 and #525 in Pi-Dev-Ops** — both are mergeable (CLEAN state), all CI checks pass (pytest, ruff, smoke tests, Vercel, CodeRabbit all green). These implement the Prove-It Gate evaluation framework slices that are foundational for quality gates across the fleet. Merging them removes the dependency blocker for RA-7014 and enables the autonomy ladder quality checks.

---

## Evidence by Project

### 1. Pi-Dev-Ops
- **Local path:** `/Users/phillmcgurk/Pi-CEO`
- **Remote:** `CleanExpo/Pi-Dev-Ops`
- **Branch:** `main`
- **Dirty:** 1 file
- **Last 24h commits:** No commits in last 24h
- **Open PRs:** 
  - #526: "feat(evals): Prove-It Gate slice 2 — binary LLM judge (RA-7014)" — CLEAN, all CI green
  - #525: "feat(evals): Prove-It Gate slice 1 — non-blocking golden evals (RA-7014)" — CLEAN, all CI green
- **Risk/Blocker signals:** CLAUDE.md mentions evaluator scores, risk tiers; strategy docs reference regulatory/compliance risk on financial features

### 2. Unite-Hub
- **Local path:** `/Users/phillmcgurk/Unite-Hub`
- **Remote:** `CleanExpo/Unite-Group` (Unite-Hub is submodule in this repo)
- **Branch:** `codex/boardroom-source-honesty`
- **Dirty:** 0 files
- **Last 24h commits:** 10 commits — dependency cleanup (#704), type fixes (#699, #697), various dependabot bumps
- **Open PRs:** None (all recent PRs merged/closed)
- **Risk/Blocker signals:** BOARD_DECISION files contain `blocked_by_hard_gate` for production migration, deploy, sandbox voice lane; COVERAGE.md notes "credential blocker" for Supabase auth

### 3. Unite-Group
- **Local path:** `/Users/phillmcgurk/Unite-Group`
- **Remote:** `CleanExpo/Unite-Group`
- **Branch:** `margot/opportunities-no-store-cfo-local-20260703`
- **Dirty:** 8 files
- **Last 24h commits:** 10 commits (same as Unite-Hub — shared repo)
- **Open PRs:** None (all recent PRs merged/closed)
- **Risk/Blocker signals:** spec.md mentions "approval" for high-risk operations; approval-lifecycle.ts gates client_merge as high-risk; CLAUDE.md notes frozen repos pending deletion

### 4. Synthex
- **Local path:** `/Users/phillmcgurk/Synthex`
- **Remote:** `CleanExpo/Synthex`
- **Branch:** `main`
- **Dirty:** 0 files
- **Last 24h commits:** No commits in last 24h
- **Open PRs:** None (last activity was 2026-07-04/05 with multiple merges)
- **Risk/Blocker signals:** Skills docs contain risk scoring: `(impact · confidence) / risk` prioritiser; flagged high-risk items marked as blocked

### 5. RestoreAssist
- **Local path:** `/Users/phillmcgurk/RestoreAssist`
- **Remote:** `CleanExpo/RestoreAssist`
- **Branch:** `fix/ra7006-completeness-hardening`
- **Dirty:** 1 file
- **Last 24h commits:** 10 commits — NIR fixes, RAG health probe, report completeness hardening, CI caching
- **Open PRs:** None (all recent PRs merged — last merge #1853 on 2026-07-07)
- **Risk/Blocker signals:** ANDROID_REMEDIATION_SPEC.md documents Google developer account verification blocker (non-code); FINAL_SHIPIT_READINESS_REPORT.md notes P0/P1 release blockers

---

## Safety Record — Forbidden Actions Not Taken

| Action | Status |
|--------|--------|
| Branch changes | ❌ Not performed |
| Commit/push | ❌ Not performed |
| PR create/merge/edit | ❌ Not performed |
| Deploy to production | ❌ Not performed |
| Database writes | ❌ Not performed |
| External service mutation | ❌ Not performed |
| Cron job modification | ❌ Not performed |
| Repo/branch deletion | ❌ Not performed |
| Credential access | ❌ Not performed |
| Environment modification | ❌ Not performed |

---

*Generated by nexus-cfo profile — read-only gate review*
