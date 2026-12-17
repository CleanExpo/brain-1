---
type: creator-intel
handle: aiDotEngineer
name: AI Engineer
channel_id: UCLKPca3kwwd-B59HNr-_lvA
youtube: https://www.youtube.com/@aiDotEngineer
x: "UNVERIFIED: candidate poteto (from channel page; conference channel, so likely a speaker, not the channel owner)"
read: 2026-12-15
videos_read: 5
---

# AI Engineer (@aiDotEngineer)

**Who:** Conference channel; each video is a different speaker's talk (Joe Zein of Soal Labs, Kent C. Dodds, UiPath's Chibi Vikram and Kevin Bernstein in the three read).
**Focus:** Practitioner talks on agents, data for agents, automation orchestration.
**Useful for Synthex:** High. The Soal Labs data pipeline and Kent Dodds' PR-trust loop map straight onto an internal marketing agency's data and release discipline.

Coverage: all three crawled at 60,000 characters. Soal Labs (about 26k) and UiPath (about 15k) are complete; the Kent C. Dodds text is cut at 60,000 characters mid-sentence (disaster-recovery story), so the end of that talk is not captured. Transcripts are auto-captions, so some product names are garbled.

## Videos read
| Date | Title | URL | Read via |
|---|---|---|---|
| not in crawl | From Filesystems to Databases (Joe Zein, Soal Labs) | https://www.youtube.com/watch?v=EQHbmhPT4oY | Exa crawl, full transcript |
| not in crawl | Closing the Agentic Loop (Kent C. Dodds) | https://www.youtube.com/watch?v=Zo4hSRXD1Ww | Exa crawl, transcript to ~60k chars (truncated) |
| not in crawl | Your Automation Is Overthinking It (UiPath) | https://www.youtube.com/watch?v=L7hEflQAQeg | Exa crawl, full transcript |
| 2026-12-09 | AFK Engineering (Part 1): From Terminal to Remote Agents (Ivan Leo, Google DeepMind) | https://www.youtube.com/watch?v=GURwzKssTnk | Exa crawl at 60000-char limit, full transcript (about 31k chars) |
| 2026-12-14 | Multiplayer Software Factories (Patrick Debois, Tessl) | https://www.youtube.com/watch?v=jff02Et8VvA | Exa crawl 2026-12-15, full transcript (about 27k chars, 32 min) |

## Practices worth copying
| # | Practice | Video (URL + rough timestamp) | Fits which project |
|---|---|---|---|
| 1 | Own the data layer: model, harness, tools and skills are rentable commodity; only your own records and decisions are a moat. Put them in one Postgres system of record with three tiers (raw evidence, resolved facts, derived judgment such as rules and learnings), served to the agent over several small MCP servers, one per permission boundary. | EQHbmhPT4oY, 5-35% | Synthex, Unite-Group |
| 2 | Cheapest-first cascade: crawl, dedupe (hash then near-duplicate), classify into about 10 exclusive classes, parse, extract, resolve, load, serve. Rules first, small model second, large model only for what is left; zero model calls for crawl, dedupe, classify. | EQHbmhPT4oY, 35-60% | Synthex (client and campaign archive), CARSI |
| 3 | Extraction as a typed schema handed to the model as a forced tool call; every field stores source page, confidence and run ID, enforced in the database. | EQHbmhPT4oY, 60-82% | Synthex, RestoreAssist |
| 4 | Entity resolution with thresholds (above 0.95 auto-merge with spot checks, 0.5-0.95 to a person, below 0.5 apart); every merge logged and reversible. | EQHbmhPT4oY, 60-82% | Synthex (contact and client records) |
| 5 | Serving: each MCP tool is one typed SQL query so results are small and deterministic; writes land as proposals for human confirmation; confidence router (high auto-accept with sampling, middle to a person, low re-extract) with one review screen under every stage. | EQHbmhPT4oY, 82-100% | Synthex, Unite-Group |
| 6 | Trust ladder: automate what you currently approve every time, then move up a level. Three pillars: good PRs, review and verification, limited blast radius. | Zo4hSRXD1Ww, 18-25% | Synthex, Unite-Group |
| 7 | Primitives map: a YAML (not markdown) map of the codebase surfaces so checks are deterministic; short agents.md (he enforces under 21 lines with a build test); ADRs written in conversation with the agent. | Zo4hSRXD1Ww, 25-50% | Synthex, Unite-Group |
| 8 | PR template with intent, one-way vs two-way door, cleanup, why, manual verification and a system-changes diagram; two-way changes auto-merge, one-way wait for the human. | Zo4hSRXD1Ww, 50-72% | Unite-Group (fits our gate if merge stays human) |
| 9 | Deterministic "ship PR" tick script (read state, return next step, check the deployed SHA is live) and a risk policy: auth, secrets, billing, data migrations, destructive changes wait for the human. | Zo4hSRXD1Ww, 72-92% | Synthex, Unite-Group |
| 10 | Friction log: after shipping, ask the agent what was hard; agents file issues, a decision model groups them, fix PRs are ready next morning. | Zo4hSRXD1Ww, 72-92% | Synthex |
| 11 | Use a fast cheap model for yes/no gates between deterministic steps, escalate to a tool-calling agent only when it says evidence is insufficient, human at the end. | L7hEflQAQeg, 25-55% | Synthex (lead triage, content QA), RestoreAssist |
| 12 | Hill-climbing harness: give a coding agent an existing eval set, the score to beat and the APIs, and let it search overnight (14-hour run). | L7hEflQAQeg, 55-75% | Synthex (prompt evals) |
| 13 | Category distillation: LLM designs categories, cheap model fills buckets over millions of items, LLM refines, then only the cheap model runs in production. | L7hEflQAQeg, 75-92% | Synthex (classifying inbound email, comments) |
| 14 | Define "what good looks like" including proof (linter run, before/after screen recording attached to the PR) instead of dictating steps; the agent finds its own path | GURwzKssTnk, early-middle | Synthex, RestoreAssist |
| 15 | End-of-day voice dump into plain markdown, so later questions (status, a six-month review) have raw context to query | GURwzKssTnk, middle | Synthex, Unite-Group |
| 16 | A "grill me" intake skill: the agent asks questions until unwritten priorities and dependencies are on file | GURwzKssTnk, middle | Synthex |
| 17 | Build a personal writing-voice skill from your own sent messages (agent scraped them and found the habits) | GURwzKssTnk, middle | Synthex (internal drafts only) |
| 18 | Daily audit automation: which skills were used, how was the agent corrected, can a cheaper model do the task; repeated corrections become deterministic lints that fire fast before the agent says done | GURwzKssTnk, second half | Synthex |
| 19 | Tool growth path: spot the friction, start with a simple bash helper, grow it into a CLI only if the problem keeps returning; for sites without an API the agent explores once, then writes a script so later runs are quick | GURwzKssTnk, second half | Synthex |
| 20 | Split work by ownership before agents start: by area (billing, auth), then file, then function; each agent claims a task and records the files it will touch in the ticket so others see it | jff02Et8VvA, 5:29-7:30 (about 20%) | Synthex, Unite-Group |
| 21 | Freeze more than code per agent: version test data, context and API state so a test does not change mid-run (fork memory, disk, APIs, not just a worktree) | jff02Et8VvA, 7:31-8:36 (about 25%) | Synthex |
| 22 | Check combined intent, not just green tests: two valid changes can break each other (a total changing to cents while a new invoice page assumes dollars); test combinations of pending PRs in a speculative merge queue | jff02Et8VvA, 10:14-13:20 (about 35%) | Synthex, Unite-Group |
| 23 | Agents offer options (A, B, C) rather than open questions; keep a decision ledger of who decided what, separate from the ticket text | jff02Et8VvA, 15:45-19:00 (about 55%) | Synthex, Unite-Group |
| 24 | Daily factory summary written per audience (engineering, sales, support) so non-engineers keep up with fast change | jff02Et8VvA, 21:47 (about 68%) | Unite-Group, Synthex |
| 25 | Treat the agent setup as a product with an owner (a "factory engineer"): weekly or nightly maintenance loop for stale context, skills and standards; per-feature cost budget to stop runaway agents | jff02Et8VvA, 23:14-28:00 (about 75-90%) | Synthex, Unite-Group |

Repeats #6 and #9 (risk tiers, canary, human for high risk, easy recovery by design): jff02Et8VvA, 19:05, adds that risk can be read from which folder changed.

## Tools, models and MCPs named
| Name | What they use it for | Claim tag |
|---|---|---|
| UiPath Maestro (Orchestrate and Flow) | Orchestrating agents, APIs, documents, people, robots; BPMN, Case and Flow modelling | VERIFIED https://www.uipath.com/product/maestro (page opened this task) |
| Postgres, pgvector, pg_trgm, dbt, row-level security | System of record, blocking, transforms | UNVERIFIED |
| PyMuPDF, pdfplumber, Tesseract, PaddleOCR, openpyxl, spaCy, GLiNER, Splink, NetworkX/igraph, RapidFuzz | Parsing, OCR, extraction, record linkage | UNVERIFIED |
| Claude with tool-calling, Haiku, Qwen | Extraction and cheap classification | UNVERIFIED |
| Official MCP Python SDK | Serving small MCP servers | UNVERIFIED |
| Cursor, Devin, GitHub, Discord, Cloudflare Workers | Kent's factory stack (donated credits) | UNVERIFIED |
| "J/Jev" fast small model and "Astra" agent (UiPath, names garbled) | Fast classification; hill-climbing | UNVERIFIED |
| Antigravity (app, CLI, IDE extension), Gemini 4 Carbon | Google's agent harness and model he works in; automations, hooks, skills, sub-agents, swarms, remote VM projects | UNVERIFIED (speaker statement; Google DeepMind employee) |
| Remote project VMs (Debian, 8 GB RAM, 20 GB disk per thread) | Cloud sandboxes per thread | UNVERIFIED (speaker statement) |
| Tessl (speaker's employer), concurrent.cd (his site cataloguing multi-agent factory practices) | Vendor product; reference site | UNVERIFIED (creator statement) |
| Speculative merge queue / merge train | Test combinations of PRs ahead of landing | UNVERIFIED (creator statement) |
| GitHub project "Ace" (raised by an audience member) | Comparable multiplayer factory platform | UNVERIFIED (audience statement) |

## Claims to check
- Soal Labs about 30 engineers; clients with 20 to over 100 billion in assets. UNVERIFIED.
- Exact-hash dedupe catches 25-35% of files, near-duplicates another 25-40%; chunks about 4,000 characters with 10% overlap. UNVERIFIED.
- Foundation Capital coined "context graphs" around December 2025. UNVERIFIED.
- Kent Dodds: 1.5 million lines (about 3 million shipped), $20-25k of donated credits, org support built in a weekend, about 100 ADRs, PocketOS incident where an agent deleted a production volume and same-volume backups. UNVERIFIED.
- UiPath: about 50x faster and 7.1x cheaper than a standard LLM call; re-ranking score 0.866 to 0.889; fraud demo 4.97 of 5; 10,000+ customers. UNVERIFIED.
- Ivan Leo (Google DeepMind): about 1,800 threads in six months; a Carbon run lasting 24 to 36 hours; an agent booking a DMV appointment and making brokerage transactions: UNVERIFIED speaker anecdotes. Antigravity harness is the one Gemini models are co-trained on: UNVERIFIED, vendor employee.
- Debois talk (jff02Et8VvA): the factory turns on more PRs and more CI cost than teams expect; agent incidents and factory-maintenance tickets arrive as new ticket types; "worst case is my blog is down versus I took down the bank" framing for risk. All UNVERIFIED speaker statements. His team plans per-feature cost budgets and a nightly or weekly maintenance loop (stated as work in progress).

## Not adopted
- Fully automated "dark factory" to production (jff02Et8VvA): the speaker himself calls it risky; conflicts with human-merge default.
- Per-customer one-off product versions and customer vibe-coding on top of a product (jff02Et8VvA, Q&A): not relevant to an internal marketing agency.
- Private-equity ontology and fund-admin integrations: wrong domain.
- UiPath RPA robots and Maestro as a purchase: pattern useful, enterprise licence not needed.
- Kent's "agents merge without me looking" for low-risk PRs: conflicts with Unite-Group's human-merge default.
- Local-inference rigs costing about $100,000: no case for it.
- Agent making brokerage trades, bank-site logins and expense filing by cookie reuse: not adopted; money moves and credential handling are outside the agent's authority here.
