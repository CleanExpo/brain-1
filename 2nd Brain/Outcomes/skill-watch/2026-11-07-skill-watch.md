---
type: outcome
created: 2026-11-07
source: skill-watch
---

# Skill watch — 2026-11-07

**Result:** 22 item(s) need review, 2 check(s) could not run.

## Needs review

- context grew: always-on skill listing 56820 -> 57213 tokens
- MEMORY.md is 22367 bytes, over the 17100 target (needs Phill-approved compaction)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> c3bb418e (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...c3bb418ee38e)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> 4bc00fb7 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...4bc00fb7fa5b)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.23
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.84
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> 688e3ab9 (https://github.com/garrytan/gstack/compare/b9706f3635b6...688e3ab9d131)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.319 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/JayPokale/Chisle has new commits (1b3203fe -> cfe34081) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/reticlehq/reticle has new commits (04143495 -> 955e45be) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (120d75d9 -> 6c3ffd16) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (3e48810e -> 1158762a) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (2e068f73 -> 4bf8898b) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.
- skills naming an API-key model lane: empire-status

## Could not check (not a pass)

- usage: `claude -p /skill-doctor` gave no rows (exit 127): Command '('claude', '-p', '/skill-doctor', '--output-format', 'text')' timed out after 600 seconds
- agent-browser: npm view agent-browser failed

## Context budget

- **57,213 tokens** of skill listing load into every session (381 skills; Claude Code's estimate).
- 17 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| agent-browser | 340 |
| arkcli-chat | 320 |
| marketing-orchestrator | 310 |
| gs-office-hours | 300 |
| arkcli-understand | 300 |
| arkcli-plans | 280 |
| firecrawl | 270 |
| tao-context-vcc | 260 |
| gs-autoplan | 250 |
| gs-plan-ceo-review | 240 |

| Biggest when used | tokens |
|---|---|
| graphify | 9,700 |
| arkcli-models | 9,300 |
| video-use | 8,700 |
| impeccable | 8,200 |
| arkcli-doctor | 7,200 |
| arkcli-agent | 7,100 |
| geo-optimization | 7,000 |
| playwright-cli | 6,300 |
| spm | 6,000 |
| arkcli-gen | 6,000 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 23391 | 5847 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 8751 | 2187 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22367 | 5591 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 4ae2317d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | c3bb418e |
| agent-browser | npm | 0.38.1 | None |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | 4bc00fb7 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.23 |
| playwright-mcp | npm | 0.0.82 | 0.0.84 |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | 688e3ab9 |

Claude Code: installed 2.1.319, latest 2.1.319.

## Model review

Skill-watch review, 2026-11-07. I couldn't read the local skills folder. `/Users/phill/.claude/skills` doesn't exist here, and a wider search timed out. So I didn't check any skill for overlap with the new Claude Code release.

**Upstream moves**
- **mattpocock:** GitHub wouldn't load the diff (82 commits, 113 files). I don't know what changed or whether it adds hooks.
  - Recommendation: don't update. Do a manual diff first.
- **swiftui-liquid-glass:** The new text says not to put `.circle` or `.square` symbols inside glass buttons. The commit messages are docs-only. The diff itself didn't load.
  - Recommendation: yes, update. The risk looks low.
- **swiftui-iphone-duo:** It now targets Xcode 27.1 and iOS 27.1 and uses real APIs instead of sketches. It's also docs-only by the commit messages.
  - Recommendation: yes, update, together with liquid-glass. Both share one upstream commit.
- **impeccable:** GitHub says 1,775 commits and over 5,000 files, and the diff won't render.
  - Recommendation: no update. It's too big to review blind.
- **playwright-cli:** 15 commits. They add bug fixes, per-context sessions, VP9 video, and token redaction in printed URLs.
  - The update check now runs `npm view`. The run-code sandbox now allows `fetch`.
  - The new bot workflows run in CI only, not on our machine.
  - Recommendation: yes, update. The new `fetch` is the one change to watch.
- **archify:** 1,488 commits and 1,131 files. The diff didn't load.
  - Recommendation: no update. Check it by hand first.
- **gstack:** 654 commits and 4,479 files. The diff didn't load.
  - The old copy is quarantined and never loaded, so the "not installed" flag is expected.
  - Recommendation: no update.

**Packages**
- **reticle-verify:** The server jumped from 2.14.0 to 3.9.0, a major version. I couldn't read its notes.
  - Recommendation: hold. Read the changelog first.
- **playwright-cli-npm** (0.1.21 to 0.1.23) and **playwright-mcp** (0.0.82 to 0.0.84): small bumps. Both are registered but not installed.
  - Recommendation: no action. Pin only if you install them.

**Claude Code 2.1.319**
- I read the notes for 2.1.309 to 2.1.319. The earlier notes (2.1.275 to 2.1.308) were cut off and I didn't read them.
- Nothing there clearly replaces a skill. The relevant changes are `/code-review` and `/ultrareview` improvements, `/claude-api latency-optimize`, and changes to the Chrome browser tools.
- Possible overlap, unconfirmed: playwright skills with the Chrome browser tools, and any custom review or API-tuning skills.
- Recommendation: don't pin `claude-code` yet. Finish the review first.

**Context growth (56820 to 57213, +393 tokens)**
- I can't name the skills that grew, because I couldn't read the folder.
- Recommendation: the big upstream bumps (impeccable, gstack, archify, mattpocock) are the likely cause. Check their listing text.

**Watchlist**
- Chisle, claude-mem and caveman were already declined. Recommendation: skip them.
- block/buzz was reviewed as method only. Recommendation: skip it.
- reticlehq/reticle is the upstream of reticle-verify. Recommendation: review it together with the 3.9.0 jump.

**API-key lane**
- empire-status names an API-key model lane. Recommendation: confirm that's intended.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

