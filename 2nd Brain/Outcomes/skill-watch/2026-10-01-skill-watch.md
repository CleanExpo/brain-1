---
type: outcome
created: 2026-10-01
source: skill-watch
---

# Skill watch — 2026-10-01

**Result:** 21 item(s) need review, 1 check(s) could not run.

## Needs review

- MEMORY.md is 17948 bytes, over the 17100 target (needs Phill-approved compaction)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> d81f3a18 (https://github.com/mattpocock/skills/compare/74ca5fe07745...d81f3a183412)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> 909726c7 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...909726c7e8be)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.4.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> d5a1333d (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...d5a1333d7447)
- gstack: upstream moved b9706f36 -> 96764e80 (https://github.com/garrytan/gstack/compare/b9706f3635b6...96764e80a641)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.284 installed, 2.1.286 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.286 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (12273846 -> ff72f22b) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (0e5f971b -> ca44bf79) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (96a4d7ab -> c51831aa) — upstream of reticle-verify

## Could not check (not a pass)

- model review failed (exit 1)

## Context budget

- **49,995 tokens** of skill listing load into every session (375 skills; Claude Code's estimate).
- 33 SKILL.md files are over the 200-line soft cap.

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
| arkcli-chat | 320 |
| brand-video | 320 |

| Biggest when used | tokens |
|---|---|
| graphify | 13,000 |
| arkcli-models | 9,300 |
| video-use | 8,700 |
| impeccable | 8,200 |
| unite-group-ci-recovery | 7,300 |
| arkcli-doctor | 7,200 |
| arkcli-agent | 7,100 |
| geo-optimization | 6,800 |
| playwright-cli | 6,300 |
| analyst | 6,200 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 22844 | 5711 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 6907 | 1726 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17948 | 4487 |

## Usage (Claude Code's /skill-doctor, this machine)

- **368 of 447 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify, playwright-cli, react-best-practices
- 16 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 149.2m | 184 |
| session-handoff | 53.8m | 412 |
| pr-release-gate | 43.5m | 102 |
| merge-gate | 12.4m | 14 |
| spm | 10.1m | 35 |
| skill-watch | 3.5m | 2 |
| chrome-browser | 1.8m | 4 |
| gs-freeze | 1.4m | 1 |
| superpowers:finishing-a-development-branch | 571.7k | 28 |
| adversarial-review | - | 0 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | d81f3a18 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | 909726c7 |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.4.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | d5a1333d |
| gstack | git | b9706f36 | 96764e80 |

Claude Code: installed 2.1.284, latest 2.1.286.

## Model review

Review run failed (exit 1); flags above still stand.

You've hit your weekly limit · resets Oct 4 at 7am (Australia/Brisbane)
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permis

