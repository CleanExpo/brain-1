---
type: outcome
created: 2026-11-02
source: skill-watch
---

# Skill watch — 2026-11-02

**Result:** 23 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 56524 -> 56820 tokens
- MEMORY.md is 22097 bytes, over the 17100 target (needs Phill-approved compaction)
- never-invoked skills grew: 366 -> 367 (retire queue is Phill's call)
- 31 fully-listed skill(s) never invoked: anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> e89e3ada (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...e89e3ada3e87)
- agent-browser: agent-browser 0.38.1 -> 0.41.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> 0a808078 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...0a808078d964)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.23
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.84
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> ab2852fb (https://github.com/garrytan/gstack/compare/b9706f3635b6...ab2852fb4021)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.316 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (7e37ab2b -> d059de16) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (8110876d -> c446d353) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (acf56fff -> cde6c1bf) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (70aa4004 -> d17c1945) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **56,820 tokens** of skill listing load into every session (378 skills; Claude Code's estimate).
- 16 SKILL.md files are over the 200-line soft cap.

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
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22097 | 5524 |

## Usage (Claude Code's /skill-doctor, this machine)

- **367 of 463 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 31 fully-listed skills never invoked (name-only candidates): anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, trd-truth-research-deliver, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:env, vercel:env-vars, vercel:status
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 55.5m | 249 |
| voicemode:install | 39.4m | 1 |
| spm | 29.9m | 62 |
| verify | 29.2m | 36 |
| sda-video | 18.8m | 1 |
| session-handoff | 16.2m | 491 |
| pr-release-gate | 12m | 132 |
| chrome-account-align | 8m | 5 |
| fleet-compute | 5.3m | 3 |
| heygen-director | 4.3m | 2 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 4ae2317d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | e89e3ada |
| agent-browser | npm | 0.38.1 | 0.41.1 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | 0a808078 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.23 |
| playwright-mcp | npm | 0.0.82 | 0.0.84 |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | ab2852fb |

Claude Code: installed 2.1.316, latest 2.1.316.

## Model review

I couldn't find `~/.claude/skills` from here, so the local checks below are marked unverified.

**Upstream moves**
- **mattpocock**: GitHub wouldn't show the diff (82 commits, 113 files). Don't update yet. Review it from a local clone first.
- **swiftui-liquid-glass / swiftui-iphone-duo**: 3 commits. They add a tip to avoid doubled SF Symbol shapes, and the iPhone Duo skill is updated for iOS 27.1. They look like doc-only changes, with no hooks or network calls seen (9 files, list not shown). Update: yes, low risk. Then run `pin`.
- **impeccable**: 1,722 commits and over 5,000 files, and the diff wouldn't load. Don't update. It's too big to trust unread.
- **archify**: 1,488 commits and 1,131 files, and the diff wouldn't load. Don't update, same reason.
- **gstack**: 393 commits and 4,114 files, and the diff wouldn't load. Don't update. The old copy is quarantined and never loaded, so there's no rush.
- **playwright-cli**: 8 commits. Changes:
  - New npm update check, with a 1.5-second timeout that fails silently.
  - Run-code scripts can now use `fetch`.
  - New bot workflows in the repo.
  - Wait for a human to review the file contents. Update: not yet.
- **playwright-cli-npm (0.1.21 → 0.1.23)** and **playwright-mcp (0.0.82 → 0.0.84)**: both are registered but not installed, so there's nothing to update. Leave them.
- **agent-browser (0.38.1 → 0.41.1)**: I couldn't check the release notes. Update: hold until someone reads them.
- **reticle-verify (2.14.0 → 3.9.0)**: this is a major version jump, and I couldn't check it. Hold, and read the changelog first.

**Claude Code 2.1.316**
I could only read the notes from 2.1.301 onward. The notes for 2.1.275–2.1.300 are unread.
- New built-ins: `/code-review`, `/verify`, `/auto-mode-setup`, a Monitor tool, `/loop` wakeups, idle compaction, Chrome integration, a dataviz skill, and `/claude-api`.
- Retirement candidates: any of our review, verify, monitor, loop, browser, or design skills. I couldn't grep for them. Do that grep before retiring anything.
- Don't run `pin claude-code` until the 2.1.275–2.1.300 notes are read.

**Context growth (+296 tokens)**
- I couldn't tell which skills grew.
- Recommendation: shorten the longest descriptions. The 31 never-invoked skills are the first to check. Retiring them is Phill's call.

**Watchlist**
- **chrisbanes/skills**: 1 small commit, a plan summary added to approval requests in `deliver-spec`. It's not worth a full review. Skip.
- **reticle**: 11 bug fixes to replay and race detection. This is the upstream of reticle-verify. It's worth reading alongside the 3.9.0 jump.
- **block/buzz**: mobile app fixes. The earlier review said method only, and nothing here changes that. Skip.
- **claude-mem**: it adds a cloud viewer and sync, and the earlier decision was DECLINED. Cloud sync makes it worse. Stay declined.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

