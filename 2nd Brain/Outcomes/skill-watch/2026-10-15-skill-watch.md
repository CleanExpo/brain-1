---
type: outcome
created: 2026-10-15
source: skill-watch
---

# Skill watch — 2026-10-15

**Result:** 25 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 39639 -> 56634 tokens
- MEMORY.md is 22079 bytes, over the 17100 target (needs Phill-approved compaction)
- never-invoked skills grew: 350 -> 521 (retire queue is Phill's call)
- 28 fully-listed skill(s) never invoked: anthropic-skills:restoreassist-national-inspection-report-nir-initiative, arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 49dd158d (https://github.com/mattpocock/skills/compare/74ca5fe07745...49dd158d1076)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 2f98774f (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...2f98774f86bc)
- agent-browser: agent-browser 0.38.1 -> 0.39.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> d0c8c7e9 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...d0c8c7e9f4e0)
- gstack: upstream moved b9706f36 -> 47d639ab (https://github.com/garrytan/gstack/compare/b9706f3635b6...47d639abffa8)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.296 installed, 2.1.300 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.300 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (c5fd1063 -> 0fd2631d) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/dmmulroy/anti-slop has new commits (c44ef22c -> 13909c9e) — declined for ~/.claude 17/09/2026: TS/JS Oxlint rules, not writing. Candidate per-repo linter via PR
- watchlist: https://github.com/chrisbanes/skills has new commits (3b9aa8b0 -> 235dfc99) — Android skills candidate
- watchlist: https://github.com/block/buzz has new commits (d6dc8132 -> 7b9551ab) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (14f49538 -> fef3402e) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **56,634 tokens** of skill listing load into every session (378 skills; Claude Code's estimate).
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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22079 | 5519 |

## Usage (Claude Code's /skill-doctor, this machine)

- **521 of 605 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 28 fully-listed skills never invoked (name-only candidates): anthropic-skills:restoreassist-national-inspection-report-nir-initiative, arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, humanizer
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| engineering-requirements | 30.5m | 8 |
| resume-from-handoff | 17.2m | 215 |
| mac-mini-external-storage | 13.3m | 2 |
| session-handoff | 12.9m | 446 |
| pr-release-gate | 11.1m | 123 |
| verify | 5.9m | 10 |
| spm | 2.8m | 40 |
| anthropic-skills:ceo-board | 2.5m | 0 |
| ceo-board | 2.5m | 5 |
| grill-me | 1.6m | 18 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 49dd158d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 2f98774f |
| agent-browser | npm | 0.38.1 | 0.39.1 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | d0c8c7e9 |
| gstack | git | b9706f36 | 47d639ab |

Claude Code: installed 2.1.296, latest 2.1.300.

## Model review

**Skill-watch review, 15/10/2026.** GitHub would not render the big compares (mattpocock, impeccable, archify, gstack). For those I have no file-level view, so I could not check hooks or network calls.

**Upstream moves**
- **mattpocock:** 74 commits and 118 files changed, but the diff did not load.
  - Recommendation: don't update. Review locally first with `git diff --stat`.
- **swiftui-liquid-glass:** 3 small commits that add guidance on SF Symbols in Liquid Glass buttons. They look like docs only.
  - Recommendation: yes, update, then `pin`. That is low risk.
- **swiftui-iphone-duo:** The same upstream moved. It now targets Xcode 27.1 and the iOS 27.1 SDK.
  - Recommendation: yes, update only if you build for iOS 27.1. Otherwise wait.
- **impeccable:** The range is huge (1,531 commits, 4,828 files), and the diff did not load.
  - Recommendation: don't update until someone reads the diff locally.
- **playwright-cli:** 2 commits that roll Playwright to 1.64 alpha and release v0.1.22. `run-code` scripts can now use `fetch`. Skill preapprovals are narrower, which is safer.
  - Recommendation: wait for the stable 1.64 build, then update.
- **playwright-cli-npm** (0.1.22) **and playwright-mcp** (0.0.83): Both are registered but not installed.
  - Recommendation: bump nothing now. Either install them or drop them from the registry.
- **archify:** The range is huge (~1,190 commits, 931 files), and the diff did not load. The visible items were README and sponsor edits.
  - Recommendation: don't update until the diff is read.
- **gstack:** 77 commits and 3,106 files, and the diff did not load. The registered path is a quarantine copy and is never loaded.
  - Recommendation: don't update. Keep it quarantined.
- **agent-browser** (0.38.1 to 0.39.1) **and reticle-verify** (2.14.0 to 3.7.0): I did not fetch their notes. The reticle-verify jump is a major version.
  - Recommendation: agent-browser, update after reading its notes. reticle-verify, test before taking it.

**Claude Code 2.1.300**
- I read only the notes for 2.1.290 to 2.1.300. The older notes did not load.
- Nothing in that range replaces one of our skills. New items are `/advisor`, updates to the bundled `claude-api`, `plugin-authoring` and `dataviz` skills, and a `/reload-skills` message change.
- There are no retirement candidates from this range. I could not grep `~/.claude/skills`, because the path was not found here.
- Recommendation: after the next run reads 2.1.275 to 2.1.289, run `skill_watch.py pin claude-code`.

**Context growth (39,639 to 56,634 tokens)**
- I could not measure per-skill growth, because the skills folder was not reachable.
- Likely causes: the 28 name-only skills (arkcli-* and others) and the 350 to 521 never-invoked jump.
- Recommendation: Phill should trim listing text on the arkcli-* group first.
- The retire queue is Phill's call.

**Watchlist**
- **caliper:** Only a v0.19.0 version bump. Nothing new to review.
- **anti-slop:** Already declined. No action.
- **chrisbanes/skills:** A `/shepherd` fix for PR-monitor auto-fix and auto-merge, plus a version bump. It's Android-oriented.
  - Recommendation: no full review yet.
- **block/buzz:** Method-only. No action.
- **claude-mem:** Declined. No action.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

