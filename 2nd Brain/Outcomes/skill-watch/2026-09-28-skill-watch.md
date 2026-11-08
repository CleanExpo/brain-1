---
type: outcome
created: 2026-09-28
source: skill-watch
---

# Skill watch — 2026-09-28

**Result:** 11 item(s) need review, 0 check(s) could not run.

## Needs review

- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> 9d715cc4 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...9d715cc4f556)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.3.0
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- gstack: upstream moved b9706f36 -> 01593aa6 (https://github.com/garrytan/gstack/compare/b9706f3635b6...01593aa67c94)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.283 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/JayPokale/Chisle has new commits (deac5e4d -> 0c21d856) — declined 17/09/2026: do not install its hooks

## Context budget

- **49,995 tokens** of skill listing load into every session (375 skills; Claude Code's estimate).
- 33 SKILL.md files are over the 200-line soft cap.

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
| arkcli-chat | 320 |
| brand-video | 320 |

| Biggest when used | tokens |
|---|---|
| graphify | 13,000 |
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
| ~/.claude/CLAUDE.md | 22844 | 5711 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 6907 | 1726 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 14495 | 3623 |

## Usage (Claude Code's /skill-doctor, this machine)

- **415 of 496 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify, playwright-cli, supabase-postgres-best-practices
- 24 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 155.2m | 178 |
| pr-release-gate | 114.4m | 90 |
| session-handoff | 65.1m | 403 |
| new-feature | 10.6m | 3 |
| ci-quality-parity | 10.2m | 13 |
| merge-gate | 9.1m | 13 |
| skill-watch | 3.5m | 2 |
| anthropic-skills:chrome-browser | 1.8m | 0 |
| chrome-browser | 1.8m | 4 |
| gs-freeze | 1.4m | 1 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | c55ee460 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | c2454e69 |
| swiftui-iphone-duo | git | c2454e69 | c2454e69 |
| impeccable | git | f2049c2b | 9d715cc4 |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.3.0 |
| playwright-cli | git | 74354ecc | 74354ecc |
| playwright-cli-npm | npm | 0.1.21 | 0.1.21 |
| playwright-mcp | npm | 0.0.82 | 0.0.82 |
| archify | git | 9e35d2b0 | 9e35d2b0 |
| gstack | git | b9706f36 | 01593aa6 |

Claude Code: installed 2.1.283, latest 2.1.283.

## Model review

Local `~/.claude/skills` isn't reachable from this sandbox, so I couldn't grep installed skills directly — noting that where it matters below. Here's the review:

**29 arkcli skills never invoked**
- These look like a full CLI toolset installed but unused. Recommend: archive/remove the ones Phill doesn't use, keep only the 2-3 he actually needs. Can't confirm usage without local access — flag for Phill to prune manually.

**mattpocock skills (74ca5fe0 → c55ee460)**
- Just one file changed: reworded the PR body template for readability. No new scripts, hooks, or network calls. Safe, low-value update — okay to update whenever, not urgent.

**skill-router-lib — registered but missing file**
- The lib file it points to isn't on disk. This is broken, not just outdated. Recommend: reinstall it or remove the registration so nothing silently fails.

**impeccable (f2049c2b → 9d715cc4)**
- Compare page too huge to render (1,025 commits, 4,173 files) — likely comparing against a stale/wrong base ref, not a real diff size. Can't verify safety from this. Recommend: don't blind-update; re-check the correct upstream tag before touching it.

**reticle-verify (@reticlehq/server 2.14.0 → 3.3.0)**
- Real fixes: safer temp-file writes for its "intent ledger," a dependency bug fix for pnpm/Yarn PnP, and a package-manager detection fix. No signs of new hooks or network calls added. Recommend: yes, update — these are real reliability/security fixes.

**playwright-cli-npm & playwright-mcp — both registered but not installed**
- Two more broken registrations pointing at nothing. Recommend: remove the registrations or reinstall — as-is they're dead entries.

**gstack (b9706f36 → 01593aa6)**
- 461 files, 6 commits: adds secret-scanning on rendered output, safer cookie import handling, a zsh compatibility fix, and faster tests. No obviously new hooks beyond existing scanning features. Recommend: worth updating — real security hardening — but do it deliberately since it's a big diff.
- Separate flag: an old gstack copy is sitting quarantined and was never loaded. Recommend: leave it quarantined, don't load it.

**Claude Code 2.1.283**
- Adds: gateway request-id headers, model-pinning/denylist settings, richer OTEL tool output, and a new `/doctor prompt-audit` command that audits CLAUDE.md/skills/agents for outdated prompting patterns. Couldn't grep local skills to name exact retirement candidates, but any skill whose job is "audit our prompts for old patterns" is now redundant. Phill should run `skill_watch.py pin claude-code` himself since I can't execute it here.

**Chisle watchlist (deac5e4d → 0c21d856)**
- Just one doc-link commit, no code/hook changes. Not worth a full review. Keep declined status as-is.

