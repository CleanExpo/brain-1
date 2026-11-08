---
type: outcome
created: 2026-10-04
source: skill-watch
---

# Skill watch — 2026-10-04

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 20580 bytes, over the 17100 target (needs Phill-approved compaction)
- never-invoked skills grew: 416 -> 418 (retire queue is Phill's call)
- 27 fully-listed skill(s) never invoked: arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> d81f3a18 (https://github.com/mattpocock/skills/compare/74ca5fe07745...d81f3a183412)
- swiftui-liquid-glass: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- swiftui-iphone-duo: upstream moved c2454e69 -> 69f95747 (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...69f957470743)
- impeccable: upstream moved f2049c2b -> e103efe7 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...e103efe779e2)
- agent-browser: agent-browser 0.38.1 -> 0.38.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.5.0
- playwright-cli: upstream moved 74354ecc -> b85c7a73 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b85c7a736bb4)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> d5a1333d (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...d5a1333d7447)
- gstack: upstream moved b9706f36 -> ac20ef1e (https://github.com/garrytan/gstack/compare/b9706f3635b6...ac20ef1e1380)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.288 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (3678b72a -> 0f94c3fb) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/JayPokale/Chisle has new commits (868464c8 -> c2004018) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/chrisbanes/skills has new commits (50e0a0a3 -> 3c4f61e4) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (4a6317f9 -> 9dc4307b) — upstream of reticle-verify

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
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 20580 | 5145 |

## Usage (Claude Code's /skill-doctor, this machine)

- **418 of 500 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 27 fully-listed skills never invoked (name-only candidates): arkcli-agent, arkcli-api-explorer, arkcli-auth, arkcli-billing, arkcli-chat, arkcli-config, arkcli-connect, arkcli-custommodel, arkcli-datasets, arkcli-deploy, arkcli-doctor, arkcli-gen, arkcli-helper, arkcli-iam, arkcli-infer-endpoint, arkcli-models, arkcli-onboard, arkcli-plans, arkcli-pricing, arkcli-profile, arkcli-resources, arkcli-shared, arkcli-train-finetune, arkcli-understand, arkcli-usage, dead-checks, react-best-practices
- 24 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| resume-from-handoff | 190.5m | 207 |
| plaud-shared | 120.8m | 2 |
| pr-release-gate | 93.3m | 111 |
| session-handoff | 73.9m | 437 |
| spm | 25.8m | 39 |
| engineering-requirements | 21.6m | 4 |
| merge-gate | 15.4m | 15 |
| ci-quality-parity | 4.2m | 16 |
| anthropic-skills:chrome-browser | 1.8m | 0 |
| chrome-browser | 1.8m | 4 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | d81f3a18 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 69f95747 |
| swiftui-iphone-duo | git | c2454e69 | 69f95747 |
| impeccable | git | f2049c2b | e103efe7 |
| agent-browser | npm | 0.38.1 | 0.38.2 |
| reticle-verify | npm | 2.14.0 | 3.5.0 |
| playwright-cli | git | 74354ecc | b85c7a73 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | d5a1333d |
| gstack | git | b9706f36 | ac20ef1e |

Claude Code: installed 2.1.288, latest 2.1.288.

## Model review

**Skill-watch report, 2026-10-04.** Nothing was changed. Several GitHub compare pages were too big to load, so those items are marked "unknown".

**Upstream moves**
- **mattpocock:** Compare page failed to load, so what changed is unknown. **Don't update yet.** Look at the diff by hand first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** There were 2 small commits across 4 files. They tell the skill not to double-wrap SF Symbols in Glass controls. I saw no hooks or network calls. **Yes, update both**, because the change is tiny and safe. Then run `pin` on each.
- **impeccable:** The compare is huge (1,068 commits, 4,300 files) and didn't load. **No update yet.** That is too big to trust blind.
- **agent-browser 0.38.1 → 0.38.2:** I didn't check it, and a patch bump is probably a bug fix. **Update**, low risk.
- **playwright-cli:** Playwright rolled to 1.64 alpha and v0.1.22 shipped. It has bug fixes and no new hooks or network calls. Its pre-approval is now limited to Playwright commands only. **Yes, update.**
- **playwright-cli-npm and playwright-mcp:** Both are registered but not installed. **Remove them from the registry or install them.** That's Phill's call.
- **archify:** Compare failed (596 commits). **No update yet.** The diff needs a manual look.
- **gstack:** There are 17 commits and 1,841 files. They add a shared hook-log script and a state-root script. They also change cookie import and browser auth. The copy is in quarantine and never loaded. **Don't update.** A big change that adds hooks needs a full review first.
- **reticle-verify 2.14 → 3.5:** This is a major version jump. The upstream repo's recent commits are fixes, but the migration notes weren't visible. **Hold off** until someone reads the 3.x release notes.

**Claude Code 2.1.288**
- I only got a thin summary of the changelog. It mentions `/code-review`, `/ultrareview`, `/doctor prompt-audit` and a better `/loop`.
- **Possible overlap:** `review-command`, `security-audit` and `pr-release-gate` may do the same job as `/code-review`. These are retirement candidates, not deletions.
- **Recommendation:** Read the full release notes before running `skill_watch.py pin claude-code`. I haven't pinned it.

**Context growth (416 → 418)**
- I can't tell which two skills grew from the data I have.
- **27 never-invoked skills:** Most are `arkcli-*`, and they are name-only listings. **Recommend retiring or merging them into one `arkcli` skill.** That is Phill's call.

**Watchlist**
- **caliper:** The new commits are lint, docs tests, a smoke-harness skill and refactors. **Worth finishing the review.** The smoke-harness skill is new.
- **Chisle:** It was declined. **Ignore it** and don't install its hooks.
- **chrisbanes/skills:** The new commits cover subagent model choice and delivery recovery. **Worth a full review** as an Android candidate, but it's a big change (89 files).
- **reticle:** It's mostly small fixes. **Nothing new to review** beyond the reticle-verify version question above.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

