---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=_IK18goX4X8
---

# Ralph Wiggum: Overnight Coding via a Bash For-Loop

## Why this matters
Ralph Wiggum (credited to Geoffrey Huntley) replaces agent swarms, meshes, and multi-phase plans with a bash for-loop that re-invokes one CLI coding agent against a PRD checklist until every item passes. Pocock now writes most of his code this way and reports it beats every orchestration setup he has tried — but only because Opus 4.5 / GPT 5.2-class models are finally good enough to carry a loop this simple. It is a direct blueprint for the estate's nightshift autonomous runs.

## Mechanics
- `ralph.sh <max_iterations>`: `set -e`, then a for-loop that runs the coding agent CLI (Claude Code, opencode, codex — any CLI agent works) once per iteration, capped at max iterations as a backstop against never terminating.
- Two files are passed in every iteration:
  - **`plans/prd.json`** — user stories with acceptance criteria ("verify three orange dots appear below the clip") and a `passes: true/false` flag per item. PRD and to-do list in one; the sprint is designed as its end state, and adding work = adding an item (no re-sequencing a phase plan). Format follows Anthropic's "Effective harnesses for long-running agents".
  - **`progress.txt`** — free-text, append-only log of learnings; the LLM's memory across context resets, deleted at sprint end. Prompt must say **append**, not update — "update" makes it rewrite the whole file.
- Prompt steps: pick the **highest-priority** feature (explicitly not "the first in the list" — it defaults to that), work on **only that one feature**, mark the PRD item `passes: true`, append progress ("leave a note for the next person"), git commit.
- One commit per iteration: git history plus progress.txt is how each fresh context learns what was already done.
- Completion sentinel: prompt says output `PROMISE COMPLETE` when the PRD is done; the script greps the echoed output and exits early. Pocock chains a notify CLI (WhatsApp message with iteration count).

## Guardrails — the loop is only as good as its feedback loops
- CI must stay green on every commit: typecheck (`pnpm typecheck`) + unit tests (`pnpm test`) run inside each iteration before commit. "Types, types, types" — the strongest types you can get are the cheapest verifier.
- Anthropic's observed failure: Claude marks features complete **without proper testing** unless explicitly prompted to verify end-to-end as a human user would (browser automation / Playwright MCP). Budget for it: e2e verification is context-expensive, another reason tasks must be small.
- Invest over time in more, higher-quality, non-flaky tests plus an MCP server that lets the agent explore the running app.

## Failure modes
- **Oversized tasks**: one huge PRD item swallows the loop; the whole PRD dance exists to stop the LLM biting off more than one small feature, because output quality degrades as context fills.
- **Amnesiac bad commits**: it commits broken code, then a fresh context can't tell where the breakage came from — small tasks + per-iteration green CI localise the blast radius.
- **Greedy batching**: "do as many as you fancy" reproduces the context-bloat problem the loop was built to avoid.
- **False completes**: `passes: true` without real verification (see guardrails).

## Two operating modes
- **AFK Ralph**: the overnight loop proper — iterations run unattended, human reviews the commit trail in the morning: read the code, test it, amend the PRD.
- **`ralph-once.sh`**: identical prompt, one interactive iteration. Used for hard-to-implement features needing steering, and to learn what the loop actually does before trusting it AFK.
- Net role shift: the human stops being the multi-phase planner and becomes the requirements gatherer / product designer — specify *what* and *how it should behave*, not *how it gets done*.

## Transfers to estate nightshift
- prd.json-with-`passes`-flags + append-only progress log + commit-per-iteration is a drop-in memory/verification harness for [[autonomous-operations-2026]] nightshift runs — sturdier than a single long session.
- Iteration cap + completion sentinel = the runner-level guards nightshift needs; per-iteration green CI matches the full-green-before-handover directive and merge-gate discipline.
- WhatsApp notify maps to the estate's edge-triggered Telegram pings (fire on completion state, not per cycle).
- Complements [[fable-5-loops-ship-75-prs-rasmic-2026-07-11-ingest]] (same loop family, PR-volume angle) and the harness-over-loop caveats in [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]]; same creator's pipeline thinking in [[pocock-skills-v11-wayfinder-pipeline-2026-07-14-ingest]].
