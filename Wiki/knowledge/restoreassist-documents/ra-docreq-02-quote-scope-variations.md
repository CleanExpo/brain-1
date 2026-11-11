---
title: "RestoreAssist document requirements: quote, estimate, scope of works and variations (AU)"
slug: ra-docreq-02-quote-scope-variations
domain: restoreassist-documents
subtopic: quote-scope-variations
source_type: standard
institution: "IICRC; NSW Government; QBCC; Victorian and Tasmanian legislation; Federal Register of Legislation"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://iicrc.org/s500/"
published: 2021
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [AU, NSW, QLD, VIC, WA, SA, TAS, ACT, NT]
grounds: [restoreassist]
tags: [quote, estimate, scope-of-works, variation, change-order, home-building-contract, ra-docreq]
status: draft
---

# Quote, estimate, scope of works and variations

> **Source:** IICRC S500 clause map (vault) plus state home building law · [IICRC S500](https://iicrc.org/s500/) · retrieved 23/10/2026
> **Evidence grade:** A2 — IICRC clauses are paraphrased from the vault clause map (standard is paywalled); state rules fetched from regulators. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `quote-scope-variations`.

## Purpose and users
States what will be done, for how much, on what terms. Prepared by the estimator; accepted (signed) by the owner, or approved by the insurer or loss adjuster. Once accepted it is the contract. A variation (change order) changes it.

## When a quote becomes a regulated contract
Restoration cleaning and drying is usually not licensed building work. Reinstatement (plasterboard, flooring, cabinetry, waterproofing, painting) becomes **residential building work** and a regulated contract once the price passes the state threshold. See [[knowledge/restoreassist-documents/ra-docreq-10-state-licensing]]:
- NSW: written contract over **$5,000 incl GST**; small works $5,000-$20,000; large over $20,000 with 5 clear business days cooling-off ([NSW](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts)).
- QLD: domestic building contract over **$3,300**; 5 business days cooling-off; licence number "as it appears on the building contractor's licence" (QBCC Act Sch 1B s13-14, s35) ([QBCC Act](https://www.legislation.qld.gov.au/view/whole/html/inforce/2026-02-01/act-1991-098)).
- VIC: major domestic building contract over **$10,000** (rising to $20,000); registration number required (DBC Act s31(1)).
- TAS from $20,000; WA $7,500-$500,000; SA over $20,000; NT $25,000.

## Recommended layout (in order)
1. Header: "Quote" or "Estimate", business name, ABN, licence number(s), contact
2. Quote number, date, **valid until**
3. Customer, property address, claim number, insurer
4. Loss summary (category, class, source) and reference to the inspection report
5. Scope of works by area: item, quantity, unit, rate, GST
6. Assumptions, exclusions, limitations and complexities (IICRC S500 11.1, approved in writing)
7. Totals incl GST; excess; deposit (within state cap)
8. Payment terms, including any late fee
9. How variations are handled: written change order with work, time, price, accepted in writing by both
10. Consumer guarantees statement; cooling-off notice where required
11. Acceptance: name, signature, date, consent to e-sign

## Required business details
Name, ABN, address, contact. **Licence number** on any home building contract above the state threshold (NSW, QLD, VIC, TAS, SA). Name and ABN also required on an unsolicited agreement (ACL s79(d)).

## Required legal content
- IICRC S500 9.1.2: written contract before starting, naming parties, the work, limitations, permits, duties, timing, price or pricing method and **the price of changes**, who pays and when.
- IICRC S500 9.1.3 / S700 2.2.3: material changes in writing, "accepted in writing by both sides".
- State contract contents, deposit caps (NSW 10%; QLD 10% / 5%; VIC 10% / 5%; WA 6.5%), consumer building guide and cooling-off (5 business days) where thresholds apply.
- Unsolicited agreements: 10 business day notice and no work or payment in that period ([[knowledge/restoreassist-documents/ra-docreq-09-consumer-law]]).
- Unfair contract terms: a one-sided right to vary price or scope is an example of an unfair term (ACL s25(d), (f)) ([ACL](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4)).

## Variations: who authorises
- Only the owner or their agent can limit or change scope (IICRC S500 11.2; S520 8.1).
- On insurer jobs the insurer or adjuster approves cost, but the owner still authorises work on their property. Record both: who approved, how (signature, email, portal), when, and the version of the scope.
- Emergency work may be documented after the event but must then be completed and corrected (S500 9.2.8).

## RestoreAssist today
Quote prints name, ABN, address and contact (`app/dashboard/quote/page.tsx:728`), but no licence, a hard-coded 30-day validity (`:952`), no signature block, and no home building contract, cooling-off or deposit logic. Variations are recorded (`prisma/schema.prisma:7829-7842`) but never printed for the customer.

## Sources
- [[knowledge/remediation-restoration/standards/iicrc-s500-administration-documentation-and-lccc-clause-map]]
- [[ra-docreq-state-home-building-licensing-2026-10-23]]
- [Victorian DBC Act 1995 (version 094)](https://content.legislation.vic.gov.au/sites/default/files/2026-07/95-91a094.docx)
