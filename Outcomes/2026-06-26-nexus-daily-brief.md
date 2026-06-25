# Nexus Daily Operating Brief
**Date:** 2026-06-26  
**Profile:** nexus-cfo (CFO brain)

---

## Top 5 Actions (Ranked by ROI × Urgency)

| # | Action | Project | Rationale |
|---|--------|---------|-----------|
| 1 | Review/merge PR #1480 (apiError batch 11 — reports) | RestoreAssist | UNSTABLE status — unblocks reports domain; ready to ship once CI passes |
| 2 | Review draft PR #590 (browser GSC sync) | Synthex | CLEAN merge state, draft — operator decision on readiness |
| 3 | Verify LINEAR_API_KEY configured for Pi-CEO MCP | Pi-Dev-Ops | Unblocks Linear issue creation; current blocker documented in ra-wave-1-prize-upgrade/13-shutdown-handoff.md |
| 4 | Clear BLOCKED-OP sandbox voice lane | Unite-Hub | Board decisions flag sandbox voice as blocked_by_hard_gate; requires operator decision |
| 5 | Address Phase 2 blocker status | RestoreAssist | Phase 2 blocked by incomplete Phase 1; ship-readiness credit pending |

---

## Blockers Requiring Operator Action

| Blocker | Project | Signal Source |
|---------|---------|----------------|
| LINEAR_API_KEY not set in Pi-CEO MCP env | Pi-Dev-Ops | `remotion-studio/briefs/ra-wave-1-prize-upgrade/13-shutdown-handoff.md` — Linear issue creation blocked |
| Phase 2 blocked by incomplete Phase 1 | RestoreAssist | `PHASE_2_COMPLETION_REPORT.md` — no ship-readiness credit until Phase 1 done |
| Production migration blocked | Unite-Hub | `BOARD_DECISION_ENGINE_RESULTS.md` — flagged as `blocked_by_hard_gate` |
| Deploy/live action blocked | Unite-Hub | `BOARD_DECISION_ENGINE_RESULTS.md` — flagged as `blocked_by_hard_gate` |
| UNSTABLE CI on PR #1480 | RestoreAssist | `gh pr list` — mergeStateStatus: UNSTABLE |

---

## What to Ignore Today

- Synthex draft PR #590 is in draft state — no urgency unless operator wants to review
- Unite-Group has no open PRs and no active blockers in local docs
- Pi-Dev-Ops has no open PRs — steady state
- RestoreAssist PR #1480 is being reviewed by CI; no additional operator action needed until CI resolves

---

## Biggest Leverage Action

**Review/merge PR #1480 (apiError envelope batch 11 — reports)** — This is the highest-ROI action. The PR has UNSTABLE status (likely failing CI checks), but once CI passes, it completes the apiError envelope batch for the reports domain. This unblocks an entire domain's error handling standardization across the RestoreAssist codebase.

---

## Evidence by Project

### 1. Pi-Dev-Ops
- **Local path:** `/Users/phillmcgurk/Pi-CEO`
- **Remote:** `CleanExpo/Pi-Dev-Ops`
- **Branch:** `main`
- **Dirty:** 1 file
- **Last 24h commits:** None in last 24h (1 commit on 2026-04-14)
- **Open PRs:** None
- **Risk/Blocker signals:** LINEAR_API_KEY missing blocks Linear issue creation; design doc awaiting written-spec review

### 2. Unite-Hub
- **Local path:** `/Users/phillmcgurk/Unite-Hub`
- **Remote:** `CleanExpo/Unite-Hub`
- **Branch:** `codex/boardroom-source-honesty`
- **Dirty:** 0 files
- **Last 24h commits:** 10 commits — Lane Orchestrator slices, Command Center screen, 2nd Brain surface
- **Open PRs:** None
- **Risk/Blocker signals:** BOARD_DECISION_ENGINE_RESULTS.md shows BLOCKED-OP sandbox voice, production migration, deploy/live action all blocked_by_hard_gate

### 3. Unite-Group
- **Local path:** `/Users/phillmcgurk/Unite-Group`
- **Remote:** `CleanExpo/Unite-Group`
- **Branch:** `main`
- **Dirty:** 0 files
- **Last 24h commits:** 10 commits — Lane Orchestrator slices, Command Center screen, 2nd Brain surface
- **Open PRs:** None
- **Risk/Blocker signals:** Multiple repos pending deletion (brain-1, Spine, hermes-workspace, pi-ceo-operator-mcp); Unite-Hub pending decommission

### 4. Synthex
- **Local path:** `/Users/phillmcgurk/Synthex`
- **Remote:** `CleanExpo/Synthex`
- **Branch:** `main`
- **Dirty:** 17 files
- **Last 24h commits:** 10 commits — onboarding video, A1 sketch rendering, apiError batches
- **Open PRs:** #590 (draft, CLEAN) — feat(browser): one-command connect + GSC "Sync from Google"
- **Risk/Blocker signals:** Risk scoring in agentic-marketing-intelligence skills; DoD-audit mentions security triage pending for xlsx/jsspdf

### 5. RestoreAssist
- **Local path:** `/Users/phillmcgurk/RestoreAssist`
- **Remote:** `CleanExpo/RestoreAssist`
- **Branch:** `feat/onboarding-welcome-video`
- **Dirty:** 0 files
- **Last 24h commits:** 10 commits — onboarding video, A1 sketch, apiError batches, security fixes
- **Open PRs:** #1480 (NOT draft, UNSTABLE) — chore(api): apiError envelope batch 11 — reports domain
- **Risk/Blocker signals:** Phase 2 blocked by incomplete Phase 1; load/surge hard gate has zero implementation; orphan testimonial components (latent risk)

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
