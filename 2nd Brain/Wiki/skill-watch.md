---
type: wiki
name: skill-watch
description: The daily 06:17 robot that checks every outside skill and tool, the context budget, and new Claude Code releases
created: 2026-09-17
updated: 2026-09-17
---

# skill-watch (daily check on everything we added from outside)

## What it is, in one line

Every morning at 06:17 a robot on the MacBook checks the things we installed from other people,
measures how much they cost every session, and writes a short report. **It never installs or
changes anything by itself.**

## What it checks

| Check | Flags when |
|---|---|
| **Context budget:** how many tokens the skill list adds to every session (`claude plugin details`) | the number grows; MEMORY.md is over 17.1KB |
| **Outside skills:** SwiftUI ×2, impeccable, agent-browser, Reticle | upstream has a newer version than the one we pinned |
| **Claude Code releases** | a release nobody has reviewed yet. Reviewers look for skills the release makes unnecessary |
| **Watch list:** caliper, anti-slop, Chisle, Android candidates, Reticle, Anthropic's official skills | a watched repo gets new commits |

After the checks, a small capped model review writes a recommendation for each flag.
- **Model review limits:** Sonnet, read-only tools plus web, $2 cap.
- **Checks that could not run** are listed as such, never as "no change".

## Where things are

- **Skill and script:** `~/.claude/skills/skill-watch/` (`scripts/skill_watch.py`)
- **Registry:** `~/.claude/skills/skill-watch/external-skills.json`
- **Schedule:** LaunchAgent `com.unite.skill-watch`
- **Reports:**
  - `~/.local/state/skill-watch/<date>.md`, plus `history.jsonl` for trends
  - a copy here: `Outcomes/skill-watch/`

## Baseline (17/09/2026)

- **Skill listing:** **44,525 tokens** in every session, across 344 skills.
- **Skills over the 200-line cap:** 28.
- **Always-loaded files:**
  - CLAUDE.md about 5.3k tokens;
  - skills index about 3.9k;
  - MEMORY.md about 5.3k;
  - communication contract about 2.1k.

## Decisions it has already fed

- **Declined:**
  - **caliper:** it runs agents with permission prompts off and copies the login token to disk. Claude Code already does both of its jobs.
  - **anti-slop:** it lints TypeScript/JavaScript code; it is not a writing tool.
  - **Chisle:** its hooks.
- **Installed:** the SwiftUI Liquid Glass and iPhone Duo skills (Markdown only).
- **Waiting on you:**
  - [[2026-09-17-impeccable-upgrade]]
  - [[2026-09-17-memory-index-compaction]]

## Rules for adding anything from outside

1. **Review first.** Use a read-only subagent to look for hooks, scripts, network calls and overlap with what we already have.
2. **Prefer merging** the good parts into an existing skill over adding a new one.
3. **Record it** in `external-skills.json`, and list it in the skills README and index.
4. **Declined repos** go on the watch list with the reason, so nobody reviews them from scratch again.
