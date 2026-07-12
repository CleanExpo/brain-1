# Nexus Daily Operating Brief — 2026-06-29

**Generated:** 2026-06-29T06:00+10:00  
**Mode:** Read-only

---

## Top 5 Actions (Ranked by ROI × Urgency)

| # | Action | ROI | Urgency | Evidence |
|---|--------|-----|---------|----------|
| 1 | **Review Unite-Group PR #546** — founder opportunity row redaction fix | High | High | MERGEABLE, CLEAN, not draft |
| 2 | **Review Synthex PR #591** — faceless-doodle video style (Command Center Phase 1) | High | High | MERGEABLE, CLEAN, not draft |
| 3 | **Decide on Pi-Dev-Ops PR #373** — universal SPM scope skill | Medium | Medium | Draft, MERGEABLE |
| 4 | **Decide on Synthex PR #590** — GSC "Sync from Google" via authenticated session | Medium | Medium | Draft, MERGEABLE |
| 5 | **Unite-Hub repo authority clarification** — local `CleanExpo/Unite-Hub` vs canonical remote | Medium | Low | Repo identity mismatch noted |

---

## Blockers Requiring Operator Action

1. **Unite-Hub repo authority mismatch** — local remote points to `CleanExpo/Unite-Hub` but portfolio says canonical is `CleanExpo/Unite-Group` (Windows path `D:\Unite-Group`). Needs resolution before proceeding with any Unite-Hub work.

2. **Synthex PR #591 disposition** — mergeable but no review decision. Human review required.

3. **Pi-Dev-Ops PR #373** — draft state. Author needs to mark ready or convert to full PR.

---

## What to Ignore Today

- RestoreAssist — no open PRs, no active blockers in recent scans
- Any deployment/mutation requests — this is a read-only brief

---

## One "If Done Today, Biggest Leverage" Action

**Review and merge Unite-Group PR #546** — this is the only non-draft, fully mergeable PR across the portfolio. It addresses a data privacy fix (redacting founder opportunity row text) and is ready for merge without further work.

---

## Evidence by Project

### 1. Pi-Dev-Ops
- **Local path:** `/Users/phillmcgurk/Pi-CEO`
- **Remote:** `CleanExpo/Pi-Dev-Ops`
- **Branch:** `main` (clean)
- **Head:** `9eb876d6f99b8bc6866110b161c73db0bada8ef6`
- **Last 24h main commits:** None
- **Open PRs:** #373 (`feat(readiness-architect-skill)` — draft, MERGEABLE, CLEAN)
- **Risk/Blocker signals:** Draft PR requires human decision

### 2. Unite-Hub
- **Local path:** `/Users/phillmcgurk/Unite-Hub`
- **Remote:** `CleanExpo/Unite-Hub`
- **Branch:** `codex/boardroom-source-honesty`
- **Head:** `8a1f651a06d6558090ab0deea182a1e1b588384a`
- **Last 24h main commits:** 5 commits (701f7d7e, b48b6cb24, 5e007a9b9, 54db52dee, dbb3d3169)
- **Open PRs:** None
- **Risk/Blocker signals:** Repo authority mismatch (local remote vs Windows path)

### 3. Unite-Group
- **Local path:** `/Users/phillmcgurk/Unite-Group`
- **Remote:** `CleanExpo/Unite-Group`
- **Branch:** `fix/opportunity-ui-redaction`
- **Head:** `d571335fe3e3ec5cf16e70e8763d2e237b2cd72c`
- **Last 24h main commits:** (same as Unite-Hub — shared repo)
- **Open PRs:** #546 (`fix(crm): redact founder opportunity row text` — not draft, MERGEABLE, CLEAN)
- **Risk/Blocker signals:** None — PR ready to merge

### 4. Synthex
- **Local path:** `/Users/phillmcgurk/Synthex`
- **Remote:** `CleanExpo/Synthex`
- **Branch:** `main` (dirty: 12 modified, 2 untracked)
- **Head:** `03b9def13dad4aa00450c156f4acf237322d9ce8`
- **Last 24h main commits:** None
- **Open PRs:** 
  - #591 (`feat(api): add faceless-doodle video style` — not draft, MERGEABLE, CLEAN)
  - #590 (`feat(browser): one-command connect + GSC "Sync from Google"` — draft, MERGEABLE, CLEAN)
- **Risk/Blocker signals:** #591 needs review decision

### 5. RestoreAssist
- **Local path:** `/Users/phillmcgurk/RestoreAssist`
- **Remote:** `CleanExpo/RestoreAssist`
- **Branch:** (detached/not shown)
- **Head:** `8f739e535d3296b8f2716659348e99790c3a4ce7`
- **Last 24h main commits:** None
- **Open PRs:** None
- **Risk/Blocker signals:** None — all quiet

---

## Safety Record

**Forbidden actions NOT taken:**
- No branch changes or creations
- No staging, commits, or pushes
- No PR edits, merges, or deployments
- No database or environment mutations
- No external service configurations
- No file cleanups or modifications
- No cron job modifications
- No secrets printed or credentials accessed

**All actions were read-only:** git status, git log, gh pr list, gh pr view.

---

## Telegram Summary

**Biggest leverage:** Merge Unite-Group PR #546 (redaction fix) — the only non-draft, mergeable PR.

**Top blockers:**
1. Unite-Hub repo authority mismatch needs resolution
2. Synthex PR #591 needs review decision
3. Pi-Dev-Ops PR #373 (draft) needs author decision
