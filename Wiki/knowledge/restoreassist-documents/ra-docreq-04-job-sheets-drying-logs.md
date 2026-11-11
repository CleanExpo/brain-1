---
title: "RestoreAssist document requirements: technician job sheets and daily drying logs (AU)"
slug: ra-docreq-04-job-sheets-drying-logs
domain: restoreassist-documents
subtopic: job-sheets-drying-logs
source_type: standard
institution: "IICRC"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://iicrc.org/s500/"
published: 2021
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [AU]
grounds: [restoreassist]
tags: [drying-log, moisture-readings, psychrometrics, equipment, attendance, ra-docreq]
status: draft
---

# Technician job sheets and daily drying logs

> **Source:** IICRC S500 clauses 9.2.1-9.2.4 via the vault clause map · [IICRC S500](https://iicrc.org/s500/) · retrieved 23/10/2026
> **Evidence grade:** A2 — paraphrase of a paywalled standard held in the vault; clause numbers not re-checked against the text.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `job-sheets-drying-logs`.

## Purpose and users
The daily evidence that drying was monitored and reached its goal. Filled in by technicians each visit; checked by the supervisor; read by the loss adjuster and, in a dispute, by AFCA or a tribunal. It also backs time-and-materials invoices.

## Recommended layout (per visit)
1. Job, claim number, property, visit number
2. Attendance: technician name(s), date, arrive and depart times, duties, supervisor validation, technician signature (S500 9.2.1)
3. Atmospheric readings: temperature, RH, GPP or dew point outside, in unaffected areas, in each affected area, and at dehumidifier inlet and outlet (S500 9.2.3)
4. Material moisture readings: location (on the moisture map), material, meter and mode, reading, dry standard or goal, trend
5. Equipment: type, ID or serial, location, placed, moved, removed (S500 9.2.2)
6. Actions taken; materials removed; antimicrobials applied (with consent, S520 6.2.2)
7. Photos for the visit
8. Drying goal status and next visit

## Required business details
Business name and job reference on each page; technician identity on each entry (who took the reading).

## Required content
- S500 9.2.3 monitoring logs: project, dates and times, **who**, instruments, temperature and RH in affected and unaffected areas and at dehumidifier or HVAC inlets and outlets, material readings with locations, and the drying goals ([[knowledge/remediation-restoration/standards/iicrc-s500-administration-documentation-and-lccc-clause-map]]).
- S500 9.2.1 time records: worker, date, duties, in and out times, task code, total time, supervisor validation, worker signature.
- S500 9.2.2 equipment and materials records, needed for time-and-materials and cost-plus invoices.
- S500 9.2.7 retention: at least the longest limitation period.
- Insurer context: dated readings and photos are the restorer's contribution to the insurer's good-faith file ([[knowledge/insurance-claims/ica-1984-good-faith-and-claims-conduct]]); GICOP requires insurers to make decisions on evidence within set timeframes ([GICOP 2023](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf)).

## Recommended content
Moisture map image per visit; graph of readings against goal; weather; occupant comments; any limitation or complication (S500 11.4).

## RestoreAssist today
Readings, psychrometrics and equipment print inside the IICRC report (`lib/generate-iicrc-report-pdf.ts:581`, `:696-702`, `:659-666`). Missing: who took each moisture reading (`prisma/schema.prisma:2473-2526` has no technician field), arrive and depart times (only a date, `:697`), equipment removal dates, and any standalone daily drying log.

## Sources
- [IICRC S500](https://iicrc.org/s500/)
- [[knowledge/remediation-restoration/water-damage/iicrc-s500-standard]]
- [Model WHS Regulations (records of work)](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf)
