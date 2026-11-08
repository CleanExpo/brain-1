---
type: outcome
created: 2026-10-07
source: skill-watch
---

# Skill watch — 2026-10-07

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 48273 -> 59291 tokens
- MEMORY.md is 22079 bytes, over the 17100 target (needs Phill-approved compaction)
- 31 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 6fd94792 (https://github.com/mattpocock/skills/compare/74ca5fe07745...6fd947921b93)
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> cf3d2fa0 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...cf3d2fa07d3a)
- agent-browser: agent-browser 0.38.1 -> 0.38.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.5.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 73aaa069 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...73aaa0696e8f)
- gstack: upstream moved b9706f36 -> 7697fb29 (https://github.com/garrytan/gstack/compare/b9706f3635b6...7697fb298173)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.291 installed, 2.1.292 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.292 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/block/buzz has new commits (1e67395f -> 1a2ddf9e) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (57744a08 -> 71ddd117) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (65719433 -> 99aafe15) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.

## Context budget

- **59,291 tokens** of skill listing load into every session (377 skills; Claude Code's estimate).
- 32 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| agent-browser | 340 |
| faceless-video | 340 |
| forward-planner | 340 |
| design-canvas-html | 330 |
| evidence-board | 330 |
| notebooklm-overlay | 320 |
| arkcli-chat | 320 |
| marketing-orchestrator | 310 |
| gs-office-hours | 300 |
| launch-review | 300 |

| Biggest when used | tokens |
|---|---|
| graphify | 9,700 |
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
| ~/.claude/skills/index.md | 7453 | 1863 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22079 | 5519 |

## Usage (Claude Code's /skill-doctor, this machine)

- **372 of 455 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 31 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, vercel:bootstrap
- 18 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 135m | 211 |
| plaud-shared | 120.8m | 2 |
| pr-release-gate | 100.4m | 119 |
| session-handoff | 50m | 442 |
| spm | 25.8m | 39 |
| engineering-requirements | 21.6m | 4 |
| merge-gate | 6.8m | 15 |
| ci-quality-parity | 4.2m | 16 |
| new-feature | 2.5m | 4 |
| verify | 508.8k | 5 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 6fd94792 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | cf3d2fa0 |
| agent-browser | npm | 0.38.1 | 0.38.2 |
| reticle-verify | npm | 2.14.0 | 3.5.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 73aaa069 |
| gstack | git | b9706f36 | 7697fb29 |

Claude Code: installed 2.1.291, latest 2.1.292.

## Model review

**Skill-watch review, 2026-10-07.** Read-only. Several GitHub compare pages would not load ("taking too long"), so I used release pages and commit lists instead.

**Upstream moves**
- **mattpocock**: Compare page failed (56 commits, 97 files). The commit list shows new chief-of-staff, triage, handoff and SCOPE.md work. No hooks seen. **Don't update yet.** Wait for a clean diff.
- **swiftui-liquid-glass and swiftui-iphone-duo**: One docs fix: don't use `.circle` or `.square` SF Symbols inside Liquid Glass buttons. No hooks or network calls. **Update: yes.** It's small and safe. Copy it, then `pin`.
- **impeccable**: Compare page failed (1,495 commits). Releases show skill 4.5.0 with new generate and component-kit features. The engine downloads prebuilt binaries on first run, which is a network call. **Update: no, not yet.** Review the binary download first.
- **playwright-cli**: Two commits. They add bug fixes and `find --filename`, and limit bundled skill approval to Playwright commands. No new hooks. **Update: yes.** Then `pin`.
- **playwright-cli-npm and playwright-mcp**: Both are "registered but not installed". The version bumps are minor. **Recommendation: nothing to do.** Either install them on purpose or drop the registration.
- **agent-browser 0.38.2**: Patch bump. Couldn't check the notes. **Update: yes**, low risk.
- **reticle-verify 2.14 → 3.5**: This is a major version jump. npm returned 403, so I couldn't read the notes. **Update: no.** Read the changelog by hand first.
- **archify**: Compare page failed. Releases show 3.0 removed guided views and share-card exports. 3.0.1 adds repeating update reminders. No hooks reported. **Update: no for now.** Check whether we use the removed exports.
- **gstack**: Compare page failed (28 commits, 2,584 files). The release page is empty. The registered path is in quarantine and was never loaded. **Update: no.** Also fix the odd `~/.claude/~/.local/...` path.

**Claude Code 2.1.292**
- The changelog is huge and I read only part of it. Findings: `/code-review` gained a `--max-findings` flag and now reports CLAUDE.md convention findings.
- A built-in "You should know" monitor now exists.
- Our `pr-release-gate`, `gs-plan-*-review` and `enforcement-loop` skills overlap a little with code review. These are retirement candidates only. **Re-test them, don't delete.**
- I did not run `pin claude-code`. Run it after Phill reads the notes.

**Context growth (48k → 59k)**
- I couldn't measure which skills grew. The compare pages and the listing data weren't readable here.
- The 31 never-used `arkcli-*` skills are the best target. **Recommendation:** shorten their descriptions, or hide them until needed.

**Never-invoked skills**
- These are name-only candidates, so **don't delete.** Trim their listing text instead.

**Watchlist**
- **block/buzz**: New commits, but it's a method-only reference. **Not worth a full review.**
- **claude-mem**: Already declined. **Skip.**
- **caveman**: Already declined. **Skip.**
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

