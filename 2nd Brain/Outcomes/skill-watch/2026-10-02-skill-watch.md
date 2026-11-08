---
type: outcome
created: 2026-10-02
source: skill-watch
---

# Skill watch — 2026-10-02

**Result:** 23 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 17948 bytes, over the 17100 target (needs Phill-approved compaction)
- never-invoked skills grew: 368 -> 417 (retire queue is Phill's call)
- 29 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> d81f3a18 (https://github.com/mattpocock/skills/compare/74ca5fe07745...d81f3a183412)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> 14dafe9c (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...14dafe9c8c21)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.4.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> d5a1333d (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...d5a1333d7447)
- gstack: upstream moved b9706f36 -> df89475b (https://github.com/garrytan/gstack/compare/b9706f3635b6...df89475b1713)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.284 installed, 2.1.287 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.287 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (ff72f22b -> c2f222b5) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (0c21d856 -> 41e7cef3) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (ca44bf79 -> 21406b5e) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (c51831aa -> 0f54c508) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17948 | 4487 |

## Usage (Claude Code's /skill-doctor, this machine)

- **417 of 498 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify, playwright-cli, vercel:status
- 25 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 149.2m | 184 |
| session-handoff | 48.5m | 412 |
| pr-release-gate | 43.5m | 102 |
| merge-gate | 12.4m | 14 |
| spm | 10.1m | 35 |
| anthropic-skills:chrome-browser | 1.8m | 0 |
| chrome-browser | 1.8m | 4 |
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
| impeccable | git | f2049c2b | 14dafe9c |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.4.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | d5a1333d |
| gstack | git | b9706f36 | df89475b |

Claude Code: installed 2.1.284, latest 2.1.287.

## Model review

Skill-watch review, 2026-10-02. Nothing was changed.

**Upstream moves**
- **mattpocock:** GitHub wouldn't render the diff. It says 22 commits and 61 files changed. I can't tell if hooks were added. **Don't update.** Check it by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** 2 small commits (4 files). They say not to use `.circle` or `.square` symbols inside Liquid Glass buttons. I saw no hooks, scripts or network calls. **Update, low risk.** Copy both, then `pin`.
- **impeccable:** The diff is too big to load (1,046 commits, 4,209 files). **Don't update.** Review it locally with `git diff`.
- **playwright-cli:** This is v0.1.22, a bug-fix release. `run-code` gets `fetch` and timers. The bundled skill now pre-approves only Playwright commands, which is safer. **Update: yes.**
- **playwright-cli-npm** (0.1.21 → 0.1.22) and **playwright-mcp** (0.0.82 → 0.0.83): They are registered but not installed. **Do nothing** unless you want them. They overlap with playwright-cli.
- **archify:** The diff is too big to load (596 commits, 546 files). **Don't update** until it's reviewed locally.
- **gstack:** 13 commits and 1,440 files. It adds `bin/gstack-state-root.sh`, reworks the cookie import and adds Windows browser support. The copy is quarantined and never loaded. **Don't update.** Cookie handling needs a careful look first.
- **reticle-verify** (server 2.14 → 3.4): The 8 newest commits are bug fixes. I saw no breaking changes and no new hooks or network calls. I only saw the newest commits, not the whole 2.14 → 3.4 jump. **Hold** until the 3.0 release notes are read.
- **skill-router-lib:** It's registered but missing at `skill-selector/scripts/vendor/skill-router/lib.mjs`. **Check** whether skill-selector breaks without it.

**Claude Code 2.1.287**
- The new items are Mods, a built-in "You Should Know" side agent, `/doctor prompt-audit` (2.1.283), and plugin configure.
- Possible overlap, which I did not confirm by reading the files:
  - **skill-authoring-standard** and **dead-checks** may overlap with `/doctor prompt-audit`.
  - **verify**, **claim-verifier** and **proof-discipline** may overlap with "You Should Know."
- These are retirement candidates, not deletions. **Re-test them, then run `skill_watch.py pin claude-code`.**
- The changelog summary covered 2.1.275 to 2.1.287, so I did not check the release notes for the earlier 2.1.274 → 2.1.275 gap.

**Context growth**
- Never-invoked skills went from 368 to 417.
- The 29 name-only candidates include the `arkcli-*` family, which looks like one bundle.
- **Shorten the listing text** for those first, or retire the whole bundle as one decision. That decision is Phill's.
- I could not tell which skills grew. No per-skill size data was available.

**Watchlist**
- **caliper:** Only a v0.16.0 version bump. **Not worth a new review.**
- **Chisle:** Declined on 17/09. **Ignore.**
- **chrisbanes/skills:** One commit about GitHub Projects (a Todo column, with Backlog read-only). It has 28 files. **Worth a look** only if you want Android skills.
- **reticle:** It's the upstream of reticle-verify. See the reticle-verify item above.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

