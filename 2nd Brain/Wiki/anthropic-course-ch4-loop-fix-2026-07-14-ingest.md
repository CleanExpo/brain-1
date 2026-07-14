---
type: wiki
updated: 2026-07-14
source_url: https://x.com/ajitcodes/status/2076501882319810994
---

# Anthropic Course Ch4 — The Fix That Makes Claude Way Smarter: Memory Stores + Dreaming

Chapter 4 (2:50:56–end) contains two Anthropic talks. The headline "fix" is **agent memory** on the Cloud Managed Agents platform: persistent Memory Stores mounted as a filesystem, plus an async "Dreaming" harness that consolidates and enriches memory between sessions — the same pattern this vault's own memory + wiki-ingest loop implements. The second talk (a Claude Code eng leader, ex-Microsoft/Meta) is loop-engineering at the team level: when coding stops being the bottleneck, rewrite the norms around review, planning, and process — and kill what no longer serves.

## The problem: sessions are isolated

- Base case on Cloud Managed Agents: one session at a time, ephemeral. Tell an agent something in session 1, ask in session 2 — "I don't have access to that information."
- No transfer of facts, decisions, or context across sessions limits real-world workflows.

## Fix part 1 — Memory Stores

- A **persistent, filesystem-like store** attached as a resource to sessions. Create as many as needed — scope per org, per user, per workspace; the boundary is yours to define.
- Mounted as a real file system in the session container — deliberately, because it is a powerful interface: the model uses **bash, grep, file reads** to explore and search memory, not a bespoke retrieval API.
- Attach via a `memory_store_id` on session creation, plus:
  - an optional **steering prompt** — what to read/write and focus on (e.g. an investment agent remembers specific signal types);
  - an **access field** defaulting to **read-only** — the session can read but not mutate memory unless granted write.
- Behavior once attached: the agent first checks memory at conversation start; new facts get written (e.g. `sessions.md`); later sessions grep for keywords and recall.
- Management endpoints: list memory files, edit files directly (fix incorrect writes, add facts by hand), add memories via API. Memory files are **versioned** on every change.

## Fix part 2 — Dreaming (async memory consolidation)

- Left alone, agents **dump** to memory on every task — stores grow unbounded, disorganized, and stale. Dreaming is the mitigation: a **batch, async job** (API or console) whose sole job is improving the memory store for future use.
- Inputs: one memory store + a list of session transcript IDs (e.g. dream daily over the last 10–20 sessions), a model choice (Opus for quality vs Sonnet for cost), and optional **custom instructions** (backfill domain details, enforce a desired file structure).
- What the dream harness does:
  - **fact-check** and enrich with details the original agents missed (dates, identifiers, resource links);
  - **consolidate duplicates** and reorganize files; remove what is stale;
  - build an **index file** with slugs pointing at memory files — future agents read the index first instead of doing wide greps, which is cheaper and faster.
- **Non-destructive**: input store is cloned to an **output** store; the dream writes only to the clone. Console shows a diff — a natural human-in-the-loop review point before you retire the old store.
- Architecture: multi-agent — an orchestrator spawns **one subagent per input transcript**, so the dream is *exhaustive by design* (100 transcripts = 100 subagents, nothing skipped). Dreaming itself is built on managed-agent primitives, so the dream session is fully observable/diagnosable.
- Runs minutes to hours depending on transcript volume — the point of async. ~95% cache hit rate on dream sessions; batch-style scheduling and token budgeting are on the roadmap.
- Design intuition: an agent mid-task cannot predict what a future agent will need, so **write more detail down** — dreaming can always prune later. More enriched memory measurably improved recall (timestamps, schedules, resource links the original sessions never captured).

## Three composable layers

- **Session** — one isolated, ephemeral agent run.
- **Memory Store** — connects information across sessions.
- **Dreaming** — organizes, enriches, and de-bloats memory over time, so memory stays manageable and current as session volume scales.

## Loop-engineering: the bottlenecks have moved (Claude Code team talk)

Recurring refrain: **"what served you prior may not serve you any longer."**

- Coding/typing is no longer the expensive part; throughput has exploded. Bottlenecks shift to **verification, review, cross-functional partners, security, and maintenance** of the much larger code volume.
- Processes "quietly stop working" — they never kill themselves; teams just layer more on (the stacked-SLA anti-pattern). Give **explicit permission to kill processes**.
- Norms the Claude Code team rewrote:
  - **Code review**: Claude handles style, lint, PR-feedback fixes, babysitting PRs, adding tests. Humans stay for **expertise, trust boundaries / security-sensitive code, legal, risk tolerance, and product taste** — trust but verify, and re-evaluate the boundary each model generation.
  - **Planning**: fewer design docs; discussion happens **in PRs and prototypes** ("go prototype" beats whiteboarding). Six-month roadmaps are too long at this rate of change; plan just-in-time.
  - **Technical debates: code wins** — generate 3 competing PRs and debate real implementations plus their impact on callers, instead of whiteboard arguments. Building is cheap, arguing is expensive — which raises the bar on team alignment culture (no "last person to check in wins").
  - **Code ownership / knowledge sharing**: roles blur (PMs code, engineers do content/design via Claude); make the **codebase the source of truth** rather than lagging docs. Replace "who made this change?" with the underlying question (regression source? domain expert?) and automate the answer.
  - **Hiring / org**: index on **creative builders with product sense** and **deep systems expertise**, not raw throughput. Keep the org flat and scrappy; every manager starts as an IC and dogfoods the product.
- Double down on: **shift-left verification and automation** — catch bugs at the source so everyone (including non-engineers shipping code) has confidence in their changes.
- Rollout balance: a few mandated core principles (every team member uses Claude; always ask "could Claude do this?"; permission to kill processes), with high agency per pod on triage, standups, on-call, and which workflows to Claudify first.
- Signals it's working: onboarding ramp-up time drops, PR cycle time shortens (a stall here exposes non-AI pipeline gaps), Claude-assisted commit share rises (theirs: effectively 100% for months). But measure the end goal — product quality and reliability — not commit counts.

## Closing playbook

- **Take one action back**: pick your **noisiest workflow** and either automate it with Claude or ask "why are we even doing this?" — and kill it. (His example: one question — "why are we having this?" — cancelled a standing ritual.)
- Open questions he still holds: does an iOS/Android org split still make sense when engineers flex across platforms? How far to push fully-automated review before losing something important? Re-evaluate every model generation — capabilities keep moving the trust/verify line.

## Related

- [[agent-memory-patterns]] — the vault's existing memory-architecture page; memory stores + dreaming are Anthropic's platform-native version of the same pattern.
- [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] — same-day ingest; this chapter's team-norms half is the org-level complement.
- [[prompt-loop-engineering-2026-06]] — loop-engineering fundamentals this chapter builds past.
- [[anthropic-prompting-course-notes-2026-07-14-ingest]] — earlier chapters of the same course.
