---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=E5-QK3CDVQM
---

# Pocock: Open-Sourced AFK Software Factory (Sandcastle)

## Why this matters

Pocock open-sourced Sandcastle (`ai-hero/sandcastle`), a TypeScript library that runs AI coding agents inside isolated sandboxes via a single `sandcastle.run({agent, sandbox, prompt})` call — the missing primitive he couldn't find without a third-party service attached. It turns GitHub issues into an AFK pipeline (planner → parallel implementers → reviewer → merger) that is agent-agnostic (Claude Code or Codex per step) and "just code", converging strongly with [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]]'s own-your-orchestration doctrine. The estate already wraps it (`sandcastle-runner`, `margot-sandcastle-bridge` skills), so this is the upstream design rationale.

## The problem: AFK needs sandboxing, not YOLO mode

- 6-month goal: coding agents running totally AFK — picking backlog tasks, implementing features, doing QA, in parallel.
- Permission prompts are the blocker. Bypassing them (YOLO mode) risks `rm -rf ~` locally or data exfiltration in enterprise settings.
- Existing sandbox options disappointed: Docker sandboxes had too many AFK friction problems; every tool he found was a wedge for a paid third-party service.
- What he wanted: one TypeScript function — "run this prompt inside this sandbox using this agent."

## What's open-sourced: Sandcastle

- Install: `npm install ai-hero/sandcastle`, then `npx sandcastle init` — pick an agent (e.g. Claude Code), a sandbox provider (Docker is first-class; more planned; custom providers implementable), a backlog manager, and a template.
- Scaffolds a `.sandcastle/` directory: `main.mts` (the orchestration script), prompt markdown files, a Dockerfile, `.env` (Anthropic API key + GitHub token; a tracked issue covers Claude-subscription auth, which Anthropic is touchy about).
- The Dockerfile IS the sandbox contract: installs system deps, GitHub CLI, the agent binary (Claude Code), renames home dir to `agent` — install anything you like.
- Run via a package.json script: `npx tsx .sandcastle/main.mts`. Deliberately unopinionated — templates are "a workflow I use", not prescriptions.

## Backlog = GitHub issues, filtered by label

- AFK agents need a ticket source; his preferred backlog manager is GitHub issues.
- Init creates a `sandcastle` label; agents only pick up issues carrying that label — a clean opt-in gate for what the factory may touch.
- Five templates ship at launch; demo uses the max one: "parallel planner with a review step."

## Factory pipeline (the shipped template)

- **Planner**: one `sandcastle.run` pulls all open `sandcastle`-labelled issues with labels + comment bodies, selects only *unblocked* issues, and emits a JSON plan wrapped in `<plan>` tags — parsed by `main.mts`, not trusted freeform.
- **Implementers**: one fresh sandbox per planned issue, run in parallel, each on its own branch (issue title + task ID passed as prompt args); prompted to red-green-refactor (test first).
- **Reviewer**: fires only if the implementer produced >1 commit. Rationale: "the implementer can make mistakes, but the reviewer generally picks it up." Review prompt = understand the change → analyze for improvements → check correctness → maintain balance, plus a fill-in coding-standards section — the natural injection point for project standards.
- **Merger**: takes all branches + their issues and merges to main, closing issues with comments. An agent (not `git merge`) does this because cross-branch conflicts can be gnarly — "a senior merger developer" pulls parallel work back in. Branch-to-main is his choice; PR flows work equally.
- Each step logs its work and reports context-window usage; demo run scaffolded a full TS/Vitest/Commander CLI project, reviewer confirmed clean, merger type-checked, merged, and closed the issue.

## Design principles worth stealing

- **Agent-agnostic per step**: swap `agent:` to Codex for planning, keep Claude Code for implementation — enables adversarial review (one vendor's agent reviews another's) and best-of-N (multiple agents implement, a reviewer picks or blends branches).
- **Prompts as executable markdown**: `!` before a backtick block (syntax copied from Claude Skills) executes the command at prompt-resolution time — e.g. the review prompt inlines a live `git diff source-branch branch`.
- **Verification is structural, not hoped-for**: commit-count-gated review, standards embedded in the review prompt, type checks at merge — the same "close the loop in the harness" stance as [[agentic-engineering-over-loop-engineering-2026-07-14-ingest]], which also converges on issues-as-backlog, parallel isolated executors, and owning the orchestration layer instead of renting a vendor loop. Where IndyDevDan pushes cloud-first factories (see [[cloudflare-software-factory-tokenomics-indydevdan-2026-07-14-ingest]]), Pocock's is a local-first library you compose in ~50 lines of TS.
- Net effect he reports: massive velocity increase; "it's just code" — mini software factories from ergonomic markdown prompts.

## Estate relevance

- Confirms the Docker-container-as-agent-substrate direction in [[docker-agentic-substrate-2026-06-30]].
- Extends the Pocock pattern lineage tracked in [[research-mattpocock-code-patterns-2026-05-15]]; his `grill-me` skill is already adopted here — Sandcastle is the execution-side counterpart.
