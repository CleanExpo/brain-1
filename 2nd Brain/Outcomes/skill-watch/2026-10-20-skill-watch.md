---
type: outcome
created: 2026-10-20
source: skill-watch
---

# Skill watch — 2026-10-20

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 56830 -> 57081 tokens
- MEMORY.md is 22227 bytes, over the 17100 target (needs Phill-approved compaction)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 46b822f7 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...46b822f7dda9)
- agent-browser: agent-browser 0.38.1 -> 0.39.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> de116403 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...de1164032a2e)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 25cf3708 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...25cf37080fc8)
- gstack: upstream moved b9706f36 -> 404ddf0f (https://github.com/garrytan/gstack/compare/b9706f3635b6...404ddf0f3f4e)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.303 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (40ecf277 -> b0d941a5) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (d8a081f3 -> 109d2905) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (7c1a8967 -> 91e7b469) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (b85cd123 -> 9e4f313a) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22227 | 5556 |

## Usage (Claude Code's /skill-doctor, this machine)

- **364 of 451 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, carsi-conveyor, dead-checks, greg-style-writer, react-best-practices
- 14 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| carsi-course-production | 112.9m | 11 |
| spm | 55.6m | 45 |
| nexus-research | 41.6m | 4 |
| anthropic-skills:deep-research | 29.7m | 0 |
| resume-from-handoff | 22.3m | 219 |
| frontend-slides | 21.1m | 1 |
| mac-mini-external-storage | 13.3m | 2 |
| humanizer | 13.1m | 3 |
| session-handoff | 10.6m | 450 |
| verify | 10.5m | 18 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 46b822f7 |
| agent-browser | npm | 0.38.1 | 0.39.1 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | de116403 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 25cf3708 |
| gstack | git | b9706f36 | 404ddf0f |

Claude Code: installed 2.1.303, latest 2.1.303.

## Model review

**Skill-watch review, 2026-10-20.** I couldn't read `~/.claude/skills` this run. The path lookup failed and the file search timed out. So I couldn't grep our skills or find which ones grew. GitHub also refused to draw most big diffs. "No hooks seen" below means I couldn't see, not that there are none.

**Upstream moved**
- **mattpocock:** 75 commits, 119 files. The diff wouldn't load. Recommendation: **no update yet.** Review it locally with `git diff --stat` first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** 3 small commits. They add a rule about SF Symbols in glass buttons, and update the Duo skill for Xcode 27.1. I saw no hooks or scripts. Recommendation: **yes, update both.** It's low risk, then `pin`.
- **impeccable:** 1,597 commits and 5,000+ files. The diff wouldn't load. Recommendation: **no.** It's too big to trust unseen.
- **archify:** 1,470 commits. The diff wouldn't load. Recommendation: **no.**
- **gstack:** 125 commits, 3,315 files. The diff wouldn't load. The installed copy is only a quarantine copy that is never loaded. Recommendation: **no.**
- **playwright-cli:** 3 commits, which are the v0.1.22 release plus small bumps. The bundled skill now pre-approves only Playwright commands, not any `npm` or `npx`. That's a safer setting. Recommendation: **yes, update.** It's low risk.
- **playwright-cli-npm (0.1.21 → 0.1.22):** Not installed. Recommendation: **skip.** The same fixes are in playwright-cli.
- **playwright-mcp (0.0.82 → 0.0.83):** Not installed. Recommendation: **skip.**
- **agent-browser (0.38.1 → 0.39.1):** I found no notes. Recommendation: **hold.** Check its changelog by hand.
- **reticle-verify (2.14.0 → 3.7.0):** This is a major version jump, so expect breaking changes. Recommendation: **no.** Test it somewhere safe first.

**Claude Code 2.1.303**
- I could only read notes for 2.1.293 to 2.1.303. The notes for 2.1.275 to 2.1.292 are unread.
- These built-in features might replace some of our skills:
  - Claude in Chrome (2.1.296) may cover browser skills like agent-browser and the playwright ones.
  - `/ultrareview` and `/code-review` (2.1.296, 2.1.299) may cover review skills.
  - The built-in `claude-api` skill gained tracing guidance (2.1.301).
  - The bundled dataviz skill was updated (2.1.296).
- I couldn't grep our skills to confirm any overlap, so these are retirement candidates only.
- Recommendation: **don't `pin claude-code` yet.** Read the notes for 2.1.275 to 2.1.292 first.

**Context growth (56830 → 57081 tokens, +251)**
- I couldn't tell which skills grew. The usual cause is longer description text.
- The 29 never-used `arkcli-*` skills each add listing text. Recommendation: **ask Phill whether to retire or shorten them.** That would cut far more than 251 tokens.

**Watchlist**
- **chrisbanes/skills:** 3 commits. They change how subagents run in the background and add a payload-digest rule. They also remove `--auto-merge`. Recommendation: **worth a full review** if we want the Android skills.
- **reticle:** 34 commits. The diff wouldn't load. Recommendation: **review it together with the reticle-verify jump.**
- **block/buzz:** Mobile and relay work. The one new thing is a snapshot-freshness alert. Recommendation: **no new review.** It's still method-only.
- **claude-mem:** 66 commits. I couldn't tell whether telemetry or hooks changed. Recommendation: **stay declined.**
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

