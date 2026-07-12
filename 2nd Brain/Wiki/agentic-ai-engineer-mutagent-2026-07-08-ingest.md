---
type: wiki
source: "The Agentic AI Engineer — Benedikt Sanftl & Burak (Mutagent), AI Engineer talk https://www.youtube.com/watch?v=pSto5YaNGUo"
integrated: 2026-07-08
tags: [agentic-engineering, eval-driven-development, diagnostics, orchestrator, multi-agent, observability]
updated: 2026-07-08
---

# The Agentic AI Engineer — Eval-Driven Development Loop

## Thesis
Apply the coding-agent loop to the *building of agents themselves*. The "Agentic AI Engineer" is a multi-agent team steered by an **orchestrator** that runs the full lifecycle — **spec → build → evaluate → (ship) → monitor → diagnose → optimize → repeat** — autonomously. Once you have more than a handful of agents/AI features, the human performing this loop manually cannot scale; doing it agentically fits many more cycles into the same window.

## The two loops
- **Offline loop** (while building): iterate → test → evaluate → improve.
- **Online loop** (after deploy): monitor traces → diagnose → feed back into optimization. Produces multiple agent versions over time.

## Stage-by-stage
- **Spec** (spec-driven dev): capture requirements + success criteria, context requirements, integrations/tools, jobs-to-be-done (and NOT-to-be-done), constraints/boundaries. Spec is a **blueprint isolated from implementation** so you can re-target frameworks (agent space changes fast — Hermes, deep agents, etc.).
- **Build**: coding agent realizes the spec on any chosen harness/framework (Claude Code, Codex, local harness). Keep it swappable — harnesses hit capability roadblocks.
- **Evaluate** (eval-driven development = TDD for agents): the termination gate. An eval suite = metrics/criteria + datasets. You can't pre-guess the full suite — the *complete* suite is a **product of discovery** built up from user feedback + production failures (edge/hard cases). Automated evals beat human eyeballing 200-item datasets (human = bottleneck).
- **Ship**: deploy (code update / platform update / harness).
- **Monitor + Diagnose**: on trigger (trace volume, daily/weekly job), collect failures → structured root-cause analysis → group by root cause (prompt section, missing/malfunctioning tools). Generate new evals to *detect* each mode, then generate remedies.
- **Optimize**: create specific mutations for found failure modes; auto-research-style experiments until the eval suite hits target scores → auto-ship.

## Sharp technical points
- **Evaluate the whole trajectory**, not isolation: was context complete? check every tool output in the chain (one wrong tool output → wrong final output). The harness itself materially affects behavior — another optimization vector.
- **Binary/criteria evals > score evals** for actionable feedback. A failing binary criterion tells you exactly what to fix; scores need a very well-defined rubric or they don't.
- **Calibrate your LLM-as-judge** — same judge scores the same input differently across runs (non-determinism); manage the variance or you can't conclusively say v2 beats v1.
- **Learned failure modes** accumulate as historical data per agent. Upfront cost is deep-reading traces; over time collect **code-checkable indicators** (specific content / tool-call sequences) so you diagnose without reading every trace — reading millions of traces costs more than execution. Use intelligent segmentation + learned indicators to pick a representative sample.
- **Product shape**: orchestrator (runs in your coding env) dispatches sub-agents. Two agents in research preview: **evaluator agent** (builds the eval set/dataset) and **diagnostics agent** (root-causes production traces, emits an HTML artifact with failure-mode tabs, recursive-why chains, an assumptions block for correction, and multi-choice remedies → final markdown task for your coding agent). Connectors pull traces from LangFuse / local transcripts / JSONL; targets include auto-raised GitHub PRs or edits to agent .md files.

## Why it matters to the estate
Second independent source (with [[agents-building-agents-graziano-2026-07-08-ingest]]) converging on the same doctrine we already run: spec-first, eval-as-termination-gate, diagnose-from-traces, fold failures back into the suite. The **binary-eval > score-eval** and **judge-calibration** points are concrete upgrades for our QA/eval gates ([[qa-lead]]). The code-checkable-indicators idea is a cost-control pattern for trace triage across our high-volume agents. Reinforces spec-isolated-from-harness so our Fable/model registry churn ([[research-fable-estate-audit-2026-07-05]]) doesn't force agent rewrites.

## Related
- [[agents-building-agents-graziano-2026-07-08-ingest]]
- [[agentic-engineering-harness-2026-05-21]]
- [[qa-lead]]
- [[self-improving-system]]
- [[agent-memory-patterns]]
