---
title: "Fifteen layers of an AI agent system: in the box, build it yourself, no dependable answer found (sourced map, Nov 2026)"
slug: ai-system-layers-sourced-map-2026-11-12
domain: agent-engineering
subtopic: harness-engineering
source_type: synthesis
institution: "Unite-Group (research lead synthesis of 19 public sources)"
authors: ["Unite-Group research lead"]
url: ""
published: 2026-11-12
retrieved: 2026-11-12
evidence_grade: B2
grounds: [fleet-eng, mission-control]
tags: [harness-engineering, agent-layers, autonomy-levels, verification, memory, continual-learning, calibration, metr, talk]
status: sourced-not-gate-verified
---

# Fifteen layers of an AI agent system (sourced map, 12 Nov 2026)

> **What this is:** a synthesis for a conference talk on what a system built on large language models needs today and what is still missing before one prompt reliably produces a finished job.
> **Status:** sourced; every numbered source reopened by the lead and by Codex (a different vendor) on 12/11/2026, quotes and dates matched with one version correction. No TRD gate PASS exists. Revision 2 was not re-reviewed.
> **Full brief with quotes and limits:** `~/session-handoffs/talk-layers-sourced-brief-20261112.md`. Codex review: `~/session-handoffs/talk-layers-codex-challenge-20261112.md`.

## The one sorting question

What does a builder have to do today to get this layer? Reliability is recorded separately, with its own date. Mixing "ships", "reliable", "needs setup" and "possible at all" in one label was the fault two reviews found in the first draft.

| Band | Layers |
|---|---|
| In the box (ships, on by default or one switch away) | Brain, hands, rulebook, notebook, helpers, code review |
| Build it yourself (parts ship, you wire and check them) | Dispatcher, long memory, trust dial, second pair of eyes, rules with alarms |
| No dependable answer found (in this search) | Proof checker, learning that sticks, honest "I don't know", marks its own work fairly |

Scope: mainly one vendor's documents (Anthropic) plus the papers below. OpenAI pages returned an access error; Google, Devin and GitHub Copilot primary pages were not reached. Not an industry survey.

## Load-bearing findings (each with source and date)

- Written rules are advice; only configured mechanisms enforce. Claude Code docs: "there's no guarantee that it'll follow your instructions"; hooks, deny rules and managed settings are applied "every time, no matter what the model decided to do". Memory files are "context, not enforced configuration".
- Self-grading is biased. Anthropic, 24/03/2026: "agents reliably skew positive when grading their own work"; a separate sceptical evaluator that operates the running app is the reported fix. Pombal et al. (v3, 03/08/2026): judges "can be more than 50% more likely to incorrectly mark them as satisfied when the output is their own".
- Passing tests is not the same as acceptable work. METR, 10/03/2026: "roughly half of test-passing SWE-bench Verified PRs" from mid-2024 to late-2025 agents would not be merged by maintainers.
- Shipped code review is advisory. Claude Code Review reads the diff "without building or running your code" and "never approves or blocks the pull request".
- Citations can be valid links and still not support the claim. Onweller et al., 07/05/2026 (preprint): "link validity above 94%" with "only 39-77% factual accuracy".
- Auto-approval has a published miss rate. Anthropic, 25/03/2026: "The 17% false-negative rate on real overeager actions is the honest number."
- Self-improving agents are not yet dependable learners. Chen et al., 19/10/2026 (preprint): "current self-evolving agents remain incomplete continual learners."
- Long-task reliability drops sharply with the reliability bar. METR data file (read 12/11/2026): Claude Mythos Preview fitted at 1044.78 minutes at 50% and 185.91 minutes at 80% (about 17.4 and 3.1 hours of human-equivalent task length). METR: "Measurements above 16 hrs are unreliable with our current task suite"; page last updated 08/09/2026 and no longer maintained.
- Harnesses go stale. Anthropic, 08/04/2026: "harnesses encode assumptions about what Claude can't do on its own", which "can go stale as models improve"; one workaround "had become dead weight" on the next model.
- A position paper (Zhang et al., 07/05/2026) argues that for long-horizon agents on comparable models the harness "is often a stronger determinant of agent performance than the model it wraps".

## Published autonomy scales (neither is a standard)

- Cloud Security Alliance, Jim Reavis, 28/01/2026, modelled on SAE J3016: Level 0 No Autonomy, 1 Assisted, 2 Supervised, 3 Conditional, 4 High Autonomy, 5 Full Autonomy.
- Feng, McDonald, Zhang, arXiv 2506.12469, 14/06/2025: operator, collaborator, consultant, approver, observer.

## Not established

- Any 2026 measurement of abstention or fabricated results for a current frontier model (newest primary numbers are November 2025).
- Any dated 2027 roadmap from a named lab leader.
- Who must fix the four open layers (harness versus model training) is the lead's inference only.

## Method lesson

A documented limitation does not determine a capability's maturity band. Sort by one question and record limits beside it. See also [[llm-evaluators-self-preference-bias]] and [[barry-zhang-how-we-build-effective-agents-ai-engineer-2025]].

## Sources

1. METR time horizons, updated 08/09/2026: https://metr.org/time-horizons/ (data: https://metr.org/assets/benchmark_results_1_1.yaml)
2. METR, 10/03/2026: https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/
3. Anthropic, harness design, 24/03/2026: https://www.anthropic.com/engineering/harness-design-long-running-apps
4. Anthropic, effective harnesses, 26/11/2025: https://anthropic.com/engineering/effective-harnesses-for-long-running-agents
5. Anthropic, scaling Managed Agents, 08/04/2026: https://anthropic.com/engineering/managed-agents
6. Anthropic, Managed Agents launch, 08/04/2026: https://claude.com/blog/claude-managed-agents
7. Anthropic, auto mode, 25/03/2026: https://anthropic.com/engineering/claude-code-auto-mode
8. Claude Code docs (undated): https://code.claude.com/docs/en/best-practices , https://code.claude.com/docs/en/code-review , https://code.claude.com/docs/en/memory
9. Anthropic alignment blog, 13/07/2026: https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/
10. arXiv 2605.06635, 07/05/2026: https://arxiv.org/abs/2605.06635
11. arXiv 2604.06996, v3 03/08/2026: https://arxiv.org/abs/2604.06996
12. arXiv 2608.02639, 31/07/2026 (stack includes contradictory rules; a lead, not a measure of obedience): https://arxiv.org/abs/2608.02639
13. arXiv 2610.25858, 19/10/2026: https://arxiv.org/abs/2610.25858
14. arXiv 2507.05257, v4 28/06/2026: https://arxiv.org/abs/2507.05257
15. arXiv 2509.04664, 04/09/2025: https://arxiv.org/abs/2509.04664
16. arXiv 2511.13029, 17/11/2025: https://arxiv.org/abs/2511.13029
17. arXiv 2605.23950, 07/05/2026: https://arxiv.org/abs/2605.23950
18. arXiv 2506.12469, 14/06/2025: https://arxiv.org/abs/2506.12469
19. Cloud Security Alliance, 28/01/2026: https://cloudsecurityalliance.org/articles/levels-of-autonomy
