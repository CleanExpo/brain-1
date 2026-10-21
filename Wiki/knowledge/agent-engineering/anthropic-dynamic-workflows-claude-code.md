---
title: "Dynamic workflows in Claude Code"
slug: anthropic-dynamic-workflows-claude-code
domain: agent-engineering
subtopic: orchestration
source_type: documentation
institution: "Anthropic"
authors: ["Anthropic"]
url: "https://code.claude.com/docs/en/workflows"
published: 2026-05-28
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [workflows, orchestration, subagents, claude-code, ultracode, anthropic]
status: verified
---

# Dynamic workflows in Claude Code

> **Source:** Anthropic · product documentation + launch post · [docs](https://code.claude.com/docs/en/workflows) · [announcement](https://claude.com/blog/introducing-dynamic-workflows-in-claude-code) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party product documentation for a shipped feature (v2.1.154+).

## Why this matters
This is the real feature underneath most "agent OS" / "greatest AI coding system" framing. It is the only Claude Code primitive where **the plan lives in code rather than in a context window**, which is what makes large fan-outs repeatable and cheap to resume.

## Key claims
- Definition: "A dynamic workflow is a JavaScript script that orchestrates subagents at scale. Claude writes the script for the task you describe, and a runtime executes it in the background while your session stays responsive."
- Launch: **28 May 2026** — "Claude dynamically writes orchestration scripts that run tens to hundreds of parallel subagents in a single session, checking its work before anything reaches you."
- Anthropic's own comparison of the four parallel-agent primitives:
  | | Subagents | Skills | Agent teams | Workflows |
  |---|---|---|---|---|
  | Who decides what runs next | Claude, turn by turn | Claude, following the prompt | The lead agent | **The script** |
  | Where intermediate results live | Claude's context | Claude's context | Shared task list | **Script variables** |
  | What's repeatable | Worker definition | The instructions | Team definition | **The orchestration itself** |
  | Scale | A few per turn | Same | A handful | **Dozens to hundreds** |
- Authoring: triggered by the keyword `ultracode` or natural language; saved from `/workflows` into `.claude/workflows/` (project) or `~/.claude/workflows/` (personal); then runs as `/<name>`. Runtime globals are `agent()` and `pipeline()`.
- Documented limits: **no mid-run user input**; no filesystem/shell access from the script itself; no `import()`; **up to 16 concurrent agents** (fewer when Claude Code has fewer CPUs available, including inside a CPU-limited container); **1,000 agents per run**; size guideline `small`/`medium`/`large` (<5 / <15 / <50) via `workflowSizeGuideline`.
- **Permission asymmetry:** "The subagents the workflow spawns always run in `acceptEdits` mode and inherit your tool allowlist, regardless of your session's mode. File edits are auto-approved."
- **Resume rule (cost-critical):** "Replay follows the order agents started. Cached results stop at the first agent that didn't finish, and every agent that started after that one runs again, even if it completed." Therefore fan out across **many short agents**, not a few long ones. Resume works only within the same session — "If you exit Claude Code while a workflow is running, the next session starts the workflow fresh."
- Bundled workflow `/deep-research` fans out searches, cross-checks, votes on claims, and marks unverifiable claims as *unverified* rather than refuted.

## Adoption notes for CARSI
- The "adversarial verification as a stage" pattern is the documented differentiator over simply spawning more agents — a natural fit for the licence-critical IICRC/CEC guard work, where a false negative is a release blocker.
- Because workflows take no mid-run input, **human sign-off must be modelled as separate workflows**: `/audit` → review → `/fix` → review → `/verify`.

## Related
[[anthropic-loop-engineering-getting-started]] · [[agent-skills-open-standard]] · [[anthropic-cross-session-messaging]]
