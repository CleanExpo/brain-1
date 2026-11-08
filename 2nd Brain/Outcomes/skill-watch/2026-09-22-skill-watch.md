---
type: outcome
created: 2026-09-22
source: skill-watch
---

# Skill watch — 2026-09-22

**Result:** 10 item(s) need review, 0 check(s) could not run.

## Needs review

- MEMORY.md is 24676 bytes, over the 17100 target (needs Phill-approved compaction)
- 45 fully-listed skill(s) never invoked: dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk ... (name-only candidates)
- mattpocock: upstream moved 74ca5fe0 -> c55ee460 (https://github.com/mattpocock/skills/compare/74ca5fe07745...c55ee46073ed)
- skill-router-lib: registered but not installed at ~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs
- impeccable: upstream moved f2049c2b -> 83c2c735 (https://github.com/pbakaus/impeccable/compare/f2049c2b7638...83c2c735777c)
- reticle-verify: @reticlehq/server 2.14.0 -> 3.1.0
- Claude Code 2.1.276 installed, 2.1.278 released: read the release notes and re-test skills it may replace
- Claude Code 2.1.278 not yet reviewed (last reviewed 2.1.274): read the release notes, name skills it now replaces, then `skill_watch.py pin claude-code`
- watchlist: https://github.com/edonadei/caliper has new commits (d7dd3bcc -> 6b442511) — skill context-cost and redundancy measurement (review 17/09/2026 in progress)
- watchlist: https://github.com/chrisbanes/skills has new commits (9d982e1d -> 58232621) — Android skills candidate

## Context budget

- **44,780 tokens** of skill listing load into every session (346 skills; Claude Code's estimate).
- 28 SKILL.md files are over the 200-line soft cap.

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
| brand-video | 320 |
| marketing-orchestrator | 310 |

| Biggest when used | tokens |
|---|---|
| graphify | 13,200 |
| video-use | 8,800 |
| impeccable | 8,300 |
| unite-group-ci-recovery | 7,400 |
| geo-optimization | 6,900 |
| analyst | 6,200 |
| proof-discipline | 6,100 |
| senior-harness-control | 5,900 |
| decision-room-production | 5,700 |
| browser-harness | 5,500 |

| Always-loaded file | bytes | ~tokens |
|---|---|---|
| ~/.claude/CLAUDE.md | 21134 | 5283 |
| ~/.claude/communication-contract.md | 8348 | 2087 |
| ~/.claude/rules/done-gate.md | 2667 | 666 |
| ~/.claude/skills/index.md | 16150 | 4037 |
| ~/.claude/projects/-Users-phillmcgurk/memory/MEMORY.md | 24676 | 6169 |

## Usage (Claude Code's /skill-doctor, this machine)

- **335 of 413 skills have never been invoked.** Retiring is Phill's call; this only measures.
- 45 fully-listed skills never invoked (name-only candidates): dead-checks, graphify, react-best-practices, supabase, supabase-postgres-best-practices, supabase-write-gate, superpowers:requesting-code-review, superpowers:verification-before-completion, task-completion-gate, vercel:access-protected-vercel-deployment, vercel:ai-gateway, vercel:ai-sdk, vercel:auth, vercel:bootstrap, vercel:build-agents, vercel:cdn-caching, vercel:chat-sdk, vercel:create-a-backend, vercel:deployments-cicd, vercel:env, vercel:env-vars, vercel:eve, vercel:flags-sdk, vercel:knowledge-update, vercel:marketplace, vercel:microfrontends, vercel:next-cache-components, vercel:next-forge, vercel:next-upgrade, vercel:nextjs, vercel:react-best-practices, vercel:routing-middleware, vercel:runtime-cache, vercel:shadcn, vercel:status, vercel:turbopack, vercel:vercel-agent, vercel:vercel-cli, vercel:vercel-connect, vercel:vercel-firewall, vercel:vercel-functions, vercel:vercel-sandbox, vercel:vercel-services, vercel:vercel-storage, video-use
- 15 claude.ai-synced skills never invoked.

| Biggest 7-day token sinks | tokens | uses |
|---|---|---|
| pr-release-gate | 91.4m | 82 |
| resume-from-handoff | 69.5m | 162 |
| session-handoff | 43.3m | 381 |
| nexus-research | 39.6m | 2 |
| new-feature | 24.4m | 2 |
| grill-me | 23.2m | 17 |
| curator-scheduled-tasks | 13.4m | 1 |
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
| impeccable | git | f2049c2b | 83c2c735 |
| agent-browser | npm | 0.38.1 | 0.38.1 |
| reticle-verify | npm | 2.14.0 | 3.1.0 |

Claude Code: installed 2.1.276, latest 2.1.278.

## Model review

## Skill-Watch Review — 2026-09-22

**mattpocock/skills (74ca5fe0 → c55ee460)**
- Just 1 file changed: reworded the PR body template so it's easier to scan. No new hooks, scripts, or network calls.
- Recommend: **update** — low risk, small text tweak. Copy the new template over, then `pin`.

**impeccable (f2049c2b → 83c2c735)**
- GitHub's compare page errored and reported 1,017 commits / 4,051 files, which is almost certainly a bad diff render, not a real change of that size — can't trust that number.
- Recommend: **don't update yet**. Data is unreliable; re-check tomorrow before touching the installed copy.

**skill-router-lib**
- Confirmed: `~/.claude/skills/skill-selector/scripts/vendor/skill-router/lib.mjs` does not exist on disk.
- Recommend: **flag to Phill** — the registration and the file are out of sync. Needs a manual copy-in; not something to fix here.

**reticle-verify (@reticlehq/server 2.14.0 → 3.1.0)**
- Big jump: auto-records/replays test flows now, MCP tools cut from 18 to 9 (old names renamed/merged, 12 tools removed unless a flag is set), `reticle init` no longer drives sessions by default, Node minimum raised, and the license changed.
- Recommend: **do not auto-update** — this is a breaking change to tool names and CLI behavior. Needs a real review before swapping in.

**Claude Code 2.1.276 → 2.1.278**
- 2.1.276: fixed a proxy/gateway bug from the prior release. 2.1.277: added AGENTS.md as a fallback for project instructions, plus gateway proxy/header controls. 2.1.278: auto mode now uses a server-side classifier (cheaper, doesn't bill for the classifier step) for API/Enterprise/Bedrock/Vertex/Foundry/gateway users.
- Grepped all skills for AGENTS.md, gateway proxy, plugin install, auto mode, and classifier — matches were just generic word hits, nothing that duplicates these features. **No retirement candidates**; these are internal/billing/auth changes, not skill-replacing ones.

**Claude Code 2.1.278 review**
- Recommend running `skill_watch.py pin claude-code` now that the notes above have been read and no skill needs retiring.

**Watchlists**
- caliper (d7dd3bcc → 6b442511): a Windows environment-variable fix plus wider CI testing, version bumped to 0.12.2. Minor, infra-only. **No full review needed yet.**
- chrisbanes/skills (9d982e1d → 58232621): release-approval workflow changes and a portability fix so subagent picks work across Codex/Claude Code/OpenCode/Pi. **Worth a full review** — the approval-workflow change could affect how Android skills get published.

**45 never-invoked skills**
- These are just costing context space as full listings. Recommend converting them to name-only entries (not deleting) until Phill decides on real use — this is the same fix as the context-growth flag, just smaller scope.

