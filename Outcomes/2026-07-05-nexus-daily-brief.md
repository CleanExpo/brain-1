# Nexus Daily Operating Brief — 2026-07-05

**Profile:** nexus-cfo | **Generated:** 2026-07-05T07:00:00Z

---

## 1️⃣ Top 5 Actions (Ranked by ROI × Urgency)

| # | Action | Project | ROI Signal | Urgency |
|---|--------|---------|------------|---------|
| 1 | **Review RestoreAssist PRs #1722–1726** | RestoreAssist | 5 draft fixes (CLEAN, rule-3 enforcement) — mergeable immediately | HIGH — awaiting human review |
| 2 | **Complete Unite-Group opportunities refactor** | Unite-Group | 5 dirty files in `margot/opportunities-no-store-cfo-local` branch — test coverage matrix updated | MEDIUM — local branch ready |
| 3 | **Finalize Pi-CEO AGENTS.md boundary sync** | Pi-Dev-Ops | 1 dirty file (brain/plaud note) — no risk to boundaries | LOW — docs only |
| 4 | **Verify Synthex last 24h deployments** | Synthex | 10 commits landed — verify no regressions | LOW — CI passed |
| 5 | **Merge RestoreAssist drying calculator branch** | RestoreAssist | Branch `feat/drying-calculator-real-au-data` — awaits merge to sandbox | MEDIUM — feature ready |

---

## 2️⃣ Blockers Requiring Operator Action

| Blocker | Project | Evidence | Next Action |
|---------|---------|----------|-------------|
| **5 draft PRs awaiting review** | RestoreAssist | `gh pr list` shows #1722–1726 all CLEAN, isDraft=true, no reviewDecision | Human review + merge |
| **Unite-Group dirty branch** | Unite-Group | 5 modified files (opportunities route + tests) — local only, no PR | Commit + PR or discard |
| **OP/1Password sandbox auth** | RestoreAssist | goals.md line 28: "remains blocked" | External credential resolution |

---

## 3️⃣ What to Ignore Today

- **Pi-Dev-Ops PRs** — none open, no action needed
- **Unite-Hub PRs** — none open, branch clean
- **Synthex PRs** — none open, main is clean
- **All project CI failures** — none detected in scan

---

## 4️⃣ Biggest Leverage Action (If Done Today)

> **Merge RestoreAssist PRs #1722–1726**
> 
> These 5 draft PRs enforce `take` limits across 5 critical query paths (submission evidence, AI provider integrations, capture tokens, assessment generations, invoice guards). All are CLEAN mergeable. Merging them prevents database query unbounded growth — a production reliability issue. **Time to merge: ~2 minutes. Impact: prevents future DB timeout cascade.**

---

## 5️⃣ Evidence by Project

### Pi-Dev-Ops
| Field | Value |
|-------|-------|
| **Local Path** | `/Users/phillmcgurk/Pi-CEO` |
| **Remote** | `CleanExpo/Pi-Dev-Ops` |
| **Branch/HEAD** | `main` |
| **Dirty** | 1 file (brain/plaud note) |
| **Last 24h commits** | 4 (docs/wiki refresh, skills updates) |
| **Open PRs** | 0 |
| **Risk/Blocker signals** | AGENTS.md tier matrix ✅; no blockers in scan |

### Unite-Hub
| Field | Value |
|-------|-------|
| **Local Path** | `/Users/phillmcgurk/Unite-Hub` |
| **Remote** | `CleanExpo/Unite-Hub` |
| **Branch/HEAD** | `codex/boardroom-source-honesty` |
| **Dirty** | 0 |
| **Last 24h commits** | 2 (Nexus Concierge OS core sign-off, Wiki KB button) |
| **Open PRs** | 0 |
| **Risk/Blocker signals** | None found |

### Unite-Group
| Field | Value |
|-------|-------|
| **Local Path** | `/Users/phillmcgurk/Unite-Group` |
| **Remote** | `CleanExpo/Unite-Group` |
| **Branch/HEAD** | `margot/opportunities-no-store-cfo-local-20260703` |
| **Dirty** | 5 files (opportunities route, tests, components) |
| **Last 24h commits** | 2 (shared with Unite-Hub) |
| **Open PRs** | 0 |
| **Risk/Blocker signals** | spec.md documents approval gates + compliance blockers (P5.8-REGIME) |

### Synthex
| Field | Value |
|-------|-------|
| **Local Path** | `/Users/phillmcgurk/Synthex` |
| **Remote** | `CleanExpo/Synthex` |
| **Branch/HEAD** | `main` |
| **Dirty** | 0 |
| **Last 24h commits** | 10 (marketing orchestrator, Remotion, video guards, seasonal engine, devex, digest, db fixes, perf, AI structured output) |
| **Open PRs** | 0 |
| **Risk/Blocker signals** | None found |

### RestoreAssist
| Field | Value |
|-------|-------|
| **Local Path** | `/Users/phillmcgurk/RestoreAssist` |
| **Remote** | `CleanExpo/RestoreAssist` |
| **Branch/HEAD** | `feat/drying-calculator-real-au-data` |
| **Dirty** | 4 untracked (session handoffs) |
| **Last 24h commits** | 10 (fixes, admin cron observability, billing scaffold, account delete, setup wizard, tests) |
| **Open PRs** | 5 draft (CLEAN): #1722, #1723, #1724, #1725, #1726 |
| **Risk/Blocker signals** | goals.md P0 ship-blockers section; OP/1Password sandbox auth blocked (goals.md:28) |

---

## 6️⃣ Safety Record — Forbidden Actions Not Taken

The following actions were **NOT** performed (enforced by design):

| ❌ Forbidden Action | Status |
|---------------------|--------|
| Branch creation/change | Not invoked |
| Commit/stage/push | Not invoked |
| PR open/merge/edit | Not invoked |
| Deploy to production | Not invoked |
| Database write/migrate | Not invoked |
| Env var modification | Not invoked |
| Cron job modification | Not invoked |
| External service mutation | Not invoked |
| File deletion (except report overwrite) | Not invoked |

---

*Generated in read-only mode. Report written to: `/Users/phillmcgurk/2nd-brain/Outcomes/2026-07-05-nexus-daily-brief.md`*
