---
type: outcome
created: 2026-10-31
source: skill-watch
---

# Skill watch — 2026-10-31

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 56431 -> 56524 tokens
- MEMORY.md is 21946 bytes, over the 17100 target (needs Phill-approved compaction)
- 33 fully-listed skill(s) never invoked: anthropic-skills:inspection-to-seo-authority-skill, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, orchestrator, react-best-practices, shared-knowledge ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> a496f551 (https://github.com/mattpocock/skills/compare/74ca5fe07745...a496f5513d4a)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> df3a4abe (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...df3a4abe7d08)
- agent-browser: agent-browser 0.38.1 -> 0.41.0
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> 86f56167 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...86f561671603)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> f325d862 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...f325d8623055)
- gstack: upstream moved b9706f36 -> 7bc20347 (https://github.com/garrytan/gstack/compare/b9706f3635b6...7bc2034724bf)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.314 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (8fc8836c -> d2f24b41) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (1c7691ba -> a1a0f4ed) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (ccfc1490 -> f3a7bab0) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (d10bc803 -> 70aa4004) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **56,524 tokens** of skill listing load into every session (376 skills; Claude Code's estimate).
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
| ~/.claude/CLAUDE.md | 21172 | 5293 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 21946 | 5486 |

## Usage (Claude Code's /skill-doctor, this machine)

- **366 of 461 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 33 fully-listed skills never invoked (name-only candidates): anthropic-skills:inspection-to-seo-authority-skill, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, orchestrator, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, trd-truth-research-deliver, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:status
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 63.2m | 247 |
| voicemode:install | 39.4m | 1 |
| session-handoff | 18m | 489 |
| spm | 16.2m | 59 |
| verify | 6.4m | 32 |
| heygen-director | 4m | 1 |
| voicemode:converse | 3m | 1 |
| voicemode:status | 1.8m | 1 |
| grill-me | 1.7m | 19 |
| engineering-requirements | 1.3m | 9 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | a496f551 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | df3a4abe |
| agent-browser | npm | 0.38.1 | 0.41.0 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | 86f56167 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | f325d862 |
| gstack | git | b9706f36 | 7bc20347 |

Claude Code: installed 2.1.314, latest 2.1.314.

## Model review

**Skill-watch report, 31/10/2026**

I couldn't find `~/.claude/skills` at `/Users/phill`, and a search timed out. So I didn't grep local skills. Several GitHub compare pages also timed out, so those items rest on thin evidence.

**Upstream moved**
- **mattpocock:** The compare page timed out. It shows 80 commits and 105 files, and I couldn't see what changed. Don't update yet. Review the diff by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo:**
  - The notes change only guidance text.
  - The Liquid Glass advice now says not to use pre-enclosed SF Symbols such as `.circle` inside glass buttons.
  - The Duo skill moves to Xcode 27.1 and iOS 27.1 and uses documented APIs.
  - I saw no hooks or network calls.
  - Update: yes. It's low risk, text only, and the Duo skill is now more accurate.
- **impeccable:** The compare timed out. It shows 1,708 commits and more than 5,000 files, which is too big to review blind. Don't update yet. Pin to a release tag if one exists.
- **playwright-cli:**
  - The Playwright dependency moved to a 1.64 alpha build.
  - `run-code` gets more globals, including `fetch`.
  - A new update check runs `npm view` with a 1.5-second timeout.
  - The rest is the repo's own bot automation.
  - Update: yes, but copy only the skill text. The update check is a small network call.
- **archify:** The compare timed out. It shows 1,481 commits and 1,124 files. Don't update until someone reviews the diff.
- **gstack:** The compare timed out. It shows 315 commits and 3,890 files. The copy is quarantined and never loaded. Don't update, and leave it quarantined.

**Version bumps**
- **agent-browser (0.38.1 → 0.41.0):** I found no changelog. Wait, then check the notes before bumping.
- **reticle-verify (2.14.0 → 3.9.0):** This is a major version jump. Don't bump until the changelog is read. The upstream reticlehq/reticle repo also has new commits.
- **playwright-cli-npm (0.1.21 → 0.1.22):** Update: yes. The 0.1.22 notes list crash fixes and more `run-code` globals.
- **playwright-mcp (0.0.82 → 0.0.83):** I have no notes. A patch bump is likely safe, but check first.
- **playwright-cli-npm and playwright-mcp "not installed":** If you want them, install them by hand and then run `pin`. Otherwise drop them from the registry.

**Claude Code 2.1.314**
- I could only read 2.1.300 to 2.1.314. Versions 2.1.275 to 2.1.299 are unread.
- Native features I saw:
  - Monitor tool
  - `/auto-mode-setup`
  - `/claude-api` migration helpers
  - Code Review levels
  - Skills usage analytics
  - Idle compaction
  - A setting that blocks writes outside the working directories
- Retirement candidates would be any local skills that do API migration or auto-mode setup, or that duplicate the skill-usage view. I can't confirm which, because I couldn't grep.
- Don't run `pin claude-code` yet. Finish reading the older notes first.

**Context growth (56431 → 56524, +93 tokens)**
- This is tiny. I couldn't tell which skills grew.
- The 33 never-invoked skills are the best place to cut. Shorten their descriptions, or hide them if they're unused.

**Watchlist**
- **chrisbanes/skills:** Worth a look. If it has Android skills, run a full review.
- **reticlehq/reticle:** Read it together with the reticle-verify jump.
- **block/buzz:** Nothing new worth reviewing. Don't install.
- **claude-mem:** Still declined. Skip.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

