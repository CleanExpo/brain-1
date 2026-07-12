# Nexus Daily Operating Brief
**Date:** 2026-07-04  
**Profile:** nexus-cfo (CFO brain)

---

## Top 5 Actions (Ranked by ROI × Urgency)

| # | Action | Project | Rationale |
|---|--------|---------|-----------|
| 1 | Review and merge Synthex PR #605 (main-green CI fix) | Synthex | CLEAN merge status; fixes 4 red CI checks on main. High ROI — unblocks deployment pipeline |
| 2 | Approve/resolve RestoreAssist BYOK PR #1655 | RestoreAssist | Report-generation family feature; needs approval decision to unblock workspace BYOK keys |
| 3 | Address Synthex PR #596 refactor blocking | Synthex | DIRTY status; Phase 4b control-module consumption stalled — dependency for command centre |
| 4 | Clear Unite-Group local dirty files (5) | Unite-Group | 5 uncommitted changes on `margot/opportunities-no-store-cfo-local-20260703` branch — verify intent |
| 5 | Check Pi-Dev-Ops 1 dirty file status | Pi-Dev-Ops | Single file changed on main; verify if intentional or staging for PR |

---

## Blockers Requiring Operator Action

| Blocker | Project | Signal Source |
|---------|---------|----------------|
| OP/1Password sandbox authentication blocked | RestoreAssist | `RESTOREASSIST_FORWARD_PLANNER_FORESIGHT_BRIEF.md` line 28 |
| P0 ship-blockers pending resolution | RestoreAssist | `goals.md` line 42 — release-gate-score must reach 100 |
| Synthex PR #596 needs rebase/resolution | Synthex | `mergeStateStatus: DIRTY` — blocked on control-module consume |
| Unite-Hub branch `codex/boardroom-source-honesty` has no recent main commits | Unite-Hub | Branch potentially stale; verify sync with origin/main |

---

## What to Ignore Today

- Pi-Dev-Ops draft PR exploration — no open PRs to review
- Synthex PR #590 (draft) — browser sync feature; low urgency
- Unite-Group empty PR queue — no immediate review load
- Daily wiki refresh commits in Pi-Dev-Ops — mechanical, low value

---

## Biggest Leverage Action

**Review and merge Synthex PR #605** — This CLEAN-status PR repairs 4 red CI checks (unit tests, build, RLS, route-safety) on the main branch. Merging it restores the deployment pipeline to green, enabling all subsequent PRs to proceed through CI. ROI: unblocks entire Synthex queue.

---

## Evidence by Project

### 1. Pi-Dev-Ops
- **Local path:** `/Users/phillmcgurk/Pi-CEO`
- **Remote:** `CleanExpo/Pi-Dev-Ops`
- **Branch:** `main`
- **Dirty:** 1 file
- **Last 24h commits:** 5 commits — `a30c0282` docs(wiki), `028440a2` feat(skills), `dfcee0b2` feat(nexus), `1c342d19` docs(wiki), `57e35f34` fix(lessons)
- **Open PRs:** None
- **Risk/Blocker signals:** None found in local docs; generic risk docs in `brain/strategy/` are historical analysis, not active blockers

### 2. Unite-Hub
- **Local path:** `/Users/phillmcgurk/Unite-Hub` (submodule of Unite-Group)
- **Remote:** `CleanExpo/Unite-Group` (Unite-Hub is path inside this repo)
- **Branch:** `codex/boardroom-source-honesty`
- **Dirty:** 0 files
- **Last 24h commits:** No recent commits
- **Open PRs:** None (uses Unite-Group repo for PRs)
- **Risk/Blocker signals:** `CLAUDE.md` line 50 — pending repo decommission review

### 3. Unite-Group
- **Local path:** `/Users/phillmcgurk/Unite-Group`
- **Remote:** `CleanExpo/Unite-Group`
- **Branch:** `margot/opportunities-no-store-cfo-local-20260703`
- **Dirty:** 5 files
- **Last 24h commits:** None
- **Open PRs:** None
- **Risk/Blocker signals:** `spec.md` — approval required for high-risk subject types (client_merge, data_export); spec-board awaiting Tailscale credentials

### 4. Synthex
- **Local path:** `/Users/phillmcgurk/Synthex`
- **Remote:** `CleanExpo/Synthex`
- **Branch:** `main`
- **Dirty:** 0 files
- **Last 24h commits:** 1 commit — `8c169056f` docs(agent-contract): Synthex Agent Contract v1
- **Open PRs:** 
  - #605 (fix/main-green-tests) — CLEAN, not draft
  - #596 (feat/control-module-consume) — DIRTY, not draft
  - #590 (browser sync) — DIRTY, draft
- **Risk/Blocker signals:** Risk registers in `src/skills/agentic-marketing-intelligence/` — placeholder items flagged blocked; high-risk SEO items require approval

### 5. RestoreAssist
- **Local path:** `/Users/phillmcgurk/RestoreAssist`
- **Remote:** `CleanExpo/RestoreAssist`
- **Branch:** `feat/drying-calculator-real-au-data`
- **Dirty:** 2 files
- **Last 24h commits:** 5 commits — `6e1e2f4d` fix(billing), `d4887149` fix(security), `ddd06c26` fix(integrations), `c713d9f2` fix(integrations), `d25c5d8c` fix(integrations)
- **Open PRs:**
  - #1655 (feat(byok)) — report-generation family, UNKNOWN merge status
- **Risk/Blocker signals:** 
  - OP/1Password sandbox auth blocked (`RESTOREASSIST_FORWARD_PLANNER_FORESIGHT_BRIEF.md`)
  - P0 ship-blockers pending (`goals.md` line 42)
  - Vercel TLS approval pending for prod (`SHIPIT_READINESS_SPM_SPEC.md`)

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
