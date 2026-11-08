---
type: outcome
created: 2026-11-05
source: skill-watch
---

# Skill watch — 2026-11-05

**Result:** 21 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 22367 bytes, over the 17100 target (needs Phill-approved compaction)
- 29 fully-listed skill(s) never invoked: anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge, source-of-truth ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 5af4319c (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...5af4319c4e7a)
- agent-browser: agent-browser 0.38.1 -> 0.41.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> f50f5790 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...f50f57905b9f)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.23
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.84
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> 622e8b1f (https://github.com/garrytan/gstack/compare/b9706f3635b6...622e8b1f76d2)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.318 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (89ab3b0a -> c1ccd508) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/reticlehq/reticle has new commits (59746b02 -> ca93fd94) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (152441ae -> 90de03aa) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (02584c4a -> d8bf121a) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

## Context budget

- **56,820 tokens** of skill listing load into every session (378 skills; Claude Code's estimate).
- 16 SKILL.md files are over the 200-line soft cap.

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
| ~/.claude/CLAUDE.md | 23391 | 5847 |
| ~/.claude/communication-contract.md | 8426 | 2106 |
| ~/.claude/rules/done-gate.md | 3221 | 805 |
| ~/.claude/skills/index.md | 7637 | 1909 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 22367 | 5591 |

## Usage (Claude Code's /skill-doctor, this machine)

- **365 of 463 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 29 fully-listed skills never invoked (name-only candidates): anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge, source-of-truth, supabase, supabase-postgres-best-practices, task-completion-gate, trd-truth-research-deliver, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:custom-metrics, vercel:env, vercel:env-vars, vercel:status
- 23 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| verify | 63.6m | 49 |
| voicemode:install | 39.4m | 1 |
| resume-from-handoff | 28m | 251 |
| sda-video | 18.8m | 1 |
| session-handoff | 18.7m | 494 |
| spm | 17.3m | 62 |
| pr-release-gate | 16.5m | 134 |
| chrome-account-align | 8m | 5 |
| done-harness | 6.1m | 1 |
| mac-mini-external-storage | 6m | 4 |

## Outside tools

| Name | Kind | Pinned | Latest |
|---|---|---|---|
| mattpocock | git | 74ca5fe0 | 4ae2317d |
| skill-router-lib | git | 4d999f89 | 4d999f89 |
| swiftui-liquid-glass | git | c2454e69 | 3a6c74be |
| swiftui-iphone-duo | git | c2454e69 | 3a6c74be |
| impeccable | git | f2049c2b | 5af4319c |
| agent-browser | npm | 0.38.1 | 0.41.2 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | f50f5790 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.23 |
| playwright-mcp | npm | 0.0.82 | 0.0.84 |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | 622e8b1f |

Claude Code: installed 2.1.318, latest 2.1.318.

## Model review

**Skill-watch review, 5 Nov 2026** (nothing installed, edited or pinned)

**Upstream moves**
- **mattpocock:** The compare page wouldn't load (82 commits, 113 files). I can't see what changed. **Don't update.** Review it by hand first.
- **swiftui-liquid-glass / swiftui-iphone-duo:** There are 3 small commits, and no hooks or network calls were shown.
  - They add a tip to not use SF Symbols that already have a shape inside Liquid Glass buttons.
  - They also update iPhone Duo for the Xcode 27.1 / iOS 27.1 SDK.
  - **Update: yes.** It's low risk and only changes docs. Copy it over by hand, then `pin`. I couldn't see the file list, so skim the diff when you copy.
- **impeccable:** The compare page wouldn't load (1,739 commits, over 5,000 files). **Don't update.** It's too big to trust unseen.
- **archify:** The compare page wouldn't load (1,488 commits, 1,131 files). **Don't update.**
- **gstack:** The compare page wouldn't load (567 commits, 4,495 files). **Don't update.** The old copy is in quarantine and never loads, so nothing is at risk.
- **playwright-cli:** I could read 11 commits.
  - They fix bugs, and the update check now runs `npm view`.
  - The new bots only touch Microsoft's own repo.
  - **Update: yes**, after a quick look. Version 0.1.23 is useful.
- **playwright-cli-npm (0.1.21 → 0.1.23) and playwright-mcp (0.0.82 → 0.0.84):** Both are registered but not installed. **Recommend:** install only if you actually use them. Otherwise remove them from the register.
- **agent-browser 0.38.1 → 0.41.2:** I didn't research it. **Recommend:** read its changelog before bumping.
- **reticle-verify (2.14.0 → 3.9.0) and the reticle watchlist:**
  - Version 3 removes many CLI commands and the `reticle_explore` / `reticle_replay` tools, though old names still redirect.
  - Verdicts may change, so old CI checks could give new answers.
  - The cloud-sync opt-out is now honored.
  - The new exhaustive crawl presses write buttons twice and can create real data.
  - **Update: not yet.** Test it on a throwaway app first and check our skill text for the removed commands.

**Claude Code 2.1.318**
- I read only 2.1.304–2.1.318. The page was cut off before 2.1.275–2.1.303.
- Nothing there clearly replaces one of our skills. Nothing in it covers fleet board work, mail triage or the tidy pass.
- The closest overlap is idle compaction (2.1.314) with our memory and compaction work. That makes it a weak retirement candidate at most.
- **Recommend:** don't pin yet. Read the missing 2.1.275–2.1.303 notes first.

**Never-invoked skills**
- Many of these are fleet or scheduled-task skills, such as `estate-tidy`, `orchestrator`, `guardian`, `mail-overseer` and `shared-knowledge`. They are probably triggered by schedules, not by name, so low use doesn't mean they're dead.
- **Recommend:** keep them for now.
- Check `react-best-practices` and the `restoreassist…nir` skill first. They are the likeliest to be unused.
- I didn't measure context growth, so I can't name skills that grew.

**Watchlist**
- **caliper:** One fix, about login refresh being shared between runs. It's not worth a full review.
- **buzz:** I didn't fetch it. It was already reviewed, so skip it.
- **claude-mem:** I didn't fetch it. You declined it before, so skip it.
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

