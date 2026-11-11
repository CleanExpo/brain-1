---
title: "RestoreAssist document requirements: work authorisation, authority to commence and direction to pay (AU)"
slug: ra-docreq-03-work-authorisation
domain: restoreassist-documents
subtopic: work-authorisation
source_type: regulation
institution: "Federal Register of Legislation; IICRC; Insurance Council of Australia"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.legislation.gov.au/C2004A00553/latest/text"
published: 2025-12-05
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
grounds: [restoreassist]
tags: [authority-to-commence, direction-to-pay, electronic-signature, unsolicited-consumer-agreement, ra-docreq]
status: draft
---

# Work authorisation, authority to commence and direction to pay

> **Source:** Electronic Transactions Act 1999 s10; ACL Div 2 Pt 3-2 and Regulations r85-r88 · [ETA 1999](https://www.legislation.gov.au/C2004A00553/latest/text) · retrieved 23/10/2026
> **Evidence grade:** A1 — authorised legislation text read directly. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `work-authorisation`.

## Purpose and users
Gives the restorer legal permission to enter and work, and often directs the insurer to pay the restorer. Signed by the **owner or their authorised agent** (tenant, strata manager, property manager with authority) before work (IICRC S500 9.1.1). On insurer jobs the insurer or adjuster may separately authorise cost; that does not replace the owner's permission.

## Recommended layout (in order)
1. Header: "Authority to commence work", business name, ABN, licence, contact
2. Property address; owner and signer names; signer's capacity (owner, agent)
3. Insurer name, claim number, policy holder; excess amount and who pays it
4. What is authorised: emergency make-safe, drying and mitigation, removal of affected materials, disposal; with a link to the scope
5. Access, keys, power and water use, pets, occupants
6. Direction to pay: "I direct [insurer] to pay [business] directly for work under claim [number]"; owner remains liable for excess and uncovered items
7. Price or pricing method; payment terms (and any agreed late fee)
8. Unsolicited agreement notice, if it applies, or the emergency repair contract record
9. Privacy collection notice ([[knowledge/restoreassist-documents/ra-docreq-08-privacy-collection-notice]])
10. Consent to sign electronically; signature, full name, date **and time**; audit trail

## Required business details
Supplier name and ABN (and for unsolicited agreements: business address, not a post box) (ACL s79(d); Consumer Protection WA).

## Required legal content
- **Electronic signature** (ETA 1999 s10(1)): a method that identifies the person and indicates intention; reliable as appropriate or proven in fact; and, for a non-government recipient, "the person to whom the signature is required to be given consents". State law signatures fall under each state's own Electronic Transactions Act (UNCONFIRMED: not reopened).
- **Unsolicited consumer agreement** (door-knock, cold call, or an upsell the technician starts on site): it is unsolicited where "the consumer did not invite the dealer ... (whether or not the consumer made such an invitation in relation to a different supply)" and the price is over $100 (ACL s69(1)) ([ACL](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4)). Then:
  - Front page: "Important Notice to the Consumer" and "You have a right to cancel this agreement within 10 business days from and including the day after you signed or received this agreement", signed and dated by the consumer, with the approved termination form (Regulations r85-r87) ([Regulations](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf)).
  - No supply of the services and no payment during the 10 business days (ACL s86).
- **Emergency call-outs:** a customer who rings for urgent help has invited the restorer, so that job is usually not unsolicited (inference from s69). Additional work the technician proposes on site can be.
- **Emergency repair contract** (r88): the s86 ban and cooling-off timing rules do not apply where a **state of emergency has been declared** for the area after a fire, flood, storm or similar event, the work is urgent (hazard, safety, or preventing substantial damage), and the supplier holds any required licence. Outside a declared emergency, there is no general urgent-repair waiver, and a consumer cannot waive these rights.

## Recommended content
Photos at authorisation; site hazards found; occupant vulnerability flag (GICOP Part 9); version hash of the scope signed.

## RestoreAssist today
Name, signature, property and claim number print (`lib/generate-authority-form-pdf.ts:576`, `:278`, `:320`); date without time (`:604-608`); no direction-to-pay wording, excess, insurer name, unsolicited agreement notice or emergency-contract record. E-sign consent is a generic tick box (`app/sign/[token]/page.tsx:355`); the audit trail is stored but not printed (`prisma/schema.prisma:3995-3997`). The technician sign-off prints "Valid under the Australian Electronic Transactions Act 1999" (`components/inspection/InspectionSignOff.tsx:108`), which overstates the Act.

## Sources
- [[ra-docreq-electronic-transactions-act-signatures-2026-10-23]]
- [[ra-docreq-acl-unsolicited-consumer-agreements-2026-10-23]]
- [Consumer Protection WA: unsolicited agreements](https://www.consumerprotection.wa.gov.au/unsolicited-agreements)
- [[knowledge/insurance-claims/gicop-2023-service-suppliers-and-repairers]]
