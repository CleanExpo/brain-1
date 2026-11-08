---
type: outcome
created: 2026-10-27
source: skill-watch
---

# Skill watch — 2026-10-27

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 56086 -> 56333 tokens
- never-invoked skills grew: 352 -> 355 (retire queue is Phill's call)
- 33 fully-listed skill(s) never invoked: carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 989c484c (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...989c484c091d)
- agent-browser: agent-browser 0.38.1 -> 0.39.4
- reticle-verify: @reticlehq/server 2.14.0 -> 3.8.1
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 81c6be8d (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...81c6be8d8709)
- gstack: upstream moved b9706f36 -> 4d48d39e (https://github.com/garrytan/gstack/compare/b9706f3635b6...4d48d39e5119)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.310 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (6c30c500 -> 183cfc9b) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (9c8ecbcb -> 488fc1e0) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (9e8c9fc0 -> a38fedb2) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (b1cfce1a -> d95096de) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **56,333 tokens** of skill listing load into every session (374 skills; Claude Code's estimate).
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
| spm | 6,000 |
| arkcli-gen | 6,000 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 17081 | 4270 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 15595 | 3898 |

## Usage (Claude Code's /skill-doctor, this machine)

- **355 of 448 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 33 fully-listed skills never invoked (name-only candidates): carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:next-upgrade, vercel:status, voicemode:install
- 14 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| spm | 219.2m | 58 |
| resume-from-handoff | 77m | 237 |
| session-handoff | 38.9m | 477 |
| verify | 8.2m | 30 |
| pr-release-gate | 5m | 129 |
| fleet-compute | 4.4m | 2 |
| heygen-director | 4m | 1 |
| voicemode:converse | 3m | 1 |
| resume | 2.8m | 15 |
| engineering-requirements | 1.3m | 9 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 989c484c |
| agent-browser | npm | 0.38.1 | 0.39.4 |
| reticle-verify | npm | 2.14.0 | 3.8.1 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 81c6be8d |
| gstack | git | b9706f36 | 4d48d39e |

Claude Code: installed 2.1.310, latest 2.1.310.

## Model review

**Skill-watch review, 27/10/2026.** Most GitHub compare pages wouldn't load ("taking too long"), so those calls are unverified.

**Upstream moves**
- **mattpocock:** 75 commits and 119 files, and the diff didn't load. Recommendation: no update yet. Check the file list for new hooks or scripts first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** 3 commits, docs only.
  - They add a rule against SF Symbol variants that already have a circle or square around them.
  - They also update the iPhone Duo skill for Xcode 27.1 and iOS 27.1.
  - No hooks or scripts are mentioned. Recommendation: yes, update, then `pin`. It's low risk.
- **impeccable:** 1,682 commits and 5,000+ files, and the diff didn't load. Recommendation: no. It's too big to trust blind, so review it by hand.
- **archify:** 1,474 commits and 1,120 files, and the diff didn't load. Recommendation: no, for the same reason.
- **gstack:** 227 commits and 3,613 files, and the diff didn't load. It's a quarantine copy that is never loaded. Recommendation: no.
- **playwright-cli:** 4 commits.
  - Fixes for `run-code`, dialogs and downloads.
  - The update check now runs `npm view` and fails silently.
  - No new hooks. Recommendation: yes, update. It's small and safe.
- **playwright-cli-npm (0.1.22), playwright-mcp (0.0.83):** small version bumps. Both are registered but not installed. Recommendation: no action. Install them only if you want them.
- **agent-browser (0.38.1 → 0.39.4):** I couldn't fetch a changelog. Recommendation: hold. It's a minor bump, so check the notes at the next manual update.
- **reticle-verify (2.14.0 → 3.8.1):** this is a major version jump and I found no changelog. Recommendation: hold until someone reads the notes.

**Claude Code 2.1.310**
- I could only read the notes for 2.1.296–2.1.310. Earlier entries were cut off.
- New built-in features:
  - `/code-review` and `/verify`
  - the Monitor tool
  - `/loop` with ScheduleWakeup
  - the Workflow tool
  - Claude in Chrome
  - scheduled routines
- Retirement candidates, not deletions:
  - **Review:** `review`, `review-command`, `agentic-review`, `adversarial-review`
  - **Verify:** `verify`, `verify-test`
  - **Loops:** `deep-loop`, `agentic-loop`, `tao-loop`, `gauntlet-loop`
  - **Scheduling:** `scheduled-tasks`
  - **Chrome:** `chrome-browser`
  - **Workflows:** `agent-workflow`
- Recommendation: compare each against the built-in before retiring it. After that, run `skill_watch.py pin claude-code`.

**Context growth (+247 tokens)**
- I couldn't tell which skills grew. Recommendation: trim the longest descriptions among the 355 never-invoked skills. The 33 name-only candidates are the first retire-queue picks.

**Watchlist**
- **chrisbanes/skills:** one commit, a version bump to 2026.10.26. Nothing worth a review.
- **reticle:** 28 commits and 221 files, and the diff didn't load. It's the upstream of reticle-verify, so review it together with the 3.8.1 jump.
- **block/buzz:** 16 commits. They cover mesh peer expiry after five minutes, agent tokens, and memory text treated as data rather than instructions. The TTL idea fits the Mission Control design input. Don't install it.
- **claude-mem:** 21 commits and 92 files, and the diff didn't load. It stays declined.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

