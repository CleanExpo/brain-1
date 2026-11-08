---
type: outcome
created: 2026-10-21
source: skill-watch
---

# Skill watch — 2026-10-21

**Result:** 20 item(s) need review, 0 check(s) could not run.

## Needs review

- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> dad8dbb3 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...dad8dbb3aac2)
- agent-browser: agent-browser 0.38.1 -> 0.39.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 25cf3708 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...25cf37080fc8)
- gstack: upstream moved b9706f36 -> 5de607f2 (https://github.com/garrytan/gstack/compare/b9706f3635b6...5de607f26ccb)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.304 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (b0d941a5 -> 0bd44a02) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (109d2905 -> 44994ab1) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (91e7b469 -> cdc2b129) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (9e4f313a -> e53739af) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **57,081 tokens** of skill listing load into every session (380 skills; Claude Code's estimate).
- 15 SKILL.md files are over the 200-line soft cap.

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
| arkcli-gen | 6,000 |
| archify | 5,700 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 9899 | 2474 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 2970 | 742 |
| ~/.claude/skills/index.md | 7505 | 1876 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 16304 | 4076 |

## Usage (Claude Code's /skill-doctor, this machine)

- **364 of 451 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, carsi-conveyor, dead-checks, greg-style-writer, react-best-practices
- 14 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| carsi-course-production | 112.9m | 11 |
| spm | 55.6m | 45 |
| nexus-research | 41.6m | 4 |
| anthropic-skills:deep-research | 29.7m | 0 |
| resume-from-handoff | 25.5m | 221 |
| frontend-slides | 21.1m | 1 |
| session-handoff | 14.2m | 452 |
| mac-mini-external-storage | 13.3m | 2 |
| humanizer | 13.1m | 3 |
| verify | 9.9m | 19 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | dad8dbb3 |
| agent-browser | npm | 0.38.1 | 0.39.1 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 25cf3708 |
| gstack | git | b9706f36 | 5de607f2 |

Claude Code: installed 2.1.304, latest 2.1.304.

## Model review

**Skill-watch review, 2026-10-21** (read-only; nothing changed)

**Never-invoked skills (29 arkcli-\*)**
- They are a family of CLI skills, and all of them are listed in context. I found no sign that anything uses them.
- Recommend: ask Phill whether Ark is still in use. If it isn't, retire the whole family in one go. If it is, shorten the listing text.

**Upstream moves**
- **mattpocock:** The diff wouldn't load. It is 75 commits and 119 files. Recommend: no update yet. Diff it locally for hooks and `curl` first.
- **swiftui-liquid-glass / swiftui-iphone-duo:** Only 3 commits. One says to avoid pre-enclosed SF Symbols in glass controls. The other updates the Duo skill for Xcode 27.1 and iOS 27.1. It looks like text guidance only. Recommend: yes, update both. Check the diff for scripts first.
- **impeccable:** The diff failed to load. It is 1,602 commits and over 5,000 files. Recommend: no update now. The jump is too big to trust unseen. Review it locally.
- **playwright-cli:** This is v0.1.22. It adds `run-code` globals, has bug fixes, and rolls Playwright forward. The update check now runs `npm view`. It is a small network call and fails silently. Recommend: yes, update, then `pin`.
- **archify:** The diff failed to load. It is 1,470 commits. Recommend: no update. Review locally first.
- **gstack:** The diff failed to load. It is 3,392 files. The quarantine copy is missing. Recommend: no update. Leave it quarantined.

**Version bumps**
- **agent-browser 0.38.1 → 0.39.1:** I couldn't check release notes. Recommend: update only after a quick look.
- **reticle-verify 2.14 → 3.7:** This is a big jump. Upstream is already on 3.8. It adds a production mode that can drive live sites, and it shares prompts by default for linked projects. Recommend: hold. Review the privacy defaults before you update.
- **playwright-cli-npm and playwright-mcp:** Both are registered but not installed. The new versions are 0.1.22 and 0.0.83. Recommend: remove the registry entries, or install them on purpose. Don't leave them half-set-up.

**Claude Code 2.1.304 (last reviewed 2.1.274)**
- I could read the notes for 2.1.295–2.1.304 only. The 2.1.275–2.1.294 entries are unread.
- New in that range: `/auto-mode-setup`, review levels per repo, `onFailure: "block"` for hooks, and `UserPromptSubmit` hooks that run before skills expand.
- Overlap candidates to retire: `merge-gate` and `curator-security` may partly overlap with the Code Review levels and the hook controls. `visual-qa` may overlap with Claude in Chrome. These are guesses, not confirmed.
- Recommend: don't `pin claude-code` yet. Read the missing notes first.

**Watchlist**
- **chrisbanes/skills:** There are two new commits. One simplifies grounded-writing, and one is a version bump. Neither touches Android. Recommend: skip.
- **reticle:** There are nine commits, covering production mode and redaction fixes. See the reticle-verify item above.
- **block/buzz:** The diff wouldn't load. Recommend: skip. The earlier verdict is still method-only.
- **claude-mem:** There are 12 commits, mostly fixes. I couldn't confirm whether the telemetry default changed. Recommend: keep it declined.

**Not covered**
- Context growth wasn't in today's flags, so there is nothing to report.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

