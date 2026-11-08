---
type: outcome
created: 2026-09-21
source: skill-watch
---

# Skill watch — 2026-09-21

**Result:** 8 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 24676 bytes, over the 17100 target (needs Phill-approved compaction)
- 45 fully-listed skill(s) never invoked: dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> f2c70518 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...f2c705185384)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.1.0
- Claude Code 2.1.276 installed, 2.1.278 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.278 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`

## Context budget

- **44,780 tokens** of skill listing load into every session (346 skills; Claude Code's estimate).
- 28 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| nexus-scientific | 380 |
| agent-browser | 340 |
| ceo-board | 340 |
| faceless-video | 340 |
| forward-planner | 340 |
| impeccable | 330 |
| evidence-board | 330 |
| notebooklm-overlay | 320 |
| brand-video | 320 |
| marketing-orchestrator | 310 |

| Biggest when used | tokens |
|---|---|
| graphify | 13,200 |
| video-use | 8,800 |
| impeccable | 8,300 |
| unite-group-ci-recovery | 7,400 |
| geo-optimization | 6,900 |
| analyst | 6,200 |
| proof-discipline | 6,100 |
| senior-harness-control | 5,900 |
| decision-room-production | 5,700 |
| browser-harness | 5,500 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 21134 | 5283 |
| ~/.claude/communication-contract.md | 8348 | 2087 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 16150 | 4037 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 24676 | 6169 |

## Usage (Claude Code's /skill-doctor, this machine)

- **335 of 413 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 45 fully-listed skills never invoked (name-only candidates): dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:microfrontends, vercel:next-cache-components, vercel:next-forge, vercel:next-upgrade, vercel:nextjs, vercel:react-best-practices, vercel:routing-middleware, vercel:runtime-cache, vercel:shadcn, vercel:status, vercel:turbopack, vercel:vercel-agent, vercel:vercel-cli, vercel:vercel-connect, vercel:vercel-firewall, vercel:vercel-functions, vercel:vercel-sandbox, vercel:vercel-services, vercel:vercel-storage, video-use
- 15 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 66.9m | 161 |
| session-handoff | 40.1m | 380 |
| nexus-research | 39.6m | 2 |
| pr-release-gate | 31.6m | 80 |
| new-feature | 24.4m | 2 |
| grill-me | 23.2m | 17 |
| curator-scheduled-tasks | 13.4m | 1 |
| mobbin-ui-patterns | 8.3m | 2 |
| merge-gate | 7.2m | 11 |
| skill-watch | 6.5m | 1 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | c55ee460 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | c2454e69 |
| swiftui-iphone-duo | git | c2454e69 | c2454e69 |
| impeccable | git | f2049c2b | f2c70518 |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.1.0 |

Claude Code: installed 2.1.276, latest 2.1.278.

## Model review

I have enough to write the review now.

## Skill-Watch Review — 2026-09-21

**mattpocock skills upstream (74ca5fe0 → c55ee460)**
- Just 1 commit, 1 file: reworded the PR template so it's easier to read. No hooks, scripts, or network calls added.
- Recommendation: **No update needed.** Purely cosmetic, safe to skip.

**impeccable upstream (f2049c2b → f2c70518)**
- GitHub's compare page timed out (too many commits/files to diff live — 1,015 commits, 4,051 files across the full repo history, not just this range). Couldn't confirm what actually changed.
- Recommendation: **Can't verify safely from here.** Don't update blind; retry the compare link tomorrow or check it manually.

**skill-router-lib missing file**
- `~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs` doesn't exist, and nothing in `skill-selector` even references a "skill-router" vendor lib.
- Recommendation: **Registration looks stale/orphaned.** Someone should confirm the skill-selector skill still needs this dependency; if not, remove the registration (not my call to do it here).

**reticle-verify: @reticlehq/server 2.14.0 → 3.1.0**
- Four "look at the page" tools got merged into one `reticle_look`. Old names still work automatically — Reticle redirects them — *unless* you have an explicit tool allowlist, in which case the allowlist blocks the call before the redirect can happen.
- Checked `reticle-verify/SKILL.md`: it uses `reticle_lease`, `reticle_query`, `reticle_act_and_wait`, `reticle_assert`, `reticle_flow` — none of the renamed "look" tools, and no hardcoded allowlist found.
- Also: now needs Node 20.11+, and Windows is newly supported. One security fix redacts payment fields in captured network bodies (good thing).
- Recommendation: **Safe to update.** No renamed tools used, no allowlist blocking. Do a manual copy + `pin`.

**Claude Code 2.1.276 → 2.1.278 (unreviewed since 2.1.274)**
- 2.1.276: fixed a proxy/gateway 400 error bug.
- 2.1.277: added native **AGENTS.md** support when no CLAUDE.md exists (configurable in `/config`); fixed hangs in `-p`/SDK sessions.
- 2.1.278: auto mode billing now defaults to server-side (no more classifier overhead charge); Bash permission-check revert; some responsiveness fixes.
- Grepped all skills for AGENTS.md/CLAUDE.md/auto-mode references — 33 files mention CLAUDE.md, but that's normal project-instruction plumbing, not a dedicated "generate AGENTS.md" skill. **No skill's job is now done natively by these releases** — nothing to retire.
- Recommendation: run `skill_watch.py pin claude-code` to mark 2.1.278 reviewed.

**45 never-invoked skills** — no upstream research needed here, just a usage flag. Recommendation: Phill should periodically prune ones he doesn't recognize, but that's a judgment call, not something to action unattended.

Nothing here needs installing/editing — just flagging your `pin` action for Claude Code and a manual copy for reticle-verify.

