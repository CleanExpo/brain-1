---
type: outcome
created: 2026-09-17
source: skill-watch
---

# Skill watch — 2026-09-17

**Result:** 3 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 21283 bytes, over the 17100 target (needs Phill-approved compaction)
- impeccable: upstream moved f2049c2b -> f2c70518 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...f2c705185384)
- Claude Code 2.1.274 not yet reviewed (last reviewed 2.1.273): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`

## Context budget

- **44,655 tokens** of skill listing load into every session (345 skills; Claude Code's estimate).
- 28 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| nexus-scientific | 380 |
| agent-browser | 340 |
| ceo-board | 340 |
| faceless-video | 340 |
| forward-planner | 340 |
| impeccable | 330 |
| evidence-board | 330 |
| notebooklm-overlay | 320 |
| brand-video | 320 |
| marketing-orchestrator | 310 |

| Biggest when used | tokens |
|---|---|
| graphify | 13,200 |
| video-use | 8,800 |
| impeccable | 8,300 |
| unite-group-ci-recovery | 7,400 |
| geo-optimization | 6,900 |
| analyst | 6,200 |
| proof-discipline | 6,100 |
| senior-harness-control | 5,900 |
| decision-room-production | 5,700 |
| browser-harness | 5,500 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 21134 | 5283 |
| ~/.claude/communication-contract.md | 8348 | 2087 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 15907 | 3976 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 21283 | 5320 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| swiftui-liquid-glass | git | c2454e69 | c2454e69 |
| swiftui-iphone-duo | git | c2454e69 | c2454e69 |
| impeccable | git | f2049c2b | f2c70518 |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 2.14.0 |

Claude Code: installed 2.1.274, latest 2.1.274.

## Model review

Here's today's skill-watch review. (Note: I only have read/fetch tools this session — no shell access — so I could not run `skill_watch.py pin claude-code`. Phill needs to run that manually once he's happy with this review.)

**1. impeccable upstream moved (f2049c2b → f2c70518)**
- Our copy is pinned at v3.9.1, installed July 14. Upstream is now about **1,015 commits ahead** (2 months of fast-moving work), last commit Sep 16.
- What changed: a big new "comp-fidelity" system (checks that generated UI matches a design comp/screenshot), a smarter live-preview accept/discard flow, a font-matching tool that picks fonts from the Google Fonts catalog, and stricter rules stopping the image generator from writing files outside its allowed folder.
- Hooks/scripts/network: **yes** — new scripts (live-server, generate-image guard) and a likely network call to Google Fonts for font matching.
- Recommendation: **Update, but only with Phill's OK first.** This is a big jump, not a small patch — worth a real look (maybe a fresh full review) before copying it in, given the new network call and script additions. I could not fetch the full diff (GitHub's compare page timed out / was too large), so a person should skim the actual commits before approving.

**2. Claude Code 2.1.274 (last reviewed 2.1.273)**
- This release is **all bug fixes** — no new features. Fixes touch: hooks (spinner/status display), MCP connections, subagent model selection, plugin loading, `/schedule`, `/status`, `/fast`, artifact tool, and corrupted-transcript recovery.
- Skills whose job this replaces: **none.** I checked skills like `hooks-system`, `persistent-subagents`, `calendar-watcher`, and `context-compressor` against the fixed areas — none of their jobs got replaced by native behavior; these are just stability fixes, not new capabilities.
- Recommendation: **Safe to mark reviewed.** Phill should run `skill_watch.py pin claude-code` himself since I can't execute it.

**3. Context growth**
- Only flag today is MEMORY.md size, which we skip per policy (Phill's call).
- No individual skill files were flagged as grown today, so nothing to shorten.

**4. Watchlist commits**
- impeccable is the only watchlist item that moved, covered above. Given the size of the jump (1,015 commits) and the new network call, it's **worth a full review**, not just a quick pin.

**Sources:**
- [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- [pbakaus/impeccable compare](https://github.com/pbakaus/impeccable/compare/f2049c2b7638...f2c705185384)

