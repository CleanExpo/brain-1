---
type: creator-intel
handle: EricWTech
name: Eric Tech
channel_id: UCOXRjenlq9PmlTqd_JhAbMQ
youtube: https://www.youtube.com/@EricWTech
x: "erictech (candidate, UNVERIFIED; link on channel page, plausible name match, could be a sponsor or other account)"
read: 2026-12-15
videos_read: 5
---

# Eric Tech (@EricWTech)

**Who:** Says he was a senior AI software engineer at Amazon and Microsoft and runs a paid AI-builder community (his statements, UNVERIFIED).
**Focus:** Claude Code habits, AI coding tools, deployment and load testing.
**Useful for Synthex:** High. The 15-lesson Claude Code video is a ready checklist for running agents reliably and cheaply.

## Videos read
All three crawled at 60,000 chars (full transcripts). Because of size, a delegated reader agent produced the structured extraction; I did not read the raw text myself.
| Date | Title | URL | Read via |
|---|---|---|---|
| 2026-12 (latest video 2026-12-01; exact dates not captured) | Google Antigravity 2.0 Is a Game Changer (3 BIG Features) | https://www.youtube.com/watch?v=-fO4nnOyIpM | Exa crawl, full transcript (via reader agent) |
| 2026-12 | How Many Users Can a $20 Server Handle? | https://www.youtube.com/watch?v=Ezu3RpfDXrI | Exa crawl, full transcript (via reader agent) |
| 2026-12 | What 1,000 Hours of Claude Code Taught Me (15 Lessons) | https://www.youtube.com/watch?v=1WPump3Eob8 | Exa crawl, full transcript (via reader agent) |
| 2026-12-09 | Can Your App Actually Scale? I Tested 9 System Design Rules | https://www.youtube.com/watch?v=IQwSgelScFc | Exa crawl at 60000-char limit, full transcript (about 16k chars) |
| 2026-12-12 | The Missing Piece in Every AI Software Factory | https://www.youtube.com/watch?v=JoAWHd70Cps | Exa crawl 2026-12-15, full transcript (35-second sponsored short) |

## Practices worth copying
Positions are rough fractions of the video.
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Do not trust a first output: run a reusable prompt or skill 10 times, count passes, change one thing, keep it only if the count improves (a simple eval). | 1WPump3Eob8, ~10% in | Synthex (prompt and skill QA), all projects |
| 2 | Give the agent a pass/fail check to loop against: tests, screenshot diff, Lighthouse. | 1WPump3Eob8, ~15% | Synthex (landing pages), RestoreAssist |
| 3 | Diagnose before fixing: have it list problems, strike the ones you disagree with, then fix the rest. | 1WPump3Eob8, ~18% | All projects |
| 4 | Let Claude write the prompt: state goal and audience, let it interview you, run the result in a fresh chat. | 1WPump3Eob8, ~22% | Synthex |
| 5 | Loosen the leash: give a definition of done, delete old "never" rules, re-add one only if the problem returns. | 1WPump3Eob8, ~26% | Unite-Group (rules hygiene) |
| 6 | Watch what eats context: disable unused MCP servers and skills, use /context and /compact (he found about a fifth of the window used by MCP tools before the first message). | 1WPump3Eob8, ~0-5% and ~32% | All projects |
| 7 | Prototype with an MCP server, then convert it to a lean custom skill. | 1WPump3Eob8, ~38% | Synthex |
| 8 | Handoff note for fresh sessions: done, decisions, next, broken; correct it, paste into a new session. | 1WPump3Eob8, ~46% | Unite-Group (session handoff) |
| 9 | Use /btw side questions so the main thread is not polluted. | 1WPump3Eob8, ~50%; -fO4nnOyIpM, ~45% | All projects |
| 10 | Parallel sub-agents on scoped areas only (no two on the same area, cap at about 3); fan out cheap models (Haiku or Sonnet) to research, fan in with Opus to decide. | 1WPump3Eob8, ~58-63% | Synthex, RestoreAssist |
| 11 | Keep a backup agent (Codex) sharing one rules file (agents.md) that CLAUDE.md pulls in; keep CLAUDE.md under about 200 lines and re-read it after each model update. | 1WPump3Eob8, ~68% and ~82% | Unite-Group |
| 12 | Record the positive fix, not just the problem; end tasks by asking how it could have been done faster with fewer tokens; use /insights. | 1WPump3Eob8, ~90% | All projects |
| 13 | Planner/executor split: a stronger model plans, a cheaper model executes; a swarm command fans out specialist reviewers (security, QA, regression) after a merged PR. | -fO4nnOyIpM, ~35% and ~65% | Synthex (weekly marketing-QA swarm: brand-voice, claim-evidence, SEO reviewers) |
| 14 | One workspace folder per project, plus a personal "OS" workspace; remote-control URL or QR code to supervise long runs from a phone. | -fO4nnOyIpM, ~5% | Unite-Group |
| 15 | Load test with a step ladder (100 to 10,000 virtual users) and fixed pass/fail gates (p95 under 0.5 s, p99 under 1 s, errors under 1 percent); model realistic user journeys with think time; have Claude run the test from a repo. | Ezu3RpfDXrI, ~25-55% | RestoreAssist (sync and upload endpoints), Synthex dashboards |
| 16 | Test each architecture rule on the same box with the same app and one pass criterion (pages under half a second) instead of trusting textbook rules | IQwSgelScFc, whole video | RestoreAssist, Synthex |
| 17 | Add a cache (even 1 second in the app, better in the web server in front) before buying a bigger server; price is stale data | IQwSgelScFc, test 4 (about 35%) | RestoreAssist, Synthex |
| 18 | Start as a monolith and split only when teams need independent shipping or failure; in his test microservices cost about half the capacity on equal spend | IQwSgelScFc, test 6 (about 55%) | Unite-Group, RestoreAssist |
| 19 | Rent a server for steady traffic; use serverless with a pay-per-request database only for spiky or tiny traffic; for uptime, several small servers behind a network load balancer survive a failure | IQwSgelScFc, tests 5 and 8 (about 45% and 75%) | Synthex (bursty background jobs), RestoreAssist |
| 20 | Give the coding agent read-only access, through one MCP connection, to a catalogue that says which team owns each service and what changed recently; code alone cannot answer ownership questions | JoAWHd70Cps, whole short | Unite-Group, RestoreAssist (idea only) |

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| k6 | Open-source load testing, scripts in JavaScript | VERIFIED (https://k6.io: Grafana k6, open source plus cloud) |
| Claude Code (/context, /compact, /btw, /insights) | Daily coding agent | UNVERIFIED (not checked against Claude docs) |
| Google Antigravity (app and CLI), Gemini "neon/carbon/argon/hydrogen" models | Agentic coding, free tier, remote control, swarm | UNVERIFIED (model names may be mis-transcribed) |
| Cloudways Velocity | Hosting for the load test | UNVERIFIED (promoted with a Black Friday deal; likely affiliate) |
| Codex, agents.md | Backup agent and shared rules file | UNVERIFIED |
| Bun, Fastify, Node, Go, Rust, SQLite, Postgres, MariaDB, Nginx | Runtimes, frameworks and databases in the scale tests | UNVERIFIED (creator statement) |
| AWS Lambda, DynamoDB, Aurora, Fargate, QStash | Serverless options costed in test 8 | UNVERIFIED (creator statement) |
| Port (Context Lake, read-only MCP) | Service and ownership catalogue for agents | UNVERIFIED, sponsor claim |

## Claims to check
- Claude Code opened to everyone in May 2025; Anthropic on pace for over 2.5 billion dollars a year; about 4 percent of public GitHub commits: UNVERIFIED.
- The $20 server (2 cores, 2 GB) passed about 4,000 users and failed near 4,500: UNVERIFIED, one app and one box, will not transfer.
- Verification loops give 2 to 3 times quality (credited to Claude Code's creator): UNVERIFIED.
- CLAUDE.md under 200 lines per Anthropic docs: UNVERIFIED.
- On a $12 box (1 CPU, 2 GB) Go held 6,500 users and Rust 6,900, Laravel 750, Node 3,250, Bun 4,200; Nginx caching lifted 2,500 to 5,250: UNVERIFIED, single-run figures he says vary about 10 percent.
- Monolith held 60,000 users versus 30,000 for the best microservices setup on the same spend; one big Postgres beat replicas and shards on reads: UNVERIFIED.
- Serverless costs $989 a month versus $211 for one 8-CPU server on a normal busy day; $17.75 for four short sales spikes: UNVERIFIED.
- Two app cores held 1.385 million users with a separate 16-core database: UNVERIFIED.
- Sponsor segments (ElevenLabs, workflow tool ads) and his paid community pitch are promotion, not evidence.
- Port is free for up to five seats: UNVERIFIED, sponsor claim.
- Claude Code named the payments team and the new refunds endpoint after connecting: UNVERIFIED, staged demo.

## Not adopted
- Switching from Claude to Antigravity: Unite-Group already runs Claude and Codex lanes.
- Cloudways hosting recommendation: affiliate-flavoured, not our stack.
- Paid community pitch: his own marketing (repeated in the scale video).
- Rewriting stacks in Go or Rust, or sharding: our apps are nowhere near these limits; the numbers are for one app on one box.
- Port product itself: a paid sponsor ad (tracking link in the description); we have no multi-team service catalogue to index. Only the idea of a read-only ownership source is kept.
