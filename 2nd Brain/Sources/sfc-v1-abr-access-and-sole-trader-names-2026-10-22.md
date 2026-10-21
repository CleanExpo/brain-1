---
title: "ABR ABN Lookup web services: access terms, public data and sole-trader names"
source: "https://abr.business.gov.au/Tools/WebServicesAgreement"
captured: "2026-10-22"
credibility: tier-1
publisher: "Australian Business Register (abr.business.gov.au, abr.gov.au); business.gov.au"
topic_tags: [sfc-v1, website-redesign, abr, abn, intake, privacy]
tags: [clippings, source-ingest]
---

# ABR ABN Lookup web services: access terms, public data and sole-trader names

Answers SFC v1 research item 3.1 (ABR access terms; sole-trader entity names) for [[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.2 facts `abn`, `abr_entity_type`, `legal_business_name` and the "infer first, then confirm" intake.
`[VERIFIED]` = reopened by the coordinating session on 22/10/2026 (WebFetch, or curl of the page text where WebFetch timed out). Government sources are Tier 1. ABN Lookup pages carry no date; footer "Version 9.9.7".

## Findings
- [VERIFIED] "Access to the ABN Lookup web services is free of charge"; you register, accept the agreement, and the ABR will "e-mail you an authentication GUID" (https://abr.business.gov.au/Tools/WebServices).
- [UNCONFIRMED] Who may register and how long it takes are not stated on the registration page (subagent search; not found).
- [VERIFIED] "You may, at your own risk, provide relevant extracts of the ABN Lookup Web Services to third parties" (Web Services Agreement, https://abr.business.gov.au/Tools/WebServicesAgreement).
- [VERIFIED] "If we notify you that specific information has been withdrawn you must immediately take all reasonable action to delete all copies of that information in your possession or control" (same agreement).
- [VERIFIED] You must keep your registered contact details "accurate and up to date", must not imply "that the Commonwealth endorses, approves, or is affiliated in any way with you", and the ABR may end the agreement on "not less than 30 days prior written notice" (same agreement).
- [VERIFIED] The agreement page text contains no clause on commercial use, rate limits or attribution (coordinator searched the full page text for "commercial", "rate" and "attribut"; no match).
- [VERIFIED] A sole trader's legal name may be "your own name if you're a sole trader" (business.gov.au, https://business.gov.au/planning/new-businesses/business-names-trading-names-and-legal-names).
- [UNCONFIRMED] The ABN Lookup entity type label is "Individual/Sole Trader" and the name shows as "SURNAME, GIVEN NAMES" (subagent observed one live public record on 22/10/2026; the official entity-types help page returned 404; label in the web-service response not checked).
- [VERIFIED] "Only the state and postcode of the main business location is available through ABN Lookup" (ABN Lookup glossary, https://abr.business.gov.au/Help/Glossary).
- [VERIFIED] Any entity may get non-disclosure; if granted, "legal and historical name trading name business name entity type postcode" are not made public (abr.gov.au, request non-disclosure page, last modified 08 Jul 2026, https://www.abr.gov.au/business-super-funds-charities/applying-abn/your-business-information-abr/request-non-disclosure-abn-details).
- [UNCONFIRMED] Trading names were to be shown only until 31 October 2025 but a live record still showed one on 22/10/2026; the glossary calls them historical with no legal status (subagent report; not reopened).

## What this means for SFC v1
- [INFERENCE] The spec's §9.2 rule is right: when the entity type is a sole trader, `legal_business_name` is the person's own name, so it is personal information and must not cross to Synthex (from the business.gov.au finding).
- [INFERENCE] An ABN can validate as active yet return no name, entity type or postcode (non-disclosure). Intake must show this as "details withheld, please type them" and never as an empty success (from the non-disclosure finding).
- [INFERENCE] Any stored ABR data needs a per-ABN delete path, and the GUID registration needs a monitored contact address, because of the withdrawal-notice clause.
- [INFERENCE] Pre-fill should use legal name and registered business names, not trading names.

> "Access to the ABN Lookup web services is free of charge." (Australian Business Register)
