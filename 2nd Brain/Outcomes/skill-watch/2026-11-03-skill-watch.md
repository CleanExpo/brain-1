---
type: outcome
created: 2026-11-03
source: skill-watch
---

# Skill watch — 2026-11-03

**Result:** 23 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 22367 bytes, over the 17100 target (needs Phill-approved compaction)
- 31 fully-listed skill(s) never invoked: anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 9c3808ba (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...9c3808ba4413)
- agent-browser: agent-browser 0.38.1 -> 0.41.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> c2d8d199 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...c2d8d199459d)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.23
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.84
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> 68410828 (https://github.com/garrytan/gstack/compare/b9706f3635b6...68410828fd85)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.316 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (96eb25fc -> 89ab3b0a) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (d059de16 -> d83f6e28) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (c446d353 -> 6d202999) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (cde6c1bf -> 35df866b) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (d17c1945 -> 63efe315) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (9b68f7ed -> 2e068f73) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22367 | 5591 |

## Usage (Claude Code's /skill-doctor, this machine)

- **367 of 463 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 31 fully-listed skills never invoked (name-only candidates): anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, trd-truth-research-deliver, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:env, vercel:env-vars, vercel:status
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| voicemode:install | 39.4m | 1 |
| verify | 35.4m | 39 |
| resume-from-handoff | 35.3m | 249 |
| sda-video | 18.8m | 1 |
| spm | 17.3m | 62 |
| session-handoff | 15.5m | 491 |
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
| impeccable | git | f2049c2b | 9c3808ba |
| agent-browser | npm | 0.38.1 | 0.41.1 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | c2d8d199 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.23 |
| playwright-mcp | npm | 0.0.82 | 0.0.84 |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | 68410828 |

Claude Code: installed 2.1.316, latest 2.1.316.

## Model review

**Skill-watch review, 2026-11-03.** I changed nothing. MEMORY.md is skipped as instructed.

**Upstream moves**
GitHub would not render most diffs ("taking too long"). For those I only have commit counts or messages, not the real code changes.
- **mattpocock:** 82 commits, 113 files. Diff didn't load, so I can't tell if it adds hooks or network calls. **Don't update.** Review it by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** Same upstream, 9 files. Commit messages show docs-only changes: an SF Symbol tip, and iPhone Duo rules for Xcode 27.1. I found no hooks or network calls, but the file list didn't load. **Update yes**, after a quick local diff for scripts. Then run `pin` on both.
- **impeccable:** 1,727 commits, over 5,000 files. Diff didn't load. **Don't update.** That's too big to trust blind.
- **archify:** 1,488 commits, 1,131 files. Diff didn't load. **Don't update.**
- **gstack:** 456 commits, 4,216 files. Diff didn't load. **Don't update.** The vendor copy is quarantined and never loaded, and the "not installed" flag matches that. Ignore it.
- **playwright-cli:** I read the commit messages.
  - It now runs `npm view @playwright/cli version` to check for updates, with a 1.5-second timeout.
  - `run-code` scripts can now call `fetch`.
  - New maintainer bots were added, but they only affect upstream CI.
  - **Update: not yet.** The new network calls need a decision from Phill.
- **playwright-cli-npm, playwright-mcp:** Both are version bumps (0.1.21→0.1.23 and 0.0.82→0.0.84), and both are registered but not installed. **Skip.** They're only worth installing if Phill wants them.
- **agent-browser** 0.38.1→0.41.1 and **reticle-verify** 2.14.0→3.9.0: I didn't fetch their changelogs. The reticle jump is a major version, so it could break things. **Hold both.** Read their release notes before updating.

**Claude Code 2.1.316**
I could only read the notes for 2.1.301 to 2.1.316. 2.1.275 to 2.1.300 is unread.
- `/code-review --fix`, `/goal`, `/loop`, Monitor, idle compaction and `/effort` are now built in.
- Skills that may overlap, as retirement candidates only:
  - `pr-release-gate` and its review scripts (`/code-review`)
  - `enforcement-loop` and `carsi-conveyor`'s loop scripts (`/loop`, `/goal`)
  - `spm`'s goal template (`/goal`)
- Nothing proves a full replacement, because those skills add their own gates. **Don't pin yet.** Read the rest of the notes first, then run `skill_watch.py pin claude-code`.

**Context growth**
I did not measure growth this run. 530 SKILL.md files exist.
- The 31 never-invoked skills are the best place to cut. Examples are `dead-checks`, `estate-tidy`, `greg-style-writer` and `library`.
- **Recommendation:** shorten their listing text, or retire them, once Phill agrees.

**Watchlist**
- **caliper:** Matches our context-cost work. **Worth a full review.**
- **chrisbanes/skills:** Android candidate. **Worth a quick look** if Android work is coming. Otherwise skip.
- **reticle:** It's the upstream of reticle-verify. **Review it together with the 3.9.0 bump.**
- **block/buzz:** Already reviewed (method only). **No action.**
- **claude-mem and caveman:** Both declined earlier. **No action.** Both new commits are unchecked, but nothing suggests the earlier reasons changed.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

