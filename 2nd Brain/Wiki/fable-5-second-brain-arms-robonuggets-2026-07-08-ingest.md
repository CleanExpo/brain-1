---
type: wiki
source: "Claude Fable 5 Built Me My Perfect Second Brain (and why you should too) — Jay E | RoboNuggets (YouTube: https://www.youtube.com/watch?v=VoKiKvgpk78, pub 2026-07-06)"
integrated: 2026-07-08
tags: [fable-5, second-brain, arms-framework, brain-js, deterministic-retrieval, token-savings]
updated: 2026-07-08
---

# Fable 5 — The ARMS Second-Brain (RoboNuggets)

**Tier 3** — creator tutorial. External articulation of the second-brain pattern the estate already
runs; useful as the outside reference our own `brain.js` / Second-Brain Standard mirror.

## Thesis

Point Fable 5 at your whole workspace and have it build a *proper* second brain — not a decorative
Obsidian graph. A good one does three jobs: **maps your whole workspace, cuts token cost, and finds
anything faster than default Claude Code**. If it slows you down or costs more to find files, it's
not worth setting up. The graph visual is only ~30% of the value; the other 70% is faster/cheaper
day-to-day retrieval.

## The ARMS framework (the four layers to get right)

Get these four right and you're ahead of 99% of agentic-tool users:

- **A — Applications:** what's connected to Claude Code (MCP / API / CLI — e.g. Google Calendar,
  Drive, HubSpot). More nodes = more power, but also more trust/risk surface. The graph lets you
  eyeball what to *disconnect* (unused or over-privileged tools).
- **R — Routines:** scheduled background tasks (e.g. a Hermes daily-log skill). More routines = more
  automation/time saved; retire ones you no longer remember setting up.
- **M — Memory:** accumulated business context/files (his = 35k+ files, mapped and cross-linked).
  Fully replaces file-explorer/Finder for locating a document.
- **S — Skills:** the most valuable layer; each skill node shows which files/routines it connects to.

Framework doubles as a **client-facing visualization** — a clearer way to show someone their agentic
OS than a raw folder tree.

## How it works under the hood (`brain.js`)

The system Fable built for him uses custom **deterministic JavaScript (`brain.js`)** invoked at the
*start* of a retrieval task — the same mechanism the estate uses:

1. Strip the query to keywords (discard filler words).
2. Score candidate sources against indexes/reference maps **without opening or reading files**
   (deterministic code, no model call → this is where the token savings come from).
3. Open only the single highest-scoring file; check for the specific answering **section**, not the
   whole file.
4. If that section is a **pointer**, follow the pointer (multi-layer, still deterministic).
5. Only then hand the found answer to the LLM to respond.

**Measured result:** ~30k tokens with the second brain vs ~50k default (GREP/Glob) for the same
lookup — **~40% token savings**, and faster. He had Fable spin up its own repeatable test to verify.

## How to have Fable build one for you (the prompt recipe)

- Run a **`/last-30-days` skill** (Matt Van Horn / Lyft co-founder) to deep-research current
  best-practice second-brain patterns across Reddit/X/YouTube/Hacker News, then feed that + a scan of
  your workspace to Fable.
- Screenshot and hand Fable these open-source memory repos as references: **QMD** (Toby / Shopify —
  semantic search over memory), **gbrain** (Gary Tan / YC), **Graphify** (YC-funded — smarter
  file/folder connections).
- For the graph UI, set a **`/go` slash-goal** so Fable checks its own work for lag and keeps
  optimizing until load < 10s.

## Why it matters to the estate

Direct external validation of our own architecture: the estate's `_system/brain.js`
find/check/bench path and the [[second-brain-standard]] implement exactly this deterministic-score-
before-model pattern, and the ~40% token-saving claim matches our "check the index first, open files
second" rule. The ARMS lens (Applications/Routines/Memory/Skills) is a clean audit grid for our own
MCP-connection sprawl and stale-routine cleanup. Note the source: this pattern is now the mainstream
creator playbook, so our differentiation is execution discipline, not the idea.

## Related

- [[second-brain-standard]]
- [[fable-5-karpathy-llm-wiki-build-herk-2026-07-08-ingest]]
- [[synthex-karpathy-research-council-2026-05-19]]
- [[hermes-agent]]
