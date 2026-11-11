---
title: "RestoreAssist document requirements: completion certificate, sign-off and satisfaction acknowledgement (AU)"
slug: ra-docreq-05-completion-signoff
domain: restoreassist-documents
subtopic: completion-signoff
source_type: regulation
institution: "Federal Register of Legislation; IICRC"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf"
published: 2026-09-01
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
grounds: [restoreassist]
tags: [completion-certificate, sign-off, warranty, consumer-guarantees, ra-docreq]
status: draft
---

# Completion certificate and sign-off

> **Source:** Competition and Consumer Regulations 2010 r90; ACL s64, s102 · [Regulations, compilation 100](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) · retrieved 23/10/2026
> **Evidence grade:** A1 — authorised text read directly. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `completion-signoff`.

## Purpose and users
Records that the work is finished, the drying or clearance goals were met, and the owner accepts handover. Signed by the owner (or agent) and the restorer; sent to the insurer to close the claim. A completion certificate is one of the S500 9.2.4 required documents.

## Recommended layout (in order)
1. Header: "Certificate of completion", business name, ABN, licence, contact
2. Job, claim number, property, dates of loss, start and completion
3. Work completed (link to final scope and variations)
4. Drying validation: goal basis, final readings against goals, date achieved (S500 9.2.4)
5. Mould clearance or post-remediation verification, if applicable (S520)
6. Outstanding items and any limitations accepted by the owner
7. Warranty against defects, if given, in the prescribed form (below)
8. Consumer guarantees statement
9. Owner acknowledgement of completion (not a waiver)
10. Signatures, names, date and time; consent to e-sign

## Required business details
If a warranty is given, it must "prominently state" the giver's name, business address, telephone number and email (Regulations r90(1)(d)).

## Required legal content
- **No waiver of guarantees:** a term that purports to "exclude, restrict or modify" the consumer guarantees is void (ACL s64) ([ACL](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4)). A satisfaction acknowledgement must not read as a release.
- **Warranty against defects** (any promise to rectify defective work): must be transparent, say how to claim, the period, who pays to claim, that it is in addition to other rights, and include the prescribed text (ACL s102; r90). For services the text begins: "Our services come with guarantees that cannot be excluded under the Australian Consumer Law. For major failures with the service, you are entitled: • to cancel your service contract with us; and • to a refund for the unused portion, or to compensation for its reduced value. ..." (r90(3)).
- State statutory warranties apply to residential building work above thresholds (NSW, QLD, VIC, TAS), see [[knowledge/restoreassist-documents/ra-docreq-10-state-licensing]].

## Recommended content
Before and after photos; care instructions (e.g. timber cupping may settle); who to call; a short satisfaction rating kept separate from the legal acknowledgement.

## RestoreAssist today
A Certificate of Completion template exists (`lib/documents/authority-catalogue.ts:555`) with client and contractor signatures (`:607`, date only). Whether its drying-goal fields print is UNPROVEN. No warranty statement or prescribed guarantee text exists anywhere outside the terms page. The restoration invoice has a satisfaction acknowledgement (`components/restoration/RestorationInvoiceForm.tsx:968-971`).

## Sources
- [[ra-docreq-acl-consumer-guarantees-warranty-text-2026-10-23]]
- [IICRC S500](https://iicrc.org/s500/)
- [IICRC S520](https://iicrc.org/s520/)
