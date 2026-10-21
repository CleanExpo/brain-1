---
title: "Privacy Act, Spam Act and Australian Consumer Law obligations for the website-redesign sign-up flow"
source: "https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business"
captured: "2026-10-22"
credibility: tier-1
publisher: "OAIC, ACMA, ACCC, Attorney-General's Department, legislation.gov.au"
topic_tags: [sfc-v1, website-redesign, privacy, spam, consumer-law, compliance]
tags: [clippings, source-ingest]
---

# Privacy Act, Spam Act and Australian Consumer Law obligations for the website-redesign sign-up flow

Answers SFC v1 research item 3.4 for [[sfc-v1-website-redesign/spec|SFC v1 spec]] §9.2 (intake facts, privacy classes, emails, initial review). **A sourced map of obligations, not legal advice;** counsel or Phill confirms before launch decisions.
`[VERIFIED]` = reopened by the coordinating session on 22/10/2026 (WebFetch, or curl of page text). Government and regulator pages are Tier 1. accc.gov.au refused scripted fetches (HTTP 403) and consumerlaw.gov.au returned 503, so ACL points are subagent reads (it used a browser pane) and stay `[UNCONFIRMED]` here.

## Findings
- [VERIFIED] "A small business is one with an annual turnover of $3 million or less"; regardless of turnover the Act still applies to, among others, businesses that "trade in personal information", contractors under a Commonwealth contract, businesses related to a covered business, and businesses that opt in (OAIC, https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/small-business).
- [UNCONFIRMED] The Attorney-General's page phrases the threshold as "$3m or more", so the two pages differ at exactly $3m (subagent read https://www.ag.gov.au/rights-and-protections/privacy; not reopened). Unite Group's own turnover and coverage are OPEN.
- [VERIFIED] The statutory tort for serious invasions of privacy "commenced on 10 June 2025" and "is broader in application than the Privacy Act", reaching entities that are not APP entities (OAIC, https://www.oaic.gov.au/privacy/your-privacy-rights/more-privacy-rights/statutory-tort-for-serious-invasions-of-privacy).
- [VERIFIED] "On 10 December 2026, APP entities must include information in their privacy policy" about automated decisions: the personal information such programs use and the decisions they make or substantially support (OAIC, https://www.oaic.gov.au/news/media-centre/new-resources-on-transparency-for-use-of-ai-and-automated-decision-making).
- [VERIFIED] Information about a sole trader's business "may be personal information about the sole trader", and for a sole trader "the distinction between business information and personal information might sometimes overlap"; "work address and contact details" are listed among employment details (OAIC, https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/handling-personal-information/what-is-personal-information).
- [UNCONFIRMED] APP 8 cross-border disclosure (e.g. to US cloud or AI providers) needs reasonable steps, typically a contract; APP 11 security includes "technical and organisational measures"; a suspected eligible data breach must be assessed within 30 days (subagent read the OAIC APP guidelines chapters 8 and 11 and the NDB scheme page, e.g. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information; not reopened).
- [VERIFIED] Spam rules: consent is "express" or "inferred", and "Inferred consent is not as reliable as getting someone's express consent"; "You cannot send an electronic message to ask for consent, because this is a marketing message"; unsubscribe must be honoured "within 5 working days"; messages must "Use the correct legal name of your business, or your name and Australian Business Number (ABN)" (ACMA, https://www.acma.gov.au/avoid-sending-spam).
- [INFERENCE] A purely factual one-time sign-in link is likely not a commercial electronic message, while the initial-review email and follow-ups that promote the service likely are (from the Act's definition as read by the subagent in the 2016 compilation, https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/pdf; no ACMA page states this; later amendments not checked).
- [UNCONFIRMED] Consumer guarantees cover a business buyer as a "consumer" when the price is $100,000 or less (raised from $40,000 for supplies from 1 July 2021); services must be supplied with due care and skill, be fit for any stated purpose and be supplied within a reasonable time (subagent read https://www.accc.gov.au/business/selling-products-and-services/consumer-rights-and-guarantees).
- [UNCONFIRMED] Since 9 November 2023 unfair terms in standard-form small-business contracts are prohibited and penalised; a business with fewer than 100 employees or under $10 million turnover is protected; company penalties reach the greatest of $50 million, three times the benefit, or 30% of adjusted turnover (subagent read https://www.accc.gov.au/media-release/accc-welcomes-new-penalties-and-expansion-of-the-unfair-contract-terms-laws; coordinator's fetch got HTTP 403).
- [UNCONFIRMED] Representations need reasonable grounds and fine print must not contradict the headline; in January 2024 a web-hosting business paid $56,340 in penalties over allegedly misleading "free" products (subagent read https://www.accc.gov.au/consumers/advertising-and-promotions/false-or-misleading-claims and https://www.accc.gov.au/media-release/web-hosting-business-pays-penalties-for-allegedly-misleading-customers-about-%E2%80%98free-gifts%E2%80%99).

## What this means for SFC v1
- [INFERENCE] Build to the Australian Privacy Principles regardless of turnover: the exemption has exceptions, the tort reaches beyond it, and the turnover facts are open (from the OAIC small-business and tort findings).
- [INFERENCE] Treat ABN legal names, addresses and contact details of sole traders as personal information, which supports the spec keeping them in Nexus and out of Synthex (from the OAIC personal-information finding).
- [INFERENCE] Sign-up needs a collection notice at the point of collection and a privacy policy that, from 10 December 2026, describes the automated scan and review (from the OAIC automated-decisions finding).
- [INFERENCE] Get express opt-in, by a tick box at sign-up, before sending the review and follow-up emails; never send an email asking for consent; carry the legal name or ABN and a working unsubscribe honoured within 5 working days (from the ACMA finding).
- [INFERENCE] Label the initial review as automated, say what it checked and what it could not check, and avoid "free" offers that roll into fees (from the ACCC findings, unconfirmed here).
- [INFERENCE] Standard client terms must avoid one-sided variation, termination and liability terms, because most clients will be protected small businesses (from the unfair-contract-terms finding, unconfirmed here).
- Open for counsel: Unite Group's coverage under the Act, the exact Spam Act text currently in force, and whether US-hosted AI processing needs specific APP 8 contract terms.

> "You cannot send an electronic message to ask for consent, because this is a marketing message" (ACMA)
