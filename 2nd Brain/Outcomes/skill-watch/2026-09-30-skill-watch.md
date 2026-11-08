---
type: outcome
created: 2026-09-30
source: skill-watch
---

# Skill watch — 2026-09-30

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 17731 bytes, over the 17100 target (needs Phill-approved compaction)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> d81f3a18 (https://github.com/mattpocock/skills/compare/74ca5fe07745...d81f3a183412)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> 40f990fa (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...40f990fac1ad)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.3.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 5ca9c123 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...5ca9c1233b82)
- gstack: upstream moved b9706f36 -> 943105f1 (https://github.com/garrytan/gstack/compare/b9706f3635b6...943105f1099c)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.284 installed, 2.1.285 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.285 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (40029d00 -> 12273846) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (359126d6 -> 0e5f971b) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (f779ec40 -> 96a4d7ab) — upstream of reticle-verify
- watchlist: https://github.com/anthropics/skills has new commits (33375500 -> 8a1541c4) — official skills; a new official skill can make one of ours redundant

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17731 | 4432 |

## Usage (Claude Code's /skill-doctor, this machine)

- **368 of 447 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify, playwright-cli, react-best-practices
- 16 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 164.4m | 184 |
| session-handoff | 81.5m | 412 |
| pr-release-gate | 79.8m | 97 |
| merge-gate | 12.4m | 14 |
| skill-watch | 3.5m | 2 |
| chrome-browser | 1.8m | 4 |
| gs-freeze | 1.4m | 1 |
| superpowers:finishing-a-development-branch | 571.7k | 28 |
| adversarial-review | - | 0 |
| afk-agent | - | 0 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | d81f3a18 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | 40f990fa |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.3.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 5ca9c123 |
| gstack | git | b9706f36 | 943105f1 |

Claude Code: installed 2.1.284, latest 2.1.285.

## Model review

**Skill-watch review, 2026-09-30.** I couldn't read `~/.claude/skills` (path missing, and a wider search timed out). Nothing was changed.

**Upstream moved**
- **mattpocock:** GitHub wouldn't load the compare. I can't say what changed. **Recommendation: no update.** Diff it locally first.
- **swiftui-liquid-glass / swiftui-iphone-duo:** One small fix. It says not to use `.circle` or `.square` symbols inside Liquid Glass buttons. No scripts or network calls seen. **Recommendation: yes, update both.** It's low risk. Copy from upstream, then `pin`.
- **impeccable:** The compare is huge (1,028 commits) and wouldn't load. **Recommendation: no update.** Can't vet it. Review locally.
- **archify:** The compare is huge (593 commits) and wouldn't load. **Recommendation: no update.** Same reason.
- **playwright-cli:** Version 0.1.22 is bug fixes. It adds `find --filename`, better dialog handling, and tighter pre-approval limited to Playwright commands. No new hooks seen. **Recommendation: yes, update.** It's safe and safer than before.
- **gstack:** 11 commits, mostly tests, cookie import for Opera, and shell fixes. No new network hooks seen. The quarantine copy is never loaded. **Recommendation: no update.** Nothing we need, and cookie handling deserves care.
- **reticle-verify:** The server jumped from 2.14.0 to 3.3.0. That's a major version, and the compare wouldn't load. **Recommendation: no update.** Read the 3.x release notes first.

**Registered but not installed**
- **playwright-cli-npm, playwright-mcp, skill-router-lib:** The paths are missing. **Recommendation:** decide whether each is still wanted. If not, drop its registration. If so, install it manually. I can't tell from here.

**Claude Code 2.1.285**
- I read the notes for 2.1.275 to 2.1.285. They add a `/doctor prompt-audit` command, `claude plugin configure`, `/mcp reconnect all`, and new models. No new browser, review, or planning feature turned up.
- I couldn't grep our skills, so I can't name any as replaced. **Recommendation:** no retirements. Run `/doctor prompt-audit` on our skills, then `skill_watch.py pin claude-code`.

**Never invoked (29 arkcli-*)**
- **Recommendation:** these are only candidates. Check whether one is still needed. If not, retire the whole family. Shorten the listing text on any you keep.

**Watchlist**
- **caliper:** README edits only. **Not worth a full review** yet. The 17/09 review can carry on.
- **chrisbanes/skills:** Android skills candidate. The changes are about agent setup and backlog handling, not Android content. **Not worth a review.**
- **reticle:** The compare wouldn't load. **Read its 3.x release notes** together with the reticle-verify flag.
- **anthropics/skills:** The `claude-api` skill changed. It now defaults to Opus 5.5 and Sonnet 5.5, and adds eval and cost-tuning flows. **Worth a look** if we have our own claude-api skill. It may now be redundant.

