---
type: decision
component: impeccable-upgrade
status: pending-founder
created: 2026-09-17
queue: AQ-012
---

# Upgrade the impeccable design skill? (v3.9.1 → v4.3.1)

**Recommendation: stay on v3.9.1 for now.**

The new version gives better design guidance, but it swaps readable scripts for a program it
downloads from the internet on first run. That program also sends usage data home unless it is
switched off. Letting a new outside program run on this Mac is your call.

## What happened

- The daily skill-watch job flagged that impeccable has moved upstream
  ([[skill-watch]]).
- **Ours:** commit `f2049c2b` (v3.9.1, 13/07/2026).
- **Upstream:** commit `f2c70518` (16/09/2026). That is 1,015 commits later, and 235 of them
  touch the skill.
- **Releases since ours:** skill v4.0.0 to v4.3.1, engine v0.1.0 to v0.1.5.

## Risks in the new version

| Risk | How serious | Off switch |
|---|---|---|
| **Downloads a Mac program on first run** and saves it in `~/.impeccable/bin/0.1.5/`. The checksum comes from the same release page, and the Mac build is not signed. | **High. This is the row that matters.** | Build it ourselves from source (needs Rust, not installed) |
| Sends data about which design direction you picked to `impeccable.style/api` | Medium | `IMPECCABLE_NO_TELEMETRY=1` or `DO_NOT_TRACK=1` |
| Checks for updates online (v3.9.1 did this too) | Low | `IMPECCABLE_NO_UPDATE_CHECK=1` |
| Makes images through OpenAI (paid per use) whenever `OPENAI_API_KEY` is set | Medium (cost law) | Keep that key out of the shell |
| Font list is bundled, but built pages link to Google Fonts | Low | none needed |
| Asks before adding hooks or a dev CSP entry | Low | same as today |

- **Nothing risky found:** no push, delete or bypass instructions.
- **Licence:** Apache 2.0, unchanged.

## What we would gain

- **Mock-to-build playbook:** turns a design mock into a build and checks the result against the mock. Includes a font matcher.
- **A quality-minimums list** that runs before every UI edit.
- **Four page types.** "Operate" fits the RestoreAssist and CARSI app screens.
- **Three new helper agents** and a `/impeccable doctor` command.
- **Half the context cost:** SKILL.md drops from 173 lines / 22,467 chars to 86 lines / 12,115 chars.

## Your choices

| Choice | What happens |
|---|---|
| **A. Stay on v3.9.1 (recommended)** | Nothing changes. The daily job keeps flagging new releases. |
| B. Upgrade with guards | Back up our copy, copy in v4.3.1, and turn off telemetry and update checks in `~/.claude/settings.json` (a settings change, so needs your OK). Then check the downloaded program's checksum. |
| C. Upgrade, building the program ourselves | Same as B, but first install Rust and build the program from the pinned source. This removes the download risk. |

**To answer:** reply `AQ-012: A`, `B` or `C`. The full upgrade commands are in the review of
17/09/2026 (session scratchpad). An agent can rebuild them from upstream commit `f2c70518`.
