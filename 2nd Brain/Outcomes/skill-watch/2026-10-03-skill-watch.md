---
type: outcome
created: 2026-10-03
source: skill-watch
---

# Skill watch — 2026-10-03

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 19584 bytes, over the 17100 target (needs Phill-approved compaction)
- 27 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> d81f3a18 (https://github.com/mattpocock/skills/compare/74ca5fe07745...d81f3a183412)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> 508d7e89 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...508d7e8955de)
- agent-browser: agent-browser 0.38.1 -> 0.38.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.5.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> d5a1333d (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...d5a1333d7447)
- gstack: upstream moved b9706f36 -> f30b7b78 (https://github.com/garrytan/gstack/compare/b9706f3635b6...f30b7b788a21)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.287 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (c2f222b5 -> 3678b72a) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (41e7cef3 -> 868464c8) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (21406b5e -> 50e0a0a3) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (0f54c508 -> 4a6317f9) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 19584 | 4896 |

## Usage (Claude Code's /skill-doctor, this machine)

- **416 of 498 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 27 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, graphify
- 24 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 159.4m | 194 |
| plaud-shared | 120.8m | 2 |
| pr-release-gate | 81m | 107 |
| session-handoff | 54.9m | 422 |
| engineering-requirements | 21.6m | 4 |
| spm | 16.2m | 37 |
| merge-gate | 15.4m | 15 |
| anthropic-skills:chrome-browser | 1.8m | 0 |
| chrome-browser | 1.8m | 4 |
| anthropic-skills:computer-use | 1.1m | 1 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | d81f3a18 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | 508d7e89 |
| agent-browser | npm | 0.38.1 | 0.38.2 |
| reticle-verify | npm | 2.14.0 | 3.5.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | d5a1333d |
| gstack | git | b9706f36 | f30b7b78 |

Claude Code: installed 2.1.287, latest 2.1.287.

## Model review

**Skill-watch review, 2026-10-03.** Nothing was changed. GitHub would not render several of the compare pages, so those items say so.

**Upstream moved**
- **mattpocock:** The compare page failed. It shows 22 commits and 61 files. I can't tell about hooks or scripts. **No update.** Review it by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** One small text fix. It tells you not to use `.circle` or `.square` SF Symbols inside Liquid Glass buttons. It adds no hooks, scripts or network calls. **Yes, update both.** The risk is low. Copy from upstream, then `pin`.
- **impeccable:** The compare page failed, so I can't see the changes. **No update.** Wait until it can be read.
- **playwright-cli and playwright-cli-npm (0.1.22):** This is a bug-fix release.
  - `run-code` scripts can now use `fetch`, timers and `crypto`. That is new network ability inside scripts.
  - It also adds a `find --filename` option.
  - It limits skill approval to Playwright commands only.
  - **Yes, update.** The fixes help, but read the `fetch` change first.
- **playwright-cli-npm and playwright-mcp:** Both are registered but not installed. **No action.** Remove the registration if you don't want them.
- **playwright-mcp 0.0.83:** I did not read its changes. **No update** until it is installed.
- **archify:** The compare page failed. It shows 596 commits and 546 files, which is too big to trust blind. **No update.** Review it by hand.
- **gstack:** There are 15 commits and 1,618 files.
  - It is mostly refactoring and test cleanup.
  - It adds cookie import for the browser.
  - It adds secret scanning for memory ingest.
  - The summary reported no new hooks.
  - The copy it points to is a quarantine path that is never loaded, so this flag has no effect on you. **No update.** It's too big and the copy isn't live.
- **agent-browser 0.38.2:** I did not fetch its notes. It is a patch bump. **Yes, update,** after a quick look at the changelog.
- **reticle-verify:** The upstream repo is at v3.5.0. The commits are bug fixes plus three new verify skills. No breaking changes were reported, though the jump from 2.14 to 3.5 is big. **No update yet.** Test it in a safe place first.
- **skill-router-lib:** The file `lib.mjs` is missing. **Recommend:** check whether skill-selector breaks without it. Reinstall it or remove the registration.

**Claude Code 2.1.287**
- I could only get a rough summary of the release notes, so treat this list as unverified.
- It seems to include native `/loop`, `/schedule`, `/ultrareview`, `/autofix-pr` and plan mode.
- The named skills below are **retirement candidates only**. Check each one before retiring it.
  - **Loops:** `deep-loop`, `agentic-loop`.
  - **Review:** `agentic-review`.
  - **Gstack plan-review skills:** `gs-plan-ceo-review`, `gs-plan-eng-review`.
- **Recommend:** read the full notes, then run `skill_watch.py pin claude-code`.

**Never-invoked arkcli skills (27)**
- **Recommend:** shorten their listing text. If you don't use ArkCLI, hide them or retire them.
- I did not measure which skills grew.

**Watchlist**
- **caliper:** Two small commits that fix timeout handling and tidy the output. Nothing new. **Skip.** Your review is still in progress.
- **Chisle:** You already declined it. **Skip.** Don't install its hooks.
- **chrisbanes/skills:** The compare page failed. The visible commit titles were about version bumps and scheduling, not Android. **Skip for now.**
- **reticle:** This is the upstream of reticle-verify. See that item above.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

