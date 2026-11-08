---
type: outcome
created: 2026-09-19
source: skill-watch
---

# Skill watch — 2026-09-19

**Result:** 9 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 24691 bytes, over the 17100 target (needs Phill-approved compaction)
- 45 fully-listed skill(s) never invoked: dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> f2c70518 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...f2c705185384)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.1.0
- Claude Code 2.1.276 installed, 2.1.277 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.277 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/reticlehq/reticle has new commits (3a7785dd -> 6fa9d8cb) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 24691 | 6172 |

## Usage (Claude Code's /skill-doctor, this machine)

- **335 of 413 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 45 fully-listed skills never invoked (name-only candidates): dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:microfrontends, vercel:next-cache-components, vercel:next-forge, vercel:next-upgrade, vercel:nextjs, vercel:react-best-practices, vercel:routing-middleware, vercel:runtime-cache, vercel:shadcn, vercel:status, vercel:turbopack, vercel:vercel-agent, vercel:vercel-cli, vercel:vercel-connect, vercel:vercel-firewall, vercel:vercel-functions, vercel:vercel-sandbox, vercel:vercel-services, vercel:vercel-storage, video-use
- 15 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| session-handoff | 57.1m | 378 |
| pr-release-gate | 49.9m | 79 |
| nexus-research | 39.6m | 2 |
| resume-from-handoff | 31.9m | 160 |
| grill-me | 25.3m | 17 |
| new-feature | 24.4m | 2 |
| curator-scheduled-tasks | 13.4m | 1 |
| mobbin-ui-patterns | 8.3m | 2 |
| merge-gate | 7.2m | 11 |
| wiki-ingest | 6.7m | 8 |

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

Claude Code: installed 2.1.276, latest 2.1.277.

## Model review

Good, that confirms local-only HTTP to the daemon (no external calls). I have enough to write the report.

## Skill-watch review — 2026-09-19

**mattpocock skills (74ca5fe0 → c55ee460)**
- One commit: reformatted the PR body template for easier scanning. No hooks, scripts, or network calls added.
- **Update: yes.** Low risk, docs-only. Manual copy + `skill_watch.py pin mattpocock` is safe.

**impeccable (f2049c2b → f2c70518)**
- This is **1,015 commits** of upstream work (comp-fidelity gates, font-matching, hero/responsive checks) — too large to read line-by-line here.
- Our copy is already a hand-adapted fork (not a straight vendor copy), so any update needs a manual merge, not a blind overwrite.
- **Update: not now.** Too big for an unattended check. Recommend Phill schedule a real review session before touching this one.

**reticle-verify — @reticlehq/server (2.14.0 → 3.1.0)**
- v3.1.0 changed the default tool surface, onboarding flow, and added Windows support; plus build/benchmark fixes. No new network calls — server still talks over local HTTP like today.
- **Update: hold.** Our skill hardcodes `2.14.0` and depends on specific flow-file behavior ("unadvertised tools" workaround). A major version bump changing the "default tool surface" could break that. Needs a manual bump + self-test rerun before pinning, not an auto-update.

**Watchlist: reticlehq/reticle (3a7785dd → 6fa9d8cb)**
- Same v3.1.0 release as above, plus docs about a future routing feature. This is the trigger for the reticle-verify flag — nothing extra worth a separate deep review right now.

**Claude Code 2.1.277 (last reviewed 2.1.274)**
- 2.1.275: send-now (ctrl+enter), skills/plugins sync from claude.ai, marketplace selection during plugin install.
- 2.1.276: hotfix for a proxy/gateway request bug.
- 2.1.277: **AGENTS.md now supported natively** alongside CLAUDE.md, plus stability/MCP fixes.
- I grepped all skills for AGENTS.md, memory-warning, and marketplace/plugin-sync behavior: nothing in this estate reimplements what these releases now do natively. **No retirement candidates found.** Recommend `skill_watch.py pin claude-code` once Phill confirms.

**45 never-invoked skills**
- Can't tell "unused" from "not yet needed" without Phill's input. Recommend he skim the name-only list and archive any that are clearly obsolete; not something to auto-prune.

**skill-router-lib**
- Registered in external-skills.json but the vendored file is missing at `~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs`. Anything depending on it will fail. **Action: reinstall the vendored copy from the pinned SHA** (4d999f89…), then re-pin if unchanged.

No other items required action; nothing here needs Phill to answer a question right now beyond the two "hold for manual review" items (impeccable, reticle-verify) and the missing vendor file.

