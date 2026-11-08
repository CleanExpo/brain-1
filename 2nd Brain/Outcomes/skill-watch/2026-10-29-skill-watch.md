---
type: outcome
created: 2026-10-29
source: skill-watch
---

# Skill watch — 2026-10-29

**Result:** 24 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 56333 -> 56431 tokens
- MEMORY.md is 17435 bytes, over the 17100 target (needs Phill-approved compaction)
- 35 fully-listed skill(s) never invoked: anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, react-best-practices, shared-knowledge, source-of-truth ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 59db609e (https://github.com/mattpocock/skills/compare/74ca5fe07745...59db609eb1e1)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 7510e233 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...7510e233b228)
- agent-browser: agent-browser 0.38.1 -> 0.40.0
- reticle-verify: @reticlehq/server 2.14.0 -> 3.8.2
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> d6059331 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...d6059331abbd)
- gstack: upstream moved b9706f36 -> 415e343b (https://github.com/garrytan/gstack/compare/b9706f3635b6...415e343b5242)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.312 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/chrisbanes/skills has new commits (183cfc9b -> 8fc8836c) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (493611da -> f26eb5bd) — upstream of reticle-verify
- watchlist: https://github.com/anthropics/skills has new commits (dbd4588f -> ca45fc49) — official skills; a new official skill can make one of ours redundant
- watchlist: https://github.com/block/buzz has new commits (c4776632 -> 0a362eef) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (35f2ec0e -> a510735c) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/blader/humanizer has new commits (8c307f36 -> 0ef9fe5b) — METHOD ADOPTED 24/09/2026 @ 9862685 (MIT): patterns 33-40 and 'When not to act' folded into skills/unslop/SKILL.md. Not vendored.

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17435 | 4358 |

## Usage (Claude Code's /skill-doctor, this machine)

- **367 of 460 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 35 fully-listed skills never invoked (name-only candidates): anthropic-skills:design-system-to-production-quick-start, anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, done-harness, estate-tidy, greg-style-writer, guardian, library, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, task-completion-gate, trd-truth-research-deliver, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:knowledge-update, vercel:status, voicemode:install
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| spm | 183.8m | 58 |
| resume-from-handoff | 75.2m | 243 |
| session-handoff | 35.7m | 483 |
| verify | 6.4m | 30 |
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
| impeccable | git | f2049c2b | 7510e233 |
| agent-browser | npm | 0.38.1 | 0.40.0 |
| reticle-verify | npm | 2.14.0 | 3.8.2 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | d6059331 |
| gstack | git | b9706f36 | 415e343b |

Claude Code: installed 2.1.312, latest 2.1.312.

## Model review

I couldn't read the local skills folder, and GitHub wouldn't render several of the big diffs, so some items below are marked "unverified". Nothing was changed.

**Upstream moves**
- **swiftui-liquid-glass and swiftui-iphone-duo** (same upstream)
  - Three commits. One says not to put pre-enclosed SF Symbols inside Liquid Glass controls. One updates the iPhone Duo skill for Xcode and iOS 27.1.
  - No hooks or scripts were mentioned.
  - **Update: yes.** The changes are guidance text only.
- **playwright-cli**
  - Playwright version bump and fixes (v0.1.22).
  - The update check now runs `npm view` instead of calling the registry directly. It's a small network call with a 1.5-second timeout.
  - **Update: yes, low risk.** Do it together with playwright-cli-npm (0.1.21 to 0.1.22).
- **mattpocock, impeccable, archify, gstack**
  - GitHub couldn't load the diffs. They're huge: 77 commits, 1,698 commits, 1,476 commits and 273 commits.
  - Hooks and network calls are unverified.
  - **Update: no, not yet.** Check the changed files first, especially hooks, install scripts and `package.json`.
- **gstack quarantine**
  - The old copy is "registered but not installed", and it's quarantined.
  - **Recommendation:** leave it alone.

**Version bumps**
- **agent-browser (0.38.1 to 0.40.0):** No notes were read. **Update: wait.** Read its changelog first.
- **reticle-verify (2.14.0 to 3.8.2):** This is a major jump, so expect breaking changes. **Update: no, not until reviewed.**
- **playwright-mcp (0.0.82 to 0.0.83):** Tiny bump. **Update: yes, when convenient.**
- **playwright-cli-npm and playwright-mcp "registered but not installed":** **Recommendation:** decide whether you want them. If not, drop the registrations. I can't tell which from here.

**Claude Code 2.1.312**
- I could only read the notes for 2.1.299 to 2.1.312. 2.1.275 to 2.1.298 are unread.
- Nothing there clearly replaces one of our skills.
- Possible overlaps are cloud Code Review levels (2.1.304), `/loop` and scheduling, and workflow `parallel()` and `pipeline()` (2.1.305).
- **Retirement candidates:** any of our review, loop or batch skills. I couldn't grep the skills folder to name them.
- **Recommendation:** don't run `pin claude-code` yet, because the review is incomplete.

**Context growth (+98 tokens)**
- I couldn't measure which skills grew.
- **Recommendation:** the growth is small. Shorten the listing text of the skills updated today if it keeps climbing.

**Never-invoked skills (35)**
- **Recommendation:** these are name-only candidates. Review them for retirement, but delete nothing without Phill's approval.

**Watchlist**
- **anthropics/skills:** The only change is a v2 TypeScript SDK guide in `mcp-builder`. **Worth a look only if we use mcp-builder.**
- **chrisbanes/skills:** One commit that rejects impossible CalVer dates in a release helper. **No review needed.**
- **reticlehq/reticle:** 31 commits, but the list wouldn't load. **Review it with the reticle-verify major bump.**
- **block/buzz:** Not checked. Method only, don't install.
- **claude-mem:** Not checked. Stays declined.
- **humanizer:** Not checked. Method already adopted, nothing to vendor.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

