---
type: outcome
created: 2026-10-30
source: skill-watch
---

# Skill watch — 2026-10-30

**Result:** 20 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 17599 bytes, over the 17100 target (needs Phill-approved compaction)
- 35 fully-listed skill(s) never invoked: anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, react-best-practices, shared-knowledge, source-of-truth ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> a496f551 (https://github.com/mattpocock/skills/compare/74ca5fe07745...a496f5513d4a)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 02523aec (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...02523aec3e4c)
- agent-browser: agent-browser 0.38.1 -> 0.41.0
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> e3920894 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...e3920894b0f3)
- gstack: upstream moved b9706f36 -> 53db038c (https://github.com/garrytan/gstack/compare/b9706f3635b6...53db038c6ba6)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.312 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/reticlehq/reticle has new commits (f26eb5bd -> 1c7691ba) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (0a362eef -> ccfc1490) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (a510735c -> d10bc803) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **56,431 tokens** of skill listing load into every session (375 skills; Claude Code's estimate).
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
| ~/.claude/CLAUDE.md | 21172 | 5293 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17599 | 4399 |

## Usage (Claude Code's /skill-doctor, this machine)

- **367 of 460 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 35 fully-listed skills never invoked (name-only candidates): anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, task-completion-gate, trd-truth-research-deliver, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:knowledge-update, vercel:status, voicemode:install
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| spm | 182m | 58 |
| resume-from-handoff | 75.2m | 243 |
| session-handoff | 19.8m | 483 |
| verify | 6.4m | 32 |
| heygen-director | 4m | 1 |
| voicemode:converse | 3m | 1 |
| resume | 2.2m | 15 |
| grill-me | 1.7m | 19 |
| engineering-requirements | 1.3m | 9 |
| merge-gate | 1.3m | 17 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | a496f551 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 02523aec |
| agent-browser | npm | 0.38.1 | 0.41.0 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | e3920894 |
| gstack | git | b9706f36 | 53db038c |

Claude Code: installed 2.1.312, latest 2.1.312.

## Model review

**Skill-watch review, 2026-10-30**

Most GitHub compare pages timed out ("taking too long to generate"). For those I only have commit counts, so my call on them is "hold."

**Upstream moves**
- **mattpocock**: 80 commits and 105 files, and the diff didn't load. Recommendation: **no update yet**. Review it locally with `git log` first.
- **swiftui-liquid-glass and swiftui-iphone-duo** (same repo): 3 small commits.
  - One adds a tip about SF Symbols in Liquid Glass buttons.
  - One updates the Duo skill for Xcode and iOS 27.1.
  - I saw no new hooks or network calls.
  - Recommendation: **yes, update both**. The change is low risk and only edits guidance text. Then run `pin`.
- **impeccable**: 1,706 commits and 5,000+ files, and the diff didn't load. Recommendation: **no**. That is too big to trust unseen.
- **archify**: 1,480 commits and 1,124 files, and the diff didn't load. Recommendation: **no**, for the same reason.
- **gstack**: 299 commits and 3,871 files, and the diff didn't load. It is quarantined and was never loaded. Recommendation: **no**. Leave it quarantined.
- **playwright-cli** (0.1.21 → 0.1.22):
  - `run-code` scripts can now use `fetch`, so they can make outbound network requests.
  - The update check now goes through `npm view`.
  - The bundled skill now preapproves only Playwright commands, which is safer.
  - I found no new hooks.
  - Recommendation: **yes, update**, but note the new `fetch` ability.
- **playwright-cli-npm and playwright-mcp**: these are version bumps, and neither is installed. Recommendation: **no action**. Either install them on purpose or drop them from the registry.
- **agent-browser** (0.38.1 → 0.41.0) and **reticle-verify** (2.14.0 → 3.9.0): I couldn't fetch their notes. Recommendation: **hold**. The reticle bump is a major version jump, so read its changelog first.

**Claude Code 2.1.312**
- I could read the notes only for 2.1.299–2.1.312, not 2.1.275–2.1.298.
- In that range I saw nothing that replaces our skills. The new items are `/auto-mode-setup`, Code Review levels, a `plugin-authoring` skill, and idle compaction.
- Possible overlap to check by hand: our review skills (`pr-release-gate`, `merge-gate`) against Code Review levels.
- Recommendation: **don't pin yet**, because the older notes are unread.

**Unused skills (35)**
- These are name-only candidates, with no evidence they are dead. Recommendation: **leave them**. Phill should review the list by hand.

**Watchlist**
- **reticle**: 27 commits, but I couldn't read them. It is upstream of reticle-verify, so check it together with that major bump.
- **block/buzz**: 27 commits, but I couldn't read them. It was already reviewed as design input only. Recommendation: **no new review**.
- **claude-mem**: 13 commits of UI work, redaction and an ingest fix. It is still declined for its hooks, telemetry and background worker. Recommendation: **stay declined**.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

