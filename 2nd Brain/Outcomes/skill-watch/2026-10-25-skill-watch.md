---
type: outcome
created: 2026-10-25
source: skill-watch
---

# Skill watch — 2026-10-25

**Result:** 21 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 21019 bytes, over the 17100 target (needs Phill-approved compaction)
- 29 fully-listed skill(s) never invoked: carsi-conveyor, dead-checks, done-harness, greg-style-writer, library, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 93686754 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...936867543ac2)
- agent-browser: agent-browser 0.38.1 -> 0.39.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 25cf3708 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...25cf37080fc8)
- gstack: upstream moved b9706f36 -> 00100f15 (https://github.com/garrytan/gstack/compare/b9706f3635b6...00100f1598dc)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.310 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (0fd2631d -> 8503b212) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (e4a4bf2b -> 1b3203fe) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/thedotmack/claude-mem has new commits (73d86abd -> 75fc021a) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (b4531dfc -> 1f951fb4) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.

## Context budget

- **55,949 tokens** of skill listing load into every session (370 skills; Claude Code's estimate).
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
| ~/.claude/CLAUDE.md | 11872 | 2968 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 21019 | 5254 |

## Usage (Claude Code's /skill-doctor, this machine)

- **353 of 445 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): carsi-conveyor, dead-checks, done-harness, greg-style-writer, library, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:status, voicemode:install
- 14 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| spm | 259.5m | 57 |
| carsi-course-production | 112.9m | 11 |
| resume-from-handoff | 58.7m | 236 |
| nexus-research | 41.6m | 4 |
| session-handoff | 38.3m | 476 |
| anthropic-skills:deep-research | 29.7m | 0 |
| frontend-slides | 21.1m | 1 |
| humanizer | 13.1m | 3 |
| pr-release-gate | 7.6m | 129 |
| verify | 6.8m | 22 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 93686754 |
| agent-browser | npm | 0.38.1 | 0.39.2 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 25cf3708 |
| gstack | git | b9706f36 | 00100f15 |

Claude Code: installed 2.1.310, latest 2.1.310.

## Model review

**Skill-watch review, 25 Oct 2026**

I couldn't read `~/.claude/skills` from this session. Bash is off and the home path I tried doesn't exist. So the retirement-candidate names below are guesses from the flag list, not a grep of the folder.

**Upstream moves**
- **mattpocock:** GitHub says 75 commits and 119 files, but the diff wouldn't load. I couldn't check for hooks or scripts. Recommendation: **no update yet**. Run `git diff --stat` in a clone first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** There are three small commits. They add a tip about SF Symbols in glass buttons. They also update the iPhone Duo skill for Xcode and iOS 27.1. I saw no hooks, scripts or network calls. Recommendation: **yes, update** both. It's text-only guidance, so the risk is low. Copy from upstream, then `pin`.
- **impeccable:** 1,666 commits and 5,000+ files, and the diff wouldn't load. Recommendation: **no**. That's too big to trust blind. Review it locally first.
- **archify:** 1,470 commits and 1,112 files, and the diff wouldn't load. Recommendation: **no**, for the same reason.
- **gstack:** 160 commits and 3,422 files, and the diff wouldn't load. The registered path is also a quarantine path that doesn't exist, so it is never loaded. Recommendation: **no**. Leave it quarantined.
- **playwright-cli:** This is a small change, v0.1.22. It has bug fixes and a Playwright bump. The bundled skill now pre-approves only Playwright commands, not all npm commands. The update check now runs `npm view`, which is a small network call, and it fails silently. Recommendation: **yes, update**. The tighter permissions are a good change.
- **playwright-cli-npm** (0.1.21 to 0.1.22) is the same release. It is registered but not installed. Recommendation: **skip**. Either install it on purpose or remove the registration.
- **playwright-mcp** (0.0.82 to 0.0.83): I couldn't fetch the notes. It is registered but not installed. Recommendation: **skip**.
- **agent-browser** (0.38.1 to 0.39.2): I didn't fetch the notes. Recommendation: **hold** until someone reads them.
- **reticle-verify** (2.14.0 to 3.7.0): This is a major version jump and I didn't fetch the notes. Recommendation: **hold** until the breaking changes are read.

**Claude Code 2.1.310**
- I could only read the 2.1.296 to 2.1.310 notes. Notes for 2.1.275 to 2.1.295 were cut off.
- Built-in features that may now do the job of some skills:
  - local `/code-review`
  - plan mode and `/goal`
  - `/loop` and scheduling
  - recall of past chats
  - Claude in Chrome
  - workflow `pipeline()` and `parallel()` agents
- Retirement candidates are any of our skills for code review, planning, scheduling, memory recall, or browser use. These are candidates, not deletions.
- Recommendation: **don't pin yet**. The review isn't complete.

**Context growth**
- I couldn't measure which skills grew. Recommendation: of the 29 never-invoked skills, start by shortening the listing text for `vercel:*` and `supabase*`. They look like overlapping name-only entries.

**Watchlist**
- **caliper:** The new commits add Windows support for hermes and a `user_path` hook inside the tool. This isn't a Claude Code hook. Recommendation: **no new full review needed**. Finish the review already in progress.
- **Chisle, claude-mem and caveman:** These were declined earlier. I didn't re-review them. Recommendation: **stay declined**.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

