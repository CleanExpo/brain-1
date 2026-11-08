---
type: outcome
created: 2026-09-26
source: skill-watch
---

# Skill watch — 2026-09-26

**Result:** 13 item(s) need review, 0 check(s) could not run.

## Needs review

- 27 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> 9d715cc4 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...9d715cc4f556)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.2.0
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- gstack: upstream moved b9706f36 -> 2a113ae7 (https://github.com/garrytan/gstack/compare/b9706f3635b6...2a113ae7e623)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.282 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (8d5c1ebf -> a63808a6) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (3e966eca -> 749793b2) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (39cc34a8 -> 8afe7443) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 13319 | 3329 |

## Usage (Claude Code's /skill-doctor, this machine)

- **411 of 492 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 27 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify
- 20 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 117.5m | 168 |
| pr-release-gate | 115.6m | 85 |
| session-handoff | 51.9m | 391 |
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
| reticle-verify | npm | 2.14.0 | 3.2.0 |
| playwright-cli | git | 74354ecc | 74354ecc |
| playwright-cli-npm | npm | 0.1.21 | 0.1.21 |
| playwright-mcp | npm | 0.0.82 | 0.0.82 |
| archify | git | 9e35d2b0 | 9e35d2b0 |
| gstack | git | b9706f36 | 2a113ae7 |

Claude Code: installed 2.1.282, latest 2.1.282.

## Model review

No local filesystem access in this sandbox, so I couldn't grep `~/.claude/skills` directly — noted below where that matters. Here's the review based on upstream sources:

**Never-invoked skills (27 arkcli-* + others)**
- Zero calls ever = dead weight in context. Recommend pruning listing text for all 27 arkcli-* skills unless Phill has a near-term reason to keep them. Not deleting anything — just flagging for his call.

**mattpocock skills** (74ca5fe0 → c55ee460): Just one commit — reworded a PR body template for readability. No hooks, scripts, or network calls added. **Update: no**, purely cosmetic text, not worth a manual copy+pin cycle.

**skill-router-lib**: Registered but the file isn't on disk at the vendor path. This will break at runtime if invoked. **Recommend Phill re-vendor it** — I can't do the copy myself (read-only).

**impeccable** (f2049c2b → 9d715cc4): GitHub's diff failed to render (couldn't reach full detail). Recommend Phill run `git diff` locally, or retry tomorrow — no verdict possible today.

**reticle-verify** (2.14.0 → 3.2.0): Two major versions jumped. 3.2.0 adds a big new capability — it can now drive your app itself (exploring journeys, auto-saving tests) — plus stricter verification so agents can't fake "it works." Also: open upstream issues report `init --flow` broken, cloud sync broken, and Windows update failing with `spawn EINVAL` on 3.1.0-era installs. **Update: not yet** — wait for those regressions to settle before bumping past 2.14.0.

**playwright-cli-npm** and **playwright-mcp**: Both registered but not installed. Same runtime-break risk as skill-router-lib. Recommend Phill install or de-register.

**gstack** (b9706f36 → 2a113ae7): Big update — 356 files, 5 commits. Adds a code-duplication auditor, makes cookie imports safer/explicit, and hardens plugin discovery for Claude Code plugins (fixes a real bug, issue #2838). Also halves test time. This does touch cookie/browser handling, which is sensitive. **Update: yes**, looks like a genuine bug fix + safety improvement, but Phill should skim the cookie-import change before copying it in. Separately, the quarantined vendor copy at `~/.local/share/gstack-vendor/b9706f36` has never loaded — safe to leave quarantined or have Phill clear it out.

**Claude Code 2.1.282**: Adds `maxProseWidth` setting, telemetry-visibility notices in `/status`/`claude doctor`, and an `allowClaudeInChromeWithManagedMcp` setting. Fixes extended-thinking being dropped on slash commands and a redacted_thinking API error. None of these look like they replace any skill's job (no native subagent routing, no native arkcli-style API tooling) — but I couldn't grep the actual skills folder to double check names. **Recommend Phill run `skill_watch.py pin claude-code`** since nothing here retires a skill.

**Watchlist — caliper** (8d5c1ebf → a63808a6): Real architecture work — unified timeouts, centralized env resolution, user-customization loading by default with an opt-out flag. This directly matters for context-cost/redundancy measurement. **Worth a full review**, especially the "loads user customizations by default" change since that could change what caliper measures.

**Watchlist — chrisbanes/skills**: Only a version bump + subagent-selection guidance doc. **Not urgent**, low-risk doc change.

**Watchlist — reticle**: Housekeeping only (export cleanup, dependency bumps, doc typo fix). **Not worth a full review** yet — matches reticle-verify's low-priority status until 3.2.0 stabilizes.

