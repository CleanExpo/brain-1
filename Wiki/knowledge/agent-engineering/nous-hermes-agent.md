---
title: "Hermes Agent — Nous Research's self-improving open-source agent harness"
slug: nous-hermes-agent
domain: agent-engineering
subtopic: agent-harnesses
source_type: documentation
institution: "Nous Research"
authors: ["Nous Research"]
url: "https://github.com/nousresearch/hermes-agent"
published: 2026
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [hermes-agent, nous-research, agent-harness, skills, mit, local-models, openrouter]
status: verified
---

# Hermes Agent — Nous Research's self-improving agent harness

> **Source:** Nous Research · repo + docs · [repo](https://github.com/nousresearch/hermes-agent) · [docs](https://hermes-agent.nousresearch.com/docs/) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party repository and documentation.

## Why this matters
"Hermes Agent" in 2026 agent content is **not** the Nous Hermes LLM family. It is a distinct MIT-licensed agent harness, and it matters here for one reason: **its skills use the same `SKILL.md` + agentskills.io standard as Claude Code**, so skill authoring is not vendor lock-in.

## Key claims
- Self-description: "The self-improving AI agent built by Nous Research. It's the only agent with a built-in learning loop — it creates skills from experience, improves them during use." Claims it can "run on a $5 VPS." **MIT licensed.**
- Core features: autonomous **skills** (procedural memory), cross-session **memory** (FTS5 + LLM summarisation), **subagents**, **cron** automations, and messaging gateways (Telegram, Discord, Slack, WhatsApp, Signal, Matrix, Teams, +15 more).
- **Skills live in `~/.hermes/skills/` as `SKILL.md` + YAML frontmatter, aligned to the agentskills.io open standard**, with the same three-level progressive disclosure. The agent self-authors skills via `skill_manage` after complex workflows. Skills Hub installs are threat-scanned, with a `--force` override.
- **Claude Code integration is official and runs Hermes → Claude Code**, not the reverse. Two modes: print mode (`claude -p '…' --allowedTools 'Read,Edit' --max-turns 10`, CI-oriented, JSON output) and interactive mode (Hermes drives a Claude Code session inside tmux). Requires Claude Code v2.x+. — https://hermes-agent.nousresearch.com/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-claude-code
- **"Basically free" has three real meanings, all documented:**
  1. **Local models** — recommended tool-calling local model is `gemma4:31b` (~20 GB disk, 24+ GB RAM). Hard requirement: **"Hermes requires at least 64,000 tokens for agentic work with tools"** (Ollama's 2048 default must be raised). Docs' own honest caveat: CPU-only ~2–5 tok/s for 31B with 30–120 s responses.
  2. **Free/near-free hosted tiers** — Hugging Face Inference Providers ($0.10/month credit), NVIDIA NIM, self-hosted vLLM/SGLang/llama.cpp.
  3. **Subscription reuse** — Anthropic OAuth supports **Claude Max with extra usage credits and explicitly NOT Claude Pro**: "Claude Pro subscribers cannot use this path; the supported alternative is an `ANTHROPIC_API_KEY`, billed pay-per-token." — https://hermes-agent.nousresearch.com/docs/integrations/providers
  4. OpenRouter routing adds `openrouter/pareto-code` — "automatically choose the cheapest model that still meets a minimum quality bar." — https://openrouter.ai/blog/tutorials/hermes-agent/

## Security posture before installing
`curl | bash` installer, MIT, with a `terminal` tool and browser automation; only destructive commands like `rm -rf` prompt for approval. Run it in a container or disposable VPS against a clone — never on a machine holding production credentials.

## The takeaway that costs nothing
The **Claude Code print-mode wrapper is just CLI flags** — `claude -p '<task>' --allowedTools 'Read,Edit' --max-turns 10 --output-format json --json-schema` gives bounded, non-interactive, structured agent runs you can drop straight into a GitHub Action. Adoptable without installing Hermes at all.

## Related
[[agent-skills-open-standard]] · [[block-buzz-agent-workspace]]
