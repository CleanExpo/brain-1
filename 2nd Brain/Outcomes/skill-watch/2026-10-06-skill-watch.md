---
type: outcome
created: 2026-10-06
source: skill-watch
---

# Skill watch — 2026-10-06

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 21757 bytes, over the 17100 target (needs Phill-approved compaction)
- 27 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4588b32e (https://github.com/mattpocock/skills/compare/74ca5fe07745...4588b32ecab9)
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> 489855d9 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...489855d98d45)
- agent-browser: agent-browser 0.38.1 -> 0.38.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.5.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 73aaa069 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...73aaa0696e8f)
- gstack: upstream moved b9706f36 -> 10315cf4 (https://github.com/garrytan/gstack/compare/b9706f3635b6...10315cf44d1e)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.289 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/JayPokale/Chisle has new commits (27767d66 -> d854ae6d) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/reticlehq/reticle has new commits (9dc4307b -> 7d312ce0) — upstream of reticle-verify
- watchlist: https://github.com/anthropics/skills has new commits (8a1541c4 -> 683bc88e) — official skills; a new official skill can make one of ours redundant
- watchlist: https://github.com/block/buzz has new commits (f0eb5575 -> 1e67395f) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (bfc50259 -> 57744a08) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **48,273 tokens** of skill listing load into every session (377 skills; Claude Code's estimate).
- 32 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| agent-browser | 340 |
| faceless-video | 340 |
| forward-planner | 340 |
| evidence-board | 330 |
| notebooklm-overlay | 320 |
| arkcli-chat | 320 |
| marketing-orchestrator | 310 |
| arkcli-understand | 310 |
| gs-office-hours | 300 |
| remotion-brand-codify | 280 |

| Biggest when used | tokens |
|---|---|
| graphify | 13,000 |
| arkcli-models | 9,300 |
| video-use | 8,700 |
| impeccable | 8,200 |
| unite-group-ci-recovery | 7,300 |
| arkcli-doctor | 7,200 |
| arkcli-agent | 7,100 |
| geo-optimization | 6,800 |
| playwright-cli | 6,300 |
| analyst | 6,200 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 23961 | 5990 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 7223 | 1805 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 21757 | 5439 |

## Usage (Claude Code's /skill-doctor, this machine)

- **418 of 500 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 27 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, react-best-practices
- 24 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| plaud-shared | 120.8m | 2 |
| resume-from-handoff | 119.9m | 210 |
| pr-release-gate | 101.9m | 115 |
| session-handoff | 59.4m | 441 |
| spm | 25.8m | 39 |
| engineering-requirements | 21.6m | 4 |
| merge-gate | 6.8m | 15 |
| ci-quality-parity | 4.2m | 16 |
| new-feature | 2.5m | 4 |
| anthropic-skills:computer-use | 1.1m | 1 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 4588b32e |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | 489855d9 |
| agent-browser | npm | 0.38.1 | 0.38.2 |
| reticle-verify | npm | 2.14.0 | 3.5.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 73aaa069 |
| gstack | git | b9706f36 | 10315cf4 |

Claude Code: installed 2.1.289, latest 2.1.289.

## Model review

**Skill-watch review, 2026-10-06.** I changed nothing. GitHub's compare pages timed out for 4 of the 6 repos, so those items have no diff.

**Upstream moves**
- **swiftui-liquid-glass and swiftui-iphone-duo:** 2 small commits. They say not to put `.circle` or `.square` SF Symbols inside Liquid Glass buttons. No hooks, scripts or network calls seen. **Update: yes**, since it's a tiny doc fix. Copy from upstream, then `pin`.
- **playwright-cli:** the changes are bug fixes and a new `find --filename` option. No new hooks or network calls seen. **Update: yes**, but it's low priority.
- **playwright-cli-npm:** 0.1.21 to 0.1.22, the same release as above. It is registered but not installed. **Update: no.** Install it or drop the registration.
- **playwright-mcp:** 0.0.82 to 0.0.83. It is also registered but not installed. **Update: no**, same advice.
- **mattpocock:** 32 commits and 74 files changed. The page failed to load. **Update: no for now.** Review the diff by hand first.
- **impeccable:** the diff is huge and failed to load. **Update: no.** It needs a manual diff review for hooks.
- **archify:** 646 commits, and the page failed to load. **Update: no**, for the same reason.
- **gstack:** the compare page failed to load. The copy is in quarantine and never loaded. **Update: no.** Keep it quarantined.
- **agent-browser 0.38.1 to 0.38.2:** this is a patch bump and I didn't fetch its notes. **Update: yes, probably.** Check the changelog first.
- **reticle-verify 2.14.0 to 3.5.0:** this is a major version jump and I didn't check it. **Update: no.** Read the breaking changes first.

**Claude Code 2.1.289**
- I read a changelog summary, and it may not be exact.
- It lists `/doctor prompt-audit`, better auto-compaction, `/mcp reconnect all`, and "Claude Mods".
- **Retirement candidates to check, not delete:** `review` and `adversarial-review` (if the release adds a native code review), and `dream` or `context-cockpit` (if native memory or compaction now covers them).
- I haven't compared these skills against the release line by line. **Recommendation:** run `/doctor prompt-audit`, then `skill_watch.py pin claude-code` once Phill agrees.

**Never-invoked skills (27)**
- There are 27 `arkcli-*` skills listed but never used.
- **Recommendation:** shorten their listing text to one line each, or turn them off if Phill doesn't use ArkCLI.
- I didn't measure which skills grew.

**Watchlist**
- **Chisle:** declined before, so keep ignoring it.
- **claude-mem:** declined before, so keep ignoring it.
- **buzz:** method-only, so skip it unless Mission Control work starts.
- **reticle:** it feeds the `reticle-verify` 3.x jump. Review them together.
- **anthropics/skills:** worth a quick look for new official skills that could replace ours. I didn't fetch it today.

**Next step:** retry the failed compare pages tomorrow, or diff them locally.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

