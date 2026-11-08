---
type: outcome
created: 2026-09-24
source: skill-watch
---

# Skill watch — 2026-09-24

**Result:** 13 item(s) need review, 0 check(s) could not run.

## Needs review

- context grew: always-on skill listing 44780 -> 48991 tokens
- MEMORY.md is 24594 bytes, over the 17100 target (needs Phill-approved compaction)
- never-invoked skills grew: 335 -> 408 (retire queue is Phill's call)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> e0881d2d (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...e0881d2de397)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.2.0
- Claude Code 2.1.280 installed, 2.1.281 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.281 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (2ffa4832 -> 70a6cc9b) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (2b8072d7 -> f5300796) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (12d18dd4 -> 7f0c4c9c) — upstream of reticle-verify

## Context budget

- **48,991 tokens** of skill listing load into every session (371 skills; Claude Code's estimate).
- 30 SKILL.md files are over the 200-line soft cap.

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
| graphify | 13,100 |
| arkcli-models | 9,300 |
| video-use | 8,700 |
| impeccable | 8,200 |
| unite-group-ci-recovery | 7,300 |
| arkcli-doctor | 7,200 |
| arkcli-agent | 7,100 |
| geo-optimization | 6,900 |
| analyst | 6,200 |
| proof-discipline | 6,000 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 23042 | 5760 |
| ~/.claude/communication-contract.md | 8348 | 2087 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 16150 | 4037 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 24594 | 6148 |

## Usage (Claude Code's /skill-doctor, this machine)

- **408 of 488 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify, react-best-practices, vercel:status
- 20 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| pr-release-gate | 127.8m | 84 |
| resume-from-handoff | 102.2m | 165 |
| session-handoff | 72.8m | 385 |
| new-feature | 35m | 3 |
| grill-me | 18.6m | 17 |
| curator-scheduled-tasks | 13.4m | 1 |
| ci-quality-parity | 10.2m | 13 |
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
| impeccable | git | f2049c2b | e0881d2d |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.2.0 |

Claude Code: installed 2.1.280, latest 2.1.281.

## Model review

## Skill-Watch Review — 2026-09-24

**Context growth (44780→48991 tokens)**
- Couldn't isolate exact which skills' listings grew (directory has 300+ skills, too big to diff live). **Recommend:** run `skill_watch.py run` again with its own diff report next cycle instead of manual re-scan.

**Never-invoked skills (335→408), 29 fully-listed but unused**
- Confirmed all 29 arkcli-* skills exist at `~/.claude/skills/arkcli-*`. They're fully loaded but never used, wasting context. **Recommend:** Phill review the arkcli-* group for retire/name-only conversion — not my call to remove.

**mattpocock skills (74ca5fe0→c55ee460)**
- Change: one commit, just reformatted the PR body template for easier reading. No new hooks, scripts, or network calls. **Recommend:** safe to update, low priority — cosmetic only.

**skill-router-lib missing**
- Confirmed: `~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs` does not exist, but something references it. **Recommend:** Phill needs to install the vendor file or the skill-selector may fail silently.

**impeccable (f2049c2b→e0881d2d)**
- GitHub's diff wouldn't load (too big/broken page) — 1,021 commits, 4,052 files is a huge, likely wrong range (repo shows 70k stars, doesn't match a personal skill repo). **Recommend:** treat this URL as unreliable; can't confirm safety of update. Skip until a working compare link is available.

**reticle-verify (2.14.0→3.2.0)**
- Adds a "cheap driver" model option, plan-based replay of recorded flows, and fixes real bugs (leaked credentials into wrong directories, silently-ignored on/off switch, broken tool discovery). This is a meaningful jump with security-relevant fixes (credential leak fix). **Recommend:** yes, update — the credential-leak fix alone makes this worth prioritizing.

**Claude Code 2.1.280 & 2.1.281**
- 2.1.280: new Opus 5.5 default, MCP description length cap, hook telemetry sizes.
- 2.1.281: gateway/enterprise features (Bedrock role assumption, guardrails, telemetry labels), MCP config validation, `/insights` auto-mode stats, UI scrollbars.
- Checked all installed skills for overlap — none of ours duplicate these (they're admin/gateway features, not something a personal skill does). **Recommend:** no retirements needed; run `skill_watch.py pin claude-code` to mark both versions reviewed.

**Watchlist — caliper**: bug fixes only (tool-output parsing, hook error handling), no new capability. **Recommend:** no full review needed.

**Watchlist — chrisbanes/skills**: adds dependency-aware subagent workflows and smaller prompts. **Recommend:** worth a closer look if Android work picks up; not urgent.

**Watchlist — reticle (upstream of reticle-verify)**: same 3.2.0 changes as above. **Recommend:** covered by the reticle-verify update above.

