---
type: outcome
created: 2026-11-06
source: skill-watch
---

# Skill watch — 2026-11-06

**Result:** 22 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 22367 bytes, over the 17100 target (needs Phill-approved compaction)
- 29 fully-listed skill(s) never invoked: anthropic-skills:restoreassist-national-inspection-report-nir-initiative, carsi-conveyor, dead-checks, estate-tidy, greg-style-writer, guardian, library, mail-overseer, orchestrator, react-best-practices, shared-knowledge, source-of-truth ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> 4ae2317d (https://github.com/mattpocock/skills/compare/74ca5fe07745...4ae2317ddb22)
- swiftui-liquid-glass: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- swiftui-iphone-duo: upstream moved c2454e69 -> 3a6c74be (https://github.com/FloWritesCode/fwc-swiftui-skills/compare/c2454e694817...3a6c74be7bf9)
- impeccable: upstream moved f2049c2b -> 8c7b98c0 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...8c7b98c0ae13)
- agent-browser: agent-browser 0.38.1 -> 0.41.2
- reticle-verify: @reticlehq/server 2.14.0 -> 3.9.0
- playwright-cli: upstream moved 74354ecc -> 2cbc57d1 (https://github.com/microsoft/playwright-cli/compare/74354ecc7a43...2cbc57d186eb)
- playwright-cli-npm: @playwright/cli 0.1.21 -> 0.1.23
- playwright-cli-npm: registered but not installed at ~/.claude/skills/playwright-cli-npm
- playwright-mcp: @playwright/mcp 0.0.82 -> 0.0.84
- playwright-mcp: registered but not installed at ~/.claude/skills/playwright-mcp
- archify: upstream moved 9e35d2b0 -> a4065941 (https://github.com/tt-a1i/archify/compare/9e35d2b0b39b...a4065941f12b)
- gstack: upstream moved b9706f36 -> c4544961 (https://github.com/garrytan/gstack/compare/b9706f3635b6...c45449614386)
- gstack: registered but not installed at ~/.claude/~/.local/share/gstack-vendor/b9706f36 (quarantine, never loaded)
- Claude Code 2.1.318 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (c1ccd508 -> aa19bd28) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (8df9735a -> 72628aea) — Android skills candidate
- watchlist: https://github.com/reticlehq/reticle has new commits (ca93fd94 -> 04143495) — upstream of reticle-verify
- watchlist: https://github.com/block/buzz has new commits (90de03aa -> 120d75d9) — reviewed 24/09/2026 @ d01e5f8: a Nostr team-chat server for people and agents, not a fleet monitor. Method only: 'unknown, never offline' presence rule, per-turn token metric schema, TTL=3x heartbeat, activity-feed render classes -> Mission Control design input. Do not install.
- watchlist: https://github.com/thedotmack/claude-mem has new commits (d8bf121a -> 3e48810e) — DECLINED 24/09/2026 @ c4bfa45: 7 hooks incl. every PostToolUse, a background worker on a local port, PostHog telemetry ON by default, model calls per tool use. Duplicates memory/ + nexus-recall.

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
| verify | 78m | 53 |
| voicemode:install | 39.4m | 1 |
| resume-from-handoff | 28m | 251 |
| pr-release-gate | 22.4m | 136 |
| sda-video | 18.8m | 1 |
| session-handoff | 18.7m | 494 |
| spm | 17.3m | 62 |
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
| impeccable | git | f2049c2b | 8c7b98c0 |
| agent-browser | npm | 0.38.1 | 0.41.2 |
| reticle-verify | npm | 2.14.0 | 3.9.0 |
| playwright-cli | git | 74354ecc | 2cbc57d1 |
| playwright-cli-npm | npm | 0.1.21 | 0.1.23 |
| playwright-mcp | npm | 0.0.82 | 0.0.84 |
| archify | git | 9e35d2b0 | a4065941 |
| gstack | git | b9706f36 | c4544961 |

Claude Code: installed 2.1.318, latest 2.1.318.

## Model review

**Skill-watch review, 2026-11-06.** Read-only. I changed nothing. GitHub would not render several of the big diffs, so those items are partly blind. I skipped the MEMORY.md flag as instructed.

**Upstream moved**
- **mattpocock:** 82 commits and 113 files changed, but GitHub would not show the diff. Hooks and network calls are unknown. **Don't update.** Diff it locally first.
- **swiftui-liquid-glass and swiftui-iphone-duo (same repo):** 3 commits.
  - They add a tip about double-circled SF Symbols in glass buttons.
  - They update the iPhone Duo skill for Xcode 27.1 and iOS 27.1.
  - No scripts or hooks were mentioned.
  - **Update: yes**, since it is guidance text only. Check the file list first, then copy and `pin`.
- **impeccable:** 1,755 commits and 5,000+ files, and the diff would not load. **Don't update.** The jump is too big to trust unseen.
- **archify:** 1,488 commits and 1,131 files, and the diff would not load. **Don't update.** Same reason.
- **gstack:** 613 commits and 4,401 files, and the diff would not load. It is quarantined and never loaded. **Leave it.**
- **playwright-cli:** 20 files changed.
  - It moves Playwright to 1.65 alpha and adds a few flags.
  - Its update check now runs `npm view`, with a 1.5-second timeout.
  - It also adds new bot workflows.
  - There are no hooks.
  - **Update: yes, later.** Do it together with the npm package.
- **agent-browser 0.38→0.41, reticle-verify 2.14→3.9, playwright-cli-npm 0.1.21→0.1.23, playwright-mcp 0.0.82→0.0.84:** I found no changelog for these.
  - **reticle-verify:** the reticle repo's new commits add a `reticle compare` command that replays clicks on two builds. It can press buttons on local builds. A major version jump needs a human look. **Hold.**
  - **Other three:** small bumps. **Update when you next need them.**
- **playwright-cli-npm and playwright-mcp "not installed":** I can't tell if that's on purpose. **Recommend:** if you don't use them, drop the registrations. Otherwise install and `pin`.

**Claude Code 2.1.318**
- I read the notes for 2.1.304 to 2.1.318. The rest of the range was cut off.
- Nothing there fully replaces a skill.
- Closest overlaps:
  - `/code-review` is better, so review skills are retirement candidates.
  - `/schedule` and `/loop` fixes overlap with scheduling and loop skills like `deep-loop`.
  - Idle compaction overlaps with memory and compaction skills.
- I couldn't list your full skills folder, so I didn't verify overlaps.
- **Recommend:** run `skill_watch.py pin claude-code` once you've glanced at those three.

**Never-invoked skills (29)**
- The list is name-only, and I can't judge it from here.
- **Recommend:** shorten the listing text on the ones you're keeping, such as `library` and `shared-knowledge`. Consider retiring any that are clearly dead, such as `dead-checks`.

**Watchlist**
- **caliper:** a small fix for unknown models, plus version 0.22.0. **Not worth a full review yet.**
- **chrisbanes/skills:** one commit that removes a CLAUDE.md symlink. **Ignore.**
- **reticle:** see reticle-verify above. **Review the compare command before any upgrade.**
- **buzz:** it is method-only, so there's no install. **Ignore.**
- **claude-mem:** declined before. **Stay declined.**
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * worktree add *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * fetch *) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push -u origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).
Permission allow rule (Users/phillmcgurk/.claude/settings.json): Bash(git -C * push origin fix/*) has a wildcard before the rest of the command, so it also matches any options inserted at that position and approves them without a prompt. For git, options such as -c and --exec-path can run arbitrary commands. Replace that * with the exact value you mean, or only use * after the subcommand (for example Bash(git status *)).

