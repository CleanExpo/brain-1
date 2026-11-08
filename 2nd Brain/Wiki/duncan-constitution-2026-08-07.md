---
type: wiki
status: draft
updated: 2026-08-07
owner: Phill McGurk
product: Duncan Projects — The Super Home Loan (current scope)
source_authority:
  - plaud/2026-08-07-duncan-audio (summary + transcript saved in evidence pack)
  - Wiki/duncan-visible-win-contexts-2026-08-07.md
  - Wiki/duncan-super-home-loan-aaa-readiness-contract-2026-08-07.md
release_gate: Phill approval required before any external send, production deployment, Rana handoff, or regulated claim
---

# Duncan Constitution — Operating Charter (Draft)

This charter locks how we work: what problem we are solving now, what is out-of-scope, how decisions and approvals work, and the binary gates that define “done”. It is a delivery constitution for the current product slice, not legal terms.

## 1) Problem and Immediate Scope

We need a professional‑first demonstration of The Super Home Loan that:
- Shows Today → 5/10/15 → DIY/GISI clearly in under five minutes
- Uses existing calculation logic only (no new formulas)
- Keeps advanced charts/evidence behind progressive disclosure
- Produces a consented, attributable, reproducible lead pathway (pilot only)

Out of scope for this slice:
- New financial logic or advice workflows
- Production deployment, external promises, or live data collection
- The 20‑rule monitoring/discipline layer (later scope)

## 2) Operating Rules (SRT + CTT)

We adopt two discipline rules from Duncan’s recording:
- SRT: Summary, Recommendation, Timeline accompanies every handoff to back‑office or reviewer
- CTT: Set expectations (who/when/cost) precisely, then exceed them on delivery (earlier/cheaper)

Every card and artifact references its SRT and records actuals vs the committed timeline.

## 3) Evidence‑First

- Every claim shown to a user links to an assumption, formula version and date
- Sources → Wiki → Outcomes loop is mandatory (Obsidian is the memory)
- No untraceable numbers; no opaque AI outputs in product copy

## 4) Decision and Approval Boundaries

- Phill may authorise internal shaping, prototyping, synthetic tests
- Requires explicit approval (no exceptions): any external send to Duncan/Mortgage House, Rana handoff, live data capture, regulated claims, deployment, merge, or spend

## 5) Acceptance Tests (binary, this slice)
A. Today is first and states the client’s current position/loan trajectory (pro comprehension)
B. 5/10/15 selection is immediate, keyboard‑operable with visible focus
C. The displayed Current‑vs‑DIY/GISI outcome at the chosen horizon uses existing engine data only
D. Existing charts/evidence remain reachable through progressive disclosure
E. Neutral working label; do not present “Smart Structure Studio” as approved branding
F. No page‑level horizontal overflow at 1440×1000 or 375×812; mobile decision story precedes full inputs
G. Disclaimer intact and visible in the correct places
H. npm test, lint, build, modelling regression and real‑browser smoke all pass on the frozen candidate

## 6) Kanban & Roles

- Graph: Context 0→6 as tasks; children gated by parents
- Lanes: Builder (RED→GREEN→REFACTOR), Critic (blind A/B, pass/fail ledger), PM (package SRT evidence), CFO (claims/guardrails)
- Every card carries: definition, inputs, guardrails, acceptance test, evidence path

## 7) Guardrails (non‑negotiable)

- No new formulas/defaults/outputs in this slice
- No real borrower PII; no live broker routing
- Education surfaces must stay distinct from licensed credit/tax/financial advice
- No external promises or deployment without the release gate

## 8) Evidence Pack & Review

- Working artifacts live under project/.evidence/gauntlet‑next
- Required for review: before/after screenshots (1440×1000, 375×812), RED→GREEN ledger, command outputs, unchanged‑modelling proof, critic A–H verdict

## 9) Success Definition (for this slice)

- Professional can explain the story without training
- Benefit is legible across 5/10/15 without new math
- Mechanism and assumptions are visible and traceable
- Trust preserved (attribution and auditability not harmed)
- Governance gates unbroken (no external send/launch without approval)

## 10) Open Questions / To Ratify with Duncan

- Confirm AAA definition or accept the internal AAA readiness model (Advantage, Attribution, Auditability) as interim
- Confirm the precise language we can use publicly vs. what remains internal-only for pilot/demo
- Confirm any Mortgage House brand/embedding boundaries for the first broker pilots

---

Appendix — Source notes
- Transcript distilled key points: see project/.evidence/gauntlet‑next/plaud/key‑points.md
- Full transcript file path: project/.evidence/gauntlet‑next/plaud/transcript.txt
- Operating visual (show‑and‑tell): project/.evidence/gauntlet‑next/duncan‑operating‑visual.html
