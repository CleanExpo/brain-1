# Nexus Daily Operating Brief
**Date:** 2026-07-10  
**Profile:** nexus-cfo (CFO brain)

---

## Top 5 Actions (Ranked by ROI × Urgency)

| # | Action | Project | Rationale |
|---|--------|---------|-----------|
| 1 | Review PR #1887 — docs(release-gate) | RestoreAssist | BLOCKED status, REVIEW_REQUIRED — unblocks release documentation |
| 2 | Address 14 dirty files on branch margot/opportunities-no-store-cfo-local-20260703 | Unite-Group | Uncommitted work is either abandoned or needs operator decision (commit/PR/discard) |
| 3 | Verify OP/1Password sandbox authentication blocker | RestoreAssist | Doc signals indicate this remains blocked since 2026-06-16 |
| 4 | Check LINEAR_API_KEY status for Pi-CEO | Pi-Dev-Ops | Missing key blocks Linear issue creation; document indicates it's not set in MCP environment |
| 5 | Monitor Unite-Hub pending schema migration | Unite-Hub/Unite-Group | Drip campaign schema migration pending application — blocks E2E testing |

---

## Blockers Requiring Operator Action

| Blocker | Project | Signal Source |
|---------|---------|----------------|
| PR #1887 blocked — needs review | RestoreAssist | gh pr list shows mergeStateStatus: BLOCKED, reviewDecision: REVIEW_REQUIRED |
| 14 uncommitted files on feature branch | Unite-Group | git status shows dirty branch margot/opportunities-no-store-cfo-local-20260703 |
| OP/1Password sandbox auth blocked | RestoreAssist | RESTOREASSIST_FORWARD_PLANNER_FORESIGHT_BRIEF.md line 28 |
| LINEAR_API_KEY not set in MCP env | Pi-CEO | remotion-studio/briefs/ra-wave-1-prize-upgrade/13-shutdown-handoff.md line 32 |
| Drip schema migration pending | Unite-Hub | COVERAGE.md — migration `20260608000000_drip_lifecycle_schema.sql` not applied |

---

## What to Ignore Today

- Pi-Dev-Ops: No open PRs, main branch clean — low priority
- Synthex: No open PRs, main branch clean — steady state
- Unite-Hub: Branch codex/boardroom-source-honesty has no dirty files — not urgent

---

## Biggest Leverage Action

**Review and merge PR #1887 (RestoreAssist)** — This is the only open PR across all 5 projects, it's already in review, and unblocking it advances the release-gate documentation. The PR title indicates "pre-stage E1/E2/F1 founder close-out" which is a documented operator deliverable.

---

## Evidence by Project

### 1. Pi-Dev-Ops
- **Local path:** /Users/phillmcgurk/Pi-CEO
- **Remote:** CleanExpo/Pi-Dev-Ops
- **Branch:** main
- **Dirty:** 1 file
- **Last 24h commits:**
  - b761ae53 chore(skills): regenerate agentskills manifest v1.16.0
  - af6aa6eb Feat/creative skills artlist director (#562)
  - 9f3be6ec harden artlist-mcp: enforce live/latest model discovery
  - a7e8069d fix(swarm): dedup + circuit-breaker in propose_idea
  - a4f06d88 feat(skills): add artlist-mcp + creative-director
- **Open PRs:** None
- **Risk/Blocker signals:** LINEAR_API_KEY not set in MCP environment (blocks Linear issue creation); some blocked items in compound-development-loop skill around CRM approval

### 2. Unite-Hub
- **Local path:** /Users/phillmcgurk/Unite-Hub
- **Remote:** CleanExpo/Unite-Group (submodule path)
- **Branch:** codex/boardroom-source-honesty
- **Dirty:** 0 files
- **Last 24h commits:**
  - 0b4210109 docs(claude): add go-live-arming skill (UNI-2349) (#746)
  - f956ad162 docs(claude): add synthex-event-contract skill (UNI-2348) (#745)
  - 979629573 docs(claude): add env-var-canon skill (UNI-2347) (#744)
  - c247c9d40 chore(claude): install Nexus skill pack (#743)
  - e2551604d test(coaches): de-flake CoachBriefs source-badge
- **Open PRs:** None
- **Risk/Blocker signals:** Drip schema migration pending (20260608000000_drip_lifecycle_schema.sql not applied); COVERAGE.md documents blocked E2E tests

### 3. Unite-Group
- **Local path:** /Users/phillmcgurk/Unite-Group
- **Remote:** CleanExpo/Unite-Group
- **Branch:** margot/opportunities-no-store-cfo-local-20260703
- **Dirty:** 14 files (UNCOMMITTED WORK)
- **Last 24h commits:** Same as Unite-Hub (shared history)
- **Open PRs:** None
- **Risk/Blocker signals:** Branch has 14 dirty files — needs operator decision to commit, discard, or PR; spec.md documents multiple blockers (B1-B4) and high-risk items

### 4. Synthex
- **Local path:** /Users/phillmcgurk/Synthex
- **Remote:** CleanExpo/Synthex
- **Branch:** main
- **Dirty:** 0 files
- **Last 24h commits:**
  - cb1126e32 fix(image-gen): repair Gemini provider (SYN-1066) (#649)
  - b6db1934c revert: remove unsanctioned fal.ai FLUX + Sentry usage (#648)
  - 99786e479 test(verify-env): use file:// URL for dynamic import
  - 43a024e69 chore(security): candidate REVOKE migration for SYN-964
  - ccdf83179 fix(webhooks): capture internal errors to Sentry (#645)
- **Open PRs:** None
- **Risk/Blocker signals:** CRITICAL_PATH.md documents blocked downstream issues (SYN-622 blocked by SYN-589+SYN-583+SYN-626); skills docs contain risk registers

### 5. RestoreAssist
- **Local path:** /Users/phillmcgurk/RestoreAssist
- **Remote:** CleanExpo/RestoreAssist
- **Branch:** claude/ra-7026-category-leakage
- **Dirty:** 0 files
- **Last 24h commits:**
  - 959b1cfc feat(analytics): category-based leakage benchmark (RA-7026) (#1886)
  - 7c0b9041 fix(ascora): labour importer read wrong response key (#1885)
  - 19a79ab3 feat(pricing): reset AU default start numbers (#1883)
  - 7bc205ca fix(ascora): coerce HistoricalJob water category to String (#1882)
  - 208a62d7 feat(cron): watchdog that alerts on silent cron failures (#1881)
- **Open PRs:** 
  - #1887 — docs(release-gate): pre-stage E1/E2/F1 founder close-out (RA-6688) — **BLOCKED**, reviewDecision: REVIEW_REQUIRED
- **Risk/Blocker signals:** goals.md documents P0 ship-blockers; OP/1Password sandbox authentication remains blocked (line 28 of forward planner); RESTOREASSIST_DOD_GAP_CLOSURE_RESULTS.md shows validator blocked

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
