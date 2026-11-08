---
type: outcome
created: 2026-10-05
source: skill-watch
---

# Skill watch — 2026-10-05

**Result:** 23 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 21480 bytes, over the 17100 target (needs Phill-approved compaction)
- 27 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 24fe0ef7 (https://github.com/mattpocock/skills/compare/74ca5fe07745...24fe0ef7737e)
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> 6e802bd0 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...6e802bd0ed99)
- agent-browser: agent-browser 0.38.1 -> 0.38.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.5.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 594f6087 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...594f60873586)
- gstack: upstream moved b9706f36 -> 2db0b3ad (https://github.com/garrytan/gstack/compare/b9706f3635b6...2db0b3adc84b)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.289 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (0f94c3fb -> f3f03559) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (c2004018 -> 27767d66) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (3c4f61e4 -> f872f97f) — Android skills candidate
- watchlist: https://github.com/block/buzz has new commits (e982f70f -> f0eb5575) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (a1951f2a -> bfc50259) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (aeb45e2f -> 65719433) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.

## Context budget

- **48,273 tokens** of skill listing load into every session (377 skills; Claude Code's estimate).
- 32 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| agent-browser | 340 |
| faceless-video | 340 |
| forward-planner | 340 |
| evidence-board | 330 |
| notebooklm-overlay | 320 |
| arkcli-chat | 320 |
| marketing-orchestrator | 310 |
| arkcli-understand | 310 |
| gs-office-hours | 300 |
| remotion-brand-codify | 280 |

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
| ~/.claude/CLAUDE.md | 23961 | 5990 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 7223 | 1805 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 21480 | 5370 |

## Usage (Claude Code's /skill-doctor, this machine)

- **418 of 500 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 27 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, react-best-practices
- 24 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 136.9m | 209 |
| plaud-shared | 120.8m | 2 |
| pr-release-gate | 85.8m | 112 |
| session-handoff | 70.6m | 440 |
| spm | 25.8m | 39 |
| engineering-requirements | 21.6m | 4 |
| merge-gate | 10m | 15 |
| ci-quality-parity | 4.2m | 16 |
| anthropic-skills:computer-use | 1.1m | 1 |
| superpowers:finishing-a-development-branch | 571.7k | 28 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 24fe0ef7 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | 6e802bd0 |
| agent-browser | npm | 0.38.1 | 0.38.2 |
| reticle-verify | npm | 2.14.0 | 3.5.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 594f6087 |
| gstack | git | b9706f36 | 2db0b3ad |

Claude Code: installed 2.1.289, latest 2.1.289.

## Model review

**Skill-watch review, 2026-10-05.** Nothing was changed. The big GitHub diffs would not load, so those items are judged from limited information.

**Upstream moved**
- **mattpocock:** 28 commits, 65 files. The diff would not render, so I can't see hooks or scripts. Recommendation: **no update yet**. Review the diff by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** 2 commits, 4 files. The change tells you not to use SF Symbols that already have a circle or square around them inside Liquid Glass buttons. No hooks or network calls were mentioned. Recommendation: **yes, update both**. It's a small text fix. Copy from upstream, then `pin`.
- **impeccable:** 1,075 commits, 4,306 files. The diff would not render. Recommendation: **no**. It's too big to trust without a manual look.
- **playwright-cli:** 2 commits. It's the 0.1.22 release with bug fixes. It adds `fetch` and timers to `run-code` and limits skill preapproval to Playwright commands. No new hooks. Recommendation: **yes, update**.
- **archify:** 637 commits, 599 files. The diff would not render. Recommendation: **no**. Review it by hand first.
- **gstack:** The 2,318 changed files are mostly tidy-up and test cleanup. It adds a state-root script and moves hook logging. It also adds Windows Opera cookie import. Nothing new is quarantined. Recommendation: **no**. Keep it in quarantine. The registered path looks wrong (`~/.claude/~/.local/...`), so fix the path in the registry.

**Version bumps**
- **agent-browser 0.38.1 → 0.38.2:** I didn't fetch notes. It's a patch release. Recommendation: **yes, update when convenient**.
- **reticle-verify 2.14.0 → 3.5.0:** This is a major version jump, and I didn't fetch the notes. Recommendation: **no**. Read the changelog for breaking changes first.
- **playwright-cli-npm 0.1.21 → 0.1.22 and playwright-mcp 0.0.82 → 0.0.83:** Both are patch releases. Both also show as "registered but not installed". Recommendation: **either install them or remove the registry entries**. Don't leave them half-registered.

**Claude Code 2.1.289**
- The new `/doctor prompt-audit` checks CLAUDE.md files and skills for old prompting habits. `skill-selector` mentions similar auditing, so it's a **retirement candidate**. Check what it does first.
- Nothing else native replaces our skills. Recommendation: **run `skill_watch.py pin claude-code` once you've read the notes**.

**Never-invoked skills (27 arkcli-\*)**
- Recommendation: **leave them**. They are name-only candidates, and I have no usage data to justify dropping them. I didn't measure listing growth, so I can't name skills that grew.

**Watchlist**
- **caliper:** I didn't fetch it. It's worth finishing the review already in progress.
- **chrisbanes/skills:** I didn't fetch it. It's worth a look, since Android skills are the stated need.
- **Chisle, buzz, claude-mem, caveman:** Skip. Each was already declined, or is method-only. Don't install.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

