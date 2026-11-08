---
type: outcome
created: 2026-11-08
source: skill-watch
---

# Skill watch — 2026-11-08

**Result:** 25 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 22367 bytes, over the 17100 target (needs Phill-approved compaction)
- 21 fully-listed skill(s) never invoked: anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, greg-style-writer, guardian, mail-overseer, orchestrator, react-best-practices, shared-knowledge, supabase, supabase-postgres-best-practices ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 687bc381 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...687bc381bc90)
- agent-browser: agent-browser 0.38.1 -> npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.
- reticle-verify: @reticlehq/server 2.14.0 -> npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.
- playwright-cli: upstream moved 74354ecc -> 4bc00fb7 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...4bc00fb7fa5b)
- playwright-cli-npm: @playwright/cli 0.1.21 -> npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> 5f9b7ef2 (https://github.com/garrytan/gstack/compare/b9706f3635b6...5f9b7ef20907)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.319 installed, npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options. released: read the release notes and re-test skills it may replace
- Claude Code npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options. not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (aa19bd28 -> 53f21398) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (cfe34081 -> 8851f7a1) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/anthropics/skills has new commits (ca45fc49 -> 2c5958ec) — official skills; a new official skill can make one of ours redundant
- watchlist: https://github.com/block/buzz has new commits (6c3ffd16 -> f3b127e3) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (1158762a -> f6a2c431) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (4bf8898b -> c310c9d3) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.
- skills naming an API-key model lane: empire-status

## Context budget

- **57,213 tokens** of skill listing load into every session (381 skills; Claude Code's estimate).
- 17 SKILL.md files are over the 200-line soft cap.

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
| ~/.claude/CLAUDE.md | 25693 | 6423 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 8751 | 2187 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22367 | 5591 |

## Usage (Claude Code's /skill-doctor, this machine)

- **368 of 466 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 21 fully-listed skills never invoked (name-only candidates): anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, greg-style-writer, guardian, mail-overseer, orchestrator, react-best-practices, shared-knowledge, supabase, supabase-postgres-best-practices, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:cdn-caching, vercel:env, vercel:status
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| verify | 54.8m | 54 |
| sda-video | 18.8m | 1 |
| session-handoff | 15.3m | 498 |
| resume-from-handoff | 10.8m | 255 |
| pr-release-gate | 10.4m | 136 |
| chrome-account-align | 7.1m | 5 |
| done-harness | 6.1m | 1 |
| mac-mini-external-storage | 6m | 4 |
| artlist-mcp | 3.9m | 2 |
| geo-optimization | 3.6m | 2 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 4ae2317d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 687bc381 |
| agent-browser | npm | 0.38.1 | npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options. |
| reticle-verify | npm | 2.14.0 | npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options. |
| playwright-cli | git | 74354ecc | 4bc00fb7 |
| playwright-cli-npm | npm | 0.1.21 | npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options. |
| playwright-mcp | npm | 0.0.82 | npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options. |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | 5f9b7ef2 |

Claude Code: installed 2.1.319, latest npm warn Unknown env config "store-dir". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options..

## Model review

**Skill-watch review, 2026-11-08** (read-only, nothing changed)

**Upstream moves**
GitHub would not render most diffs ("taking too long"), so I could not check any of them for new hooks or scripts. I'm relying on commit messages where I got them.
- **mattpocock:** 82 commits, 113 files. I could not read the diff. **No update.** Check the file list for hooks first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** Commit messages describe docs only: SF Symbols advice, and iPhone Duo guidance for the iOS 27.1 SDK. Nothing about hooks or network calls. **Yes, update** after a quick look at the 9 changed files. Run `pin` afterward.
- **impeccable:** 1,776 commits, over 5,000 files. I could not read the diff. **No update.** That is too big to trust blind.
- **playwright-cli:** Adds v0.1.22 and v0.1.23: isolated tab sessions, URL-parameter redaction, and better error codes. The update check now runs `npm view`. It adds no hooks. **Yes, update.** It is useful and low risk.
- **archify:** 1,488 commits, 1,131 files. I could not read the diff. **No update.**
- **gstack:** 688 commits, 4,529 files. I could not read the diff. **No update.** The copy it points to is in quarantine and never loads.

**Install and version flags**
- **npm "store-dir" warning:** This is a harmless npm config warning. It also hides the real version numbers in the agent-browser, reticle-verify and playwright flags. **Fix:** remove the `store-dir` setting from the npm config. The next run should then show real versions.
- **playwright-cli-npm and playwright-mcp:** Both are registered but not installed. **Fix:** install them or drop the registry entries. I'd drop them, since playwright-cli covers the same job.

**Claude Code 2.1.319 (last reviewed 2.1.274)**
- I only read the notes for 2.1.309 to 2.1.319. The earlier 2.1.275 to 2.1.308 notes did not load.
- `/code-review` and `/ultrareview` now exist natively. That makes any of our own review skills retirement candidates, for example `pr-release-gate`. I did not compare them.
- Claude in Chrome is now built in. Skills that drive a browser, such as `visual-qa`, `firecrawl-browser` and the playwright ones, may overlap. Test before retiring any.
- Mods, `/loop` and `/context` are new too. Mods hot-reload from `.claude/skills`, so they may interact with our skills.
- **Recommend:** a human reads the 2.1.275 to 2.1.308 notes, then runs `skill_watch.py pin claude-code`.

**Unused skills**
- These 21 are name-only candidates. **Recommend:** don't delete any yet. Review `dead-checks`, `shared-knowledge` and `orchestrator` first, since they sound like duplicates.
- `empire-status` names an API-key model lane. **Recommend:** check that it uses a subscription lane.

**Watchlist**
- **anthropics/skills:** New in this range: `discernment-nudge` and `academy-guide`. The `claude-api` skill has frequent updates, and `frontend-design` was updated Sep 3. **Worth a look:** compare `frontend-design` and `claude-api` with our copies. The new `mcp-builder` update is also worth a look if we use it.
- **caliper:** New commits, and a review is already in progress. **Finish that review.**
- **Chisle, claude-mem, caveman:** Already declined. **Ignore.**
- **block/buzz:** Method-only reference, not for install. **Ignore.**

**Context growth:** No per-skill size data was supplied, so I can't name growers.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

