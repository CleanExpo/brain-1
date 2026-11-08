---
type: wiki
status: draft
updated: 2026-08-07
owner: Phill McGurk
product: Duncan  ITR Button (DIY triage  pro handoff)
source_authority:
  - Wiki/proposal-duncan-itr-platform-2026-05-13.md
  - Outcomes/2026-08-07-duncan-super-home-loan-aaa-definition.md
release_gate: Phill approval required before any external send, production deployment, Rana handoff, or regulated claim
---

# Project Constitution  ITR Button (Draft)

Purpose
- Provide a transparent DIY intake lane (as little as $30) with a guided chatbot and manual steps, then an explicit escalation to a professional for complex cases; record SRT and CTT on every handoff.

Operating rules
- Gate chain: /judge 100/100  /spm  /ceo-board (Board consistency)  /storm  /nexus
- SRT + CTT discipline on every handoff; backoffice executes repetitive work from an SRT brief
- Builder  Harsh Critic loop per slice; critic compares ours vs the bar blind, names single biggest gap; loop until ours wins
- Wikifirst evidence writeback; Board decisions logged

Explicit scope (first slice)
- DIY chatbot flow covering AML/ID and data collection, with manual steps clearly defined
- Clear escalation mechanism to named professionals; track who/when/cost
- Transparent scope: what DIY covers vs what requires professional intervention

Explicit nogos
- Hidden regulated advice or guaranteed outcomes
- Unconsented data collection
- Production deploy or external promises without approval

Binary acceptance tests (first slice)
A. DIY path is manual and transparent; users understand what they must do
B. Chatbot guidance covers common questions; visible focus/keyboard works
C. Escalation triggers are explicit; professional handoff includes SRT (who/when/cost)
D. No regulated claims; education vs licensed advice boundary honoured
E. Evidence and consent are recorded; PII minimised and safe
F. Pilot demos pass usability and transparency checks
G. Tests/lint/build/realbrowser smoke pass on the frozen candidate

Evidence pack
- REDGREEN ledger, command outputs
- Chatbot scripts and escalation SRTs
- Sameviewport screenshots (desktop/mobile)
- Critic blind verdict + single biggest gap

Decision & approval boundaries
- Internal shaping allowed; external send, spend/deploy/merge/production activation, regulated claims require Phill approval

Success (leading indicators)
- DIY users receive manual guidance without misrepresentation
- Escalations produce clean professional handoffs
- Governance gates unbroken (no external send/launch without approval)

Related
- [[proposal-duncan-itr-platform-2026-05-13]]
- [[nexus-operating-model]]
