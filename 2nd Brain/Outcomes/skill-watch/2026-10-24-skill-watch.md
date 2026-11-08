---
type: outcome
created: 2026-10-24
source: skill-watch
---

# Skill watch — 2026-10-24

**Result:** 21 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 17641 bytes, over the 17100 target (needs Phill-approved compaction)
- 30 fully-listed skill(s) never invoked: carsi-conveyor, dead-checks, done-harness, greg-style-writer, library, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 5beb35b0 (https://github.com/mattpocock/skills/compare/74ca5fe07745...5beb35b040e3)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 7e51b1e1 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...7e51b1e1aa61)
- agent-browser: agent-browser 0.38.1 -> 0.39.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.7.0
- playwright-cli: upstream moved 74354ecc -> b1a5903c (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...b1a5903c5b63)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.22
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.83
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> 25cf3708 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...25cf37080fc8)
- gstack: upstream moved b9706f36 -> 6f7488a7 (https://github.com/garrytan/gstack/compare/b9706f3635b6...6f7488a70f23)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.309 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/JayPokale/Chisle has new commits (0d4bc99c -> e4a4bf2b) — declined 17/09/2026: do not install its hooks
- watchlist: https://github.com/block/buzz has new commits (20ba95ed -> 9e8c9fc0) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (fe156e0e -> 73d86abd) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.
- watchlist: https://github.com/JuliusBrussee/caveman has new commits (bad48a0e -> b4531dfc) — DECLINED 24/09/2026 @ 2fd153c: SessionStart+UserPromptSubmit hooks, writes settings.json and statusLine, unpinned npx MCP, parts under BSL-1.1, own docs publish no savings figure. Conflicts with the plain-words communication rule.

## Context budget

- **55,949 tokens** of skill listing load into every session (370 skills; Claude Code's estimate).
- 15 SKILL.md files are over the 200-line soft cap.

| Biggest listing (always-on) | tokens |
|---|---|
| agent-browser | 340 |
| arkcli-chat | 320 |
| marketing-orchestrator | 310 |
| gs-office-hours | 300 |
| arkcli-understand | 300 |
| arkcli-plans | 280 |
| firecrawl | 270 |
| tao-context-vcc | 260 |
| gs-autoplan | 250 |
| gs-plan-ceo-review | 240 |

| Biggest when used | tokens |
|---|---|
| graphify | 9,700 |
| arkcli-models | 9,300 |
| video-use | 8,700 |
| impeccable | 8,200 |
| arkcli-doctor | 7,200 |
| arkcli-agent | 7,100 |
| geo-optimization | 7,000 |
| playwright-cli | 6,300 |
| spm | 6,000 |
| arkcli-gen | 6,000 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 11445 | 2861 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 17641 | 4410 |

## Usage (Claude Code's /skill-doctor, this machine)

- **353 of 441 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 30 fully-listed skills never invoked (name-only candidates): carsi-conveyor, dead-checks, done-harness, greg-style-writer, library, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:next-forge, vercel:status, video-use
- 14 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| spm | 258.8m | 56 |
| carsi-course-production | 112.9m | 11 |
| resume-from-handoff | 41.9m | 232 |
| nexus-research | 41.6m | 4 |
| session-handoff | 35.5m | 471 |
| anthropic-skills:deep-research | 29.7m | 0 |
| frontend-slides | 21.1m | 1 |
| humanizer | 13.1m | 3 |
| pr-release-gate | 7.6m | 129 |
| verify | 6.8m | 22 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 5beb35b0 |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 7e51b1e1 |
| agent-browser | npm | 0.38.1 | 0.39.2 |
| reticle-verify | npm | 2.14.0 | 3.7.0 |
| playwright-cli | git | 74354ecc | b1a5903c |
| playwright-cli-npm | npm | 0.1.21 | 0.1.22 |
| playwright-mcp | npm | 0.0.82 | 0.0.83 |
| archify | git | 9e35d2b0 | 25cf3708 |
| gstack | git | b9706f36 | 6f7488a7 |

Claude Code: installed 2.1.309, latest 2.1.309.

## Model review

**Skill-watch review, 2026-10-24.** Nothing was installed, edited or deleted.

**Upstream moves**
- **mattpocock:** GitHub would not load the diff (75 commits, 119 files). I can't say if hooks or network calls were added. **Recommendation: don't update yet.** Review the diff locally first.
- **swiftui-liquid-glass and swiftui-iphone-duo:** these share one upstream with 3 small commits. They are text-only guidance: no double-wrapped SF Symbols, and iPhone Duo notes for Xcode 27.1. The commit messages show no hooks or scripts, but the diff did not load. **Recommendation: yes, update both.** The risk is low. Then run `pin`.
- **impeccable:** 1,658 commits and 5,000+ files, and the diff would not load. **Recommendation: no. Hold.** The change is too big to trust without a local diff.
- **archify:** 1,470 commits, and the diff would not load. **Recommendation: no. Hold.**
- **gstack:** 159 commits and 3,422 files, and the diff would not load. The registered copy is also missing. **Recommendation: no. Keep it in quarantine.**
- **playwright-cli:** 4 commits, which are the 0.1.22 release. It has small fixes, and the bundled skill now pre-approves only Playwright commands. `run-code` scripts gain `fetch`, and the update check now runs through `npm`. No new hooks. **Recommendation: yes, update.**
- **playwright-cli-npm (0.1.22):** this matches the fixes above. It is registered but not installed. **Recommendation: install it by hand only if you want it, then `pin`.** Otherwise leave it.
- **playwright-mcp (0.0.83):** it is registered but not installed. I did not check its notes. **Recommendation: no action.**
- **agent-browser (0.38.1 → 0.39.2) and reticle-verify (2.14.0 → 3.7.0):** I did not fetch their notes. reticle-verify jumps a whole major version. **Recommendation: hold reticle-verify until its changelog is read.** agent-browser can wait.

**Claude Code 2.1.309**
- I read the notes for 2.1.296 to 2.1.309. The notes for 2.1.275 to 2.1.295 were cut off and I did not read them.
- Retirement candidates, not deletions:
  - **`/code-review` with `--fix`, plus Quick/Standard/Deep cloud levels:** this may cover `review` and `adversarial-review`.
  - **Workflow scripts with `pipeline()` and `parallel()`, and `/advisor`:** these may cover `deep-loop`, `gauntlet-pair` and `agent-workflow`.
  - **`/loop` self-paced wakeups and scheduled tasks:** these may cover any of our scheduling skills.
  - **"Mods" hooks:** these are new native hooks. They are an addition, not a replacement.
- **Recommendation:** compare those skills against the native features before retiring any. Then run `skill_watch.py pin claude-code`. Don't pin until the older notes are read.

**Context growth**
- **Unused skills:** 30 skills were never invoked, and the list shows only some of them. The listing text is the cost. **Recommendation:** shorten their descriptions to one line, or drop the ones Claude Code now covers. The `supabase*` and `vercel:*` groups are the best place to start.
- **Which skills grew:** I could not tell. The tool gave no size history. **Recommendation:** none until the next run shows numbers.

**Watchlist** (I did not fetch these; they are judged on your notes)
- **Chisle:** declined. Nothing new is worth a review. Don't install its hooks.
- **block/buzz:** method only, so keep it as input for Mission Control. Nothing to review unless the presence or token-metric docs changed.
- **claude-mem:** declined. The decline reasons still stand. No review.
- **caveman:** declined. No review.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

