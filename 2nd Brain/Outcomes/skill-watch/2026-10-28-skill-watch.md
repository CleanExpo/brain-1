---
type: outcome
created: 2026-10-28
source: skill-watch
---

# Skill watch — 2026-10-28

**Result:** 21 item(s) need review, 0 check(s) could not run.

## Needs review

- never-invoked skills grew: 355 -> 511 (retire queue is Phill's call)
- 21 fully-listed skill(s) never invoked: anthropic-skills:restoreassist-national-inspection-report-nir-initiative, brand-voice:discover-brand, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, nimble:search, react-best-practices, shared-knowledge ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 59db609e (https://github.com/mattpocock/skills/compare/74ca5fe07745...59db609eb1e1)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> d34c87e1 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...d34c87e1a009)
- agent-browser: agent-browser 0.38.1 -> 0.39.4
- reticle-verify: @reticlehq/server 2.14.0 -> 3.8.2
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 81c6be8d (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...81c6be8d8709)
- gstack: upstream moved b9706f36 -> 392f50d4 (https://github.com/garrytan/gstack/compare/b9706f3635b6...392f50d47b5a)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.311 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (b37e9236 -> 96eb25fc) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/reticlehq/reticle has new commits (488fc1e0 -> 493611da) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (a38fedb2 -> c4776632) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (d95096de -> 35f2ec0e) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **56,333 tokens** of skill listing load into every session (374 skills; Claude Code's estimate).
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
| ~/.claude/CLAUDE.md | 19296 | 4824 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 16711 | 4177 |

## Usage (Claude Code's /skill-doctor, this machine)

- **511 of 604 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 21 fully-listed skills never invoked (name-only candidates): anthropic-skills:restoreassist-national-inspection-report-nir-initiative, brand-voice:discover-brand, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, nimble:search, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:bootstrap, vercel:env, vercel:status, voicemode:install
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| spm | 219.2m | 58 |
| resume-from-handoff | 79.9m | 239 |
| session-handoff | 37.6m | 479 |
| verify | 8.2m | 30 |
| pr-release-gate | 5m | 129 |
| fleet-compute | 4.4m | 2 |
| heygen-director | 4m | 1 |
| voicemode:converse | 3m | 1 |
| resume | 2.8m | 15 |
| engineering-requirements | 1.3m | 9 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 59db609e |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | d34c87e1 |
| agent-browser | npm | 0.38.1 | 0.39.4 |
| reticle-verify | npm | 2.14.0 | 3.8.2 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 81c6be8d |
| gstack | git | b9706f36 | 392f50d4 |

Claude Code: installed 2.1.311, latest 2.1.311.

## Model review

**Skill-watch review, 2026-10-28.** Nothing was changed. GitHub would not render 5 of the 6 compare pages ("taking too long"), so for those I only have commit and file counts.

**Upstream moves**
- **mattpocock**: 77 commits, 122 files. I couldn't see the contents. Recommendation: **don't update.** Clone it and diff by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo**: I read this one. It has 3 commits, all guidance text: no stacking `.circle` symbols in glass buttons, and iPhone Duo updated for Xcode 27.1. No scripts were described. Recommendation: **yes, update both**, then `pin`.
- **impeccable**: 1,692 commits, 5,000+ files. Contents unseen. Recommendation: **no.** That jump is too big to review blind.
- **playwright-cli**: 4 commits. It has a new version check that runs `npm view` (1.5-second timeout, fails silently). It adds no hooks. Recommendation: **yes, low risk**, but note the new network call.
- **archify**: 1,474 commits. Contents unseen. Recommendation: **no.** Diff it locally first.
- **gstack**: 255 commits, 3,754 files. Contents unseen. The installed copy is in quarantine and never loaded. Recommendation: **no.** Leave it quarantined.

**Version bumps**
- **agent-browser** 0.38.1 → 0.39.4, **reticle-verify** 2.14.0 → 3.8.2, **playwright-cli-npm** 0.1.21 → 0.1.22 and **playwright-mcp** 0.0.82 → 0.0.83. I didn't fetch changelogs for any of these.
  - agent-browser: minor bump. Update when convenient.
  - reticle-verify: a major version jump. Read the notes first.
  - playwright-cli-npm and playwright-mcp: patch bumps. Update, but both show "registered but not installed", so fix or drop the registry entries first.

**Claude Code 2.1.311**
- I could read only 2.1.299–2.1.311. The older notes (2.1.275–2.1.298) were cut off, so the review is partial.
- Nothing there says it replaces a user skill.
- Weak overlaps worth a look: our `review`, `review-command`, `agentic-review` and `adversarial-review` against the bundled `/code-review`. Also our `scheduled-tasks` skills against `/loop` and ScheduleWakeup.
- Recommendation: **don't pin yet.** Read the 2.1.275–2.1.298 notes, then run `skill_watch.py pin claude-code`.

**Context growth (355 → 511 never invoked)**
- I can't tell which skills were added from the data I have. Of the 21 never-invoked skills listed, `estate-tidy`, `dead-checks`, `done-harness`, `library` and `shared-knowledge` look like retire candidates.
- Recommendation: shorten the listing text on the long-named ones, such as `anthropic-skills:restoreassist-national-inspection-report-nir-initiative`. The retire call is Phill's.

**Watchlist**
- **caliper**: new commits, and its topic (measuring skill cost) matches this review. **Worth a full review.**
- **reticle**: new commits, upstream of reticle-verify. Review it together with the 3.8.2 jump.
- **buzz**: already reviewed, design input only. **Skip.**
- **claude-mem**: already declined. **Skip.**
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

