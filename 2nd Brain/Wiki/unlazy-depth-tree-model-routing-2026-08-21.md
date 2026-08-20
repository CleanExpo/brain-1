---
type: wiki
updated: 2026-08-21
source: "Sources/Completed/GitHub's 1 Trending Author's New Claude Skill Is Insane.md"
---

# Unlazy Depth Tree and model routing

## Verdict

Adopt the **structural pattern**, not a second orchestration stack. Unlazy v2 is useful because it moves completion from agent prose into files, runnable checks, parent re-verification, and—on Claude Code only—a Stop hook. Pi-Dev-Ops already has a model router, quota-aware fleet optimizer, tier roles, skills, and multiple gate systems. The estate implementation should therefore add one thin `model-router` decision skill and one `unlazy` execution skill that compose with the existing runtime instead of introducing another provider client or project manager.

## What the upstream project establishes

- `tree 2-3` fits a feature or bug hunt; `tree 4-5` fits a subsystem; `tree 6-7` fits a whole project. A leaf must still represent at least about ten minutes of real work, one deliverable, one owner, and one gates file. Smaller leaves mean the tree is too deep.
- `tree 4+` is orchestrated mode: contracts, naming, interfaces, and file ownership are fixed in `PLAN.md` before fan-out; independent leaves run in fresh contexts; branches carry integration gates.
- Completion is a ledger, not a confidence statement. Each gate has an outcome, `CHECK`, exact `EXPECT`, and recorded `EVIDENCE`. A checked box with pending evidence remains unmet.
- Verification is hierarchical: leaf checks, branch integration checks, parent re-verification, then final report audit. The parent—not the leaf author—re-runs decisive checks.
- Unlazy v2 retracts v1's exponential-effort arithmetic. Its own controlled tests found deeper trees raised effort and self-found defects, but `tree 6` cost only about 1.0-1.5 times `tree 3`, not the previously claimed eightfold multiplier. Depth is decomposition, not a token promise.
- The zero-token Stop hook is Claude Code-specific. Codex, Cursor, VS Code agents, and other `SKILL.md` readers need a wrapper/finalizer that refuses the final receipt when the ledger is incomplete.

Primary source: [Leonxlnx/unlazy](https://github.com/Leonxlnx/unlazy) (MIT). The AI Labs video is a useful walkthrough and supplies the parallel-dispatch modification, but it is a creator tutorial rather than independent validation.

## Estate-specific architecture

Keep two entry skills only:

1. **`model-router`** classifies substantive work before execution and returns a machine-readable routing decision. It does not perform the task, decompose the tree, or own gates.
2. **`unlazy`** converts an approved task into a depth tree, freezes contracts, dispatches independent leaves, runs gates, integrates branches, and emits the final evidence receipt. It consumes the routing decision rather than embedding model names and pricing prose.

The routing decision should contain `task_class`, `role`, `stakes`, `depth`, `decomposability`, `tool_profile`, `context_need`, `privacy`, `latency_target`, `budget_cap`, `preferred_lane`, `fallback_lanes`, and `reason`. Use stable lane names—`orchestrator`, `senior`, `worker`, `verifier`, `mechanical`, `local`—and resolve them to current provider/model IDs at runtime.

## Default routing policy

- **Mechanical first:** use tests, linters, parsers, search, and scripts when the result is deterministic. Do not spend model tokens re-reading what a command can decide.
- **Orchestrator:** strongest included subscription lane for scope, architecture, security, irreversible decisions, merge integration, and final synthesis. Keep it out of bulk edits.
- **Senior:** balanced high-capability lane for difficult implementation, debugging, migrations, and specialist review.
- **Worker:** lower-cost lane for narrow leaves with fixed ownership and objective gates. OpenRouter belongs here for burst fan-out and overflow, not as an unbounded replacement for senior judgment.
- **Verifier:** fresh context, read-only where possible, preferably a different model family for high-stakes claims.
- **Local:** privacy-sensitive or offline work only when the local model passes the required capability gate.

Use paid subscriptions before metered inference when they have remaining entitlement and fit the role. Select OpenRouter models dynamically from its Models API by required tool support, context, privacy/ZDR policy, recent availability, latency, and maximum price; never freeze a cheap-model slug into the skill. OpenRouter prices and models are volatile, and its provider router already supports price/throughput/latency sorting, fallbacks, parameter enforcement, ZDR filters, and `max_price`.

## Prompt pathway

```text
user task
  -> model-router preflight
  -> depth/mode decision
  -> PLAN.md contract and ownership map
  -> ready leaves dispatched in bounded parallel waves
  -> leaf gates run and evidence recorded
  -> parent re-verifies leaf gates
  -> branch integration gates run once
  -> fresh verifier checks spec coverage and numbers
  -> final receipt only when the ledger is complete
```

The leaf prompt carries only its deliverable, owned files, dependency contracts, relevant context pointers, gates path, selected lane, token/time cap, and escalation conditions. The orchestrator retains the whole-project context; workers do not receive the full conversation by default.

## Cost and bloat controls

- Start solo below about thirty minutes of real work; require an explicit reason for `tree 4+`.
- Enforce a ten-minute leaf floor, bounded concurrency, disjoint file ownership, and readiness-based dispatch. `tree N` is a decomposition ceiling, not permission to spawn `2^(N-1)` agents.
- Cache stable system/reference prefixes, pass pointers instead of duplicated prose, and cap output verbosity per role.
- Record actual provider, model, input/output tokens, cached tokens, cost, latency, retries, gate result, and defect escape for each leaf. Promote or demote lanes from measured quality-per-dollar, not reputation.
- Keep the two SKILL.md files small; put schemas, adapters, prompt templates, and platform-specific enforcement in `references/` and deterministic helpers in `scripts/`.

## Acceptance boundary for a future build

The design is not complete until identical test tasks can run through Claude Code, Codex, and the VS Code/OpenRouter adapter; the router selects the expected lane; parallel leaves never overlap ownership; a failing gate blocks the final receipt; an `ABANDON` record exits honestly; integration gates run once; and benchmark results show the skills improve completion quality without unacceptable token, latency, or cost regression against no-skill baselines.

## Connections

[[nexus-prompt]] · [[prompting-claude-fable-5]] · [[skills-architecture-audit-2026-07-03]] · [[oh-my-codex-orchestration-2026-06]] · [[verified-data-plane-2026-07-16]]
