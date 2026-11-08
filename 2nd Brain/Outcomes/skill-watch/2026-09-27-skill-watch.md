---
type: outcome
created: 2026-09-27
source: skill-watch
---

# Skill watch — 2026-09-27

**Result:** 15 item(s) need review, 0 check(s) could not run.

## Needs review

- never-invoked skills grew: 411 -> 415 (retire queue is Phill's call)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> 9d715cc4 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...9d715cc4f556)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.3.0
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- gstack: upstream moved b9706f36 -> 2a113ae7 (https://github.com/garrytan/gstack/compare/b9706f3635b6...2a113ae7e623)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.283 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (a63808a6 -> d82fdafc) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (2003a4db -> deac5e4d) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (749793b2 -> 359126d6) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (8afe7443 -> d855606d) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 13713 | 3428 |

## Usage (Claude Code's /skill-doctor, this machine)

- **415 of 496 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify, playwright-cli, supabase-postgres-best-practices
- 24 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 141.1m | 170 |
| pr-release-gate | 120.7m | 87 |
| session-handoff | 55.2m | 393 |
| new-feature | 10.6m | 3 |
| ci-quality-parity | 10.2m | 13 |
| merge-gate | 3.8m | 12 |
| skill-watch | 3.5m | 2 |
| gs-freeze | 1.4m | 1 |
| adversarial-review | - | 0 |
| afk-agent | - | 0 |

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
| gstack | git | b9706f36 | 2a113ae7 |

Claude Code: installed 2.1.283, latest 2.1.283.

## Model review

Couldn't reach `~/.claude/skills` on disk from this sandbox, so local checks (grep counts, file existence) aren't verified this run — flagging that gap below. Here's the review from what I could fetch:

**Never-invoked skills (411→415, +29 arkcli-*)**
- More skills sit unused. The new ones are all `arkcli-*` tools, probably one big install.
- Recommendation: Don't retire anything — that's Phill's call. Just keep them on the watch list.

**Missing/not installed**
- `skill-router-lib`, `playwright-cli-npm`, `playwright-mcp`, and `gstack` (quarantine copy) are registered but not on disk.
- Recommendation: No action from me (read-only). Phill should confirm if these were meant to be installed or removed from the registry.

**Upstream moved**
- **mattpocock**: 1 file changed — just reworded a PR template. No hooks/scripts/network calls. Low risk, safe to update whenever.
- **impeccable**: Compare page failed to load (GitHub timeout), so I can't confirm details. Recommend retrying tomorrow before updating.
- **gstack**: Big update — 356 files, 5 commits. Adds cookie-import safety, plugin-discovery hardening, CI changes, and Windows/macOS fixes. No obvious malicious hooks, but it's a large change. Recommendation: worth a real review before copying in, don't rubber-stamp it.

**reticle-verify**: server bump 2.14.0 → 3.3.0 (major version jump). Recommend checking reticle's own changelog for breaking changes before updating.

**Claude Code 2.1.283**: Adds gateway/model-blocking settings, MCP tool-output improvements, and a new `/doctor prompt-audit` command that audits CLAUDE.md/skills/agents for stale prompting patterns. That audit feature could replace any skill doing prompt-linting duty — I couldn't grep locally to name one, so Phill should check for a "prompt-audit"-style skill by hand. Recommendation: run `skill_watch.py pin claude-code` since notes are read and no clear full replacement found.

**Watchlist**
- **caliper**: internal refactor only (renamed classes/files, dropped an unused install extra). No new network calls. Not worth a full review beyond what's already in progress.
- **Chisle**: only a naming-change commit. Already declined for hooks — nothing new to reconsider.
- **chrisbanes/skills**: one commit, "avoid automatic live evals for routine tasks." Small, low-risk — light look, not a full review.
- **reticle**: compare page failed to load, couldn't assess. Recommend re-check next run since it's upstream of reticle-verify's pending update.

**Note**: Local filesystem checks (arkcli grep, path existence) couldn't run this session — treat those items as unverified until re-run.

