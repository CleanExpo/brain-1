---
title: "RestoreAssist document requirements: state licensing and home building thresholds (NSW, QLD, VIC, WA, SA, TAS, ACT, NT)"
slug: ra-docreq-10-state-licensing
domain: restoreassist-documents
subtopic: state-licensing
source_type: regulation
institution: "NSW Government; QBCC; Consumer Affairs Victoria; state and territory legislation registers"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts"
published: 2026-06-11
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [AU, NSW, QLD, VIC, WA, SA, TAS, ACT, NT]
grounds: [restoreassist]
tags: [licensing, qbcc, home-building, home-warranty, licence-number, thresholds, ra-docreq]
status: draft
---

# State licensing and home building thresholds

> **Source:** state regulators and legislation registers · [NSW guide to home building contracts](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) · retrieved 23/10/2026
> **Evidence grade:** B2 — NSW and QLD figures reopened directly (A1); the rest from a research subagent's primary fetches with several state sites blocked. Thresholds change; recheck before relying. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `state-licensing`. Full detail and labels: [[ra-docreq-state-home-building-licensing-2026-10-23]].

## When restoration becomes residential building work
Cleaning, drying and mould remediation are generally not licensed building work (NSW lists "minor maintenance and cleaning work" as its own category, licensable above $5,000). Reinstatement (replacing plasterboard, flooring, joinery, waterproofing, tiling, painting) is residential building work once the job value passes the state line. Plumbing, drainage, gasfitting and electrical need a licence at any value in every state. **No state examined exempts insurer-funded repairs.**

## Thresholds (value incl GST, labour and materials)

| State | Licence needed | Written contract | Deposit cap | Cooling-off | Home warranty / HBC |
|---|---|---|---|---|---|
| NSW | over $5,000 | over $5,000 (small works to $20,000; large over $20,000) | 10% | 5 clear business days (large) | over $20,000 |
| QLD | over $3,300 (QBCC) | over $3,300 (level 1 to $19,999; level 2 $20,000+) | 10% / 5% | 5 business days | over $3,300 |
| VIC | multi-trade over $10,000; structural any value | over $10,000 (rising to $20,000, date unconfirmed) | 10% under $20,000; 5% at or above | 5 clear business days | over $20,000 (BPC Home Warranty from 1/7/2026) |
| WA | $20,000 with building permit | $7,500 to $500,000 | 6.5% | none found | $20,000 |
| SA | licence to contract for building work | over $20,000 (from 10/11/2025) | $1,000 to $20,000; 5% over | 5 clear business days | over $20,000 |
| TAS | by work category, no dollar line (U) | $20,000 or more | 10% / 5% | 5 business days | none in current Act |
| ACT | builder licence, no value threshold found | prescribed-amount rules; warranties from $12,000 | none found | none found | from $12,000 |
| NT | registered contractor at $25,000 | $25,000 | no cap; no payment before insurance | none found | prescribed work (U) |

## Licence numbers that must appear
- **Contracts:** NSW (contractor licence number and exact licence name), QLD (licence number "as it appears on the building contractor's licence", Sch 1B s13-14), VIC (registration number, DBC Act s31(1)(f)), TAS (s14(1)(d)), SA (business name and licence number).
- **Advertising:** NSW ("The licensee's name and licence number", [NSW](https://www.nsw.gov.au/business-and-economy/running-a-business/advertising-laws-and-your-business/building-trade-advertisements)), QLD (QBCC Act s54), WA (BSR Act s8). Websites and quote emails count as advertising in practice (inference).
- **Recommended:** print every licence the firm holds (builder, QBCC class, plumbing, electrical, asbestos removal) on quotes, invoices, reports and authorities, with the state and licence class. A single "QBCC Lic #" label is wrong outside Queensland.

## Data RestoreAssist needs on the organisation profile
Licence number, licence class, issuing state, expiry, per licence (a list); GST-registered flag; legal name and trading name; ABN; ACN; street address; IICRC firm and technician certification numbers; home warranty insurer and policy.

## RestoreAssist today
Licence fields exist only on the dormant BusinessProfile model (`prisma/schema.prisma:8897-8899`), which no code writes. The restoration invoice has a free-text "QBCC Lic #" in every state (`components/restoration/RestorationInvoiceForm.tsx:550`). No document prints a business licence number from the profile. businessState is stored (`prisma/schema.prisma:166`) but drives no threshold logic.

## Sources
- [QBCC: building work](https://www.qbcc.qld.gov.au/resources/building-work)
- [QBCC Act 1991](https://www.legislation.qld.gov.au/view/whole/html/inforce/2026-02-01/act-1991-098)
- [Consumer Affairs Victoria: home improvements $10,000 or less](https://www.consumer.vic.gov.au/housing/building-and-renovating/checklists/home-improvements-costing-10000-or-less)
- [Tasmania RBWC Act 2016](https://www.legislation.tas.gov.au/view/whole/html/inforce/current/act-2016-032)
- [Victoria: Home Warranty insurance](https://www.vic.gov.au/better-domestic-building-insurance)
