---
type: delivery-plan
status: active
updated: 2026-08-07
owner: Phill McGurk
product: Duncan DIY Home Loan calculator
source_authority:
  - Duncan feedback email dated 2026-08-03
  - duncan-super-home-loan-aaa-readiness-contract-2026-08-07
release_gate: Phill approval required before external sharing, production deployment or contact with Duncan/Rana/Mortgage House
---

# Duncan — small visible-win delivery contexts

## Checkable win

Duncan can open one coherent professional-facing demonstration and understand, without training:

1. where the client is today;
2. why a conventional offset often fails in real life;
3. how the DIY/GISI discipline changes the trajectory;
4. what the same client looks like in years 5, 10 and 15; and
5. which assumptions produced every number.

Each context below must be independently demoable and reviewable. A context is not complete because code exists; it is complete when its visible acceptance test passes.

## Context 0 — Recover the real build authority

**Purpose:** prevent more work in the wrong repository or against stale requirements.

**Inputs**
- Current Vercel application: `https://mortgahe-house-smart-structure-calc.vercel.app/`
- Duncan’s 03/08/2026 feedback
- Current calculation engine and tests
- Duncan’s attached source documents, when recovered

**Output**
- Canonical repository, branch, deployment project and owner identified
- Before-state screenshots captured
- Current calculation assumptions and test coverage mapped
- Short source ledger separating Duncan-confirmed facts from provisional assumptions

**Visible acceptance test**
- One-page authority map answers: “Where does the live build come from, which engine is running, and which Duncan source supports each product claim?”

**Hard stop**
- No feature implementation until the canonical repository is proven.

## Context 1 — Professional-first opening story

**Purpose:** fix Duncan’s highest-priority objection: the first user is a professional, not the borrower.

**Scope**
- Replace the four-card calculator opening with a guided professional workflow
- Stage 1: client position today
- Stage 2: select 5, 10 or 15 years
- Stage 3: show the DIY/GISI comparison
- Keep advanced charts and detailed evidence behind progressive disclosure
- Use a neutral working title; do not present “Smart Structure Studio” as approved branding

**Output**
- Clickable professional-facing first journey
- Default worked example
- Before/after visual evidence

**Visible acceptance test**
- A broker, planner, lawyer or accountant can explain the client’s current position and the projected DIY difference in under five minutes without training.

**Not included**
- New financial logic
- Real lead capture
- Production deployment

## Context 2 — Make the offset failure argument visible

**Purpose:** show the behavioural reason the DIY model exists, rather than treating offset as a neutral ideal strategy.

**Scope**
- Add explicit offset leakage assumptions
- Illustrate common withdrawals: holidays, vehicles, school fees, emergencies and discretionary credit spending
- Compare “perfect offset discipline” with “observed behavioural leakage”
- Make leakage adjustable and transparent, never hidden

**Output**
- Offset leakage control and explanatory visual
- Side-by-side outcome at years 5, 10 and 15
- Assumption trace for every displayed result

**Visible acceptance test**
- The professional can show why a theoretically strong offset may underperform in practice without claiming that every borrower behaves identically.

**Guardrail**
- Present scenarios and assumptions, not universal behavioural claims or personal advice.

## Context 3 — Show the growing-surplus engine

**Purpose:** deliver Duncan’s true “wow” mechanism: the household becomes Fitter Financially and its recyclable surplus grows.

**Scope**
- Replace the single static monthly-surplus input with a year-by-year surplus trajectory
- Separate income growth from discipline-driven improvement
- Show quarterly budget reviews
- Show how rule adherence changes available surplus
- Provide conservative, expected and strong-discipline scenarios

**Output**
- Surplus growth timeline
- 5/10/15-year projections
- Clear split between income growth, expense control and recycled surplus

**Visible acceptance test**
- The professional can point to when and why surplus changes, and every increase is tied to an editable assumption rather than unexplained compounding.

**Guardrail**
- No fabricated historical performance or guaranteed outcome language.

## Context 4 — Explain GISI: money goes in and stays in

**Purpose:** make the mechanism producing the outcome understandable and defensible.

**Scope**
- Visualise the GISI facility and “money in stays in” rule
- Show quarterly budget submission
- Show separate, term-matched lending for depreciating assets
- Show LOC/ETF/super/tax-refund flows only as scenario inputs pending professional confirmation
- Separate the education surface from licensed credit, tax and financial advice

**Output**
- Plain-English flow diagram
- Mechanism walkthrough inside the calculator
- Rule-to-outcome trace

**Visible acceptance test**
- A professional can explain how the structure changes behaviour and cash flow before discussing the headline result.

**Guardrail**
- Unconfirmed tax, super, ETF, ACL/AFSL and lender rules remain labelled provisional and cannot be presented as approved advice.

## Context 5 — Trusted evidence and meeting pack

**Purpose:** turn the selling story into something a professional can trust and present.

**Scope**
- Calculation version and timestamp
- Editable assumptions register
- Year 5/10/15 result table
- Current vs DIY/GISI visual narrative
- Scenario warnings and missing-data rules
- Professional review checklist
- PDF strategy pack aligned to the new story

**Output**
- Evidence drawer in the product
- One concise meeting-ready PDF
- Reproducible fixture with expected outputs

**Visible acceptance test**
- A reviewer can reproduce the headline outputs from recorded inputs and identify which claims still need Duncan, lender, accountant, tax or licensing confirmation.

## Context 6 — Duncan review package

**Purpose:** make progress undeniable while preserving Phill’s approval gate.

**Scope**
- Working preview or verified local demonstration
- Five-minute walkthrough script
- Before/after screenshots
- Short “you said / we changed / still need confirmation” table
- No defensive explanation of engineering effort

**Output**
- Review package prepared for Phill
- Draft communication for Duncan and Jack
- Explicit list of three or fewer decisions needed from Duncan

**Visible acceptance test**
- Phill can review the exact experience Duncan would receive and approve, amend or stop it before anything is sent externally.

## Execution order

1. Context 0 proves the workspace.
2. Context 1 ships the first visible correction.
3. Contexts 2 and 3 create the commercial “wow”.
4. Context 4 explains why the result is credible.
5. Context 5 makes it professionally defensible.
6. Context 6 packages the win for Phill’s approval.

Do not wait for all contexts to finish before reviewing. Contexts 1, 2, 3 and 4 each get their own visible checkpoint. Contexts may use mocked, clearly labelled scenario data; no real borrower data is required.

## Definition of overall success

All of the following must pass:

- **Comprehension:** professional user understands the story without training.
- **Commercial force:** 5/10/15-year comparison makes the benefit legible.
- **Mechanism:** offset leakage, growing surplus and GISI discipline are visible.
- **Trust:** assumptions and calculation lineage are reproducible.
- **Governance:** no external send, merge, production deployment or regulated claim occurs without the correct approval.
