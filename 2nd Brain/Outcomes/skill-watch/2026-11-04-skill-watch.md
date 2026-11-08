---
type: outcome
created: 2026-11-04
source: skill-watch
---

# Skill watch — 2026-11-04

**Result:** 21 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 22367 bytes, over the 17100 target (needs Phill-approved compaction)
- 30 fully-listed skill(s) never invoked: anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 9fadc417 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...9fadc41729c3)
- agent-browser: agent-browser 0.38.1 -> 0.41.1
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> db2a0fad (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...db2a0fad3a76)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.23
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.84
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> 95806d00 (https://github.com/garrytan/gstack/compare/b9706f3635b6...95806d002fa9)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.317 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (d83f6e28 -> 8df9735a) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (6d202999 -> 59746b02) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (35df866b -> 152441ae) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (63efe315 -> 02584c4a) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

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

- **366 of 463 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 30 fully-listed skills never invoked (name-only candidates): anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, task-completion-gate, trd-truth-research-deliver, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:env, vercel:env-vars, vercel:status
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| verify | 45.5m | 42 |
| voicemode:install | 39.4m | 1 |
| resume-from-handoff | 35.8m | 250 |
| session-handoff | 20.8m | 492 |
| sda-video | 18.8m | 1 |
| spm | 17.3m | 62 |
| pr-release-gate | 12m | 132 |
| chrome-account-align | 8m | 5 |
| mac-mini-external-storage | 6m | 4 |
| fleet-compute | 5.3m | 3 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 4ae2317d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 9fadc417 |
| agent-browser | npm | 0.38.1 | 0.41.1 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | db2a0fad |
| playwright-cli-npm | npm | 0.1.21 | 0.1.23 |
| playwright-mcp | npm | 0.0.82 | 0.0.84 |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | 95806d00 |

Claude Code: installed 2.1.317, latest 2.1.317.

## Model review

**Skill-watch review, 2026-11-04** (read-only; nothing changed)

**Upstream moves.** GitHub would not render most diffs ("taking too long"), so file lists and hook checks are unverified for those. My advice is to hold on every update that has no verified diff.
- **mattpocock** (82 commits, 113 files): the diff did not load. **No update yet.** Review it locally with `git diff --stat`.
- **swiftui-liquid-glass / swiftui-iphone-duo** (3 commits, 9 files): the commit messages show doc-only guidance edits. One says not to put circle or square SF Symbols inside glass buttons. The other updates iPhone Duo for the Xcode 27.1 / iOS 27.1 SDK. No hooks or network calls are mentioned. **Update: yes.** It is low risk and keeps the SDK advice current. Copy it manually, then `pin`.
- **impeccable** (1,730 commits, 5,000+ files): the diff did not load. **No update yet.** It is too big to trust blind.
- **archify** (1,488 commits, 1,131 files): the diff did not load. **No update yet.**
- **gstack** (520 commits, 4,393 files): the diff did not load. **No update.** It is quarantined and never loaded, so leave it.
- **playwright-cli** (10 commits): it adds an update check that runs `npm view @playwright/cli version`. The check is new network behavior. It also adds bot workflows pinned to `@main`, which are CI-only. v0.1.23 adds per-context tabs, VP9 video and URL-token redaction. **Update: yes, but later.** Do it with the npm package below.

**Version bumps**
- **agent-browser** 0.38.1 → 0.41.1: I could not read the notes. **Hold.** Test it in a scratch folder first.
- **reticle-verify** 2.14.0 → 3.9.0: this is a major version jump. **Hold** until someone reads the changelog.
- **playwright-cli-npm** 0.1.21 → 0.1.23 and **playwright-mcp** 0.0.82 → 0.0.84: both are small bumps. Both are also registered but not installed. **Recommendation:** install them if you want them, otherwise remove the registry entries.

**Claude Code 2.1.317.** I only read 2.1.302–317, because the changelog was cut off. I did not read 2.1.275–301. Nothing there replaces a skill.
- Closest overlaps are `/schedule`, Monitor, and Code Review, which are cloud features.
- Possible overlaps to check by hand: **session-handoff**, **merge-gate**, **pr-release-gate**.
- **Recommendation:** do not run `pin claude-code` yet. Read 2.1.275–301 first.

**Never-invoked skills (30).** The list is name-only. Likely duplicates of native features: **orchestrator**, **estate-tidy**, **done-harness**. **Recommendation:** keep them all for now. Retire one only after checking its usage logs. I did not check the listing text for growth.

**Watchlist**
- **chrisbanes/skills**: I did not look at the new commits. Android is not in the estate, so a full review is low priority.
- **reticlehq/reticle**: I did not look at the new commits. Review it together with the reticle-verify jump.
- **block/buzz**: method-only, do not install. **Skip.**
- **claude-mem**: declined earlier. **Skip.**
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

