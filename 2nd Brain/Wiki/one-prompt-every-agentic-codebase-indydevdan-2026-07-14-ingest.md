---
type: wiki
updated: 2026-07-14
creator: IndyDevDan
source_url: https://www.youtube.com/watch?v=3_mwKbYvbUg
---

# The /install Prompt: Standardized Agentic Setup + Maintenance for Every Codebase

**Why this matters:** You can measure an engineering team's quality by how long it takes a new engineer to run the project locally — great teams need one doc and a few commands; most need 1-2 days of pair programming. IndyDevDan's pattern layers an agentic `/install` prompt on top of Claude Code's new deterministic `setup` hook, turning onboarding into one command with intelligent recovery when things break. Scripts alone aren't novel; scripts + logging + a validating agent prompt is the new standard worth deploying in every codebase.

## The three-layer pattern

- **Layer 1 — deterministic scripts via Claude Code's `setup` hook.** A new hook (absent from the hooks lifecycle diagram) with two matchers: `init` and `maintenance`. `claude --init` runs the setup script (e.g. `uv sync`, `npm install`, DB init) *before* the session boots; the maintenance matcher runs periodic work (dependency updates, migrations, artifact cleanup). Anthropic's stated purpose: operations you do NOT want on every session start.
- **Layer 2 — logging.** Each hook script appends to a log file so the agent can read what actually happened, not guess.
- **Layer 3 — the agentic prompt (`.claude/commands/install.md`).** Standard agentic-prompt format: run `/prime` (dynamic CLAUDE.md-equivalent context loader), check interactive-mode variable, read the setup log, validate the install, write results docs, report to the user. The agent verifies and resolves what the script alone cannot.

## Human-in-the-loop mode

- The install prompt takes a `mode` argument; if true it branches to `install-hitl.md` and ignores the rest of the prompt.
- The HITL workflow asks the user setup questions (fresh vs existing DB, full/minimal/skip install, env-var check, guided vs manual config) — Claude Code supports ~4 questions per batch — then runs preliminary environment tests (Python/Node/uv) and walks the setup step by step.
- Blocked files (e.g. `.env`) make the agent ask the human directly instead of touching secrets; it also fetches third-party docs once credentials exist.
- Add verification steps so the agent confirms each file/variable/asset landed correctly after each stage; or run the one-shot fully-agentic variant that reports everything that went right or wrong.

## Encoding tribal knowledge: the Common Issues section

- When installs fail in recurring ways, recode the fix into the prompt: "If you encounter exactly any of the following issues, follow the steps to resolve them" then repeated `Problem:` / `Solution:` pairs (YAML or prose — agents read either).
- This makes the prompt a **living document that executes**: when setup changes, you update the init script and the install prompt, not a README that drifts.

## `just` as the launchpad

- A minimal command runner (`justfile`) standardizes every way the team and its agents launch work: `just cli` (Claude Code with `--init`), `just clmm` (maintenance mode), plus agent launches with pre-baked CLI flags.
- Nobody — human or agent — memorizes flags more than once; typing `just` lists all available commands. Same value for agent sandboxes: clone repo, run one just command, environment is up.

## Why teams should adopt it

- **Onboarding:** new engineers run one command and get intelligent help when stuck — direct ROI on hiring velocity, and it spares the lead engineer the pairing session.
- **Consistency:** everyone (and every agent sandbox) sets up identically, every time.
- **Maintenance:** scheduled health checks, dependency/vulnerability updates, dead-code and secret-leak sweeps run as deterministic script + agent validation, not scattered scripts.
- The pattern is converging industry-wide (Mintlify's Jan 2026 "standard for LLM executables" pitch); the standard doesn't matter, the idea does — `/install`, `/setup`, whatever the name.
- Fits the 2026 theme of increasing trust in agents: deterministic hooks give predictable execution, prompt engineering gives intelligent oversight, HITL gives interactivity only when needed.

## Related

- [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]] — same creator; the broader agentic-engineering framing this pattern lives inside.
- [[claude-code-guide]] — Claude Code hooks, commands, and settings reference.
- [[agentic-engineering-harness-2026-05-21]] — the estate's harness where a `/install`-style gate would slot in.
- [[claude-skills-patterns-2026-06]] — reusable prompt/skill packaging patterns this complements.
