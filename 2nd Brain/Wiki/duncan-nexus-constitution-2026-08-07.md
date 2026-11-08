---
type: wiki
status: draft
updated: 2026-08-07
owner: Phill McGurk
product: Duncan Nexus Model (cross-project)
source_authority:
  - Wiki/nexus-operating-model.md
  - Wiki/unite-group-nexus-architecture.md
  - Wiki/nexus-team-composition.md
release_gate: Phill approval required before any external send, production deployment, Rana handoff, or regulated claim
---

# Duncan Nexus Model — Operating Constitution (Cross-Project)

This constitution is the standing charter for Duncan’s projects under the Nexus model. It defines the interface, decision gates, evidence loop, and acceptance rules every project follows. It applies before any code is written and governs every slice to completion.

## 1) Purpose
Build Duncan’s portfolio on a single operating model: one interface, a hard decision gate chain, forward planning (15–20 moves), autonomous execution with value-maximised model plans, and an evidence-first knowledge loop.

## 2) Scope
In scope for all projects:
- L1–L5 Nexus Operating Model layers
- Decision gate chain: /judge → /spm → /ceo-board (Board-consistency) → /storm → /nexus
- SRT + CTT discipline, Builder × Harsh Critic loop
- Kanban graph with evidence packs and binary acceptance gates
- Wiki-first evidence write-back and Board logging

Out of scope (cross-project defaults):
- Regulated advice, personal financial/tax product recommendations
- Unbounded autonomous publish/deploy without human gates
- Net-new model provider expansion unless Board-approved

## 3) Interface (L1)
- Single human interface: Margot. Duncan and collaborators speak to Margot only for intents.
- Margot clarifies and files a structured Linear mandate (work bus): intent, success criteria, constraints.
- If Margot is unavailable, mandates can be filed directly in Linear; the gate chain still applies.

## 4) Decision Gate Chain (L2) — hard lines
- /judge: **100/100 mandatory rubric** — APPROVE BUILD reachable only at 100 (all must-haves satisfied). Anything below 100 loops or halts. Kill-switch applies (max iterations/cost/hard stop). Human waiver allowed, recorded as a Board decision.
- /spm: exact spec with mechanism, test, rollback for any net-new element.
- /ceo-board: **Board-consistency check** — load Board pack + relevant Wiki; any contradiction rejects the mandate.
- /storm: fact-gather; write verifiable sources into Wiki.
- /nexus: execution wrapper with builder × harsh critic and evidence discipline.

## 5) Forward Planning (L3)
- Each accepted mandate expands into a 15–20 move plan-of-record (dependency-ordered, with scenario branches and second/third-order consequences).
- Plans update when reality diverges; plan-of-record is persisted on the mandate.

## 6) Autonomous Execution + Fleet Value-Optimizer (L4)
- TAO loop executes mandates. The fleet scheduler maximises monthly plan value:
  - Anthropic Max: primary for autonomous loops, build and review
  - OpenAI Codex: precision-only, non-loop
  - MiniMax: media/generation lane
  - OpenRouter: overflow, cheap classification
- Spend routes only after the optimizer clears its own 100/100 gate + dry-run harness.
- Monthly utilisation is reported; Codex loop-usage asserted = 0.

## 7) Knowledge Loop (L5)
- Every cycle writes lessons + evidence to the Wiki; decisions to the Board.
- All claims trace to inputs, formula version, sources, and dates; expired/unapproved assumptions fail closed.

## 8) Discipline — SRT + CTT
- SRT accompanies every handoff: Summary, Recommendation, Timeline (who/when/cost).
- CTT: set expectations precisely, then exceed them (earlier/cheaper actuals).

## 9) Kanban Standards
- Builder × Harsh Critic lanes. Children gated by parents; no independent children of gated parents.
- Each card carries: definition, inputs, guardrails, acceptance tests, evidence paths.
- Evidence pack per slice: RED→GREEN ledger, command outputs, unchanged-modelling proof, screenshots, critic A/B blind verdict and single biggest gap.

## 10) Guardrails (cross-project)
- No autonomous publish or deploy without all gates: publish-approval (human or brand-guardian), channel allow-list, rate limit, and PII/brand-safety check.
- PII minimised, encrypted in transit/at rest, access-controlled, retention/deletion rules applied.
- Education surfaces must be distinct from licensed advice.

## 11) Acceptance Criteria (leading indicators)
Across all projects:
- Interface adoption: intents flow through Margot→Linear.
- Gate adherence: merged non-trivial mandates carry /judge + /spm records and pass Board-consistency.
- Plan utilisation reported each month across model plans; Anthropic ≥ target, Codex loop-usage = 0.
- Wiki growth: ≥ N new evidence/lesson pages/week (portfolio target set per quarter).
- Autonomy % climbs toward target as gaps close.

## 12) Communication & Co-Authoring
- Constitution co-authored with Duncan via Telegram assistant using Grill‑Me: one question at a time, with defaults he can accept (“default”) or override.
- Each answer writes back to Wiki; rabbit holes and no‑gos recorded explicitly.
- For LLM CLI use, a paste-ready gauntlet prompt is available to run the Builder×Critic loop against a named bar.

## 13) Releases & Approvals
- Phill approval required before external sends, production activation, Rana handoffs, regulated claims, spend/deploy/merge.
- Human waiver allowed on blocked-but-valuable mandates; logged as Board decisions.

## 14) Project Constitution Template (per-project instantiation)
Every project MUST have a short Constitution page with:
- Problem (first slice)
- Scope and explicit no‑gos
- Operating rules (SRT + CTT, gate chain, Kanban/evidence standards)
- Decision & approval boundaries
- Binary acceptance tests for the slice
- Evidence pack requirements
- Success definition (leading indicators)

Related:
- [[nexus-operating-model]]
- [[unite-group-nexus-architecture]]
- [[nexus-team-composition]]
- [[portfolio-nexus-council-state]]
