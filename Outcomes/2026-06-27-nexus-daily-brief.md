# Nexus Daily Operating Brief
**Date:** 2026-06-27  
**Profile:** nexus-cfo (CFO brain)

---

## Top 5 Actions (Ranked by ROI × Urgency)

| # | Action | Project | Rationale |
|---|--------|---------|-----------|
| 1 | **Review & merge Synthex #591** (faceless video style) | Synthex | CLEAN merge status, all 19 CI checks pass, unblocks Command Center Phase 1 feature |
| 2 | **Fix RestoreAssist #1493 Quality Checks failure** | RestoreAssist | UNSTABLE - CI failing; backup tool PR needs test fixes before merge |
| 3 | **Fix RestoreAssist #1488 Quality Checks failure** | RestoreAssist | UNSTABLE - CI failing; BYOK parity fix blocked on test fixes |
| 4 | **Decide on drip campaign schema migration** | Unite-Hub | COVERAGE.md shows migration pending; PR blocked until DB change applied |
| 5 | **Address Unite-Hub credential blocker** | Unite-Hub | `ANTHROPIC_API_KEY` credential blocker noted in COVERAGE.md for multimedia upload |

---

## Blockers Requiring Operator Action

| Blocker | Project | Signal Source |
|---------|---------|----------------|
| Quality Checks failing | RestoreAssist | PR #1493, #1488 both show "Quality Checks fail" in CI |
| Drip schema migration pending | Unite-Hub | COVERAGE.md: "dedicated drip E2E remains blocked until migration is applied" |
| Multimedia upload credential blocker | Unite-Hub | COVERAGE.md: "tiny upload returned 500 with ANTHROPIC_API_KEY credential blocker" |
| Drip campaign E2E blocked | Unite-Hub | COVERAGE.md: "No schema was applied; dedicated drip E2E remains blocked" |
| Pi-CEO restore pending founder migration | Pi-Dev-Ops | RA-1912_RESTORE_RUNBOOK: "Phase 2 — pending founder migration" |

---

## What to Ignore Today

- **Pi-Dev-Ops dirty state (1 file)** — local AGENTS.md context, no open PRs requiring attention
- **Unite-Group dirty state (4 files)** — working on redaction fix, no external blockers
- **Synthex #590 (draft)** — DRAFT PR, all checks pass, can wait for final review
- **Synthex dirty state (17 files)** — active development, no merge urgency
- **Unite-Hub zero dirty files** — clean working tree, no immediate action needed

---

## Biggest Leverage Action

**Merge Synthex PR #591** — This CLEAN, fully-tested PR adds the faceless-doodle video style to Command Center. All 19 CI checks pass including Build, Lint, Security Scan, and CodeQL. One operator action (approve/merge) delivers a verified feature with zero risk.

---

## Evidence by Project

### 1. Pi-Dev-Ops
- **Local path:** /Users/phillmcgurk/Pi-CEO
- **Remote:** CleanExpo/Pi-Dev-Ops
- **Branch:** main
- **Dirty:** 1 file
- **Last 24h commits:** None on origin/main
- **Open PRs:** None
- **Risk/Blocker signals:** RA-1912_RESTORE_RUNBOOK.md mentions "at risk" and "Phase 2 — pending founder migration"

### 2. Unite-Hub
- **Local path:** /Users/phillmcgurk/Unite-Hub
- **Remote:** CleanExpo/Unite-Hub
- **Branch:** codex/boardroom-source-honesty
- **Dirty:** 0 files
- **Last 24h commits:** 7 commits (command-centre, autopilot-runner features)
- **Open PRs:** None
- **Risk/Blocker signals:** COVERAGE.md documents "credential blocker" (ANTHROPIC_API_KEY), "schema-gated" drip campaigns, and E2E tests blocked pending migration

### 3. Unite-Group
- **Local path:** /Users/phillmcgurk/Unite-Group
- **Remote:** CleanExpo/Unite-Group
- **Branch:** fix/daily-crm-digest-redaction-20260626
- **Dirty:** 4 files
- **Last 24h commits:** 7 commits on origin/main
- **Open PRs:** None
- **Risk/Blocker signals:** CLAUDE.md references repos "pending decommission" and "pending deletion"

### 4. Synthex
- **Local path:** /Users/phillmcgurk/Synthex
- **Remote:** CleanExpo/Synthex
- **Branch:** main
- **Dirty:** 17 files
- **Last 24h commits:** 3 commits (social/disaster recovery docs)
- **Open PRs:**
  - **#591** — feat(api): add faceless-doodle video style — CLEAN, NOT DRAFT — All 19 CI checks PASS
  - **#590** — feat(browser): one-command connect + GSC "Sync from Google" — CLEAN, DRAFT — All 19 CI checks PASS
- **Risk/Blocker signals:** Skills documentation references risk scoring and blocked items in backlog

### 5. RestoreAssist
- **Local path:** /Users/phillmcgurk/RestoreAssist
- **Remote:** CleanExpo/RestoreAssist
- **Branch:** local-data-backup-spec
- **Dirty:** 1 file
- **Last 24h commits:** 8 commits (onboarding video pipeline)
- **Open PRs:**
  - **#1493** — feat(backup): personal local-data backup & recovery tool — UNSTABLE — Quality Checks FAIL
  - **#1488** — fix(onboarding): recognise BYOK key in onboarding status — UNSTABLE — Quality Checks FAIL
- **Risk/Blocker signals:** RESTOREASSIST_DOD_GAP_CLOSURE_RESULTS.md notes "pending server-side checks/review"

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
