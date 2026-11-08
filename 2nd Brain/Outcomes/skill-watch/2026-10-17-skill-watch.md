---
type: outcome
created: 2026-10-17
source: skill-watch
---

# Skill watch — 2026-10-17

**Result:** 24 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 56634 -> 56830 tokens
- MEMORY.md is 22079 bytes, over the 17100 target (needs Phill-approved compaction)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 49dd158d (https://github.com/mattpocock/skills/compare/74ca5fe07745...49dd158d1076)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 6af45ac9 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...6af45ac9a5eb)
- agent-browser: agent-browser 0.38.1 -> 0.39.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> ca67c9f1 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...ca67c9f16be0)
- gstack: upstream moved b9706f36 -> 47d639ab (https://github.com/garrytan/gstack/compare/b9706f3635b6...47d639abffa8)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.301 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/JayPokale/Chisle has new commits (f95cc529 -> 1262871e) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (1806b68d -> e92fae92) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (64dda69d -> e907dc62) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (fea02d17 -> 60de1db0) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (2b4bb437 -> 26e839a3) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/blader/humanizer has new commits (225a6f39 -> 8c307f36) — METHOD ADOPTED 24/09/2026 @ 9862685 (MIT): patterns 33-40 and 'When not to act' folded into skills/unslop/SKILL.md. Not vendored.

## Context budget

- **56,830 tokens** of skill listing load into every session (379 skills; Claude Code's estimate).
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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22079 | 5519 |

## Usage (Claude Code's /skill-doctor, this machine)

- **416 of 502 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, greg-style-writer, humanizer, supabase-postgres-best-practices
- 24 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 22.5m | 218 |
| session-handoff | 20m | 449 |
| mac-mini-external-storage | 13.3m | 2 |
| engineering-requirements | 11.6m | 8 |
| verify | 10.6m | 14 |
| pr-release-gate | 4.9m | 124 |
| spm | 2.8m | 40 |
| ceo-board | 2.5m | 5 |
| grill-me | 1.6m | 18 |
| merge-gate | 889k | 16 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 49dd158d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 6af45ac9 |
| agent-browser | npm | 0.38.1 | 0.39.1 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | ca67c9f1 |
| gstack | git | b9706f36 | 47d639ab |

Claude Code: installed 2.1.301, latest 2.1.301.

## Model review

**Skill-watch report, 2026-10-17** (nothing was changed)

**Upstream moves**
- **mattpocock:** The compare page wouldn't load (74 commits, 118 files). I can't see the hooks or scripts. **No update.** Review it locally first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** There are 3 small commits, and they look like docs only. They add an SF Symbols tip and update iPhone Duo for Xcode 27.1. I saw no hooks or network calls, but the file list didn't load. **Yes, update.** The risk is low.
- **impeccable:** The compare page failed (1,579 commits, 4,979 files). **No update.** It's too big to judge from here.
- **archify:** The compare page failed (1,217 commits, 958 files). **No update.** Same reason.
- **gstack:** The compare page failed (77 commits, 3,106 files). The installed copy is in quarantine and is never loaded. **No update.** Leave it quarantined.
- **playwright-cli:** Two commits, a Playwright version bump plus the 0.1.22 release. `run-code` scripts can now use `fetch`, which allows outbound web calls. The bundled skill now pre-approves only Playwright commands, not any `npm` or `npx` command, which is safer. **Yes, update**, after a quick look at the `fetch` change.

**Packages**
- **agent-browser 0.38.1 → 0.39.1:** I couldn't read the changelog. **Hold** until it's checked.
- **reticle-verify 2.14.0 → 3.7.0:** This is a major version jump, so it may break things. **Hold** and read the notes first.
- **playwright-cli-npm 0.1.21 → 0.1.22:** This matches the playwright-cli release above. **Update.** It is registered but not installed, so install it first if you want it.
- **playwright-mcp 0.0.82 → 0.0.83:** It's a tiny bump and it's also not installed. **Skip** unless you want it.

**Claude Code 2.1.301**
- I could only read notes for 2.1.290 to 2.1.301. I couldn't read 2.1.275 to 2.1.289.
- New features include idle compaction, `/advisor`, `claude attach` and `claude logs`, and `onFailure: "block"` for hooks.
- I found no skill of ours that these clearly replace.
- **Don't pin yet.** The review isn't complete.

**Context growth (+196 tokens)**
- I didn't measure which skills grew.
- The 23 `arkcli-*` skills I could see in the file list are the best place to trim.
- 29 skills have never been invoked, and most are `arkcli-*`. **Shorten their listing text, or hide them.** Retiring them is Phill's decision.

**Watchlist**
- **Chisle:** It was declined, and it has new commits. **Ignore it.**
- **chrisbanes/skills:** These are Android skill candidates. **Worth a full review** if Phill does Android work.
- **reticlehq/reticle:** It's upstream of reticle-verify. **Review it** together with the 3.7.0 jump.
- **block/buzz:** The method was already taken. **Ignore it.**
- **claude-mem:** It was declined. **Ignore it.**
- **humanizer:** The method was already adopted. **Ignore it.**

**Follow-ups**
- Four of the compare pages were too big for GitHub to render. A local `git diff --stat` would settle those.
- I didn't run `pin` for anything.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

