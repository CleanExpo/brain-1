---
title: "Agent Skills — the open SKILL.md standard"
slug: agent-skills-open-standard
domain: agent-engineering
subtopic: skills
source_type: documentation
institution: "agentskills.io / Anthropic"
authors: ["Anthropic","Agent Skills contributors"]
url: "https://agentskills.io/specification"
published: 2026
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [skills, skill-md, progressive-disclosure, open-standard, claude-code, codex, portability]
status: verified
---

# Agent Skills — the open SKILL.md standard

> **Source:** agentskills.io specification + Anthropic platform docs + Claude Code docs · [spec](https://agentskills.io/specification) · [platform](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) · [claude code](https://code.claude.com/docs/en/skills) · retrieved 2026-08-15
> **Evidence grade:** A1 — the canonical specification plus the two first-party implementations' documentation.

## Why this matters
This is the single highest-leverage finding for CARSI. The repo currently carries **23 `skills/*.skill.md` files in a bespoke format that no agent runtime loads**, and exactly one real Agent Skill (`.claude/skills/carsi-course-production/SKILL.md`). Converting the former to the standard turns a static docs folder into on-demand agent capability at near-zero context cost.

## Key claims
- A skill is "a folder containing a `SKILL.md` file". Directory layout: `SKILL.md` (required), plus optional `scripts/`, `references/`, `assets/`.
- **The spec has exactly six fields:** `name` (required; 1–64 chars, lowercase `a-z0-9-`, **must match the parent directory name**), `description` (required; 1–1024 chars, what it does AND when to use it), `license`, `compatibility`, `metadata`, `allowed-tools` (experimental). Anthropic adds that `name` cannot contain the reserved words "anthropic" or "claude".
- **Progressive disclosure, three levels:** metadata always loaded (~100 tokens/skill) → SKILL.md body on trigger (keep under 5k tokens) → bundled resources on demand (zero cost until read; **scripts run via bash so only their output enters context**).
- **Portability is real and broad.** The standard "was originally developed by Anthropic, released as an open standard". Named adopters include Claude Code, Claude, **ChatGPT & Codex, Cursor, GitHub Copilot, VS Code**, Gemini CLI, OpenCode, Goose, JetBrains Junie, Hermes Agent and ~30 more.
- **Portability constraint (critical):** Claude Code accepts many extra frontmatter fields (`argument-hint`, `context: fork`, `paths`, `model`, `effort`, `hooks`, `disable-model-invocation`, …). Outside Claude Code **only the six spec fields are legal** — claude.ai uploads and the Skills API hard-error on anything else.
- **Path differs by runtime:** Claude Code reads `.claude/skills/<name>/SKILL.md`; **Codex reads `.agents/skills/`** (plus `$HOME/.agents/skills`, `/etc/codex/skills`) — https://developers.openai.com/codex/skills/
- Discovery: only `name` + `description` sit in context at startup. "The `description` is what Claude matches your request against." Listing budget scales at **1% of the model's context window**; each entry capped at 1,536 characters.
- **Stickiness:** once invoked, the rendered SKILL.md "enters the conversation as a single message and stays there for the rest of the session" — Claude Code does not re-read the file. After auto-compaction it re-attaches the first 5,000 tokens of each recent skill under a combined 25,000-token budget.

## Authoring rules (Anthropic's own best practices)
- Keep SKILL.md **under 500 lines**; references **one level deep** only; any reference file over 100 lines needs a table of contents.
- Descriptions in **third person**, with trigger keywords, stating WHAT and WHEN.
- Prefer **gerund names**: `processing-pdfs`, `writing-server-actions`.
- Match degrees of freedom to fragility: prose where many approaches work, exact scripts where operations are fragile.
- Build **evals before documentation** (`skill-creator` plugin stores them in `evals/evals.json` and benchmarks with-skill vs without-skill pass rate).
- "Every line is a recurring token cost. State what to do rather than narrating how or why."
— https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

## Related
[[anthropic-dynamic-workflows-claude-code]] · [[nous-hermes-agent]] · [[google-open-knowledge-format]]
