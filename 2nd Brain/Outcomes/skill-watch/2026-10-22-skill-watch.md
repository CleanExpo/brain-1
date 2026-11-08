---
type: outcome
created: 2026-10-22
source: skill-watch
---

# Skill watch — 2026-10-22

**Result:** 21 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 17933 bytes, over the 17100 target (needs Phill-approved compaction)
- never-invoked skills grew: 364 -> 520 (retire queue is Phill's call)
- 23 fully-listed skill(s) never invoked: anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, brand-voice:discover-brand, brand-voice:enforce-voice, brand-voice:generate-guidelines, carsi-conveyor, dead-checks, greg-style-writer, nimble:search, product-management:brainstorm, react-best-practices, supabase ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> a0dc1d7f (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...a0dc1d7f010a)
- agent-browser: agent-browser 0.38.1 -> 0.39.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 25cf3708 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...25cf37080fc8)
- gstack: upstream moved b9706f36 -> 514fbfdc (https://github.com/garrytan/gstack/compare/b9706f3635b6...514fbfdc9799)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.306 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (0bd44a02 -> f0a89e31) — Android skills candidate
- watchlist: https://github.com/block/buzz has new commits (cdc2b129 -> d97f6b4c) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (e53739af -> bbb33790) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17933 | 4483 |

## Usage (Claude Code's /skill-doctor, this machine)

- **520 of 607 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 23 fully-listed skills never invoked (name-only candidates): anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, brand-voice:discover-brand, brand-voice:enforce-voice, brand-voice:generate-guidelines, carsi-conveyor, dead-checks, greg-style-writer, nimble:search, product-management:brainstorm, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:bootstrap, vercel:build-agents, vercel:env, vercel:status, video-use
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| carsi-course-production | 112.9m | 11 |
| spm | 88.2m | 52 |
| nexus-research | 41.6m | 4 |
| anthropic-skills:deep-research | 29.7m | 0 |
| resume-from-handoff | 24.5m | 226 |
| frontend-slides | 21.1m | 1 |
| session-handoff | 19.4m | 459 |
| humanizer | 13.1m | 3 |
| verify | 11.6m | 22 |
| creative-director | 4.8m | 1 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | a0dc1d7f |
| agent-browser | npm | 0.38.1 | 0.39.1 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 25cf3708 |
| gstack | git | b9706f36 | 514fbfdc |

Claude Code: installed 2.1.306, latest 2.1.306.

## Model review

**Skill-watch report, 22/10/2026**

Most compare pages would not load (GitHub said "taking too long"), so several items below are unverified. Nothing was changed.

**Upstream moves**
- **mattpocock** (75 commits): the diff did not load. Recommend: don't update yet. Check by hand with `git log`, then decide.
- **swiftui-liquid-glass and swiftui-iphone-duo** (3 commits): text-only advice. One covers SF Symbols in glass buttons. One updates iPhone Duo for the Xcode 27.1 SDK. I could not list the 9 files. Recommend: yes, update both, since the change looks like docs. Check for added scripts first.
- **impeccable** (1,609 commits) and **archify** (1,470 commits): the diffs did not load, and the jumps are too big to judge. Recommend: no update until someone reviews them.
- **gstack** (150 commits): the diff did not load. The copy is quarantined and never loaded. Recommend: no.
- **playwright-cli** (4 commits, v0.1.22): fixes only. The update check now runs `npm view`, which makes a network call through your npm settings. The bundled skill now pre-approves only Playwright commands, which is safer. Recommend: yes, update, then `pin`.
- **playwright-cli-npm and playwright-mcp:** they are registered but not installed. I did not check their version bumps. Recommend: install nothing. Remove the registrations or install them, whichever Phill prefers.
- **agent-browser** (0.38.1 to 0.39.1): I could not read the changelog. This is a small bump. Recommend: wait.
- **reticle-verify** (2.14.0 to 3.7.0): this is a major jump and I could not read the notes. Recommend: hold until someone reads them.

**Claude Code 2.1.306**
- I read the notes for 2.1.296–306 only. 2.1.275–294 were not read, so `pin claude-code` is premature.
- New in that range:
  - Code Review has Quick, Standard and Deep levels.
  - Claude can look up an earlier conversation.
  - Idle sessions compact themselves.
  - `/auto-mode-setup` was added.
- Possible overlap, not confirmed:
  - `review` and `adversarial-review` (Code Review levels).
  - `resume` (earlier-conversation lookup).
- Recommend: put these on the retire queue as candidates only. Read the missing notes, then pin.

**Context growth (364 to 520 never-invoked)**
- I cannot see which skills grew, because the file list was cut off at 100.
- The `arkcli-*` family is 20 or more skills. It is the likeliest cause, and the plaud-* skills are the next likeliest.
- Recommend: shorten the listing text on those families, or retire the unused ones.
- The 23 named never-invoked skills (brand-voice:*, dead-checks, carsi-conveyor and others) are retire candidates. Phill decides.

**Watchlist**
- **chrisbanes/skills:** small text fixes, no new Android skills. Recommend: no full review yet.
- **block/buzz:** a token-lean output format for event reads, and new push rules. Presence and heartbeat did not change. Recommend: no new review. The token-format idea could go in as a note for Mission Control.
- **claude-mem:** a memory-search rework (v15). The page did not mention telemetry or hooks. Recommend: stay declined. It still duplicates memory/ and nexus-recall.

**Skipped:** the MEMORY.md size flag, as instructed.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

