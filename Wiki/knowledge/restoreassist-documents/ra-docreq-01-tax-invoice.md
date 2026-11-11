---
title: "RestoreAssist document requirements: tax invoice and invoice (AU)"
slug: ra-docreq-01-tax-invoice
domain: restoreassist-documents
subtopic: tax-invoice
source_type: regulation
institution: "Australian Taxation Office; Federal Register of Legislation; High Court of Australia"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices"
published: 2026-09-18
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
grounds: [restoreassist]
tags: [tax-invoice, gst, abn, late-fees, payment-terms, ra-docreq]
status: draft
---

# Tax invoice and invoice

> **Source:** ATO · regulation · [Tax invoices, updated 18/09/2026](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices) · retrieved 23/10/2026
> **Evidence grade:** A1 — ATO guidance and the authorised ACL text, fetched directly. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `tax-invoice` in [[knowledge/restoreassist-documents/ra-docreq-11-audit-checklist]].

## Purpose and users
Asks the customer, insurer or builder to pay, and lets a GST-registered buyer claim GST credits. Issued by the restorer's office; read by the owner, insurer accounts team or head contractor. No signature needed.

## "Tax invoice" or "invoice"
- GST-registered (turnover $75,000 or more, or registered voluntarily): head it **"Tax invoice"**.
- Not registered: head it **"Invoice"**. The ATO says such invoices "should not include the words 'tax invoice'" ([ATO](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/record-keeping-for-business/setting-up-and-managing-records/setting-up-your-business-invoices)).
- So the document title depends on a **GST-registered flag on the organisation profile**.

## Recommended layout (in order)
1. Header: "Tax invoice" (or "Invoice"), business legal or trading name, ABN, licence number(s), logo
2. Supplier address, phone, email
3. Invoice number, date issued, due date
4. Bill to: customer name (and ABN if a business), property address, claim number and insurer if applicable
5. Line items: description, quantity, unit price, GST per line, GST-free lines marked
6. Totals: subtotal, GST, total, and "Total price includes GST" where GST is exactly 1/11
7. Less excess or deposit received; balance due
8. Payment details: BSB and account, payment link, reference to quote
9. Payment terms, including any late fee **already agreed in the quote or authority**
10. Footer: ACL proof of transaction is satisfied by this document

## Required business details
- Seller's identity (name) and **ABN** ([ATO](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices)).
- For sales of **$1,000 or more**: also "the buyer's identity or ABN" (same page). A buyer name satisfies "identity".

## Required legal content
- The 7 ATO details for sales under $1,000: intended to be a tax invoice; seller's identity; seller's ABN; date issued; description, quantity and price; GST amount (or the "Total price includes GST" statement); extent each item is taxable.
- Provide one within **28 days** of a request, unless the sale is **$82.50 (incl GST) or less**.
- ACL s100: a consumer supply of **$75 or more** (excl GST) needs a proof of transaction (supplier, ABN, date, services, price) ([ACL](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4)). A compliant tax invoice does this.
- Statements printed must be true (ACL s29): do not print "ABN verified" unless verified.

## Payment terms and late fees
- Payment terms are a contract term: put them in the quote or work authorisation, not first on the invoice.
- A late fee is lawful if agreed in advance and not out of all proportion to the restorer's legitimate interests. The High Court held bank late fees "were not unenforceable as penalties" because legitimate interests reach beyond provable loss ([Paciocco v ANZ [2016] HCA 28](https://www.hcourt.gov.au/assets/publications/judgment-summaries/2016/hca-28-2016-07-27.pdf)).
- In a standard form contract with a consumer or small business, a term that "penalises ... one party (but not another party) for a breach" is an example of an unfair term (ACL s25(c)); see [[knowledge/restoreassist-documents/ra-docreq-09-consumer-law]].
- Recommended: a fixed, modest fee or a stated interest rate, disclosed before work starts and repeated on the invoice.

## Recommended content
Unique invoice number, due date, payment methods, claim number, excess, reference to the signed authority, photos or report link for insurer invoices.

## RestoreAssist today (origin/main d34ea862)
- Prints "TAX INVOICE" unconditionally (`lib/invoices/pdf-generator.ts:217`) and there is no GST-registered flag, so an unregistered firm issues a tax invoice it must not.
- ABN prints only if set (`:413`); bank details never print (`:17-24`); late-fee wording is vague and unagreed (`app/dashboard/invoices/new/page.tsx:107`); no licence number.

## Sources
- [[ra-docreq-ato-tax-invoices-2026-10-23]] (Sources capture)
- [[ra-docreq-acl-unfair-contract-terms-penalties-2026-10-23]]
- [business.gov.au: How to invoice](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice)
