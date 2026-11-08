---
type: outcome
created: 2026-09-23
source: skill-watch
---

# Skill watch — 2026-09-23

**Result:** 12 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 24332 bytes, over the 17100 target (needs Phill-approved compaction)
- 45 fully-listed skill(s) never invoked: dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> e0881d2d (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...e0881d2de397)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.1.0
- Claude Code 2.1.276 installed, 2.1.280 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.280 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (6b442511 -> 2ffa4832) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (47b7dd71 -> 2003a4db) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (58232621 -> 2b8072d7) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (aaf68d2e -> 12d18dd4) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 24332 | 6083 |

## Usage (Claude Code's /skill-doctor, this machine)

- **335 of 413 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 45 fully-listed skills never invoked (name-only candidates): dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:microfrontends, vercel:next-cache-components, vercel:next-forge, vercel:next-upgrade, vercel:nextjs, vercel:react-best-practices, vercel:routing-middleware, vercel:runtime-cache, vercel:shadcn, vercel:status, vercel:turbopack, vercel:vercel-agent, vercel:vercel-cli, vercel:vercel-connect, vercel:vercel-firewall, vercel:vercel-functions, vercel:vercel-sandbox, vercel:vercel-services, vercel:vercel-storage, video-use
- 15 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| pr-release-gate | 91.6m | 83 |
| resume-from-handoff | 87.1m | 163 |
| session-handoff | 45.1m | 382 |
| nexus-research | 39.6m | 2 |
| new-feature | 35m | 3 |
| grill-me | 23.2m | 17 |
| curator-scheduled-tasks | 13.4m | 1 |
| ci-quality-parity | 10.2m | 13 |
| mobbin-ui-patterns | 8.3m | 2 |
| merge-gate | 7.2m | 11 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | c55ee460 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | c2454e69 |
| swiftui-iphone-duo | git | c2454e69 | c2454e69 |
| impeccable | git | f2049c2b | e0881d2d |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.1.0 |

Claude Code: installed 2.1.276, latest 2.1.280.

## Model review

## Skill-Watch Review — 2026-09-23

**Upstream moves**
- **mattpocock/skills** (74ca5fe0→c55ee460): Just one commit — reworded a PR template for readability. No hooks, scripts, or network calls added. **Recommend: skip update**, nothing functional changed.
- **impeccable** (f2049c2b→e0881d2d): GitHub's compare page failed to load twice ("taking too long to generate"). **Could not verify this item — try again tomorrow.**

**Registered but missing**
- **skill-router-lib**: Confirmed — `~/.claude/skills/skill-selector/scripts/vendor/` doesn't exist at all. **Recommend: either vendor the file in from upstream or remove the registration**, since right now it's a dangling reference.
- **superpowers:requesting-code-review** and **superpowers:verification-before-completion**: confirmed these have no SKILL.md anywhere under `~/.claude/skills` — they really are name-only, never installed. **Recommend: drop them from the roster** rather than keep flagging as "never invoked."

**Package version**
- **reticle-verify**: `@reticlehq/server` jumped 2.14.0→3.1.0 — a major version bump, released Sept 18. This lines up with the reticle watchlist item below. **Recommend: hold off updating until someone reads the v3 migration notes** — major bumps usually mean breaking changes.

**Claude Code release (2.1.276→2.1.280)**
- 2.1.277 added native AGENTS.md support, skill/plugin sync from claude.ai, and proxy header config.
- 2.1.278 changed auto-mode classifier billing (server-side by default now).
- 2.1.280 makes Opus 5.5 default (1M context), plus fixes to skill management in `~/.claude/skills/`, MCP description limits, and mouse/keyboard input bugs.
- Grepped skills for overlap: nothing installed does the job these releases now do natively — no retirement candidates found this round. **Recommend: `skill_watch.py pin claude-code`** now that it's been read and checked.

**Watchlists**
- **caliper** (6b442511→2ffa4832): CI/test-coverage and Windows env-var fixes, v0.12.2 release. Maintenance only. **No full review needed yet.**
- **Chisle** (47b7dd71→2003a4db): New hooks config for suppressing rule sections by output style, v3.5.0. **Decline stands** — still don't install its hooks.
- **chrisbanes/skills** (58232621→2b8072d7): Version-process changes plus a real feature — "to-plan" now emits detailed execution recipes, and subagent selection got more portable. **Worth a light look** as an Android candidate.
- **reticle** (aaf68d2e→12d18dd4): ~15 fixes plus the v3.1.0 npm release (matches reticle-verify flag above) — browser/session fixes, new routing-model doc. **Recommend: review before bumping reticle-verify to 3.x.**

