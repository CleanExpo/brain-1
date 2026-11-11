---
title: "RestoreAssist document requirements: privacy collection notice (APP 5) for customer data and photos (AU)"
slug: ra-docreq-08-privacy-collection-notice
domain: restoreassist-documents
subtopic: privacy
source_type: regulation
institution: "Office of the Australian Information Commissioner"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information"
published: 2019-07-22
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
grounds: [restoreassist]
tags: [privacy, app-5, collection-notice, photos, small-business-exemption, ra-docreq]
status: draft
---

# Privacy collection notice (APP 5)

> **Source:** OAIC APP guidelines chapter 5 · [OAIC](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-5-app-5-notification-of-the-collection-of-personal-information) · retrieved 23/10/2026
> **Evidence grade:** A1 — regulator guidance read directly. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `privacy-collection-notice`.

## Purpose and users
Tells the customer, at the point of collection, who is collecting their information and photos, why, and who will see them. Shown on intake forms, the authority to commence, the customer portal and the signing page. No signature is required, but acknowledgement is useful.

## Does the Privacy Act apply?
- Businesses with annual turnover of **$3 million or less** are usually exempt, with exceptions (for example businesses that "trade in personal information", Commonwealth contractors, or those that opt in) ([OAIC small business](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business)).
- Many restorers are under $3m, but insurer panel contracts commonly require privacy compliance (inference), and RestoreAssist as the platform holding the data should carry a notice in every tenant's documents regardless.

## Required content (APP 5 matters)
1. The business's identity and contact details
2. The fact and circumstances of collection (including photos taken on site, data from the insurer)
3. Whether collection is required or authorised by law
4. The purposes of collection
5. Consequences if the information is not collected
6. Usual disclosures (insurer, loss adjuster, builder, subcontractors, RestoreAssist as software provider)
7. The privacy policy, how to access and correct, and how to complain
8. Whether information goes overseas and, if practicable, the countries (cloud hosting, AI services)

Timing: "at or before the time an APP entity collects an individual's personal information", or as soon as practicable after (paras 5.34, 5.38).

## Photos
Job photos showing occupants, belongings, documents, or tied to a named customer and address are personal information (inference; the chapter 5 page does not mention photographs). The notice should say photos are taken, why (evidence for the claim), who receives them, and how long they are kept. Avoid photographing people and identity documents unless needed.

## Recommended layout (short notice on documents)
"[Business] collects your name, contact details, property details, claim information and photos of the property to carry out and document the restoration and to deal with your insurer. We share it with your insurer, loss adjuster and our subcontractors, and store it using RestoreAssist (hosted in [location]). If you do not provide it we may not be able to do the work or support your claim. See our privacy policy at [link] for access, correction and complaints."

## Coming change
From 10 December 2026, privacy policies must describe automated decisions that use personal information ([OAIC](https://www.oaic.gov.au/news/media-centre/new-resources-on-transparency-for-use-of-ai-and-automated-decision-making)); relevant if AI drafts scopes or reports.

## RestoreAssist today
No collection notice on any customer-facing surface: sign page, portal, invoice or PDFs. The only privacy link is at RestoreAssist's own signup (`app/signup/page.tsx:534`). No photo notice.

## Sources
- [[ra-docreq-privacy-app5-collection-notice-2026-10-23]]
- [[sfc-v1-au-privacy-spam-acl-obligations-2026-10-22]]
