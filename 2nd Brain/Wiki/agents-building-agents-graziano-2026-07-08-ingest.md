---
type: wiki
source: "Agents Building Agents — Alfonso Graziano (Nearform), AI Engineer talk https://www.youtube.com/watch?v=aHhB3sjGjkI"
integrated: 2026-07-08
tags: [agentic-engineering, evals, self-healing, harness-engineering, coding-agents]
updated: 2026-07-08
---

# Agents Building Agents — Self-Healing Evals

## Thesis
Building a production agent is a systems problem, not a prompt problem. Use **two agents with different jobs**: the *coding agent* (the builder — writes/changes the target agent's codebase) and the *product agent* (the custom agent you ship). The builder improves the product agent autonomously against an eval suite, opening PRs with reports, escalating to a human only when blocked.

## Key patterns
- **First-principles agent** = an LLM in an agentic loop, connected to tools, able to retrieve context. Everything else (observability, evals) wraps that.
- **Golden dataset** = a test suite for a non-deterministic system. Built with subject-matter experts; defines input + expected output. Expected output can be a value, OR "call this tool", "call this tool with these params", "call this tool chain". Pair it with a **scorer** that emits an accuracy number → baseline + regression detection.
- **Two failure classes**: (1) bad performance on evals; (2) bad performance on live data (messier, wider). Handle separately.
- **Common eval failure modes**: missing the right tools, weak system prompt, no/poor context-retrieval tools. Most optimizations are prompt tweaks + tool additions.
- **AutoAgent** (Graziano's tool, inspired by Karpathy's *auto-research* for ML): a loop where a coding agent (Claude Code) runs evals, forms a hypothesis, changes the agent on a new branch, re-runs evals, keeps the branch on improvement / rolls back on regression, updates a global **memory file** + per-iteration **reports.md**. Naive stat-agent went 18% → 83% in ~10 iterations; a *humanly-optimized production* agent gained +10% (67% → 86%) by finding edge cases, improving tool descriptions, fixing tool logic — without cheating.
- **Guardrail**: humans forbid the coding agent from editing golden datasets/scorers just to pass. Failed-but-promising hypotheses are readable so a human can re-steer.
- **Live-data loop**: collect traces + user feedback (thumbs up/down + note) or SME trace annotations → cluster failure modes → root-cause with coding agent (it has code + trace access) → markdown report with trace IDs → human triage (fix now / later / discard false-positive) → coding-agent fix → ship → use the traces as regression tests. New failure modes are folded back into the golden dataset. Report cadence ≈ once per sprint.
- **Harness Engineering** underpins both loops: build the environment around the coding agent so it can change code, *validate its own changes*, and propose new ones. Ingredients: spec-per-failure-mode, quality gates (lint, unit tests, evals, LLM code review), context engineering, observability.

## Why it matters to the estate
This is the doctrinal blueprint behind our own Mission-Control + evals + AutoAgent-style loop. Directly validates [[agentic-engineering-harness-2026-05-21]] and the self-improving B.U.I.L.D. loop ([[self-improving-system]]). The golden-dataset-as-test-suite and "fold every discovered failure mode back into the eval suite" discipline is exactly the prove-it gate we want on Nexus agents. Pairs with Mutagent's eval-driven loop ([[agentic-ai-engineer-mutagent-2026-07-08-ingest]]) — same idea, second independent source.

## Related
- [[agentic-ai-engineer-mutagent-2026-07-08-ingest]]
- [[agentic-engineering-harness-2026-05-21]]
- [[self-improving-system]]
- [[agent-saas-playbook]]
- [[agent-memory-patterns]]
