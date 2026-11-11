---
title: "RestoreAssist — Document Requirements (AU)"
slug: ra-docreq-00-hub
domain: restoreassist-documents
subtopic: hub
source_type: regulation
institution: "ATO; Federal Register of Legislation; OAIC; Safe Work Australia; IICRC; Insurance Council of Australia; state regulators"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.legislation.gov.au/C2004A00109/latest/text"
published: 2026-10-23
retrieved: 2026-10-23
evidence_grade: A2
jurisdiction: [AU, NSW, QLD, VIC, WA, SA, TAS, ACT, NT]
grounds: [restoreassist]
tags: [restoreassist, documents, compliance, tax-invoice, quote, authority, report, swms, privacy, acl, licensing, ra-docreq, restoreassist-document-requirements]
status: draft
---

# RestoreAssist — Document Requirements (AU)

> **Source:** primary Australian law, regulators and standards, captured 23/10/2026 · [ACL (Competition and Consumer Act 2010 Sch 2)](https://www.legislation.gov.au/C2004A00109/latest/text)
> **Evidence grade:** A2 overall — most legal points read directly from authorised text (A1); IICRC points from paraphrased vault clause maps; some state figures from a subagent with blocked sites (B2). **Not legal advice**: have a lawyer confirm template wording before release.

What every customer- and staff-facing document RestoreAssist produces for Australian water, fire and mould restorers must contain, and what the app prints today. Australian English.

## Notes
1. [[knowledge/restoreassist-documents/ra-docreq-01-tax-invoice]] — tax invoice vs invoice, ATO 7 details, $1,000 buyer rule, payment terms, late fees
2. [[knowledge/restoreassist-documents/ra-docreq-02-quote-scope-variations]] — quote, estimate, scope, variations and who authorises them
3. [[knowledge/restoreassist-documents/ra-docreq-03-work-authorisation]] — authority to commence, direction to pay, e-signatures, unsolicited agreements
4. [[knowledge/restoreassist-documents/ra-docreq-04-job-sheets-drying-logs]] — attendance, moisture and psychrometric logs, equipment
5. [[knowledge/restoreassist-documents/ra-docreq-05-completion-signoff]] — completion certificate, warranty text, satisfaction
6. [[knowledge/restoreassist-documents/ra-docreq-06-inspection-restoration-reports]] — insurer reports, S500/S520/S700, photos
7. [[knowledge/restoreassist-documents/ra-docreq-07-safety-documents]] — SWMS, JSA, asbestos (pre-2004) and lead, mould PPE
8. [[knowledge/restoreassist-documents/ra-docreq-08-privacy-collection-notice]] — APP 5 notice, photos
9. [[knowledge/restoreassist-documents/ra-docreq-09-consumer-law]] — guarantees, unsolicited agreements and cooling-off, unfair terms
10. [[knowledge/restoreassist-documents/ra-docreq-10-state-licensing]] — thresholds and licence numbers by state
11. [[knowledge/restoreassist-documents/ra-docreq-11-audit-checklist]] — **the per-field checklist and audit** (JSON: `Wiki/knowledge/restoreassist-documents/ra-docreq-checklist.json`)

## Business details every document should carry
Legal or trading name; ABN (and ACN for companies); every licence number with class and state; street address (not a PO box); phone; email; logo. Add "Tax invoice" only if GST-registered. The organisation profile therefore needs: GST-registered flag, licences (list), bank details, IICRC certifications, home warranty insurer.

## Corrections to the brief
- **Asbestos:** the legal presumption trigger is structures built **before 31 December 2003** (WHS r447, r451(4)), not pre-1990. Pre-1990 only marks higher likelihood. RestoreAssist already uses pre-2004.
- **Unfair contract terms penalty:** the current law text (compilation 167, 16/09/2026) sets the company maximum at the greater of **$100 million**, 3 times the benefit, or 30% of adjusted turnover, higher than the $50 million reported in 2023.
- **Emergency call-outs:** there is no general "urgent repairs" waiver of the 10-day cooling-off. The exception (Regulations r88) needs a **declared state of emergency**, urgent work and a licensed supplier. A customer who calls the restorer in has usually invited them, so the agreement is not unsolicited in the first place.

## Top 10 gaps in RestoreAssist today (ranked by legal and commercial risk)
1. **Unsolicited agreements: nothing** (MISSING). No cooling-off notice, termination form or 10-business-day block on work and payment. Storm door-knocks and technician upsells breach ACL s79/s86; services supplied in breach are treated as unsolicited services, so the restorer may not be able to recover payment.
2. **No business licence number anywhere** (MISSING). It is required on home building contracts in NSW, QLD, VIC, TAS and SA. The only licence fields sit on a profile model nothing writes (`prisma/schema.prisma:8897`).
3. **No home building contract path for reinstatement** (MISSING). Nothing handles the written contract, 5-day cooling-off, deposit cap or home warranty above state thresholds (QLD from $3,300, NSW from $5,000).
4. **"TAX INVOICE" printed for everyone** (PARTIAL). There is no GST-registered flag (`lib/invoices/pdf-generator.ts:217`), so unregistered firms issue tax invoices. The ABN is optional, and the restoration invoice prints an unverified "ABN verified" claim.
5. **No privacy collection notice or photo notice** on any customer-facing document (MISSING, APP 5).
6. **Authority form has no direction to pay, excess or insurer name** (MISSING). This invites payment disputes on insurer jobs.
7. **E-signature evidence is thin** (PARTIAL). The record has a date but no time, a generic consent and an audit trail that is not printed. The sign-off text overstates the Electronic Transactions Act.
8. **Insurer report is branded "RestoreAssist", not the firm** (PARTIAL). It also has no date of loss, no photo timestamps and no technician IICRC certification.
9. **No warranty-against-defects or guarantee text on completion** (MISSING). The satisfaction acknowledgement is unreviewed against ACL s64.
10. **Attendance times and "who took the reading" are missing** (MISSING, S500 9.2.1, 9.2.3). Time-and-materials invoices and drying logs cannot be defended.

Also notable: the invoice carries no bank details; late-fee wording is vague and was never agreed; variations are never printed for customer signature; the SWMS is JSON-only, with no lead presumption and no worker sign-on.

## Source captures (in the Obsidian vault, `2nd Brain/Sources/`)
`ra-docreq-ato-tax-invoices-2026-10-23.md` · `ra-docreq-acl-consumer-guarantees-warranty-text-2026-10-23.md` · `ra-docreq-acl-unsolicited-consumer-agreements-2026-10-23.md` · `ra-docreq-acl-unfair-contract-terms-penalties-2026-10-23.md` · `ra-docreq-electronic-transactions-act-signatures-2026-10-23.md` · `ra-docreq-privacy-app5-collection-notice-2026-10-23.md` · `ra-docreq-whs-swms-asbestos-model-regs-2026-10-23.md` · `ra-docreq-state-home-building-licensing-2026-10-23.md`

## Reused vault knowledge
[[knowledge/remediation-restoration/standards/iicrc-s500-administration-documentation-and-lccc-clause-map]] · [[knowledge/remediation-restoration/standards/iicrc-s520-qualifications-administration-and-inspection-clause-map]] · [[knowledge/remediation-restoration/standards/iicrc-s700-assessment-administration-and-equipment-clause-map]] · [[knowledge/insurance-claims/gicop-2023-service-suppliers-and-repairers]] · [[knowledge/insurance-claims/gicop-2023-scope-and-claims-timeframes]] · [[knowledge/whs-chemicals/code-of-practice-construction-work]] · [[knowledge/whs-chemicals/code-of-practice-how-to-manage-and-control-asbestos]]

## Key primary URLs
- [ATO tax invoices](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices)
- [Competition and Consumer Regulations 2010](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf)
- [OAIC APP 5](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information)
- [Model WHS Regulations](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf)
