---
type: outcome
created: 2026-09-20
source: skill-watch
---

# Skill watch — 2026-09-20

**Result:** 10 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 25103 bytes, over the 17100 target (needs Phill-approved compaction)
- 45 fully-listed skill(s) never invoked: dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> f2c70518 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...f2c705185384)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.1.0
- Claude Code 2.1.276 installed, 2.1.278 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.278 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/JayPokale/Chisle has new commits (07c603bc -> 47b7dd71) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/reticlehq/reticle has new commits (6fa9d8cb -> aaf68d2e) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 25103 | 6275 |

## Usage (Claude Code's /skill-doctor, this machine)

- **335 of 413 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 45 fully-listed skills never invoked (name-only candidates): dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:microfrontends, vercel:next-cache-components, vercel:next-forge, vercel:next-upgrade, vercel:nextjs, vercel:react-best-practices, vercel:routing-middleware, vercel:runtime-cache, vercel:shadcn, vercel:status, vercel:turbopack, vercel:vercel-agent, vercel:vercel-cli, vercel:vercel-connect, vercel:vercel-firewall, vercel:vercel-functions, vercel:vercel-sandbox, vercel:vercel-services, vercel:vercel-storage, video-use
- 15 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| session-handoff | 54.6m | 378 |
| nexus-research | 39.6m | 2 |
| pr-release-gate | 36.2m | 79 |
| resume-from-handoff | 30.2m | 160 |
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

Claude Code: installed 2.1.276, latest 2.1.278.

## Model review

## Skill-Watch Review — 2026-09-20

**Never-invoked skills (45)**
- Big group includes supabase*, vercel:*, react-best-practices, superpowers:*, task-completion-gate, dead-checks, graphify.
- These add to what Claude has to read every session, even unused.
- **Recommend:** Phill picks 5–10 he's sure he'll never use and archives them (move out of ~/.claude/skills, don't delete). Keep the rest a bit longer to be safe.

**mattpocock skills (74ca5fe0 → c55ee460)**
- One commit: reworded a PR template for easier reading. No new scripts, hooks, or network calls.
- **Recommend:** Safe to update, but low priority since it's just wording.

**skill-router-lib missing on disk**
- The registry says this file should be at `~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs`, but it isn't there.
- If `skill-selector` depends on it, that skill may currently be broken.
- **Recommend:** Re-copy the file from the pinned commit (4d999f89) and confirm the sha256 still matches `72fc3a01...` before trusting it again.

**impeccable (f2049c2b → f2c70518)**
- GitHub's compare page failed to load and showed an odd 1,015 commits / 4,051 files, which is too big to trust without loading properly (possibly a fork history mismatch on GitHub's side).
- **Recommend:** Don't update yet. Try the compare page again later or check with `git log` locally; don't merge changes into the adapted local copy from an unclear diff.

**reticle-verify (@reticlehq/server 2.14.0 → 3.1.0)**
- Not fetched separately, but reticle's own recent commits (below) mention a v3.1.0 restructuring that broke 40 PRs upstream — a sign v3.1.0 was a rocky release.
- **Recommend:** Hold off upgrading the pin until upstream's own PR/CI mess settles; re-run the gate self-test before pinning if Phill does upgrade.

**Claude Code 2.1.276 → 2.1.278**
- 2.1.278 adds AGENTS.md support (reads it when there's no CLAUDE.md) and a VSCode Memory dialog to view/edit/delete saved memory, plus a free server-side Auto mode classifier.
- Grepped all skills: no installed skill exists purely to work around these gaps — the AGENTS.md hits found were incidental text matches, not real overlap.
- **Recommend:** No retirement candidates this round. Phill should run `skill_watch.py pin claude-code` to mark 2.1.278 reviewed.

**Chisle watchlist (07c603bc → 47b7dd71)**
- New commits add config-only "sections" filtering and output-style detection; no real system/git hooks added, despite the name.
- **Recommend:** Still fine to leave declined; nothing new pushes this toward install.

**reticle watchlist (6fa9d8cb → aaf68d2e)**
- Bug-fix commits: recovering 40 PRs broken by a v3.1.0 restructure, doc clarifications, better port-conflict error message.
- **Recommend:** No full review needed now, but explains the rocky 3.1.0 bump above.

