---
type: wiki
updated: 2026-06-30
tier: tier-3
tags: [source-ingest, ingested-2026-06-30]
---

# Prompt & Loop Engineering patterns (June 2026)

⚠️ Tier-3 (YouTube/blog clippings) — directional signal only, figures not citable as fact.

## I Stopped Prompting AI One Task At A Time. This Works Better. (Nate B Jones)

**Source:** `Sources/Completed/I Stopped Prompting AI One Task At A Time. This Works Better..md` — tier-3 — ingested 2026-06-30

**Relevance:** Direct conceptual match to Pi-CEO/Mission Control: the loop / loop-of-loops + edge-triggered-stop pattern is exactly the autonomous-routine + escalate-on-change architecture, and his "ladder use cases into Linear tickets then PRDs" example mirrors the existing pipeline.

### Summary
Nate B Jones argues the leverage in AI shifts from one-off prompting to "loops" — recurring jobs with memory that notice what changed and stop where human judgment matters — and then to a "loop of loops," a control pattern where multiple loops notice each other and hand off context (e.g. a school-trip loop waking packing, weather, schedule, and calendar sub-loops, drafting a text to the other parent but stopping before sending). His framing: apps digitized every piece of life but left the wiring between them on the human; loops live between apps and organize your attention so you're only woken when it matters. He stresses safe boundaries — an agent that never asks is dangerous; give it world state, reasonable choices, and an action you're comfortable with, then loop. The piece is conceptual (a teaser for a Friday build walkthrough) rather than a how-to, with no metrics or technical specifics.

### Key facts
- A prompt is one request; a loop is one recurring job with memory; a loop of loops is when recurring jobs notice each other, share what changed, and stop at your boundaries.
- Example loop: 'Every Monday give me the top 50 tweets in AI organized by theme, then do it again next Monday.'
- A loop of loops in simplest form looks across two source loops (e.g. Twitter loop + Google AI-news loop), aggregates, and gives a perspective on what matters today.
- The difference between prompting and the loop space is described as '99% of your mental effort.'
- Four questions that define a good loop: What can it do safely? What should it ask? What record should it leave behind? How would it get smarter for next time? (plus: what other recurring job should know about this?)
- Safety guidance: don't pick banking for a first loop of loops; pick something tedious-but-low-stakes you can 'chuckle' about if it runs off the rails — e.g. filling out product use cases, laddering them into Linear tickets, then another loop tackling PRDs.
- The message loop drafts a text to the other parent but stops before sending — human stays in the send decision.

### Entities
Nate B Jones, AI News & Strategy Daily, Claude, Codex, Anthropic, Linear, Substack

## I Was The Only Thing Connecting Claude, ChatGPT, and Codex. So I Built My Replacement. (Open Engine)

**Source:** `Sources/Completed/I Was The Only Thing Connecting Claude, ChatGPT, and Codex. So I Built My Replacement..md` — tier-3 — ingested 2026-06-30

**Relevance:** Directly validates Pi-CEO's Linear-as-shared-queue agent-handoff substrate (board_mandates, claim-locks, receipts, agent-ready tickets) — external corroboration of the ticket-as-coordination-plane pattern already in use.

### Summary
Nate B Jones argues the real bottleneck in 2026 multi-agent workflows is not model capability but the handoff between agents, where the human becomes "the hallway" manually carrying context, sources and review between Claude, Codex, ChatGPT, OpenClaw and Hermes. His solution, "Open Engine," is a shared task queue (he uses Linear) that both humans and agents can read and write, so agents from different vendors coordinate indirectly through tickets rather than direct integration. A good ticket specifies the outcome, owner, background, what the agent may do, where it must stop, and what it must show when done — shifting work from "prompt mode" (asking for an answer) to "work mode" (a reviewable, accountable result). The protocol uses claim-locks, status transitions (agent to-do → agent working → needs input → agent done), and "receipts" so work is auditable without reading chat transcripts. He packages it as a guide with five components: a Linear queue plus four agent skills (setup, status, run-a-queue, smoke test).

### Key facts
- Open Engine guide has 5 components: a Linear queue (ticketing system) plus four skills — setup skill, status skill, a queue-run skill, and a smoke test
- Status flow: agent to-do -> agent working (with claim-lock + 'agent claimed' receipt) -> needs input (asks exact blocking question) -> agent done
- Claimed positioning: Claude is better at front-end design; OpenAI/Codex has a strong reputation for back-end engineering
- Cross-vendor handoff example: Codex writes a self-contained Linear issue assigning a task to Leo's agent (Claude), labels it 'agent instructions', Claude picks it up on its own heartbeat
- Prior framing 'Open Brain' = memory you control between agents; 'Open Engine' = the next piece, how work moves once AI can remember
- The friend persona juggles at least 5 different AI systems; often sees 6 different tools between two people
- Smoke test = create an issue 'say hello from the queue', assign to a human or agent, give it an instruction label, verify it can move to done
- Author explicitly says it works with OpenClaw and Hermes as a skill — 'not an anti-openclaw sentiment'

### Entities
Nate B Jones, AI News & Strategy Daily, Open Engine, Open Brain, Linear, Jira, Claude, Claude Code, Codex, ChatGPT, OpenClaw, Hermes, Slack, Substack

## Stop Prompting Claude. Start Loop Engineering.

**Source:** `Sources/Completed/Stop Prompting Claude. Start Loop Engineering..md` — tier-3 — ingested 2026-06-30

**Relevance:** Direct conceptual map onto Pi-CEO's existing loop substrate (improve-system B.U.I.L.D. loop, curator-scheduled-tasks, orchestration skills, opus-adversary separate-agent verification, markdown memory) — validates the skill-driven loop + verification-via-separate-agent + memory-file pattern already in use.

### Summary
A YouTube explainer by Austin Marchese framing "loop engineering" — citing Boris Cherny (Claude Code creator) and Peter Steinberger saying they no longer prompt Claude directly but write self-prompting loops that run until a goal is verified. A loop is a prompt that re-runs until a defined goal is complete, and is justified only when a 4-condition test passes: the task repeats, has a clear definition of done, you can afford token waste, and the loop has all tools needed to verify. He decomposes a working loop into building blocks: a trigger (/loop local interval, /schedule cloud cron, or a custom orchestration skill), battle-tested execution skills, paired goal+verification (bridging abstract quality to a verifiable approved/not-approved or 1-10 score, ideally judged by a separate agent/sub-agent), and output+memory (a markdown notes file so the loop improves and stops repeating mistakes). Practical guardrails: "loop training mode" pauses at every step for human approval on first runs to avoid burning tokens, and less-quantifiable goals must be broken into smaller loops with human checkpoints at high-leverage decision points.

### Key facts
- Quotes Boris Cherny (creator of Claude Code): 'I don't prompt Claude anymore... My job is to write loops.'
- Peter Steinberger (creator of 'Open Claude'/CLI) echoes: design loops that prompt your agents instead of prompting agents directly
- 4-condition test for building a loop: (1) does the task repeat, (2) is there a clear definition of done, (3) can you afford to be wasteful (token cost), (4) does the loop have all tools needed to verify/complete
- Building blocks: trigger, execution skills, goal+verification, output+memory (titled '5 building blocks' but presenter says four)
- Three trigger types: /loop (local interval, stops when laptop closes), /schedule (cloud cron, e.g. 8:00 a.m. daily), custom loop orchestration skill (presenter's preferred method)
- Verification pattern: bridge abstract quality to verifiable output via a review skill returning 'approved/not approved' or a score 1-10
- Recommends separate-agent verification for less bias — via Codex plugin or Claude sub-agents
- Memory: Anthropic docs cited — 'Provide a place to write notes, as simple as a markdown file'; quote 'The agent forgets, the repo doesn't' (attributed to Adadi Asmani)
- 'Loop training mode' guardrail: loop pauses at every step for approval on first runs ('Quick check before I burn the tokens')
- Author self-claims: COO of a $25M+ tech startup (IYK), $20M+ real estate portfolio, 100k+ followers; 6,000+ people through his email series

### Entities
Austin Marchese, Boris Cherny, Peter Steinberger, Anthropic, Claude Code, The Incubator, BuildPartner.ai, IYK, Codex

## The most important concept to learn in AI... (Alex Finn — local AI masterclass)

**Source:** `Sources/Completed/The most important concept to learn in AI....md` — tier-3 — ingested 2026-06-30

**Relevance:** Validates Pi-CEO's Hermes-orchestrated ambient-agent pattern (always-on local models scanning code + mining opportunity signal) and the Tailscale mesh as the cross-device substrate — but treat the model names/policy claims as hype, not fact.

### Summary
Alex Finn argues that running AI models locally ("becoming sovereign") is now the most important skill to acquire, citing a framed near-future where governments restrict frontier-model access to hand-selected users and hardware prices spiral out of reach. He walks through a home AI lab (multiple Mac Studios, Mac Minis, a DGX Spark, a self-built RTX 5090 rig) and a hardware taxonomy by unified-memory vs bandwidth tradeoffs: Macs = high memory/low bandwidth, AI workstations (DGX Spark, AMD Halo) = medium/medium, GPUs (5090, RTX 6000 Pro) = low VRAM/high bandwidth. The killer-app argument is always-on, unlimited, private 24/7 ambient agents — continuous codebase security scans and round-the-clock Reddit/X opportunity-mining — that would be cost-prohibitive on metered cloud APIs. He names Tailscale (private mesh network across devices) and Hermes/OpenClaw as the essential free software glue that lets an orchestrator agent load and route work across local models on any device. Much of the framing (banned frontier models, garbled model names) is speculative/hype, but the architecture pattern of local-model ambient agents is the durable signal.

### Key facts
- Presenter's home AI lab: 3x Mac Studio 512GB, 2x Mac Mini, 1x DGX Spark, plus a self-built RTX 5090 rig; total spend cited ~$40,000
- Self-built 5090 computer cited at ~$9,000; adding 128GB RAM would have cost $4,000 extra
- Mac architecture = high unified memory, low bandwidth (can load big models, runs slow); GLM 5.2 cited as a 250GB model loaded on a Mac Studio 512GB
- DGX Spark = 128GB unified memory, medium bandwidth; RTX 6000 Pro = 96GB VRAM at ~$12,000; RTX 5090 = 32GB VRAM, very high bandwidth/fast
- Apple device prices cited rising 20-25%; Mac Minis 'not less than $1,500'
- Software stack: Tailscale (private mesh network across all devices) + Hermes or OpenClaw (orchestrator agent that loads/routes local models) — both free
- Local-model use cases shown: 24/7 codebase security scans, database anomaly detection, and a model scraping Reddit/X every ~20 minutes ranking business/SaaS opportunities with sources
- Claimed GLM 5.2 tests 'just as smart as Opus 48'; presenter's startup named Henry Intelligent Machines (meethenry.ai); his app CreatorBuddy.io cited at $300k/yr

### Entities
Alex Finn, Hermes Agent (Nous Research), OpenClaw, Tailscale, GLM 5.2, DGX Spark, RTX 5090, RTX 6000 Pro, Mac Studio 512GB, Vibe Coding Academy, Henry Intelligent Machines / meethenry.ai, CreatorBuddy.io, Ornith 1.0

## This "Karpathy System" could 701x your AI Workflows (86,000 GitHub Stars!)

**Source:** `Sources/Completed/This "Karpathy System" could 701x your AI Workflows (86,000 GitHub Stars!).md` — tier-3 — ingested 2026-06-30

**Relevance:** Maps directly to the B.U.I.L.D./improve-system loop — validates the locked-scoring-file + overnight hill-climb pattern, with a useful must-have/nice-to-have screen for which Pi-CEO assets are safe to auto-optimize (objective metric, fast loop, write access).

### Summary
A Dream Labs AI YouTube clipping repackaging Andrej Karpathy's open-sourced "Auto Research" repo into a business-marketing playbook. The core idea is a three-file self-improvement loop: a human-locked instructions file, an editable asset file, and a tamper-proof objective scoring file; the AI agent mutates the asset, scores it, keeps winners and discards losers in repeating loops overnight without human involvement (evolutionary/hill-climbing search). The video argues this can be pointed at any business asset that meets three must-haves (objective scoring, fast feedback loop in minutes/hours, AI has write access) plus three nice-to-haves (high feedback volume, cheap-to-fail iterations, consistent measuring sticks). It demos three loops set up via a "master prompt" pasted into Claude Code: website speed, cold-email subject lines, and Facebook ad variations — though only the website demo shows real results; the email and ad demos use mocked data. Heavy on hype framing ("701x", "meat computers", singularity) with promotional CTAs for the creator's paid community.

### Key facts
- Claimed 86,000 / 85,000 GitHub stars for Karpathy's Auto Research repo (title vs transcript differ)
- Karpathy's tweet got 11 million views; his own LLM agent found an 11% improvement after 83 experiments on a 5-minute loop
- Shopify CEO Tobi Lutke: +19% score after 8 hours / 37 experiments overnight; later 53% faster with 61% fewer object allocations on the liquid codebase
- Eric Seu claim: '701 times faster' — 36,500 experiments/year vs ~30 experiments/year for most marketing teams
- Karpathy's three files: program (instructions), train (asset), prepare (scoring) — relabeled instructions/asset/scoring in the video
- Three must-haves: objective scoring, fast feedback loop (minutes-hours not weeks), AI write-access to the asset
- Three nice-to-haves: high feedback volume, cheap to fail, consistent measuring sticks
- Live Test 1 (website): 800ms baseline down to 90.5ms per Claude Code report; Tests 2 and 3 used mocked data
- Setup is via a 'master prompt' pasted into Claude Code that builds the 3-file system
- Gary Tan (YC): 'One GPU, 100 ML experiments overnight... the bottleneck is your program.md'

### Entities
Andrej Karpathy, Auto Research, Dream Labs AI, Claude Code, Anthropic, Tobi Lutke, Shopify, Gary Tan, Y Combinator, Chamath Palihapitiya, Eric Seu, Nick Sareev, Nano Banana, SmartLead AI, ManyChat
