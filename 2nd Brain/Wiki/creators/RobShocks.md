---
type: creator-intel
handle: RobShocks
name: Rob Shocks - Switch Dimension
channel_id: UCsVgseBnKuyIGaH54XVoK3Q
youtube: https://www.youtube.com/@RobShocks
x: "none found (no x_candidates on channel page)"
read: 2026-12-15
videos_read: 5
---

# Rob Shocks - Switch Dimension (@RobShocks)

**Who:** Solo creator reviewing agentic development setups and "software factory" workflows; says he uses a Contabo VPS in Ireland and sells a course and community.
**Focus:** Claude Code releases, MCP and skills, agent dev environments, PR automation.
**Useful for Synthex:** High. Skills-over-MCP, PR steward loops, risk-tiered merging and worktree-per-agent setups are directly reusable.

Coverage: all three crawled at 60,000 characters and read in full (about 15k, 13k, 12k characters). Auto-captions garble names ("Grokbot" is unresolved; "Entropic" is Anthropic).

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| not in crawl | 2027 - Stop Building App Agents Claude Says Do This | https://www.youtube.com/watch?v=eQparZNB1g4 | Exa crawl, full transcript |
| not in crawl | Is Claude's New /Ship Worth Turning On? | https://www.youtube.com/watch?v=i4B0969zYDs | Exa crawl, full transcript |
| not in crawl | The Best Way to Run Claude Code in 2026 | https://www.youtube.com/watch?v=73DrNNvEKH0 | Exa crawl, full transcript |
| 2026-12-03 | How Hackers Will Get Into Your App (And Tools to Stop Them) | https://www.youtube.com/watch?v=TpQQXLCioDg | Exa crawl at 60000-char limit, full transcript (about 11k chars) |
| 2026-12-11 | Did Local AI Just Beat Claude? Qwen 4 Uncensored and Edge0 Tested | https://www.youtube.com/watch?v=EFBh2WjlsSI | Exa crawl 2026-12-15, full transcript (23:26 video, about 27k chars) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Ship playbooks with the tools: put standard procedures as skills inside your own MCP server so every connecting agent gets the prescribed happy path with no separate install; skills update with the server. | eQparZNB1g4, 7-47% | Synthex, RestoreAssist, CARSI |
| 2 | Progressive disclosure plus code mode and tool search to cut context: small skill catalog first, full SKILL.md only when needed. | eQparZNB1g4, 47-60% | Synthex |
| 3 | Internal workflow on an internal MCP server: package one weekly workflow (deploy, brief, refund) once and every client gets it. | eQparZNB1g4, 75-90% | Synthex, Unite-Group |
| 4 | Guard destructive MCP actions: elicitation before destructive steps, a type-the-name confirmation, and a pre-skill hook that refuses a skill's inline shell commands. Admins should be sceptical because remote servers can change the instructions an agent follows with no diff. | eQparZNB1g4, 75-90% | Unite-Group (security) |
| 5 | Pilot any new MCP or plugin personally before team rollout. | eQparZNB1g4, 90-100% | Unite-Group |
| 6 | Brand guide stored in a deck tool, agent generates on-brand LinkedIn carousels via MCP and publishes; use view analytics to see which decks clients open (sponsor demo). | eQparZNB1g4, 30-38% | Synthex |
| 7 | PR steward loop: after a PR is up, an agent watches CI, fixes failures, resolves conflicts and applies review comments, commenting after each push; runs up to 7 days, session must stay open, auto mode needed. Demo: CI fix pushed in about 2 minutes, comment picked up in about 2 minutes. | i4B0969zYDs, 55-85% | Synthex (own repos) |
| 8 | Declarative approvals file (.claude/approvals.yml): paths, number of approvals, and whether the agent approves, comments or blocks. | i4B0969zYDs, 22-32% | Unite-Group |
| 9 | Risk-tiered merging: green merges automatically, orange and red (for example payments) always get human review; own your own ship skill (security scan, tests, type check, secrets, dependency scan) with your documented fix flow. | i4B0969zYDs, 85-100% | Unite-Group (works with human-merge default if red/orange gate stays human) |
| 10 | Do not trust agent-only secret detection: use real hooks, since filename checks are non-deterministic. | i4B0969zYDs, 55-75% | Unite-Group |
| 11 | Worktree per agent task, issues from GitHub/Jira/Linear start a worktree and agent, workspace board (in progress, in review, done), port manager, automations for scheduled security skills. | 73DrNNvEKH0, 45-58% and 70-82% | Synthex, Unite-Group |
| 12 | Annotate a live page in the built-in browser and send batched markups to a chosen agent; shared browser profiles and passwords for repeatable testing; agent-driven mobile emulator. | 73DrNNvEKH0, 58-70% | Synthex (site QA) |
| 13 | Run CLI agents on subscriptions, not API pricing, and mix several agents (Claude Code, Codex, Copilot, Gemini, Cursor) to avoid lock-in; run on a VPS and use chat mode to hide latency. | 73DrNNvEKH0, 8-20% and 70-82% | Unite-Group |
| 14 | Skill-usage monitor plugin to see which skills actually get called. | 73DrNNvEKH0, 82-95% | Synthex |
| 15 | Nine-layer app security checklist: secrets, database exposure, weak login, missing ownership checks, trusting the front end, injection, dependencies, misconfiguration, backups and logs | TpQQXLCioDg, whole video | Synthex, CARSI, RestoreAssist |
| 16 | Run a secret scanner (Gitleaks) on commits and history; revoke any leaked key, do not just delete it | TpQQXLCioDg, early | Synthex |
| 17 | Turn on row-level security and use the database security advisor; ask the agent to write the policy | TpQQXLCioDg, about a quarter in | Synthex (Supabase), CARSI |
| 18 | Validate every request on the server (Zod) and take prices from the server catalogue; use parameterised queries | TpQQXLCioDg, middle | Synthex, RestoreAssist |
| 19 | Narrow agent permissions so prompt injection from web, email or issues has a small blast radius | TpQQXLCioDg, later middle | Synthex |
| 20 | Delay new package versions by 48 hours; keep backups under separate access and practise a restore | TpQQXLCioDg, late | Synthex, Unite-Group |
| 21 | Run your own private evals in a sandbox on a rotating task set (bug hunt, landing page, SVG, UI mock) instead of trusting public leaderboards; record score and minutes per task | EFBh2WjlsSI, middle (about 25-60%) | Synthex, Unite-Group |
| 22 | Model routing: frontier model for planning and verification, cheap or local models for discovery and private checks; weaker models need a verification step because one returned an off-topic result that a check would have caught | EFBh2WjlsSI, early and middle | Unite-Group, Synthex |
| 23 | Do the real cost sum before calling a local model free: hardware divided over about 3 years per month plus power, compared with cloud per-token price; local only pays for private data, no coverage, constant 24/7 load, or pinned weights | EFBh2WjlsSI, last third (about 75-95%) | Unite-Group (RestoreAssist data privacy question) |
| 24 | Rent a GPU by the hour for a one-off private-model job and shut it down, rather than buying hardware | EFBh2WjlsSI, end | none (no new spend; note only) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| MCP tasks and elicitation | Long-running work, confirmation prompts | VERIFIED https://modelcontextprotocol.io/specification/2025-11-25/changelog (experimental tasks and URL-mode elicitation listed in the 2025-11-25 revision) |
| Agent Skills progressive disclosure | Name and description loaded first, body on trigger | VERIFIED https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview |
| Skills over MCP (public beta), Claude plugins | Servers ship skills; plugins bundle connectors and skills | UNVERIFIED |
| Claude /ship, /steward, Claude Approvals | PR shipping, watching, sign-off policy | UNVERIFIED |
| Orca (open source agent dev environment) | Worktrees, chat mode, browser, VPS, mobile app, plugins | UNVERIFIED |
| Gamma (sponsor), Zernio, Linear, PostHog/Stripe, Context7 (sponsor), Contabo VPS | Decks, social publishing, tracking, docs, hosting | UNVERIFIED |
| Cursor Bugbot, CodeRabbit, GitHub Copilot, Qodo | Competing PR review/fix tools | UNVERIFIED |
| Jentic (as transcribed) | Enterprise workflow reuse alternative | UNVERIFIED |
| Gitleaks, Semgrep, promptfoo | Secret, code and prompt-injection scanning | (creator statement) UNVERIFIED |
| Aikido Safe Chain | 48-hour minimum age for new packages | (creator statement) UNVERIFIED |
| Restic | Encrypted backups | (creator statement) UNVERIFIED |
| Claude Code security review skill, Cloudflare security audit skill | PR and repo audits | (creator statement) UNVERIFIED |
| Claude Bug Hunter plugin | Bug-bounty-pattern skills | (creator statement) UNVERIFIED |
| JetBrains Air | Multi-agent IDE | sponsor claim |
| Qwen 4 35B-A3B (Alibaba, Apache 2.0) | Open-weight local model | UNVERIFIED (creator statement) |
| Edge0 (145B model streamed from SSD) | Big model on one gaming GPU | UNVERIFIED, sponsor claim |
| Ollama, LM Studio, Llama.cpp, Unsloth quantised builds | Running local models | UNVERIFIED (creator statement) |
| Artificial Analysis | Public model index | UNVERIFIED (creator statement) |
| Project NOMAD | Offline AI and archive bundle | UNVERIFIED (creator statement) |
| RunPod, Lambda | Hourly GPU rental | UNVERIFIED (creator statement) |
| Abliteration tools and refusal-removed model builds | Removing model refusals | UNVERIFIED; see Not adopted |

## Claims to check
- Skills over MCP shipped 24 November (public beta); plugins a day earlier; Shopify, HubSpot, Atlassian launch partners; Claude Code about 2.1.332. UNVERIFIED.
- Code mode cuts 150,000 tokens to 2,000; tool search cuts context by over 85%. UNVERIFIED.
- /ship and approvals in public beta, billed to usage credits; approvals needs Team or Enterprise; gh CLI 2.63+; steward will not start in bypass-permissions mode or on native Windows. UNVERIFIED (Unite-Group runs on Windows).
- Google Workspace agents must use MCP not REST from 1 February; Agent Plugins 1.0 shipped August 2026. UNVERIFIED.
- Orca about 124,000 GitHub stars; about 40 ms VPS latency. UNVERIFIED.
- Context7: about a fifth of tokens, wrong answers 7-8% to just over 2%. UNVERIFIED (sponsor).
- Over 200,000 chat messages readable without sign-in in Lovable-built apps (cited researchers) - UNVERIFIED.
- Axios maintainer account compromised March 2026, bad versions live about 3 hours - UNVERIFIED.
- Chick-fil-A credential-stuffing and McHire exposure cases; a coding agent deleting a production volume and backups - UNVERIFIED.
- Bug Hunter draws on 681 disclosed reports and gained thousands of stars - UNVERIFIED.
- Qwen 4 35B-A3B released 4 December under Apache 2.0, about 3.8B active parameters, 1M context, scores about 25 on the Artificial Analysis index versus about 58-59 for Opus 5.5: UNVERIFIED.
- His private evals: bug test Opus 9.8, Qwen 9.6, Edge 9.4; average minutes per task Opus 17, Qwen 5.6, Edge 24: UNVERIFIED, self-run.
- Qwen 4 via Alibaba Cloud or OpenRouter about 6 cents per million input and 36 cents per million output tokens: UNVERIFIED.
- Hardware prices (DGX Spark about $6,950, GM Tech about $3,500-3,650, Mac Studio $2,499-$5,499, RTX 5090 desktop $3,500-$5,000) and RunPod 5090/H100 at about $1.39-$2.89 an hour: UNVERIFIED.
- Edge0 runs a 145B model on about 16 GB VRAM plus 20 GB RAM: UNVERIFIED, sponsor claim.

## Not adopted
- Unattended PR fixing on shared repos: our gate needs hash-bound independent review and human merge; only for sandbox branches.
- Agent-posted approvals: approval stays human.
- Gamma, Context7 and course/community upsells: sponsor content.
- Hosted remote MCP servers from vendors without a change-diff: his own caveat; treat as untrusted.
- Paid bug-hunting for other companies and uncensored-model suggestion: not our business.
- JetBrains Air sponsor link: advert.
- Abliterated (refusal-removed) models: not adopted; a vendor refusal is fixed by rewording the brief or taking another lane, not by removing safeguards.
- Edge0 sponsor segment and buying DGX Spark, Mac Studio or GPU hardware: sponsor advert, and no new spend.
- Local models as a daily driver: he himself says not for critical work; subscriptions-only rule applies.
- AI girlfriend and doomsday-box asides: not our business.
- Renting RunPod/Lambda GPUs: metered spend, needs Phill's approval.
