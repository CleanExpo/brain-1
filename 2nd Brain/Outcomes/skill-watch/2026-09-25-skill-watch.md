---
type: outcome
created: 2026-09-25
source: skill-watch
---

# Skill watch — 2026-09-25

**Result:** 17 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 48991 -> 49995 tokens
- never-invoked skills grew: 408 -> 411 (retire queue is Phill's call)
- 27 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> edb9c7fb (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...edb9c7fbcba1)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.2.0
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- gstack: upstream moved b9706f36 -> 06ed920a (https://github.com/garrytan/gstack/compare/b9706f3635b6...06ed920a9748)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.280 installed, 2.1.282 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.282 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (70a6cc9b -> 8d5c1ebf) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (f5300796 -> 3e966eca) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (7f0c4c9c -> 39cc34a8) — upstream of reticle-verify
- watchlist: https://github.com/anthropics/skills has new commits (34040c9c -> 33375500) — official skills; a new official skill can make one of ours redundant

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 12933 | 3233 |

## Usage (Claude Code's /skill-doctor, this machine)

- **411 of 492 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 27 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify
- 20 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| pr-release-gate | 118.3m | 84 |
| resume-from-handoff | 92.3m | 165 |
| session-handoff | 64.9m | 386 |
| new-feature | 21.9m | 3 |
| grill-me | 15.1m | 17 |
| ci-quality-parity | 10.2m | 13 |
| skill-watch | 10m | 2 |
| merge-gate | 7.2m | 11 |
| gs-freeze | 1.4m | 1 |
| adversarial-review | - | 0 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | c55ee460 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | c2454e69 |
| swiftui-iphone-duo | git | c2454e69 | c2454e69 |
| impeccable | git | f2049c2b | edb9c7fb |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.2.0 |
| playwright-cli | git | 74354ecc | 74354ecc |
| playwright-cli-npm | npm | 0.1.21 | 0.1.21 |
| playwright-mcp | npm | 0.0.82 | 0.0.82 |
| archify | git | 9e35d2b0 | 9e35d2b0 |
| gstack | git | b9706f36 | 06ed920a |

Claude Code: installed 2.1.280, latest 2.1.282.

## Model review

Couldn't reach `~/.claude/skills` in this environment (the sandbox has no real `/Users/phill` path), so anything needing a local file check is marked "unverified" below.

**Context grew (48991 → 49995 tokens)**
- Can't see which skill listings got longer (no local access). Recommend: run `skill_watch.py run` again on Phill's real machine to get the per-skill token diff, then shorten the top 2-3 growers' descriptions.

**Never-invoked skills (408 → 411) + 27 arkcli/misc never used**
- This needs local grep to confirm — couldn't check. Recommendation: leave retirement to Phill as noted; just keep the list growing on his radar.

**mattpocock (74ca5fe0 → c55ee460)**
- Just one commit: reworded a PR body template so it's easier to scan. No new scripts, hooks, or network calls. **Update: no need**, it's a wording tweak only.

**impeccable (f2049c2b → edb9c7fb)**
- GitHub's compare page failed to load / timed out, so I can't confirm contents. **Update: hold off** until the diff can actually be reviewed.

**skill-router-lib** — registered but `lib.mjs` missing on disk. Broken reference. Recommend Phill either reinstall the file or unregister it.

**reticle-verify (@reticlehq/server 2.14.0 → 3.2.0)**
- Upstream reticle repo had 10 commits / 83 files: bug fixes (snapshot handling, CLI validation, session-ending logic), some refactors, and a new "event ledger" monitoring feature. No obvious breaking hooks. **Update: yes**, looks like a safe bug-fix-heavy bump — worth testing before pinning.

**playwright-cli-npm, playwright-mcp** — both registered but not installed. Two dead entries. Recommend Phill remove the registration or reinstall.

**gstack (b9706f36 → 06ed920a)**
- Big update: 177 files, adds a "shared-code extraction audit" feature and new review/eval tooling. No explicit new network calls found, but it's a large change. Also flagged: a stale quarantined gstack copy sitting in vendor, never loaded — safe to ignore, it's not active. **Update: review carefully before updating** — too big to rubber-stamp.

**Claude Code 2.1.280 → 2.1.282**
- Mostly UI/stability fixes (Opus 5.5 default, `/artifacts` scrollbars, `/skills` dialog now shows token cost per skill, auto-mode tweaks). **No new built-in tool replaces any of our skills** — nothing to retire. Safe to `skill_watch.py pin claude-code`.

**Watchlist:**
- **caliper**: compare page wouldn't load, so unverified — worth a manual look since it's already mid-review.
- **chrisbanes/skills**: 5 commits, mostly eval/model-version updates, not new Android skills yet — low priority.
- **reticlehq/reticle**: same commits covered above under reticle-verify — already relevant, no separate action.
- **anthropics/skills**: only a doc fix to the claude-api skill, nothing new that replaces our skills — skip.

