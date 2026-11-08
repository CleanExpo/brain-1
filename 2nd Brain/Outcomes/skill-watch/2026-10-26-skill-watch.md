---
type: outcome
created: 2026-10-26
source: skill-watch
---

# Skill watch — 2026-10-26

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 55949 -> 56086 tokens
- 30 fully-listed skill(s) never invoked: carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, library, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, task-completion-gate ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 3671d50f (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...3671d50f0ac9)
- agent-browser: agent-browser 0.38.1 -> 0.39.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.8.0
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 81c6be8d (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...81c6be8d8709)
- gstack: upstream moved b9706f36 -> 64d82101 (https://github.com/garrytan/gstack/compare/b9706f3635b6...64d82101cac1)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.310 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (8503b212 -> b37e9236) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (e8e32270 -> 6c30c500) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (b750e885 -> 9c8ecbcb) — upstream of reticle-verify
- watchlist: https://github.com/thedotmack/claude-mem has new commits (75fc021a -> b1cfce1a) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (1f951fb4 -> 9b68f7ed) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.

## Context budget

- **56,086 tokens** of skill listing load into every session (371 skills; Claude Code's estimate).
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
| ~/.claude/CLAUDE.md | 15623 | 3905 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 13835 | 3458 |

## Usage (Claude Code's /skill-doctor, this machine)

- **352 of 446 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 30 fully-listed skills never invoked (name-only candidates): carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, library, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:status, voicemode:install
- 14 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| spm | 215.4m | 57 |
| resume-from-handoff | 56.8m | 236 |
| nexus-research | 41.6m | 4 |
| session-handoff | 38.3m | 476 |
| carsi-course-production | 37.2m | 11 |
| frontend-slides | 21.1m | 1 |
| humanizer | 13.1m | 3 |
| verify | 10.1m | 28 |
| pr-release-gate | 7.6m | 129 |
| creative-director | 4.8m | 1 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 3671d50f |
| agent-browser | npm | 0.38.1 | 0.39.2 |
| reticle-verify | npm | 2.14.0 | 3.8.0 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 81c6be8d |
| gstack | git | b9706f36 | 64d82101 |

Claude Code: installed 2.1.310, latest 2.1.310.

## Model review

**Skill-watch review, 26/10/2026.** I only read things. I changed nothing.

**Upstream moves**
GitHub could not load most of the compare pages ("taking too long"). For those, I have no diff, so I can't say if hooks or network calls were added.
- **mattpocock:** 75 commits, 119 files. Diff didn't load. Recommendation: **don't update yet**. Review it by hand with `git log` and `git diff` on a local clone.
- **swiftui-liquid-glass / swiftui-iphone-duo:** 3 small commits, all guidance text.
  - They say not to wrap SF Symbols in circles inside glass buttons.
  - They update the iPhone Duo skill for Xcode 27.1.
  - No hooks or scripts are mentioned.
  - Recommendation: **yes, update both**, then `pin`. The risk is low.
- **impeccable:** 1,670 commits, 5,000+ files. Diff didn't load. Recommendation: **no**. That's too big to trust blind, so it needs a real review first.
- **playwright-cli:** 4 commits.
  - It's the 0.1.22 release with a few fixes.
  - The update check now runs `npm view` instead of calling the registry directly.
  - Recommendation: **yes, update**. Low risk. This also covers the `playwright-cli-npm` bump.
- **archify:** 1,474 commits, 1,120 files. Diff didn't load. Recommendation: **no**, until reviewed.
- **gstack:** 190 commits, 3,445 files. Diff didn't load. Recommendation: **no**. The old copy is in quarantine and isn't loaded, so nothing is at risk.

**Version bumps**
- **agent-browser 0.38.1 → 0.39.2:** I found no notes. Recommendation: **wait**, then read its changelog.
- **reticle-verify:** @reticlehq/server jumped from 2.14.0 to 3.8.0. That's a major version change. Recommendation: **no** until its release notes are read. The reticle repo also has new commits.
- **playwright-mcp 0.0.83:** Recommendation: **wait**. It's a tiny bump.
- **"Registered but not installed" (playwright-cli-npm, playwright-mcp):** Recommendation: **check whether they're meant to be installed**. If not, drop the registration.

**Claude Code 2.1.310**
I could only read notes for 2.1.296 to 2.1.310. The notes for 2.1.275 to 2.1.295 were cut off.
- Built-in features that touch our skills:
  - Code Review levels. Check `superpowers:requesting-code-review` and `qa-lead`.
  - Auto-mode setup guide.
  - Idle compaction.
  - `/reload-skills` sends only new or changed skills.
- None clearly replaces a skill of ours. Retirement candidates: `superpowers:requesting-code-review` (it's also unused).
- Recommendation: **run `skill_watch.py pin claude-code` only after someone reads the 2.1.275 to 2.1.295 notes.**

**Context growth (+137 tokens)**
- I couldn't tell which skills grew. Recommendation: **trim the longest descriptions** in the 30 unused skills.
- Retire these never-used ones first: `carsi-conveyor`, `dead-checks`, `greg-style-writer`, `library`.

**Watchlist**
- **caliper:** Recommendation: **worth a full look**. It measures skill context cost, which matches today's flag.
- **chrisbanes/skills:** **Skip** unless we do Android work.
- **reticle:** **Review together with the reticle-verify bump.**
- **claude-mem and caveman:** Both are **still declined**. New commits don't change the reasons.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

