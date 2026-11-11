---
title: "RestoreAssist document requirements: audit checklist against origin/main (machine-readable)"
slug: ra-docreq-11-audit-checklist
domain: restoreassist-documents
subtopic: audit-checklist
source_type: audit
institution: "Unite-Group research (audit of CleanExpo/RestoreAssist origin/main d34ea862)"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://github.com/CleanExpo/RestoreAssist"
published: 2026-10-23
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [AU]
grounds: [restoreassist]
tags: [audit, checklist, compliance, documents, ra-docreq, restoreassist-document-checklist]
status: draft
---

# RestoreAssist document checklist and audit (23/10/2026)

> **Source:** read-only audit of `origin/main` at `d34ea8625d8d0de3d4e33696047fcdc089b0b8a3` (`git show` and `git grep` only, nothing edited) · requirements from the ten notes linked from [[knowledge/restoreassist-documents/ra-docreq-00-hub]]
> **Evidence grade:** B2 — every PRESENT/PARTIAL line was located in `git show` output by an audit subagent; the coordinating session reopened about 25 of them and ran the negative searches itself. MISSING means "searched app/, components/, lib/ (tests excluded) and not found", not proof of absence elsewhere.

**Machine-readable copy:** `Wiki/knowledge/restoreassist-documents/ra-docreq-checklist.json` (same rows; schema `ra-docreq-checklist/1`; row fields `field`, `required`, `required_by`, `required_by_url`, `ra_status`, `ra_evidence`, `note`; plus `business_details_matrix`). Agents: run second-brain MCP search `unite_group_search("ra-docreq")` (observed 23/10/2026 to return this note first; broader phrases such as "restoreassist document checklist" were outranked by catalogue pages), then read the JSON by path. Line numbers bind to the SHA above; re-run the audit after RestoreAssist changes.

Status key: **PRESENT** prints today · **PARTIAL** exists but incomplete or not printed · **MISSING** searched, not found · **UNPROVEN** not determined. "Req" = yes (law or standard) / rec (recommended).

## Root cause: three business profiles, one used
Documents read business details from `User.business*` (`prisma/schema.prisma:161-168`: name, address, logo, ABN, ACN, state, phone, email). `Organization` (`:985-995`, edited in `/setup`) and `BusinessProfile` (`:8889-8899`, the only model with `licenceNumber`, `licenceClass`, `licenceExpiry`) are not read by the document generators, and no code writes `BusinessProfile`. There is **no GST-registered flag** and **no bank details** on any profile. The settings page edits only business name and address (`components/settings/BusinessDetailsSetting.tsx:9-10`); ABN, ACN and state are captured once at onboarding (`app/api/onboarding/account-type/route.ts:118-121`).

### Tax invoice / invoice  (`tax-invoice`, see [[knowledge/restoreassist-documents/ra-docreq-01-tax-invoice]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Words 'tax invoice' only if GST-registered; 'invoice' otherwise | yes | [ATO tax invoices; ATO setting up invoices](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/record-keeping-for-business/setting-up-and-managing-records/setting-up-your-business-invoices) | **PARTIAL** | lib/invoices/pdf-generator.ts:217 | Always prints TAX INVOICE; no GST-registered flag exists (prisma/schema.prisma:161-168), so an unregistered firm issues a document it must not. Email heading says 'Invoice' (lib/invoices/email-templates.ts:197). |
| Seller's identity | yes | [ATO tax invoices (7 details)](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **PRESENT** | lib/invoices/pdf-generator.ts:385 | Falls back to user name if businessName blank. |
| Seller's ABN | yes | [ATO tax invoices (7 details)](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **PARTIAL** | lib/invoices/pdf-generator.ts:413 | Printed only if set; nothing blocks issuing a tax invoice without an ABN. |
| Date issued | yes | [ATO tax invoices (7 details)](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **PRESENT** | lib/invoices/pdf-generator.ts:607 |  |
| Description, quantity and price of each item | yes | [ATO tax invoices (7 details)](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **PRESENT** | lib/invoices/pdf-generator.ts:864 |  |
| GST amount payable | yes | [ATO tax invoices (7 details)](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **PRESENT** | lib/invoices/pdf-generator.ts:947 |  |
| Extent each line is taxable (GST-free lines identified) | yes | [ATO tax invoices (7 details)](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **PARTIAL** | lib/gst-rules.ts:62 | Per-line gstRate exists but is never drawn on the PDF. |
| Buyer's identity or ABN when total is $1,000 or more | yes | [ATO tax invoices](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **PRESENT** | lib/invoices/pdf-generator.ts:511 | Buyer name always printed (satisfies 'identity'); buyer ABN optional at pdf-generator.ts:561. |
| Provided within 28 days of request (above $82.50) | yes | [ATO tax invoices](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) | **UNPROVEN** | — | Workflow timing not audited. |
| Proof of transaction for consumer supplies of $75 or more | yes | [ACL s100](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **PRESENT** | lib/invoices/pdf-generator.ts:217 | The tax invoice satisfies s100(4) when name, ABN, date, services and price print. |
| Unique invoice number | rec | [business.gov.au How to invoice](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice) | **PRESENT** | lib/invoices/pdf-generator.ts:225 |  |
| Payment terms and due date | rec | [business.gov.au How to invoice](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice) | **PRESENT** | lib/invoices/pdf-generator.ts:626 |  |
| Bank / payment details | rec | [business.gov.au How to invoice](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice) | **MISSING** | lib/invoices/pdf-generator.ts:17-24 data contract has no bank fields; InvoiceTemplate bank fields prisma/schema.prisma:5228-5230 unused | The restoration invoice form has its own bank fields (components/restoration/RestorationInvoiceForm.tsx:906). |
| Late fee or interest only as a term agreed before work, proportionate | yes | [Penalty doctrine (Paciocco [2016] HCA 28); ACL s25(c)](https://www.hcourt.gov.au/assets/publications/judgment-summaries/2016/hca-28-2016-07-27.pdf) | **PARTIAL** | app/dashboard/invoices/new/page.tsx:107 | Default text 'Late payments may incur additional charges' states no rate and appears first on the invoice, so it is not an agreed term. |
| Supplier address and contact | rec | [business.gov.au How to invoice](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice) | **PRESENT** | lib/invoices/pdf-generator.ts:427-463 |  |
| Business licence number | rec | [State licensing (good practice on invoices; mandatory on contracts)](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **MISSING** | no licence field reaches lib/invoices/pdf-generator.ts:17-24 |  |
| No untrue compliance statements | yes | [ACL s29 (false or misleading representations)](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **PARTIAL** | components/restoration/RestorationInvoiceForm.tsx:1018 | Prints 'ABN verified at abn.business.gov.au' but the form performs no ABR lookup. |

### Quote, estimate, scope of works and variations  (`quote-scope-variations`, see [[knowledge/restoreassist-documents/ra-docreq-02-quote-scope-variations]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Supplier name, ABN, address, contact | yes | [ACL s79(d) where unsolicited; state contract rules](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **PRESENT** | app/dashboard/quote/page.tsx:728 |  |
| Contractor licence number (residential building work above state threshold) | yes | [NSW HBA small/large works contract; QBCC Act Sch 1B s13-14; DBC Act (Vic) s31(1); TAS RBWC Act s14(1)(d)](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **MISSING** | searched app/, components/, lib/ for licence fields on quote: none; BusinessProfile.licenceNumber (prisma/schema.prisma:8897) is never written |  |
| Validity period | rec | [Good practice](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice) | **PARTIAL** | app/dashboard/quote/page.tsx:952 | Hard-coded 30 days; Estimate model has no valid-until field. |
| Itemised scope with prices and GST | yes | [IICRC S500 9.1.2 contract contents](https://iicrc.org/s500/) | **PRESENT** | app/dashboard/quote/page.tsx:864 |  |
| Known limitations, complexities and exclusions approved in writing | yes | [IICRC S500 11.1 and 9.1.2](https://iicrc.org/s500/) | **PARTIAL** | prisma/schema.prisma:1570 | Stored on Estimate; not printed on the quote page. |
| Written variations (change orders) with work, time, price, accepted in writing by both | yes | [IICRC S500 9.1.3; S700 2.2.3](https://iicrc.org/s500/) | **PARTIAL** | prisma/schema.prisma:7829-7842 | ScopeVariation records authorisationSource/approvedBy but no customer-facing variation document prints them. |
| Customer acceptance signature and date | yes | [IICRC S500 9.1.2 (written contract before start)](https://iicrc.org/s500/) | **PARTIAL** | app/api/reports/[id]/download-json/route.ts:196 | Acceptance fields exist only in the JSON download; no signature block on the quote. |
| Home building contract content above threshold (NSW > $5,000, QLD > $3,300, VIC > $10,000, TAS >= $20,000, WA > $7,500) | yes | [State home building Acts](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **MISSING** | no home building contract template found in app/, components/, lib/ |  |
| Cooling-off notice: 5 business days (state contracts) or 10 business days (unsolicited agreement) | yes | [NSW large contract; QBCC Act Sch 1B s35; DBC Act s34; ACL s82](https://www.legislation.qld.gov.au/view/whole/html/inforce/2026-02-01/act-1991-098) | **MISSING** | no match for 'cooling' in app/, components/, lib/ |  |
| Deposit within state cap (NSW 10%, QLD 10%/5%, VIC 10%/5%, WA 6.5%) | yes | [NSW HBA; QBCC Act Sch 1B s33; DBC Act s11](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **MISSING** | no deposit or progress-payment logic found |  |
| Price-variation terms not one-sided | yes | [ACL s23, s25(d), s25(f)](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **UNPROVEN** | — | No standard terms template was located to review. |

### Work authorisation, authority to commence, direction to pay  (`work-authorisation`, see [[knowledge/restoreassist-documents/ra-docreq-03-work-authorisation]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Written authority signed by owner or agent before work | yes | [IICRC S500 9.1.1; S700 2.2.1](https://iicrc.org/s500/) | **PRESENT** | lib/generate-authority-form-pdf.ts:576 |  |
| Signature captured | yes | [IICRC S500 9.1.1](https://iicrc.org/s500/) | **PRESENT** | prisma/schema.prisma:3986 |  |
| Date and time signed | yes | [ETA s10 reliability; S500 9.2 records](https://www.legislation.gov.au/C2004A00553/latest/text) | **PARTIAL** | lib/generate-authority-form-pdf.ts:604-608 | Date only, no time. |
| Property address | yes | [IICRC S500 9.1.2](https://iicrc.org/s500/) | **PRESENT** | lib/generate-authority-form-pdf.ts:278 |  |
| Plain authority wording (what work is authorised) | yes | [IICRC S500 9.1.1](https://iicrc.org/s500/) | **PARTIAL** | lib/documents/authority-catalogue.ts:173 | Free-text authorityDescription; no standard wording. |
| Insurer name and claim number | rec | [GICOP 2023 para 35 (supplier states whom it acts for)](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf) | **PARTIAL** | lib/generate-authority-form-pdf.ts:320 | Claim reference only; no insurer name. |
| Direction to pay (insurer pays restorer directly) | rec | [Industry practice](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf) | **MISSING** | no match for 'direction to pay' in app/, components/, lib/ |  |
| Excess payable by the owner | rec | [Industry practice](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf) | **MISSING** | only on components/restoration/RestorationInvoiceForm.tsx:315 |  |
| Signer consents to electronic signing | yes | [ETA 1999 s10(1)(d)](https://www.legislation.gov.au/C2004A00553/latest/text) | **PARTIAL** | app/sign/[token]/page.tsx:355 | Generic tick box; no statement that the signer agrees to sign electronically. |
| Identity and intention method, with audit trail (IP, device, time) | yes | [ETA 1999 s10(1)(a)-(b)](https://www.legislation.gov.au/C2004A00553/latest/text) | **PARTIAL** | prisma/schema.prisma:3995-3997 | Stored, not printed on the PDF. |
| Unsolicited agreement front page: 'Important Notice to the Consumer' and 10 business day text, signed and dated, with termination form | yes | [ACL s79; Regulations r85-r87](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **MISSING** | no match for 'unsolicited' or 'cooling' in app/, components/, lib/ |  |
| No work or payment within 10 business days on an unsolicited agreement, unless an emergency repair contract (declared emergency, urgent work, licensed) | yes | [ACL s86; Regulations r88](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **MISSING** | no gating found |  |
| Supplier name and ABN on the signing page | yes | [ACL s79(d) where unsolicited](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **PARTIAL** | app/api/sign/[token]/route.ts:97-100 | Signing page omits the ABN. |
| No overstated legal-validity claims | yes | [ACL s29](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **PARTIAL** | components/inspection/InspectionSignOff.tsx:108 | Prints 'Valid under the Australian Electronic Transactions Act 1999'; the Cth Act covers Commonwealth-law signatures and needs consent; state Acts govern state contracts. |

### Technician job sheets and daily drying logs  (`job-sheets-drying-logs`, see [[knowledge/restoreassist-documents/ra-docreq-04-job-sheets-drying-logs]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Moisture readings with location and date | yes | [IICRC S500 9.2.3 monitoring logs](https://iicrc.org/s500/) | **PRESENT** | lib/generate-iicrc-report-pdf.ts:581 |  |
| Who took each reading | yes | [IICRC S500 9.2.3](https://iicrc.org/s500/) | **MISSING** | MoistureReading model prisma/schema.prisma:2473-2526 has no technician field |  |
| Temperature and RH in affected and unaffected areas and at dehumidifier inlet/outlet | yes | [IICRC S500 9.2.3](https://iicrc.org/s500/) | **PRESENT** | lib/generate-iicrc-report-pdf.ts:696-702 |  |
| Instruments used | yes | [IICRC S500 9.2.3](https://iicrc.org/s500/) | **UNPROVEN** | — | Not checked. |
| Drying goals | yes | [IICRC S500 9.2.3](https://iicrc.org/s500/) | **PARTIAL** | lib/documents/authority-catalogue.ts:567 | Defined on the completion certificate template; not shown printing. |
| Equipment placed, with placement and removal dates | yes | [IICRC S500 9.2.2](https://iicrc.org/s500/) | **PARTIAL** | lib/generate-iicrc-report-pdf.ts:659-666 | Removal date (endTime, prisma/schema.prisma:8922) not printed. |
| Attendance: worker, date, in and out times, duties, supervisor validation, worker signature | yes | [IICRC S500 9.2.1 time records](https://iicrc.org/s500/) | **MISSING** | only technicianAttendanceDate (prisma/schema.prisma:697), a date with no times |  |
| Standalone daily drying log document | rec | [IICRC S500 9.2.3](https://iicrc.org/s500/) | **MISSING** | monitoring page app/dashboard/inspections/[id]/monitoring/page.tsx has no generator |  |

### Completion certificate and sign-off  (`completion-signoff`, see [[knowledge/restoreassist-documents/ra-docreq-05-completion-signoff]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Certificate of completion | yes | [IICRC S500 9.2.4 required documents](https://iicrc.org/s500/) | **PRESENT** | lib/documents/authority-catalogue.ts:555 |  |
| Drying validation and completion criteria on the certificate | yes | [IICRC S500 9.2.4](https://iicrc.org/s500/) | **UNPROVEN** | — | Fields defined at authority-catalogue.ts:567/574 but the PDF contract carries only authorityDescription. |
| Customer signature and date | yes | [IICRC S500 9.2.4](https://iicrc.org/s500/) | **PRESENT** | lib/documents/authority-catalogue.ts:607 |  |
| Satisfaction acknowledgement that does not waive ACL rights | yes | [ACL s64](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **PARTIAL** | components/restoration/RestorationInvoiceForm.tsx:968-971 | Wording not checked against s64. |
| Warranty against defects in prescribed form, if any warranty is offered | yes | [ACL s102; Regulations r90](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **MISSING** | no warranty statement found in app/, components/, lib/ |  |
| Mandatory 'Our services come with guarantees...' text inside any warranty | yes | [Regulations r90(3)](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **MISSING** | no match for the prescribed text in app/, components/, lib/ (terms page only) |  |
| Business name, ABN, address, phone, email | yes | [Regulations r90(1)(d) when a warranty is given](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **PRESENT** | lib/generate-authority-form-pdf.ts:117-151 |  |

### Inspection and restoration reports (insurer-facing)  (`inspection-restoration-reports`, see [[knowledge/restoreassist-documents/ra-docreq-06-inspection-restoration-reports]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Standard applied (S500 water, S520 mould, S700 fire) | yes | [IICRC S500/S520/S700](https://iicrc.org/s500/) | **PARTIAL** | lib/generate-iicrc-report-pdf.ts:85-94 | S500 only; S520 and S700 not cited by this generator. |
| Water category and class | yes | [IICRC S500 inspection clauses](https://iicrc.org/s500/) | **PRESENT** | lib/generate-iicrc-report-pdf.ts:488-533 |  |
| Loss details: source, date of loss, date discovered | yes | [IICRC S500 9.2.4](https://iicrc.org/s500/) | **PARTIAL** | lib/generate-iicrc-report-pdf.ts:543 | Source printed; date of loss absent from the data contract (lines 28-64) though Report.incidentDate exists (prisma/schema.prisma:696). |
| Affected areas and moisture map | yes | [IICRC S500 9.2.3](https://iicrc.org/s500/) | **PRESENT** | lib/generate-iicrc-report-pdf.ts:553-562 |  |
| Photos with captions and timestamps | yes | [IICRC S500 9.2.5; S700 2.5 pre-work photos](https://iicrc.org/s700/) | **PARTIAL** | lib/reports/append-photo-pages.ts:123-125 | Captions print; timestamps are not selected (app/api/reports/[id]/pdf/route.ts:186-195). |
| Limitations, complexities, deviations disclosed | yes | [IICRC S500 9.2.6 and 11](https://iicrc.org/s500/) | **UNPROVEN** | — | Only via free-text sections. |
| Technician name and IICRC certification | yes | [IICRC S520 4.2; GICOP para 38 (qualified suppliers)](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf) | **PARTIAL** | lib/generate-iicrc-report-pdf.ts:476 | Account user's name; no certification number. |
| Firm name, ABN, licence, logo in the header | yes | [GICOP para 35; ACL s29 (who is supplying)](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf) | **PARTIAL** | lib/generate-iicrc-report-pdf.ts:300 | Header reads 'RestoreAssist'; firm ABN at line 478; no licence. |
| Claim number | rec | [GICOP claims handling](https://insurancecouncil.com.au/wp-content/uploads/2023/11/2023-COP_UPDATE_October_FINAL.pdf) | **PRESENT** | lib/generate-iicrc-report-pdf.ts:467-468 |  |
| Author signature | yes | [IICRC S500 9.2.4](https://iicrc.org/s500/) | **PARTIAL** | lib/generate-iicrc-report-pdf.ts:877-884 | Blank lines only. |
| Asbestos and lead presumption noted | yes | [WHS r451(4); SWA asbestos code](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **PRESENT** | components/RestorationInspectionReportViewer.tsx:409-415 | In the report viewer; not confirmed in the IICRC PDF. |

### SWMS, JSA and risk assessment  (`safety-documents`, see [[knowledge/restoreassist-documents/ra-docreq-07-safety-documents]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| SWMS prepared before high risk construction work | yes | [Model WHS Regulations r299](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **PARTIAL** | app/api/inspections/[id]/swms/route.ts:62 | JSON draft only; no printable SWMS. |
| High risk construction work triggers identified | yes | [Model WHS Regulations r291](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **PARTIAL** | lib/swms/activity-swms-types.ts:94-97 | Categories to assess; templates start empty. |
| Asbestos assumed in pre-31 Dec 2003 structures unless a competent person determines otherwise | yes | [Model WHS Regulations r447, r451(4)](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **PRESENT** | lib/swms/auto-generator.ts:246-267 | Correctly uses pre-2004, not pre-1990. |
| Lead paint presumption in the SWMS | rec | [WHS Regulations r34-35 (identify hazards, manage risk); lead presumption by age is guidance, not a regulation](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **MISSING** | lead presumption lives in lib/compliance/lead-era.ts and the report viewer, not lib/swms/ |  |
| Mould PPE (P2 minimum) | yes | [WHS reg 44 PPE; AS/NZS 1716](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **PRESENT** | lib/swms/auto-generator.ts:125 |  |
| Workers sign on to the SWMS | yes | [Model WHS Regulations r300 (work in accordance); construction code](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **PARTIAL** | prisma/schema.prisma:7862-7863 | One signedBy on the draft; no worker sign-on. |
| PCBU name and ABN on the SWMS | rec | [Construction code good practice](https://www.safeworkaustralia.gov.au/sites/default/files/2025-12/model-whs-regulations-5_december_2025.pdf) | **MISSING** | SWMS JSON carries no business fields |  |

### Privacy collection notice (APP 5) and photo consent  (`privacy-collection-notice`, see [[knowledge/restoreassist-documents/ra-docreq-08-privacy-collection-notice]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| APP 5 notice at or before collection on customer-facing forms | yes | [Privacy Act APP 5; OAIC chapter 5](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information) | **MISSING** | only a privacy-policy link at RestoreAssist's own signup (app/signup/page.tsx:534); none on sign page, portal, invoice or PDFs |  |
| Notice of photo collection and use | yes | [APP 5 (photos as personal information, inference)](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information) | **MISSING** | no match for photo consent in app/, components/, lib/ |  |
| Overseas disclosure statement | yes | [APP 5.2(i)-(j)](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information) | **UNPROVEN** | — | Hosting locations not audited. |

### Australian Consumer Law content  (`consumer-law`, see [[knowledge/restoreassist-documents/ra-docreq-09-consumer-law]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Mandatory guarantee text when a warranty against defects is given | yes | [Regulations r90(3)](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **MISSING** | prescribed text absent outside app/terms/page.tsx |  |
| No term excluding or limiting consumer guarantees | yes | [ACL s64](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **UNPROVEN** | — | components/reports/damage-report-view.tsx:456 mentions the ACL; full terms not reviewed. |
| Unsolicited agreement disclosures and 10 business day cooling-off | yes | [ACL s69, s79, s82, s86; Regulations r85-r88](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **MISSING** | no match for 'unsolicited' or 'cooling' in app/, components/, lib/ |  |
| Emergency repair contract conditions recorded (declared emergency, urgent work, licence held) | yes | [Regulations r88](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf) | **MISSING** | no field records a declared emergency |  |
| Standard terms free of one-sided penalties, variation and termination rights | yes | [ACL s23, s25; s224 (up to $100m for companies)](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) | **UNPROVEN** | — | No contractor terms template located. |

### State licensing and home building documents  (`state-licensing`, see [[knowledge/restoreassist-documents/ra-docreq-10-state-licensing]])

| Field | Req | Required by | RA status | RA evidence (file:line) | Note |
|---|---|---|---|---|---|
| Business licence number stored on the organisation profile | yes | [Precondition for all state display rules](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **PARTIAL** | prisma/schema.prisma:8897-8899 | Only on BusinessProfile, which no code writes; User and Organization have no licence field. |
| Licence number on home building contracts and quotes | yes | [NSW HBA; QBCC Act Sch 1B s14; DBC Act s31(1)(f); TAS RBWC Act s14(1)(d); SA BWC Act](https://www.legislation.qld.gov.au/view/whole/html/inforce/2026-02-01/act-1991-098) | **MISSING** | see quote row |  |
| Licence number on invoices | rec | [Good practice](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **PARTIAL** | components/restoration/RestorationInvoiceForm.tsx:550 | Free-text field labelled 'QBCC Lic #' in every state; not filled from the profile. |
| Licence number in advertising | yes | [NSW HB Reg cl 33; QBCC Act s54; WA BSR Act s8](https://www.nsw.gov.au/business-and-economy/running-a-business/advertising-laws-and-your-business/building-trade-advertisements) | **UNPROVEN** | — | Marketing surfaces not audited. |
| State-aware thresholds (contract, deposit, home warranty) | yes | [State home building Acts](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **PARTIAL** | prisma/schema.prisma:166 | businessState is stored; no threshold logic uses it. |
| Home warranty / HBC certificate above threshold | yes | [NSW HBA (> $20,000); QBCC Act s67WC (> $3,300); VIC (> $20,000 from 1/7/2026)](https://www.nsw.gov.au/housing-and-construction/compliance-and-regulation/your-obligations-to-your-customers/guide-to-providing-home-building-contracts) | **MISSING** | no match for home warranty or HBCF |  |

### Business details on each document

| Document | Name | Abn | Licence | Address | Phone | Email | Logo |
|---|---|---|---|---|---|---|---|
| Invoice PDF (lib/invoices/pdf-generator.ts) | 385 | 413 | MISSING | 456 | 442 | 427 | 372 |
| Invoice email (lib/invoices/email-templates.ts) | 198 | MISSING | MISSING | MISSING | 239 | 238 | MISSING |
| Public invoice page (app/invoices/public/[token]/page.tsx) | 163 | 165 | MISSING | 168 | 223 | 217 | 150 |
| Restoration invoice (components/restoration/RestorationInvoiceForm.tsx) | 548 | 549 | 550 (QBCC free text) | 551 | 552 | 553 | MISSING |
| Quote (app/dashboard/quote/page.tsx) | 728 | 730 | MISSING | 735 | 741 | 744 | 719 |
| Authority / completion PDF (lib/generate-authority-form-pdf.ts) | 117 | 127 | MISSING | 138 | 150 | 151 | 76 |
| IICRC report PDF (lib/generate-iicrc-report-pdf.ts) | 477 | 478 | MISSING | 479 | MISSING | MISSING | 425 (Organization logo) |
| SWMS (JSON draft) | MISSING | MISSING | MISSING | MISSING | MISSING | MISSING | MISSING |

## Not audited (UNPROVEN)
- Other report generators: `lib/generate-{enhanced,forensic,basic,assessment}-report-pdf.ts`, `lib/assessments/generate-assessment-pdf.ts`, and the HTML/Excel route `app/api/inspections/[id]/report/route.ts`. `lib/pdf-export.ts` prints an optional technician licence number (`lib/pdf-export.ts:168`).
- Xero-synced invoices (`lib/integrations/xero.ts:103-104` passes the buyer ABN); what Xero prints is outside the repo.
- Marketing site and ads (licence-number advertising rules).
- Whether tenants' real data fills these fields: a field that prints only when set is marked PARTIAL.
