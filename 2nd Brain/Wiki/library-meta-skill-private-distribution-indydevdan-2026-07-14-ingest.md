---
type: wiki
updated: 2026-07-14
creator: IndyDevDan
source_url: https://www.youtube.com/watch?v=_vpNQ6IwP9w
---

# The Library Meta-Skill: Private Distribution of Skills, Agents and Prompts

**Why this matters:** Once you run 10+ codebases, multiple devices, and multiple agents, skills/agents/prompts get duplicated everywhere and drift out of sync. IndyDevDan's fix is a "library" meta-skill — one pure-agentic skill plus one YAML catalog of *references* (not copies) that distributes private agentics across devices, teammates, and agents with a push-back path to one source of truth. Directly relevant to the estate's existing check-out/check-in library and skills-library hub repo.

## The problem it solves

- Deploying skills, agents, and slash commands across many repos produces duplicates that go stale; copying between teammates and devices makes it worse.
- Explicitly NOT for 1-2 repo engineers (use plugins/public installs) and NOT for people installing unreviewed public skills — this is **private** agentic distribution for paid, specialized work. Top-value skills stay in private Git repos.
- Precedent: Stripe solves the same problem with a meta-tool ("tool shed"); this broadens it from tools to skills + agents + prompts.

## The three primitives (stack model)

- **Skills** = raw capabilities. **Agents** = scale and parallelism. **Prompts** (single-file slash commands) = orchestration of the two levels below. Optional justfile on top.
- Anti-pattern he calls out: overloading everything into skills when prompts and agents are separate primitives with distinct jobs.

## How the library works

- Two artifacts only: `SKILL.md` + `library.yaml`. No code — a "pure agent application"; the application IS the skill, so any harness (Claude Code, Pi coding agent) or an autonomous agent can run the entire workflow.
- `library.yaml` is like `package.json`/`pyproject`: it stores **pointers** to where agentics live — private GitHub repos, public repos, or local file paths. Nothing is vendored into the catalog.
- Two-repo distinction: the **source repo(s)** hold the actual reusable skills/agents/prompts (can be many: engineering, support, sales); the **library** is only the YAML reference file + skill. You can point at any number of sources.
- Config: `default_dirs` maps named install targets (default / global / custom like "special") to paths for skills, agents, and commands (note: Claude Code stores prompts under `commands/`, not `prompts/`).
- Skill body is organized as a `cookbook/` — one plain-English workflow file per command name, with SKILL.md describing when to use each. Good for humans and agents alike.

## The API (all against one YAML file)

- `add` — catalog a new item by GitHub URL or local path (pulls latest first, then writes the reference).
- `use` — install referenced items into a target: locally into `.claude/skills` or globally, e.g. `/library use meta-* install globally`.
- `push` — after editing an installed copy, push the change back to the source repository (one source of truth; demoed edit-on-agent-device → source repo updated).
- `list` / `search` — inspect the catalog (list also pulls to ensure latest).
- `sync` — syncs the actual source codebases, not just the catalog, so every device has the latest version.

## Workflow and versioning

- Lifecycle: **build → catalog → distribute → use.** Build natively inside the value-generating repo (don't interrupt flow), then `library add` catalogs a pointer; reuse anywhere.
- Versioning: deliberately none — "latest only." A package system for agentics without version pins; `sync`/`use` always pull HEAD. (Tradeoff: simple, but no rollback or pinned deps.)
- New-device bootstrap: clone the library repo into the global skills dir, then `library use` to install what that device needs. Works for teammates, Mac-mini agent devices, cloud sandboxes — anything with access to the private repos.
- Prime distribution candidates: the **meta-agentics** (meta-skill, meta-prompt, meta-agent, meta-prime — the skills that build skills/prompts/agents). His meta-prompt is ~800 lines of templated engineering; a prompt that important must be byte-identical across every device, human- or agent-operated. Build your own rather than adopting public ones.
- 2026 trust theme: know exactly what your agents run, down to the lines inside skills/prompts/agents — another reason for private, self-authored agentics.

## vs Phill's estate library

- **Confirms:** the estate already runs the core pattern — skills out of context, a single always-loaded reference point (index.md router ≈ his catalog), check-out on demand, private self-authored skills, and skills-library as the hub repo. Cookbook-per-command matches the estate's entry-point-dispatches-sub-skills rule.
- **Differs / worth adopting:** (1) his catalog is a *distribution* manifest with `use`/`push`/`sync` verbs — the estate's index.md is routing-only, and cross-device sync is manual git of skills-library; an add/use/push/sync cookbook would formalize Mac↔Windows/cloud propagation. (2) He catalogs pointers to skills that stay in their value-generating repos; the estate centralizes bodies in ~/.claude/skills — pointer-based cataloging would let per-project skills join the library without moving. (3) He treats prompts (commands) and agents as first-class distributables alongside skills; the estate's catalog covers skills only.
- **Estate is ahead on:** deterministic recall (brain.js), routing discipline, and lifecycle/consolidation rules; he has no versioning story at all.

## Related

- [[capability-library-2026-07-08]]
- [[skills-architecture-audit-2026-07-03]]
- [[claude-skills-patterns-2026-06]]
- [[second-brain-standard]]
