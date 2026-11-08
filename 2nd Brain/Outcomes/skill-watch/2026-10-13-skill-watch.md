---
type: outcome
created: 2026-10-13
source: skill-watch
---

# Skill watch — 2026-10-13

**Result:** 23 item(s) need review, 1 check(s) could not run.

## Needs review

- context grew: always-on skill listing 39612 -> 39639 tokens
- MEMORY.md is 22079 bytes, over the 17100 target (needs Phill-approved compaction)
- 31 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 49dd158d (https://github.com/mattpocock/skills/compare/74ca5fe07745...49dd158d1076)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 245ad82d (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...245ad82def45)
- agent-browser: agent-browser 0.38.1 -> 0.39.0
- reticle-verify: @reticlehq/server 2.14.0 -> 3.6.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 58ab0b98 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...58ab0b98d2d0)
- gstack: upstream moved b9706f36 -> 70fab3e2 (https://github.com/garrytan/gstack/compare/b9706f3635b6...70fab3e24612)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.296 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (da912d7e -> 7fc53488) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (52c954b9 -> f95cc529) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (def7d0ab -> 0455e0e6) — Android skills candidate
- watchlist: https://github.com/block/buzz has new commits (30873ba4 -> 799cfd70) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (fa8ab09f -> 2d1eafc1) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Could not check (not a pass)

- model review failed (exit 1)

## Context budget

- **39,639 tokens** of skill listing load into every session (377 skills; Claude Code's estimate).
- 15 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| agent-browser | 240 |
| arkcli-chat | 230 |
| marketing-orchestrator | 220 |
| gs-office-hours | 210 |
| arkcli-understand | 210 |
| arkcli-plans | 200 |
| firecrawl | 190 |
| tao-context-vcc | 180 |
| gs-plan-ceo-review | 170 |
| archify | 170 |

| Biggest when used | tokens |
|---|---|
| graphify | 6,300 |
| arkcli-models | 6,000 |
| video-use | 5,600 |
| impeccable | 5,300 |
| arkcli-doctor | 4,600 |
| arkcli-agent | 4,600 |
| geo-optimization | 4,500 |
| playwright-cli | 4,100 |
| arkcli-gen | 3,900 |
| arkcli-custommodel | 3,600 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 9899 | 2474 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 2970 | 742 |
| ~/.claude/skills/index.md | 7505 | 1876 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22079 | 5519 |

## Usage (Claude Code's /skill-doctor, this machine)

- **350 of 433 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 31 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, vercel:bootstrap
- 0 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| engineering-requirements | 26.9m | 7 |
| resume-from-handoff | 23.7m | 213 |
| session-handoff | 11.1m | 445 |
| pr-release-gate | 7m | 120 |
| verify | 5.2m | 6 |
| ceo-board | 2.5m | 5 |
| adopt-gstack | - | 0 |
| adversarial-review | - | 0 |
| afk-agent | - | 0 |
| agent-expert | - | 0 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 49dd158d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 245ad82d |
| agent-browser | npm | 0.38.1 | 0.39.0 |
| reticle-verify | npm | 2.14.0 | 3.6.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 58ab0b98 |
| gstack | git | b9706f36 | 70fab3e2 |

Claude Code: installed 2.1.296, latest 2.1.296.

## Model review

Review run failed (exit 1); flags above still stand.

Failed to authenticate: OAuth session expired and could not be refreshed
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permi

