---
title: "RestoreAssist document requirements: inspection and restoration reports for insurers (AU)"
slug: ra-docreq-06-inspection-restoration-reports
domain: restoreassist-documents
subtopic: inspection-restoration-reports
source_type: standard
institution: "IICRC; Insurance Council of Australia"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://iicrc.org/s500/"
published: 2021
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [AU]
grounds: [restoreassist]
tags: [inspection-report, nir, s500, s520, s700, photos, loss-adjuster, gicop, ra-docreq]
status: draft
---

# Inspection and restoration reports (insurer-facing)

> **Source:** IICRC S500, S520 and S700 clause maps (vault); General Insurance Code of Practice 2023 · [IICRC S500](https://iicrc.org/s500/) · retrieved 23/10/2026
> **Evidence grade:** A2 — standards paraphrased in vault clause maps; GICOP fetched by an earlier vault ingest. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `inspection-restoration-reports`.

## Purpose and users
Tells the insurer and loss adjuster what happened, how bad it is, what the standard requires, and what it will cost. Written by the inspecting technician; reviewed and signed by the author; read by the adjuster, insurer, and AFCA in disputes.

## Recommended layout (in order)
1. Cover: firm name, ABN, licence, logo; claim number, insurer, adjuster; property; dates of loss, discovery, inspection; author and IICRC certification number
2. Summary: cause, category and class (water) / condition (mould) / residue type (fire), urgency, recommendation
3. Source of loss and proximate cause evidence (photographed before removal)
4. Affected areas and materials; moisture map; readings table
5. Standard applied and how: S500 (water), S520 (mould), S700 (fire and smoke)
6. Hazards: asbestos and lead presumption by build year, electrical, structural, occupant vulnerability
7. Limitations, complexities and pre-existing conditions (recorded, not blamed on the loss)
8. Scope of works and estimate, or link
9. Photo schedule: each photo numbered, captioned, timestamped, located
10. Declaration and author signature; disclaimer of what was not inspected

## Required content by standard
- **S500 (water):** loss details (source, date, discovery), category and class, drying validation and completion criteria, scope and work plan, work logs, LCCC records (S500 9.2.4); recommended photos and building evaluation (9.2.5) ([[knowledge/remediation-restoration/standards/iicrc-s500-administration-documentation-and-lccc-clause-map]]).
- **S520 (mould):** building history, occupant information, condition 1/2/3 determination with reasons sent in writing, whether an IEP is recommended, the remediation work plan, asbestos and lead tested before disturbance (S520 7.3-7.5) ([[knowledge/remediation-restoration/standards/iicrc-s520-qualifications-administration-and-inspection-clause-map]]).
- **S700 (fire):** initial and full assessment, pre-work photographs, residue type (wipe tests), odour tests, pre-existing conditions recorded, estimating not biased toward the payer (S700 1.7, 1.9, 2.5) ([[knowledge/remediation-restoration/standards/iicrc-s700-assessment-administration-and-equipment-clause-map]]).

## What insurers and adjusters require
- GICOP para 35: a supplier tells the customer what the insurer authorised it to do and that it acts for the insurer; para 38: insurers use suppliers who hold required licences and are qualified ([GICOP 2023](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf)). So the report must show who the firm is and its qualifications.
- GICOP paras 81-82: on denial the customer can ask for copies of Service Supplier and External Expert reports, so write the report for the customer to read too ([[knowledge/insurance-claims/gicop-2023-scope-and-claims-timeframes]]).
- Proximate cause: photograph and describe the source, staining and condition before anything is removed ([[knowledge/insurance-claims/afca-approach-proximate-cause-2022]]).

## Photo evidence
Each photo: date and time taken, location (room), caption, which reading or item it supports, and the photographer. Do not edit originals. Photos of people or documents are personal information ([[knowledge/restoreassist-documents/ra-docreq-08-privacy-collection-notice]]).

## RestoreAssist today
Strong on S500 content: category and class, source, areas, readings (`lib/generate-iicrc-report-pdf.ts:488-562`). Gaps: header says "RestoreAssist", not the firm (`:300`); no date of loss (data contract `:28-64`); photo timestamps not printed (`lib/reports/append-photo-pages.ts:123-125`); no technician IICRC certification; S520/S700 not cited in this generator; signature lines blank (`:877-884`). Five other report generators were not audited (UNPROVEN).

## Sources
- [IICRC S500](https://iicrc.org/s500/), [IICRC S520](https://iicrc.org/s520/), [IICRC S700](https://iicrc.org/s700/)
- [[knowledge/insurance-claims/gicop-2023-service-suppliers-and-repairers]]
