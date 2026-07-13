---
type: wiki
updated: 2026-07-14
creator: Matt Pocock
source_url: https://www.youtube.com/watch?v=MzWIIlx0Gpc
---

# Pocock /triage — label state machine that turns a messy backlog into agent-ready tasks

## Why this matters

Pocock's `/triage` skill is the human-AI translation layer between raw issue reports and AFK agents: a label-encoded state machine that classifies every ticket and only releases fully-specified work to autonomous pickup. The estate already runs a continuous Linear pull (Urgent→High); what `/triage` adds is the upstream gate — an explicit `ready-for-agent` state plus written agent briefs, so the queue-puller never stumbles on under-specified tickets.

## The label state machine

- Two **category** labels: `bug` and `enhancement`. Five **state** labels — every triaged issue carries exactly one of each (states are mutually exclusive, hence "state machine"):
  - `needs-triage` — awaiting a maintainer's look
  - `needs-info` — waiting on the reporter
  - `ready-for-agent` — fully specified; an AFK agent may pick it up
  - `ready-for-human` — needs a human to implement now
  - `wont-fix` — will not be actioned
- Backlog-agnostic: he runs it on every open-source repo's GitHub issues, but it plugs into Jira or any backlog.
- Promotion to `ready-for-agent` is gated: you must write a brief for the picking-up agent, using an **agent brief template** bundled in the skill.

## Workflow in practice

- Invocation modes: triage one specific issue; sweep the whole backlog ("show me anything needing my attention" / "just the untriaged ones"); or move a single issue to a target state.
- First pass: agent explores the repo, detects the tracker, walks each untriaged issue and applies category + state labels — bulk initial triage so the human makes fewer decisions.
- **Don't trust reporter claims**: when triage recommended `ready-for-agent` off a reporter's stack trace, Pocock instead invoked his `diagnose` skill in the same session — reproduce the bug yourself, build the regression test/feedback loop first (same shape as his TDD skill), then fix inside that loop. Triage-then-fix in one session is a supported path.
- His Sandcastle AFK software-factory plan prompt **only touches issues explicitly labeled `ready-for-agent`** — the label is the sole dispatch signal.
- Composes with his PRD skill: PRDs and their child tickets (parent-linked) can themselves be marked `ready-for-agent` for pickup.

## Out-of-scope directory (ADRs for rejection)

- A top-level `.out-of-scope/` directory holds short records of features the maintainer has ruled out — "architectural decision records specifically for features we're not going to implement" (e.g. Sandcastle won't abstract Dockerfile composition).
- During triage of enhancement issues the agent checks these references and auto-closes matching requests without escalating — rejections compound into policy.

## Operating habits worth stealing

- Managing AFK agents is mostly **queue management**: pruning and translating human tickets into machine-actionable ones.
- Watch context budget while triaging (~100K self-imposed cap per session); diagnose+fix only if headroom remains.
- Run two sessions in parallel: one triaging/diagnosing an issue, one on main fixing another.
- Prefer PRs that reference the issue (merge auto-closes) over pushing straight to main.

## What this adds to the estate's Linear pull

- The continuous pull consumes the queue; `/triage` is the missing **producer-side gate**: state labels + a mandatory agent brief before anything is marked pullable, so agents "don't stumble around on crap tasks that aren't ready."
- An `.out-of-scope/` rejection-ADR convention would let triage auto-close recurring out-of-scope ideas (cf. the swarm idea filer's dedup controls).
- One-category-plus-one-state invariant is trivially enforceable in Linear labels/status and auditable.

## Related

- [[research-mattpocock-code-patterns-2026-05-15]] — prior distillation of Pocock's skill/code patterns
- [[autonomous-sdlc]] — where a triage gate sits in the estate's agent-run SDLC
- [[hermes-kanban-lifecycle-audit-operating-guide]] — kanban/state lifecycle discipline for agent queues
- [[building-great-agent-skills]] — skill-authoring patterns this exemplifies (state machine + template + composability)
