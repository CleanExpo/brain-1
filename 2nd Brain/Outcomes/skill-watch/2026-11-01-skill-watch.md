---
type: outcome
created: 2026-11-01
source: skill-watch
---

# Skill watch — 2026-11-01

**Result:** 20 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 21946 bytes, over the 17100 target (needs Phill-approved compaction)
- 33 fully-listed skill(s) never invoked: anthropic-skills:inspection-to-seo-authority-skill, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, orchestrator, react-best-practices, shared-knowledge ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 4f956490 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...4f956490f005)
- agent-browser: agent-browser 0.38.1 -> 0.41.0
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> 0a808078 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...0a808078d964)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.23
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.84
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> 2d1b55d7 (https://github.com/garrytan/gstack/compare/b9706f3635b6...2d1b55d7621d)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.316 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (d2f24b41 -> 7e37ab2b) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (a1a0f4ed -> 8110876d) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (f3a7bab0 -> acf56fff) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.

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
| resume-from-handoff | 55.5m | 249 |
| voicemode:install | 39.4m | 1 |
| verify | 30.7m | 35 |
| spm | 29.9m | 62 |
| session-handoff | 16.2m | 491 |
| pr-release-gate | 12m | 132 |
| fleet-compute | 5.3m | 3 |
| heygen-director | 4.3m | 2 |
| voicemode:converse | 3m | 1 |
| grill-me | 2.9m | 20 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 4ae2317d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 4f956490 |
| agent-browser | npm | 0.38.1 | 0.41.0 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | 0a808078 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.23 |
| playwright-mcp | npm | 0.0.82 | 0.0.84 |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | 2d1b55d7 |

Claude Code: installed 2.1.316, latest 2.1.316.

## Model review

**Skill-watch review, 2026-11-01** (read-only; nothing changed)

Several GitHub compare pages timed out, so for those I only have the commit counts.

**Upstream moved**
- **mattpocock:** 82 commits and 113 files, but the diff didn't load. Recommendation: **no update yet.** Review it in a local clone first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** 3 small commits that change guidance text. One says not to use `.circle` or `.square` symbols inside glass buttons. One updates the Duo skill for Xcode 27.1. No hooks or network calls were mentioned. Recommendation: **yes, update both.** The risk is low and the advice is newer.
- **impeccable:** 1,718 commits and 5,000+ files, and the diff didn't load. Recommendation: **no.** It's too big to trust unseen. Do a full review first.
- **playwright-cli:** 8 commits, which are Playwright version bumps and release notes for 0.1.22 and 0.1.23. The update check now runs `npm view` with a 1.5 second timeout. Bots were added for GitHub automation, which doesn't affect us. Recommendation: **yes, update.** The changes are fixes and no hooks were added.
- **archify:** 1,488 commits and the diff didn't load. Recommendation: **no.** Review it in a local clone first.
- **gstack:** 354 commits and 4,010 files, and the diff didn't load. Recommendation: **no.**
- **gstack quarantine path:** `~/.claude/~/.local/...` looks like a typo in the registry, with `~` repeated. Recommendation: **fix the registry path by hand.**

**Version bumps**
- **agent-browser** 0.38.1 → 0.41.0: I didn't fetch the notes. Recommendation: **wait, then read the changelog before updating.**
- **reticle-verify** 2.14 → 3.9 is a major jump. The Reticle repo's 14 new commits add flow steps, richer results files and a `--bridge-port` flag. One change is that `reticle init` no longer edits `index.html`. Recommendation: **review before updating**, since results files and init behaviour changed.
- **playwright-cli-npm and playwright-mcp:** small bumps. Both are registered but not installed. Recommendation: **leave them.** Remove the registry entries if you don't want them.

**Claude Code 2.1.316**
- I could only read the notes for 2.1.301 to 2.1.316, not 2.1.275 to 2.1.300.
- Built-in features that may now do the job of some of our skills:
  - `/ultrareview` and Code Review levels
  - `--worktree`
  - `/loop` and the Monitor tool
  - plan mode and `/goal`
- My grep didn't match skills to these features, so I name no retirement candidates.
- Recommendation: **don't pin yet.** Match these features against our review, worktree and loop skills first.

**Watchlist**
- **chrisbanes/skills:** one commit, "Bump version to 2026.10.31". Nothing worth a full review.
- **reticlehq/reticle:** see reticle-verify above. Worth a review.
- **block/buzz:** I didn't check it. It was already reviewed as method-only and we're not installing it. Recommendation: **ignore.**

**Never-invoked skills (33)**
- These were flagged by name only. Recommendation: **keep them all for now.** Recheck in 30 days, and don't delete any on this evidence.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

