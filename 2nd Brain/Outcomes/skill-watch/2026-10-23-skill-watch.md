---
type: outcome
created: 2026-10-23
source: skill-watch
---

# Skill watch — 2026-10-23

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 57081 -> 57111 tokens
- MEMORY.md is 17661 bytes, over the 17100 target (needs Phill-approved compaction)
- 30 fully-listed skill(s) never invoked: carsi-conveyor, dead-checks, greg-style-writer, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 69c34b7c (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...69c34b7c3d62)
- agent-browser: agent-browser 0.38.1 -> 0.39.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 25cf3708 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...25cf37080fc8)
- gstack: upstream moved b9706f36 -> a59b5e40 (https://github.com/garrytan/gstack/compare/b9706f3635b6...a59b5e4097ef)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.308 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (f0a89e31 -> e8e32270) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (44994ab1 -> b750e885) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (d97f6b4c -> 20ba95ed) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (bbb33790 -> fe156e0e) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **57,111 tokens** of skill listing load into every session (380 skills; Claude Code's estimate).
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
| ~/.claude/CLAUDE.md | 23961 | 5990 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 7461 | 1865 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17661 | 4415 |

## Usage (Claude Code's /skill-doctor, this machine)

- **364 of 451 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 30 fully-listed skills never invoked (name-only candidates): carsi-conveyor, dead-checks, greg-style-writer, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:microfrontends, vercel:next-cache-components, vercel:next-forge, vercel:status, video-use
- 14 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| carsi-course-production | 112.9m | 11 |
| spm | 90m | 54 |
| nexus-research | 41.6m | 4 |
| session-handoff | 30.9m | 466 |
| anthropic-skills:deep-research | 29.7m | 0 |
| resume-from-handoff | 22.6m | 228 |
| frontend-slides | 21.1m | 1 |
| humanizer | 13.1m | 3 |
| verify | 11.6m | 22 |
| pr-release-gate | 8.4m | 128 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 69c34b7c |
| agent-browser | npm | 0.38.1 | 0.39.2 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 25cf3708 |
| gstack | git | b9706f36 | a59b5e40 |

Claude Code: installed 2.1.308, latest 2.1.308.

## Model review

**Skill-watch review, 2026-10-23**

I couldn't read ~/.claude/skills. Both searches timed out, so I haven't checked any of our skills against the release notes. Most GitHub compare pages also wouldn't load ("taking too long"), so several upstream items are unreviewed.

**Upstream moves**
- **mattpocock:** The compare is 75 commits and 119 files, and it wouldn't load. Recommendation: don't update yet. Review it by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** This was 3 small commits.
  - Liquid Glass: don't put SF Symbols that already have a circle or square inside glass buttons.
  - iPhone Duo: updated for Xcode 27.1 / iOS 27.1.
  - Nothing about hooks or network calls was visible. Recommendation: **yes**, update both, since they are text-only guidance. Then `pin`.
- **impeccable:** The compare is 1,631 commits and over 5,000 files, and it wouldn't load. Recommendation: **no**. That jump is too big to trust unread. Do a full review first.
- **archify:** The compare is 1,470 commits and 1,112 files, and it wouldn't load. Recommendation: **no**, same reason.
- **gstack:** The compare is 153 commits and 3,412 files, and it wouldn't load. Recommendation: **no**. It's quarantined and not installed, so there's no risk right now.
- **playwright-cli (0.1.22):** I could read this one.
  - It has bug fixes, and the bundled skill now pre-approves only Playwright commands instead of all npm/npx.
  - The update check now runs `npm view`, and `run-code` scripts can use `fetch`.
  - No hooks were added. Recommendation: **yes**, update. The tighter permissions are a gain.
- **playwright-cli-npm and playwright-mcp:** Both are registered but not installed. Recommendation: install them or drop them from the registry. Don't pin them as they are.
- **agent-browser (0.38.1 → 0.39.2):** I didn't look at its release notes. Recommendation: update after a quick changelog read.
- **reticle-verify (2.14.0 → 3.7.0):** This is a major version jump. Upstream is already at 3.8.0, and several behaviors changed:
  - `verify --select` now narrows the suite instead of refusing.
  - `--drive` on a running daemon is refused.
  - Checks read more console levels.
  - Recommendation: **no**. Test it on a spare project first.

**Claude Code 2.1.308**
- I could only read 2.1.295 to 2.1.308. Versions 2.1.275 to 2.1.294 are unread, so don't `pin claude-code` yet.
- New in that range:
  - idle compaction
  - `/auto-mode-setup`
  - `/claude-api api-version`
  - `onFailure: "block"` for hooks
  - the `allow_large` Read option
  - fork subagents on by default
- Retirement candidates: I can't name any, because I couldn't search our skills. Recommendation: grep for compaction, auto-mode and claude-api skills next run.

**Context growth (+30 tokens)**
- I can't tell which skills grew. Recommendation: the growth is small, so ignore it. The swiftui updates may be the cause.

**Never-invoked skills**
- Recommendation: leave them. They are name-only candidates. Revisit the vercel:* group if it still has no calls next month.

**Watchlist**
- **chrisbanes/skills:** Recent work is mostly evals plus the Project, shepherd and Gradle skills. Recommendation: **yes**, do a full review, since these are Android candidates.
- **reticle:** This is upstream of reticle-verify. Review it with the 3.x upgrade above.
- **block/buzz:** I didn't fetch the new commits. Recommendation: nothing to do. It's method-only and not for install.
- **claude-mem:** I didn't fetch the new commits. Recommendation: stay declined.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

