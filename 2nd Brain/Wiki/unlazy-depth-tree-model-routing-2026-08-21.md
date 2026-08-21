---
type: wiki
updated: 2026-08-21
source: "Sources/Completed/GitHub's 1 Trending Author's New Claude Skill Is Insane.md"
---

# Unlazy, model routing, and the Senior Harness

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

## The larger correction: the Harness must sit above the LLM

Unlazy and model routing solve useful bounded problems, but neither is the final control plane. The required authority ladder is:

```text
Senior Harness
  -> Lead LLM under an issued contract
  -> bounded specialist workers
  -> immutable candidate
  -> independent verifier / arbiter
  -> accepted outcome or evidence-backed rejection
  -> human only when authority, business judgment, ethics, finance,
     credentials, or irreversibility genuinely require it
```

The Lead LLM may propose routes. It cannot directly authorize workers, widen scope or spend, skip a required source/capability, verify its own candidate, repeat an unchanged failed path, accept an outcome, or promote learning. The durable execution graph issues every work order and the Harness is the only writer of acceptance state.

No system found in the 2026-08-21 primary-source survey supplies this complete control plane as one product. The strongest composable precedents are:

- Temporal, Dapr Agents, Microsoft Agent Framework, and LangGraph for durable/graph execution;
- Agent Skills for portable human-readable capability packages;
- OpenHands path-triggered context injection as a recall pattern, while injection still does not prove compliance;
- MCP for tools/resources and A2A for agent interoperability beneath Harness policy;
- OPA or Amazon Bedrock AgentCore Policy for model-independent authorization;
- OpenTelemetry for schema-pinned trace capture;
- OpenRouter only as a downstream provider gateway;
- Claude, Codex, OpenHands, Factory, Devin, Cursor, Replit, and similar systems as replaceable worker/runtime adapters.

The Nexus-specific product is the governance and integration above those primitives: task contracts, project archaeology, evidence/claim truth, policy compilation, anti-spin, independent acceptance, Capability Pack lifecycle, Horizon Engine, and the truthful human experience.

## Project archaeology and the first commercial wedge

The narrow external product remains **Unfinished AI Project Recovery**:

> Bring the project Codex, Lovable, Replit, or another AI builder could not finish. The system discovers what can actually be verified, why progress stalled, what can be salvaged, and the shortest evidence-backed pathway to market.

Discovery attempts a read-only inventory across repositories/worktrees, provider branches, AI conversations, plans, Wiki decisions, deployments, databases/migrations, integrations, tests/CI, runtime telemetry, accounts, and paid entitlements. It never claims perfect access. The output includes a coverage manifest and marks each material claim `verified`, `stale`, `conflicting`, `inferred`, `inaccessible`, or `unknown`.

Graphify is an **Assess** candidate for bootstrapping code/corpus and local agent-history graphs, not truth authority. Its extracted/inferred provenance and Claude/Codex/Gemini transcript attribution are promising, but it still needs estate-corpus precision/recall, scale, privacy, export-fidelity, API-availability, and candidate-lineage tests. Direct vendor APIs and exact runtime evidence remain authoritative.

The visual studio may show named bots at desks, but every animation is downstream of the event/evidence ledger. A bot works only while a real span and heartbeat exist; a green check requires a non-stale receipt bound to the exact candidate; telemetry loss freezes the room; changed candidate bytes stale the earlier verdict.

## Information-gain anti-spin

A retry is admissible only when it adds at least one of:

- new authoritative evidence;
- a discriminating controlled experiment;
- a materially different specialist, tool, model, or method;
- a safely reduced scope.

The Harness fingerprints the hypothesis, evidence set/freshness, tools, capability versions, candidate, and expected observation. The same fingerprint is rejected before another model call. This replaces arbitrary “think harder” loops with evidence gain.

## Evidence-gated Capability Packs

The lifecycle is:

```text
candidate
  -> first independently verified success
  -> provisional and immediately reusable
  -> qualified independent replay or second application
  -> durable
  -> dependency/vendor drift
  -> stale and revalidation required
  -> durable | quarantined | retired
```

A qualified second application uses identical frozen pack bytes, a separate principal, fresh workspace/session, no cached answer, comparable compatibility fingerprint, and objective evaluation. A Markdown lesson or repeated observation is not promotion evidence.

## Continuous Horizon Engine

Every conversation is a signal, not a research boundary. The Harness separately records:

1. the literal authorized request;
2. the deeper outcome and frustration;
3. inferred adjacent questions, portfolio effects, risks, and opportunities;
4. conflicts with current evidence, stack, paid entitlements, and prior decisions.

The current user instruction outranks the portfolio North Star. Inferred outcomes and adjacent opportunities retain provenance, confidence, and `authorization_status=proposal`; they cannot silently widen execution authority.

For genuinely strategic tasks, “15–20 moves ahead” becomes a validated branching move graph—not a twenty-year story. Each meaningful move declares its state change, parents, prerequisites, evidence, counter-case, owner, value/cost contract, reversibility, observable trigger, expiry, status, and required authority. An independent validator rejects cycles, duplicates, filler moves, empty state changes, and unobservable triggers. Routine tasks are exempt.

The requested time horizons serve different purposes:

- **3 and 6 months:** executable options, trials, vendor/API changes, and immediate threats;
- **12 months:** capability, contracts, architecture, and specialist capacity with explicit signposts;
- **5, 10, 15, and 20 years:** divergent scenarios, stress tests, robust capabilities, and option-preserving moves—never an approved backlog.

Discovery is open in topical breadth but each scan run is bounded by a scoping question, cadence, source/privacy allowlist, spend, retention, value-of-information threshold, and stop conditions. Daily AI/vendor/security intelligence updates the signal ledger and affected decisions; it does not dump a wall of news on the human.

Forecasts are separately governed from scenarios. A scored forecast needs mutually exclusive outcomes, probabilities, resolution criteria/source/date, scoring-rule version, freeze time, and a resolution receipt. Scenarios and strategic moves are not laundered into predictions.

The fixed folklore that ordinary people see 2–3 moves, elite thinkers 9–12, or a named founder 12–15 was not supported by authoritative evidence found in the survey. Chess expertise research supports a better design principle: strong performers recognize better candidate moves earlier, search selectively, preserve branches, and learn from feedback. The Harness should reproduce those mechanisms rather than celebrate unsupported depth.

## Transcript-derived leads that survived primary-source checking

- Screenshot-to-code supports screenshots, Figma, and screen recordings as multimodal intent evidence; generated interfaces remain candidates, not requirements truth.
- PostHog is an Assess candidate for product outcomes, replay, feature exposure, experiments, errors, logs, traces, and AI observability; instrumentation quality and independent candidate acceptance remain mandatory.
- Zapier MCP can widen connected-app access, but only explicitly configured tools are available, successful calls consume plan tasks, and deletion removes its server logs. Consequential actions need external content-addressed receipts.
- RTK can reduce noisy shell output, but output reduction is not bill reduction or evidence reduction. Consequential gates retain hashed raw output under Harness control, with compact views as a reversible presentation layer.
- Matt Pocock's composable skills and curated lists are discovery feeds. Popularity and reputation never bypass license, security, compatibility, controlled-test, and replay gates.

The durable rule is: **watch broadly, verify narrowly, integrate only what survives the Harness.**

## Connections

[[nexus-operating-model]] · [[nexus-dynamic-knowledge-operations]] · [[nexus-prompt]] · [[prompting-claude-fable-5]] · [[skills-architecture-audit-2026-07-03]] · [[oh-my-codex-orchestration-2026-06]] · [[verified-data-plane-2026-07-16]]
