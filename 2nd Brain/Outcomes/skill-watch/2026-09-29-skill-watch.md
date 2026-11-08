---
type: outcome
created: 2026-09-29
source: skill-watch
---

# Skill watch — 2026-09-29

**Result:** 17 item(s) need review, 0 check(s) could not run.

## Needs review

- never-invoked skills grew: 415 -> 417 (retire queue is Phill's call)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> 114ea1d3 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...114ea1d3838f)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.3.0
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 0e4949f9 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...0e4949f910a8)
- gstack: upstream moved b9706f36 -> d2a0bbcf (https://github.com/garrytan/gstack/compare/b9706f3635b6...d2a0bbcf4c11)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.283 installed, 2.1.284 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.284 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (d82fdafc -> 40029d00) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/reticlehq/reticle has new commits (d855606d -> f779ec40) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 16524 | 4131 |

## Usage (Claude Code's /skill-doctor, this machine)

- **417 of 498 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify, playwright-cli, vercel:status
- 25 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 175.4m | 181 |
| pr-release-gate | 78.5m | 96 |
| session-handoff | 74.6m | 407 |
| merge-gate | 12.4m | 14 |
| new-feature | 10.6m | 3 |
| ci-quality-parity | 10.2m | 13 |
| skill-watch | 3.5m | 2 |
| anthropic-skills:chrome-browser | 1.8m | 0 |
| chrome-browser | 1.8m | 4 |
| gs-freeze | 1.4m | 1 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | c55ee460 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | 114ea1d3 |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.3.0 |
| playwright-cli | git | 74354ecc | 74354ecc |
| playwright-cli-npm | npm | 0.1.21 | 0.1.21 |
| playwright-mcp | npm | 0.0.82 | 0.0.82 |
| archify | git | 9e35d2b0 | 0e4949f9 |
| gstack | git | b9706f36 | d2a0bbcf |

Claude Code: installed 2.1.283, latest 2.1.284.

## Model review

Couldn't access `~/.claude/skills` this run — every path attempt timed out or wasn't found in this sandbox, so I can't grep for skills replaced by 2.1.284 or verify the missing vendor files directly. Everything else below is from the upstream sources.

**Never-invoked skills (415→417, 29 arkcli/etc. never used)**
Just a count, not urgent. Recommend: no action — leave on the retire queue for Phill to decide.

**mattpocock (74ca5fe0→c55ee460)**: 1 commit, just reworded a PR body template. No hooks/scripts/network. Recommend: skip, cosmetic only.

**swiftui-liquid-glass / swiftui-iphone-duo (c2454e69→69f95747)**: 2 commits, tells devs not to nest SF Symbols inside Liquid Glass buttons (avoids doubled icons). No hooks/network. Recommend: safe small update, worth copying in.

**impeccable (f2049c2b→114ea1d3)**: GitHub's diff view failed and showed whole-repo stats (1,026 commits, 4,173 files), not the real diff — unreliable. Recommend: can't verify, retry tomorrow.

**archify (9e35d2b0→0e4949f9)**: Same GitHub diff-timeout problem (569 commits shown, clearly whole-repo, not the real diff). Recommend: can't verify, retry tomorrow.

**reticle-verify**: `@reticlehq/server` 2.14.0→3.3.0 is a major version jump, likely breaking changes. Recommend: hold, read the package changelog before updating.

**skill-router-lib / playwright-cli-npm / playwright-mcp**: all "registered but not installed." These are broken entries right now — nothing to update, they're just not there. Recommend: Phill should either install them or remove the registration.

**gstack (b9706f36→d2a0bbcf)**: Real changelog found — 7 releases adding browser cookie import (Windows DPAPI decrypt, Opera support), secret scanning on page ingestion, and hardened plugin discovery. This touches credentials, so it's higher risk. Recommend: review by hand before copying in, don't auto-update.
Separately, the quarantined gstack vendor copy has never loaded, so it's not a current risk. Recommend: leave it quarantined.

**Claude Code 2.1.284**: Adds Sonnet 5.5 as default (1M context), a smarter auto-mode prompt, and dollar-amount usage display. Since I couldn't read the skills folder, I can't name which skills this replaces. Recommend: Phill manually check for any "usage tracking" or "cost display" skills before running `skill_watch.py pin claude-code`.

**Watchlist – caliper**: 4 real commits (judge defaults, skill-activation reporting, reproducibility). Recommend: worth the full review already in progress.

**Watchlist – reticle**: 10 commits, mostly accessibility fixes plus dependency bumps. Recommend: worth a quick look, especially since reticle-verify itself has a pending major bump.

