---
type: wiki
status: provisional
updated: 2026-08-07
owner: Phill McGurk
linear_issue: UNI-2441
product: The Super Home Loan
source_authority:
  - plaud/2026-07-17-07-17-strategy-note-developing-a-wow-factor-mortgage-calculator-for-lead-generation.md
  - duncan-fitr-venture-brief-2026-05-21.md
---

# The Super Home Loan — provisional AAA readiness contract

## Status and authority

This is the **provisional internal acceptance contract** for Duncan Projects' current mortgage lead-generation product, **The Super Home Loan**. It converts Phill's direction to reach “AAA ratings” into measurable gates without pretending an external AAA standard has been supplied.

The authoritative Duncan/Mortgage House definition of AAA has not yet been recovered. The live Gmail IMAP route returned `AUTHENTICATIONFAILED` on 2026-08-07. Until Duncan or Mortgage House confirms the term, **AAA means Advantage + Attribution + Auditability** below. Any conflicting later primary material supersedes this interpretation.

This contract is safe to use for internal shaping, prototype evaluation and test design. It is **not approved for client commitment, production launch, Rana handoff, regulated advice, or Mortgage House representation**.

## Product North Star

A borrower receives a simple, trusted and evidence-backed pathway to a materially stronger financial position; the originating broker receives a consented, qualified and correctly attributed lead; and every material calculation and claim can be reproduced and defended under Mortgage House, credit, privacy, tax and financial-services review.

The product is not an all-in-one finance platform. Its first wedge is a fast, high-impact calculator embedded on subscribing brokers' sites. It should make the potential benefit understandable, capture an attributable lead and return that lead to the originating broker. The 20-rule monitoring and borrower-support layer is later scope and cannot silently expand the first release.

## AAA gate model

AAA is conjunctive: **all three A gates must pass**. An average score cannot hide a failed compliance, consent or referral-routing control.

### A1 — Advantage

The borrower can understand and verify the potential benefit without being misled.

Hard gates:

1. The calculator asks only for inputs required by an approved formula or lead-qualification rule.
2. A first result is reachable in three minutes or less during moderated pilot testing.
3. Loan amortisation outputs match an independently approved reference engine within AUD $1 and one month across the signed scenario pack.
4. Every tax, investment and superannuation output is labelled as an illustrative scenario, names its assumptions and carries the required professional-advice boundary.
5. No result is expressed as guaranteed approval, guaranteed savings, guaranteed tax treatment or guaranteed investment return.
6. The result explains the key drivers, not only the headline number.
7. At least 8 of 10 representative pilot participants can correctly explain the principal result and the next step without coaching.
8. Accessibility, mobile layout, loading, empty, invalid-input and error paths pass the agreed acceptance matrix.

Pilot evidence:

- signed formula and assumptions register;
- deterministic reference scenarios, including adverse and edge cases;
- moderated comprehension record;
- approved result copy and disclaimers;
- mobile and accessibility test evidence.

### A2 — Attribution

The calculator creates measurable broker value without losing consent, source or ownership.

Hard gates:

1. The originating broker identity survives embed, calculation, consent and lead-delivery steps in 100% of the signed routing test matrix.
2. Lead capture is explicit, purpose-limited and records consent text/version, timestamp and source.
3. Duplicate submissions are idempotent and do not create conflicting broker ownership.
4. Every accepted lead has a traceable source, broker, calculator session, consent record and delivery status.
5. Lead delivery succeeds within five minutes in the pilot or raises a visible, assigned exception; silent loss is prohibited.
6. The borrower receives a clear next step and knows who will contact them.
7. The broker can see lead status without receiving unnecessary financial or identity data.
8. Mortgage House routing is enabled only after the commercial/referral rules and ownership boundary are signed.

Pilot evidence:

- broker embed and referral-token test pack;
- consent and privacy review;
- duplicate/retry/failure-path tests;
- delivery SLA evidence;
- source-to-broker attribution report.

### A3 — Auditability

Every material output and workflow decision is reproducible, current and reviewable.

Hard gates:

1. The same inputs, formula version and assumptions produce the same result.
2. Every displayed figure is traceable to input, formula, source date and calculation version.
3. Assumptions have an owner, authoritative source, effective date, review date and expiry behaviour.
4. Expired or unapproved assumptions fail closed; the system does not silently serve stale figures.
5. Credit assistance, general information, tax advice and financial-product advice boundaries are documented and reflected in copy and workflow.
6. PII is minimised, encrypted in transit and at rest, access-controlled and covered by retention/deletion rules.
7. Material events are logged without secrets or unnecessary raw financial data.
8. Security, privacy, professional-domain and Mortgage House reviewers issue explicit verdicts against the same frozen candidate.
9. Production release, external commitments and regulated workflow activation remain human-gated.

Pilot evidence:

- formula/version manifest and replay report;
- assumptions/source register;
- privacy and threat review;
- immutable candidate manifest;
- named reviewer verdicts and unresolved-objection ledger;
- rollback and incident runbook.

## AAA verdict

A candidate is **AAA-ready** only when:

- every hard gate in A1, A2 and A3 passes;
- every critical or high-severity objection is resolved or explicitly accepted by Phill and the responsible domain owner;
- the exact candidate reviewed is the exact candidate tested;
- Duncan confirms that this provisional AAA interpretation matches his intent;
- Mortgage House signs the calculation, lead-routing, brand and compliance boundaries that apply to it;
- one limited pilot proves the borrower and broker journeys with no silent lead loss, material calculation variance or advice-boundary breach.

Possible verdicts:

- `AAA-READY`: all gates and human approvals pass.
- `AA-BLOCKED`: two gates pass; one gate has an unresolved hard failure.
- `A-DISCOVERY`: requirements or authority remain incomplete.
- `NO-GO`: a safety, legal, privacy, attribution or calculation failure makes pilot release unsafe.

Current verdict on 2026-08-07: **A-DISCOVERY**. Product direction is understood; the external AAA definition, signed calculation authority, Mortgage House operating boundary and current implementation baseline remain unverified.

## First-release scope

In scope:

- broker-embeddable calculator;
- minimal borrower inputs;
- deterministic illustrative outcome;
- transparent assumptions;
- consented lead capture;
- originating-broker attribution;
- Mortgage House handoff only after signed rules;
- analytics sufficient to measure completion, lead conversion and routing integrity.

Explicit no-gos for the first release:

- autonomous lending decisions or eligibility promises;
- personalised tax or financial-product recommendations;
- investment selection;
- automatic superannuation contribution advice;
- the full 20-rule monitoring platform;
- opaque AI-generated calculations;
- production launch or external client promise without the approval gates above.

## Success measures for the limited pilot

Quality gates:

- 100% signed reference scenarios inside the stated tolerance;
- 100% referral-routing test matrix correct;
- 100% accepted leads carry valid consent and delivery evidence;
- zero silent lead losses;
- zero unresolved critical/high security, privacy or compliance findings;
- at least 8/10 representative users correctly understand the result and next action.

Commercial learning measures, not launch guarantees:

- calculator start-to-result completion rate;
- result-to-consented-lead conversion rate;
- qualified-lead rate agreed with participating brokers;
- broker response time;
- broker willingness to pay and retain;
- Mortgage House acceptance of referral quality.

No commercial threshold is ratified until Duncan and the pilot brokers agree the baseline and target.

## Decision and approval boundaries

Phill may authorise internal shaping, prototyping and synthetic testing. Separate approval is required for:

- sending or committing this contract to Duncan or Mortgage House;
- releasing a build or implementation brief to Rana;
- collecting real borrower data;
- enabling real broker or Mortgage House routing;
- publishing regulated claims;
- spending, deployment, production database writes, merge or launch.

## Delivery spine

The validated 20-move plan is stored at [duncan-super-home-loan-aaa-forward-plan-2026-08-07.json](duncan-super-home-loan-aaa-forward-plan-2026-08-07.json). The immediate next move is to recover and freeze Duncan's latest primary requirements/attachments and ask him to ratify or correct the three-A definition before formulas or UI are treated as approved.

## Related

- [[plaud/2026-07-17-07-17-strategy-note-developing-a-wow-factor-mortgage-calculator-for-lead-generation]]
- [[duncan-fitr-venture-brief-2026-05-21]]
- [[proposal-duncan-itr-platform-2026-05-13]] — historical, different product scope
- [[exit-thesis]]
- [[operational-priorities-q2-2026]]

## Source-recovery clarification and test packet — 12/08/2026

**Receipt marker:** `CPO-20260812-DUNCAN-BASELINE`

### Material correction

The source referred to by the programme contract was recovered at:

`/Users/phillmcgurk/2nd-brain/Wiki/sources/2026-08-09-duncan-source-diy-home-loan-20-rules-and-recycling-outline.md`

Observed 12/08/2026; 6,105 bytes; SHA-256 `40fc9a9ff22310abebabc32d39a93f259429ec6ef91a2459bc695491bf3422da`. It is a source-faithful transcription of two photographed Duncan/Home Loan Essentials handouts supplied on 09/08/2026. It supplies an enumerated 20-rule list and a worked GISI/LOC recycling outline, but explicitly says the financial, tax, legal and product claims are not independently validated.

This materially contradicts the current canonical repo spec at `Unite-Group/apps/spec-board/projects/duncan-diy-home-loan/spec.md`, which says the canonical rule list is not in the corpus. The repo spec remains current technical truth until separately approved and changed; this Wiki correction records that the missing input now exists but is **unratified**, not that executable semantics are approved.

The expected canonical path under `2nd Brain/Wiki/sources/` is still absent. This is a vault-split/indexing defect: retrieval can find the sibling-vault source, while the programme contract's stated canonical path cannot resolve.

### Safe rule-dictionary intake contract

All 20 rules enter as `pending_review`; none may become eligibility, advice, fee, tax, referral or progression logic yet. Each dictionary entry must contain:

`rule_id`, verbatim source text, plain-English purpose, definitions/units, authoritative reviewer, evidence type, cadence, consent requirement, customer visibility, SS field mapping, SRT/task mapping, state (`pending|pass|fail|not_applicable`), effective/review dates and fail-closed behaviour.

Required clarification gates before implementation:

1. Define Rule 1's median dataset, geography and effective date, and Rule 2's gross/net income basis.
2. Ratify GISI, DCA, CC, NOA and Rule 11 exception meanings.
3. Decide whether Rule 7 is an obligation, partner KPI or optional referral request.
4. Name the authorised reviewers and retention limits for wills, insurance, super, tax, broker and legal evidence.
5. Confirm whether the $12,000 and approximately $4,000 figures are examples or configurable assumptions.
6. Supply the qualified tax/credit/legal basis and approved disclaimers for deductibility, contribution and refund claims.
7. Map Rule 19 to SS/Dimitri/Noah and define whether failure blocks, recommends or creates a follow-up task.
8. Confirm the exact refund mechanic before any ledger test is treated as product authority.

### Generation-gap receipt — `DUNCAN-GEN-GAP-001`

No current canonical Duncan rule-processing or report generator was proven. The spec-board test interface was safely exercised and produced `/tmp/duncan-spec-board-tests-2026-08-12.txt` (14/14 tests passed; SHA-256 `6a7e191aec58fbb3571d5cb247b574d52dc48691f5a56651aa1f45bd8ce9110e`), but those tests cover generic parsing/playbook behaviour, not Duncan's rule semantics.

**Draft implementation ticket — do not build without the normal Judge/SPM and human gates:**

- **Outcome:** a read-only `duncan-rule-dictionary validate` interface accepts a versioned JSON fixture and emits a deterministic validation report to a caller-supplied sandbox path.
- **Guardrails:** no real borrower data; no TFN/identity fields; no advice/eligibility result; all rules default `pending_review`; source hash and reviewer status mandatory; no network, production DB, deploy or external send.
- **Acceptance:** identical input yields identical report hash; all 20 verbatim rules are present; undefined terms and unapproved professional claims fail closed; duplicate IDs/text fail; source/effective/review dates are required; a redacted report is readable back from `/tmp`.
- **Kill criterion:** stop if the interface needs personal borrower data or implies that a pending rule is approved.

### Programme dependency graph

1. Recover and ratify source transcription → 2. resolve rule definitions/reviewers → 3. version the read-only dictionary → 4. validate rule fixtures → 5. reconcile The Super Home Loan assumptions and existing engine authority → 6. only then consider advice-gated implementation. FITR, ITR Button and Home Loan Essentials remain adjacent but separated; the ITR guide-only versus ATO-touching design conflict remains unresolved.
