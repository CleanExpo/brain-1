---
title: "RestoreAssist document requirements: SWMS, JSA, asbestos and lead presumptions, mould PPE (AU)"
slug: ra-docreq-07-safety-documents
domain: restoreassist-documents
subtopic: safety-documents
source_type: regulation
institution: "Safe Work Australia"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf"
published: 2025-12-05
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
grounds: [restoreassist]
tags: [swms, jsa, risk-assessment, asbestos, lead, mould, ppe, whs, ra-docreq]
status: draft
---

# Safety documents: SWMS, JSA and risk assessments

> **Source:** Model WHS Regulations (5 December 2025) · [Safe Work Australia](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) · retrieved 23/10/2026
> **Evidence grade:** A1 — model text read directly; each state's adopted regulations govern (Victoria uses its own OHS Regulations). Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `safety-documents`.

## Purpose and users
Plans how hazardous work will be done safely. Prepared by the PCBU (the restoration business) with the workers doing the job; workers sign on; kept on site; given to the principal contractor on larger projects.

## When a SWMS is legally required
Before any **high risk construction work** (r299(1)): r291 lists, among others, a risk of falling more than 2 metres, work likely to disturb asbestos, structural alterations needing temporary support, confined spaces, near energised electrical installations, and in a contaminated or flammable atmosphere. Restoration triggers it often: removing ceilings (asbestos), working in roof spaces, sewage-contaminated sites, live electrics after flooding. For other jobs a **JSA or risk assessment** is good practice and is how the PCBU shows it managed risk.

## Recommended layout (in order)
1. PCBU name, ABN, contact; principal contractor if any
2. Job, address, date, version; who prepared it and consulted workers
3. High risk construction work categories that apply (r291)
4. Task steps; hazards per step; risk; controls (hierarchy of controls); who is responsible
5. Asbestos and lead: build year, presumption, competent-person determination, register if any
6. PPE: respirator class (mould: P2 minimum), gloves, eye protection, suits
7. Emergency and first aid
8. Review triggers
9. Worker sign-on: names, signatures, date

## Required legal content
- r299(2): identify the work, the hazards and risks, and the control measures; r300: work in accordance with it ([Model WHS Regulations](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf)).
- **Asbestos (the date is 2003, not 1990):** Part 8.6 applies to refurbishment of a structure "constructed or installed before 31 December 2003" (r447(1)), excluding "minor or routine maintenance work" (r447(2)). With no register (most homes), the PCBU "must assume that asbestos or ACM is fixed to or installed in the structure" if a competent person is uncertain, or part is inaccessible and likely to be disturbed (r451(4)). The SWA code notes buildings before 1990 commonly contain asbestos ([[knowledge/whs-chemicals/code-of-practice-how-to-manage-and-control-asbestos]]); "pre-1990" is a likelihood marker, not the legal line.
- **Lead:** the model regulations' lead part (Part 7.2) is about lead processes and health monitoring, not a housing-age presumption. Presuming lead paint in older housing until tested is guidance (RestoreAssist's registry cites the sources in `lib/compliance/regulatory-registry/lead.ts`), and it follows from the general duty to identify hazards and manage risk. Sanding, cutting or demolishing painted surfaces needs controls.
- **Mould PPE:** PPE must be suitable, fitted and maintained, with training (WHS reg 44); P2 suits mechanically and thermally generated particles ([[knowledge/whs-chemicals/respirator-standards-as-nzs-1715-and-1716]]).
- Construction code: SWMS kept until the work is complete, available to workers, reviewed when controls change ([SWA construction code](https://www.safeworkaustralia.gov.au/system/files/documents/1705/mcop-construction-work-v2.pdf)).

## RestoreAssist today
A SWMS is drafted as JSON only (`app/api/inspections/[id]/swms/route.ts:62`), with no printable document or business details. It correctly presumes asbestos before 2004 (`lib/swms/auto-generator.ts:246-267`) and lists P2 for mould (`:125`). Lead is presumed in the report viewer but not in the SWMS. Worker sign-on is a single signedBy field (`prisma/schema.prisma:7862-7863`).

## Sources
- [[ra-docreq-whs-swms-asbestos-model-regs-2026-10-23]]
- [[knowledge/whs-chemicals/code-of-practice-construction-work]]
- [[knowledge/remediation-restoration/hazmat-safety/swa-cop-manage-control-asbestos-workplace]]
- [SWA model code: how to manage and control asbestos in the workplace](https://www.safeworkaustralia.gov.au/system/files/documents/2003/model-cop-how-to-manage-asbestos-in-workplace.pdf)
- [IICRC S520 (asbestos and lead testing before disturbance, 7.3.3)](https://iicrc.org/s520/)
