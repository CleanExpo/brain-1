---
title: "RestoreAssist document requirements: Australian Consumer Law (guarantees, unsolicited agreements, unfair contract terms)"
slug: ra-docreq-09-consumer-law
domain: restoreassist-documents
subtopic: consumer-law
source_type: regulation
institution: "Federal Register of Legislation; Consumer Protection WA"
authors: ["Unite-Group research, 23/10/2026"]
url: "https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4"
published: 2026-09-16
retrieved: 2026-10-23
evidence_grade: A1
jurisdiction: [AU]
grounds: [restoreassist]
tags: [acl, consumer-guarantees, unsolicited-consumer-agreement, cooling-off, unfair-contract-terms, penalties, ra-docreq]
status: draft
---

# Australian Consumer Law

> **Source:** Competition and Consumer Act 2010 Sch 2, compilation 167 (16/09/2026), and Regulations compilation 100 · [Federal Register of Legislation](https://www.legislation.gov.au/C2004A00109/2026-09-16/2026-09-16/text/original/pdf/4) · retrieved 23/10/2026
> **Evidence grade:** A1 — authorised text read directly. accc.gov.au refused scripted fetches, so ACCC guidance is not quoted. Not legal advice.

Part of [[knowledge/restoreassist-documents/ra-docreq-00-hub]]. Checklist rows: `consumer-law`.

## Who is a consumer
A buyer is a consumer if the price is **$100,000 or less** (ACL s3 and Regulations r77A) or the services are of a kind ordinarily acquired for personal or household use. Most homeowner and small-business jobs qualify.

## Consumer guarantees (services)
- Services must be rendered "with due care and skill" (s60), be fit for a made-known purpose and result (s61), and supplied within a reasonable time (s62).
- Any term that tries to "exclude, restrict or modify" them is void (s64).
- Wording on documents: there is no general duty to print guarantee text on a quote or invoice, but **any warranty against defects must include the prescribed text** (Regulations r90(3)): "Our services come with guarantees that cannot be excluded under the Australian Consumer Law. For major failures with the service, you are entitled: • to cancel your service contract with us; and • to a refund for the unused portion, or to compensation for its reduced value. You are also entitled to be compensated for any other reasonably foreseeable loss or damage. If the failure does not amount to a major failure you are entitled to have problems with the service rectified in a reasonable time and, if this is not done, to cancel your contract and obtain a refund for the unused portion of the contract" ([Regulations](https://www.legislation.gov.au/F1996B01420/2026-09-01/2026-09-01/text/original/pdf)). Use the goods-and-services version (r90(4)) where materials are supplied.

## Unsolicited consumer agreements (door-knocking and some call-outs)
- Unsolicited when made face to face away from the business's premises, or by phone, without the consumer inviting the trader **for that supply**, and over $100 (s69).
- Storm-chasing door-knocks are unsolicited. A customer's own emergency call is an invitation (inference from s69(1)(c)); extra work the technician proposes on site can be unsolicited (UNCONFIRMED WA plumbing FAQ).
- Requirements: full terms and total price; front-page notice "Important Notice to the Consumer" with the 10 business day text; signed and dated front page; approved termination form; supplier name, ABN and street address (s79; r85-r87).
- **10 business day cooling-off**; no supply and no payment during it (s82, s86). Breaches extend termination rights to six months (Consumer Protection WA, [cooling-off](https://www.consumerprotection.wa.gov.au/cooling-and-cancelling-unsolicited-contracts)).
- **Emergency repair contract exception (r88):** only where a state of emergency has been declared for the area after an earthquake, fire, flood, storm or similar event, for urgent work (hazard, safety, or preventing substantial damage), by a supplier holding any required licence. Penalty for Division 2 breaches: up to $50,000 per contravention for a company (s224 item 5).

## Unfair contract terms (small business and consumers)
- Applies to standard form contracts where a party has fewer than 100 employees or turnover under $10 million, or is a consumer (s23(3)-(4)).
- Since 9 November 2023, proposing or relying on an unfair term is a contravention, each term separately (s23(2A)-(2C)).
- Penalty in the current compilation (s224(3A)): for a company the greater of **$100,000,000**, 3 times the benefit, or 30% of adjusted turnover; $2,500,000 for an individual. (The 2023 figure was widely reported as $50m; the current law text says $100m.)
- Examples (s25): one-sided penalties for breach, one-sided rights to vary terms or price, to terminate, or to decide whether a breach occurred.
- For RestoreAssist: the standard terms on tenant quotes and authorities must be balanced, and RestoreAssist's own subscription terms with contractors (small businesses) are in scope too.

## RestoreAssist today
No cooling-off, unsolicited agreement notice, emergency-contract record or warranty text anywhere in app/, components/ or lib/. One line in `components/reports/damage-report-view.tsx:456` mentions the ACL. Terms templates were not found, so UCT compliance is UNPROVEN.

## Sources
- [[ra-docreq-acl-consumer-guarantees-warranty-text-2026-10-23]]
- [[ra-docreq-acl-unsolicited-consumer-agreements-2026-10-23]]
- [[ra-docreq-acl-unfair-contract-terms-penalties-2026-10-23]]
- [Consumer Protection WA: unsolicited agreements](https://www.consumerprotection.wa.gov.au/unsolicited-agreements)
