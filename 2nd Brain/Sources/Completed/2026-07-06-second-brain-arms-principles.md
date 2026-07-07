---
type: source
component: second-brain-architecture
status: ratified
created: 2026-07-06
source_pdf: ~/Downloads/Second Brain - Principles and Starter Prompts.pdf
related: "[[Claude Fable 5 Built Me My Perfect Second Brain (and why you should too)]]"
author: Jay E (RoboNuggets)
---

# Second Brain — ARMS framework + 5 build principles

Distilled from the RoboNuggets PDF guide + video transcript (2026-07-06). The transcript
lives in [[Claude Fable 5 Built Me My Perfect Second Brain (and why you should too)]].
The author's core caveat: **the principles transfer, the exact system does not** — let the
agent study *this* workspace and build *its* version.

## The ARMS framework

A second brain is an agentic operating system with four layers. Get all four right and
you're ahead of 99% of agentic-tool users:

| Layer | What it is | The audit question |
|---|---|---|
| **A — Applications** | Everything connected via MCP / API / CLI | Missing connection = untapped automation. Unused connection = live risk — disconnect it. More nodes = more power AND more trust surface. |
| **R — Routines** | Scheduled/background tasks (cron, LaunchAgents, Hermes) | A routine you don't remember setting up is a candidate for retirement. |
| **M — Memory** | Accumulated context: files, notes, indexes, reference maps | Can code (not the model) locate the right file from the index alone? |
| **S — Skills** | Reusable capabilities the agent can invoke | Each skill should be visible, openable, and traceably connected to the files/routines it touches. |

The graph/visual view of ARMS is ~30% of the value (communication — especially to clients).
The other 70% is day-to-day retrieval being **faster and cheaper** than default.

## The 5 principles

1. **Research before you build.** Pull what's working for people right now (Reddit/X/YT/HN),
   scan the actual workspace, combine both into a plan. Have the builder interview you
   (≥3 questions) before building.
2. **Stand on proven shoulders.** Study, don't copy: Karpathy's LLM wiki (plain markdown
   the agent writes itself, one small index read first — our OKF layer is this), qmd by
   Tobi Lütke (semantic search over memory), Garry Tan's gbrain (answers cite sources;
   the brain cleans itself), Graphify (notes already form a graph; use the links).
3. **Deterministic code before the model.** Most of a memory lookup needs zero
   intelligence. The ladder: strip question to keywords → score every candidate from the
   index WITHOUT opening files → open only the single best file → read only the answering
   section → follow one pointer if it redirects → only then does the model see anything
   (question + evidence, answered in one go). Milliseconds, because it's code, not model turns.
4. **Keep a small index of everything.** One catalogue file, one line per memory
   (name, link, one-sentence description) + a map of which big doc owns which topic.
   The one habit: every new fact gets a file AND an index line, same step, so the index
   can never drift. A routing note in CLAUDE.md: check the index first, open files second.
5. **Make it prove itself.** Same real questions: fresh default session vs second-brain
   path. Compare tokens (/context) and wall time; verify correctness. If the brain doesn't
   clearly win, keep optimising until it does. Honest finding: for facts already in the
   always-loaded index, default is instantly fast — the brain wins on deep stuff (facts
   buried inside files, multi-file questions, saving new memories).

## The /goal trick

Give the agent a hard pass-fail line and permission to keep working until it's met:
"don't stop until retrieval is clearly faster and cheaper than default, verified by real
tests you run yourself — and keep the test prompts ready so I can rerun them anytime."

## How this maps to OUR estate (2026-07-06 assessment)

- **Principle 4 — already built.** MEMORY.md (one line per memory), skills/index.md
  (router), OKF index.md per vault folder. This is the Karpathy pattern, already live.
- **Principle 3 — was missing.** Retrieval was model-driven (Grep/Glob/Read = the
  "default Claude" losing side of the author's A/B test). Closed by
  [[../_system/brain|_system/brain.js]].
- **Principle 5 — was missing.** No retrieval benchmark existed. Closed by
  `node brain.js bench` (test prompts kept, rerunnable).
- **ARMS audit** — Applications/Routines layers are governed elsewhere
  (context-cockpit, curator-scheduled-tasks); the audit questions above feed those skills.
- **Margot per-project brains** — standard captured in [[../Wiki/second-brain-standard]].
