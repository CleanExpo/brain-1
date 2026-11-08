---
title: "Suncorp Group: resilient homes and claims documents: domain scope"
domain: insurance-claims
status: draft
retrieved: 2026-10-22
---

# Suncorp Group: resilient homes and claims documents

## Scope
Suncorp Group's published documents on sustainable, resilient and climate-ready homes (One House, Resilience Road, the Cyclone Resilience Benefit, the JCU/CSIRO research, climate and annual reports, government submissions) and the documents that govern how its brands handle home and business damage (home and landlord PDS wordings, Vero business wordings, the supplier code). Founder principle: the player runs their own business, not the insurer's. The notes report what the documents say. They do not promote Suncorp. Parent domain: `insurance-claims` (see `../_domain.md`).

## Canonical-source shortlist
- Resilience research and features: [[suncorp-one-house-project-fact-sheet]], [[suncorp-one-house-csiro-burnover-and-nsw-planning-summary]], [[suncorp-resilience-road-media-release-2022]], [[suncorp-build-to-last-protecting-the-north-report]], [[suncorp-protecting-the-north-policy-proposal-2019]].
- Benefits and incentives: [[suncorp-cyclone-resilience-benefit]], [[suncorp-build-it-back-better]], [[qld-household-resilience-program-and-resilient-homes-fund-insurer-interface]].
- Reporting and policy position: [[suncorp-fy25-climate-related-disclosures]], [[suncorp-fy25-annual-report-natural-hazards-and-resilience]], [[suncorp-four-point-plan-and-2025-housing-resilience-paper]], [[suncorp-royal-commission-2020-submission]].
- Home wordings: [[suncorp-home-contents-pds-insured-events]], [[suncorp-home-contents-pds-escape-of-liquid-mould-and-maintenance]], [[suncorp-home-contents-pds-temporary-accommodation-and-rebuild-costs]], [[suncorp-home-contents-pds-claim-settlement-and-supplier-network]], [[suncorp-landlord-insurance-pds]], [[aami-and-shannons-home-pds-compared-with-suncorp]].
- Business wordings and suppliers: [[vero-business-insurance-pds-property-damage]], [[vero-business-insurance-pds-business-interruption]], [[suncorp-supplier-code-of-practice]].
- Existing notes in the parent folder: [[suncorp-repairs-before-claim-faq]], [[gicop-2023-service-suppliers-and-repairers]], [[chu-builder-and-restoration-panel]].

## How it maps to the game

**Brand-rules matrix (claim engine)**

| Rule | Suncorp Home | AAMI Building | Shannons | Suncorp Landlord | Vero Business |
|---|---|---|---|---|---|
| Flood | In cover | Can be removed (certificate shows) | Covered (p45) | See landlord note | Excluded unless endorsed |
| Wait for bushfire/storm/flood at start | 72 hours | 72 hours | 72 hours | See landlord note | 72 hours for bushfire; named cyclone 72 hours |
| Build it Back Better | Yes, over $50,000 claims, $7,500 / $10,000 / $15,000 by level | None found | None found | None found | Not applicable; environmental upgrade extra up to 10% |
| Emergency repairs cap | 15 / 20 / 25% of sum insured | 15% unless Complete Replacement Cover | 15% | See landlord note | Debris and temporary repairs to $50,000 |
| Temporary accommodation | 10 / 10 / 15% plus 5% for delays | 10% (up to 52 weeks with CRC) plus delay | 10% plus 5% for delays | Not covered; loss of rent 52 weeks or 10% | Via BI |
| Repair standard | New for old | New for old; CRC option | New for old | See landlord note | Equal to but not better than new |

Check each cell against the linked note before coding; page numbers are in the notes.

**Building-model feature table (resilience features per house type)**
- Cyclone (north Queensland pre-1984 timber and fibro): roof tie-down, over-battens, wind-rated garage doors, window protection, external structure tie-downs, solid doors. Sources: [[suncorp-build-to-last-protecting-the-north-report]], [[suncorp-protecting-the-north-policy-proposal-2019]], [[qld-household-resilience-program-and-resilient-homes-fund-insurer-interface]].
- Flood: raised outlets and services, water-resistant linings and floor finishes, non-cavity walls. Sources: [[suncorp-one-house-project-fact-sheet]], [[qld-household-resilience-program-and-resilient-homes-fund-insurer-interface]].
- Bushfire: ember-resistant openings, window glazing (the Mogo test window failed at 80 s of 120 s at 40 kW/m2). Source: [[suncorp-one-house-csiro-burnover-and-nsw-planning-summary]].
- Upgrade cost band: $200 to $6,000 (Resilience Road). Source: [[suncorp-resilience-road-media-release-2022]].

**Scenario triggers**
North Queensland cyclone (named-cyclone 72-hour exclusion, benefit withdrawn for policies on or after 24 May 2025: [[suncorp-cyclone-resilience-benefit]]); Townsville-type flood (flood exclusion on business wordings; AAMI flood removal); NSW and Victorian bushfire (72-hour wait); gradual leak and mould ([[suncorp-home-contents-pds-escape-of-liquid-mould-and-maintenance]]).

**Year-4 business layer**
Panel and scope-of-works settlement path ([[suncorp-home-contents-pds-claim-settlement-and-supplier-network]]); supplier code compliance and 48-hour breach disclosure ([[suncorp-supplier-code-of-practice]]); grant and insurance overlap on resilience retrofits; BI-driven staged handovers for commercial jobs; resilience upgrades as a service line (retrofit quotes with standards, licence and surveyor certification); hazard cost context (FY25 natural hazard allowance $1,560m against $1,355m cost: [[suncorp-fy25-climate-related-disclosures]]).

## Open gaps
- **GIO, Apia and Bingle home PDS** were not opened. The Apia policy-documents page was fetched but no PDF links were found. [apia.com.au, gio.com.au, bingle.com.au policy documents.]
- **Suncorp's home panel builder agreement** is not public. Only the Supplier Code and procurement page were read. [Request via a panel application.]
- **ACCC letter date** is only partly supported (the PDF returned 403; Exa highlights used). [accc.gov.au.]
- **Haven report** on Suncorp resilience was not opened. [Suncorp Group media releases.]
- **1H23 results deck** on Resilient Homes Fund figures was not read. [suncorpgroup.com.au investor pages.]
- **Hazard Insurance Partnership** documents were not read. [Suncorp Group sustainability pages.]
- **Strata PDS** (Suncorp and GIO) was not read. [GIO strata policy documents.]
- **Vero SME BizCover PDS and Steadfast PDS** were not read. [vero.com.au broker documents.]
- **Vero Part F home-building section** was not read. [Vero PDS, later sections.]
- **Royal Commission submission Appendix D** is an image and could not be extracted. [Suncorp submission PDF, visual read.]
- **Suncorp motor Vehicle Repairer Standard / Code of Conduct** exists but is a motor document and not relevant to home. Not read.
- **JCU strong-room guide** is a JCU document, not Suncorp, and was not read. [JCU Cyclone Testing Station.]
- **Page numbers** in the notes are printed page numbers; PDF viewers show a different offset.
