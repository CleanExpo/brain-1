---
type: wiki
updated: 2026-11-25
---

# Selling without a salesperson: Australian and NZ law, methods, pricing and an agent playbook (seen 25/11/2026)

**Summary.** For a founder who will not sell by hand, the safe order is: fixed-price offers with a payment link, instant honest replies to people who asked, referrals, then content and lead magnets. Cold outbound by an AI agent ranks last: the Spam Act needs consent for every commercial email, SMS or instant message, ACMA rejected inferred consent for former customers (SpinTel, November 2026), and penalties count per message. AI or recorded voice calls are telemarketing calls. Prices must be one GST-inclusive figure. The Unfair Trading Practices Act 2026 (from 1 July 2027) bans dark patterns and drip pricing and requires easy online cancellation, so build funnels to that standard now. Privacy policies must disclose significant automated decisions from 10 December 2026. Research summary, not legal advice; sourcing caveat below. Used by [[income-plan-ranked-2026-11-25]]; channel facts on [[selling-channels-au-nz-2026-11]].

Grounded 2026-11-25 (Unite-Group production database, counts only): 0 of 1,923 CRM contacts carry a recorded marketing consent (1,903 imported from Xero, 20 from Gmail), so no bulk marketing email may go to that list — table crm_contacts, columns marketing_consent and source (queried 2026-11-25).

Seen: 2026-11-25. Research summary, not legal advice.

Method note: WebFetch timed out on most primary pages (ACMA, ACCC), so most items below come from search-result extracts of the cited URLs, not full page reads. Page dates are given only where the result showed one. Anything I could not confirm is marked UNVERIFIED and repeated in the last section. Before any automation goes live, a lawyer or the regulator page itself should confirm the "must" lines.

---
## 1. LAW CHECKLIST AN AUTOMATION MUST PASS

### 1A. Australia

**Spam Act 2003 (email, SMS, instant messages; commercial electronic messages)**
- [ ] Consent before sending. Express (the person asked or ticked) is the strong basis. Inferred consent exists (existing relationship, or "conspicuous publication" of a work address) but ACMA says it is less reliable than express consent.
  - Conspicuous publication: the published address must not carry a "no unsolicited marketing" statement, and the message must relate to the recipient's work role. ACMA found a breach where Oneflare's ads did not relate to recipients' work. Source: https://www.acma.gov.au/avoid-sending-spam (seen 2026-11-25, via search extract; page date not shown); Oneflare discussion https://legalvision.com.au/oneflare-spam-act-lessons-for-business-owners (seen 2026-11-25); statutory basis, Spam Act Sch 2: https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html
  - Former customers: ACMA's 2026 SpinTel investigation rejected inferred consent for ex-customers, because the relationship had ended. Report: https://www.acma.gov.au/sites/default/files/2026-11/SpinTel%20Spam%20investigation%20report_Redacted.pdf (seen 2026-11-25; extract only).
  - ACMA's 2024 Statement of Expectations says publishing a contact address does not by itself mean consent. https://acma.gov.au/sites/default/files/2024-06/ACMA%20-%20Statement%20of%20Expectations%20-%20Use%20of%20consent%20in%20telemarketing%20~%20marketing%20FINAL_0.DOCX (seen 2026-11-25). Design rule: treat express consent as the only automation-safe basis; treat inferred consent as a human-reviewed exception.
- [ ] Identify the sender (business name and contact details) accurately in every message.
- [ ] Working unsubscribe in every commercial message: clear instructions, free, honoured within 5 working days. Business.gov.au adds it must stay functional for at least 30 days after sending. Sources: ACMA fact sheet https://acma.gov.au/sites/default/files/2024-05/Fact%20sheet%20-%20email%20and%20SMS%20unsubscribe%20rules.pdf ; https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages (both seen 2026-11-25).
- [ ] No "service message" shortcut when the message has any marketing purpose. ACMA penalised Ticketek for this. https://www.corrs.com.au/insights/acma-spam-act-enforcement-and-the-implications-for-business (seen 2026-11-25; secondary).
- [ ] Do not use address-harvesting lists. (The NZ DIA page covers this for NZ; the AU Act has the equivalent rule. AU primary page not fetched. UNVERIFIED for AU wording.)
- [ ] Keep a consent record (source, date, wording) per contact; the sender carries the burden of proving consent. (Burden stated explicitly for NZ; for AU it is ACMA practice. UNVERIFIED as an AU statutory quote.)

Recent ACMA enforcement (all seen 2026-11-25, extracts only):
- SpinTel: $653,400 infringement notice plus 3-year enforceable undertaking, messaging former customers. https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers (Nov 2026 per URL)
- Tabcorp: $1,254,000 infringement notice, 190 contraventions (3,800 penalty units at $330/unit). https://www.acma.gov.au/sites/default/files/2026-07/Tabcorp%20Holdings%20Limited%20-%20Infringement%20Notice%20-%20Spam%20Act%202003_Redacted.pdf ; TAB $2.7m for telemarketing and spam breaches https://www.acma.gov.au/articles/2026-07/tab-pays-27m-telemarketing-and-spam-breaches
- Latitude Finance: $3.96m, over 2.7 million breaches. https://www.acma.gov.au/articles/2026-04/latitude-finance-pays-396m-more-spam-breaches
- Lululemon: $702,900 plus enforceable undertaking. https://www.acma.gov.au/articles/2026-03/lululemon-penalised-702k-spam-breaches
- Betfair $871k (July 2025) https://www.acma.gov.au/articles/2025-07/betfair-pays-871k-vip-customer-spam-breaches ; Telstra (March 2025) https://www.acma.gov.au/articles/2025-03/telstra-penalised-spam-breaches (amount not read: UNVERIFIED).
- Unpaid infringement notices can go to Federal Court civil penalty proceedings, with much higher penalties (stated in the SpinTel notice, https://www.acma.gov.au/sites/default/files/2026-11/Infringement%20Notice%20-%20SpinTel%20Pty%20Ltd%20-%20Spam%20Act%202003_Redacted.pdf). I did not find a 2025-26 Federal Court Spam Act judgment in the results.
- Takeaway for the founder: penalties scale per message. An agent that sends thousands of messages without a consent record multiplies exposure.

**Do Not Call Register Act 2006 and Telemarketing Industry Standard 2017**
- [ ] Calling hours: weekdays 9am-8pm, Saturdays 9am-5pm, none on Sundays or public holidays. Source: https://www.donotcall.gov.au/media/1212/dncr-industry-guide.pdf (seen 2026-11-25, extract).
- [ ] Check numbers against the register (wash within the allowed window) unless exempt or consent held. Rules in https://www.donotcall.gov.au/industry/industry-overview/using-the-register
- [ ] Business phone lines are generally NOT eligible for the register (official FAQ: https://www.donotcall.gov.au/Industry/Industry-FAQs ; https://www.donotcall.gov.au/consumers/bulk-applications-register-remove-check). But the Standard (hours, caller ID, call purpose, ending calls on request) applies regardless. Sole traders on mixed-use numbers are a grey area: UNVERIFIED.
- [ ] AI and recorded voices: the Act's "voice call" includes recorded or synthetic voice; ACMA guidance treats AI/pre-recorded calls as telemarketing. The Standard waives only the caller's given name for fully synthetic calls; purpose still must be stated. Caller line identification must be enabled. Source: https://www.legislation.gov.au/F2017L00323/asmade/2017-03-28/es/original/word (explanatory statement, seen 2026-11-25). Whether any newer AI-specific ACMA rule exists: UNVERIFIED.
- Penalty example: $1.5m Federal Court penalty against V Marketing, March 2025 (DNCR Act); ACMA article https://www.acma.gov.au/articles/2025-04/acma-welcomes-15m-penalty-federal-court-telemarketing-case (seen 2026-11-25).
- Design rule: no outbound AI voice calling in v1. Inbound calls and callbacks the person requested are a different case.

**Australian Consumer Law (ACL)**
- [ ] Misleading or deceptive conduct (s18) and false representations (s29). No invented scarcity, fake "was" prices, fake testimonials. Overview: https://www.gtlaw.com.au/smart-counsel/australian-consumer-law2 (seen 2026-11-25, secondary).
- [ ] Single price (s48): one figure for the minimum total price including GST and any pre-selected extras; optional extras shown separately; B2B-only price statements are generally outside the rule, but the offers here ($249/$449) go to sole traders and may be seen by consumers, so show GST-inclusive. Sources: https://www.nsw.gov.au/legal-and-justice/consumer-rights-and-protection/advertising-product-packaging-and-pricing-laws/pricing-standards ; https://www.qld.gov.au/community/fair-trading/selling-your-products-and-services/sales-practices/rules-for-total-and-component-pricing ; EconomyBookings $39,600 infringement notices https://hwlebsworth.com.au/price-transparency-and-compliance-under-the-acl-what-businesses-can-learn-from-the-economybookings-action/ (all seen 2026-11-25).
- [ ] Unsolicited consumer agreements (phone or door-to-door where the supplier initiates): agreements over $100, 10 business-day cooling-off, no payment or supply (goods over $500) during cooling-off, set calling-hour and disclosure rules, max penalty $50,000 per corporation breach. Sources: https://www.accc.gov.au/business/selling-products-and-services/telemarketing-and-door-to-door-sales ; https://www.consumer.vic.gov.au/consumers-and-businesses/products-and-services/business-practices/penalties/penalties-australian-consumer-law-competition-and-consumer-act-2010-schedule-2/penalties-unsolicited-consumer-agreements (seen 2026-11-25). Inbound-initiated sales (customer clicks Pay) are not unsolicited. Whether a business buyer is a "consumer" depends on the ACL test, UNVERIFIED for these offers.
- [ ] Consumer guarantees (acceptable quality, fit for purpose, as described) apply to the $249/$449 products and to training courses; no "no refunds" language. Statutory text not fetched this session: UNVERIFIED here.
- [ ] Unfair contract terms rules cover small-business standard-form contracts (existing ACL; not fetched this session: UNVERIFIED).
- **New regime (watch list, not yet in force):** Competition and Consumer Amendment (Unfair Trading Practices) Act 2026. Commences 1 July 2027 per McCullough; Royal Assent 6 July 2026 per one law firm (sources vary). Covers: a general ban on conduct that manipulates or distorts consumer decisions; drip-pricing (per-transaction charges shown with the base price; B2B-only offers excluded); subscription rules (disclose key terms before sign-up, renewal notices, easy online cancellation if sign-up is online); maximum penalty the greatest of $100m, 3x benefit, or 30% of turnover. Sources: https://mccullough.com.au/2026/07/03/unfair-trading-practices-laws-australia-2027/ (read in full); https://mccullough.com.au/2026/02/23/competition-and-consumer-law-unfair-trading-practices-bill/ ; https://www.allens.com.au/insights-news/insights/2026/07/australias-new-unfair-trading-practices-regime-what-businesses-need-to-know/ ; https://www.aph.gov.au/Parliamentary_Business/Bills_Legislation/bd/bd2526/26bd058 (all seen 2026-11-25). Design rule now: build funnels with no dark patterns, one-click cancel and renewal reminders, so no rework in 2027.

**Privacy Act 1988 (APPs)**
- [ ] APP 7: direct marketing use of personal information needs a lawful basis (consent, or reasonable expectation plus a simple opt-out), and an opt-out must be honoured. OAIC guidance v1.3, 3 Oct 2025: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-7-app-7-direct-marketing (seen 2026-11-25, extract). APP 6 still applies where APP 7 does not.
- [ ] Privacy and Other Legislation Amendment Act 2024: Royal Assent 10 December 2024; automated decision-making disclosure in the privacy policy has a two-year grace period ending 10 December 2026 (i.e. about two weeks away); statutory tort for serious privacy invasions was to start by proclamation within 6 months. Sources: https://www.minterellison.com/articles/privacy-and-other-legislation-amendment-act-2024-now-in-effect ; https://www.ashurst.com/en/insights/australias-first-tranche-of-privacy-reforms-a-deep-dive-and-why-they-matter/ ; OAIC ADM issues paper 18 May 2026 (via MinterEllison https://www.minterellison.com/articles/oaic-seeks-feedback-on-automated-decision-making) (seen 2026-11-25). Whether the tort commenced on 10 June 2025: UNVERIFIED.
- [ ] If an AI agent uses personal information to make decisions that significantly affect people (e.g. who gets an offer), the privacy policy must say so from 10 Dec 2026. A pure follow-up reply bot probably does not qualify; confirm with counsel (UNVERIFIED).
- [ ] The small business exemption (turnover under $3m) status: UNVERIFIED. Assume APPs apply, since the group has multiple entities and the Spam Act applies regardless of size.

### 1B. New Zealand
- [ ] Unsolicited Electronic Messages Act 2007 (UEMA): need consent, sender identification, and a functional unsubscribe in each commercial message. Sender carries the onus of proving consent (s9(3)); unsubscribe in s11. Sources: https://legislation.govt.nz/act/public/2007/7/en/latest ; https://www.dia.govt.nz/Spam-NZ-Spam-Law-for-Businesses ; https://dia.govt.nz/Information-about-unsubscribing ; https://www.dia.govt.nz/Spam-Case-Studies (seen 2026-11-25). Unsubscribe expectation of 5 working days is stated on the DIA page.
- [ ] Penalty: Simpson Grierson states up to NZ$500,000 for organisations (https://simpsongrierson.com/insights-news/legal-updates/regulators-come-down-hard-on-spam-breaches-are-your-marketing-emails-compliant, 12/07/2022); not confirmed against the Act: UNVERIFIED. DIA examples: $6,500 infringement ($250 per breach of ss 9 and 11); NZ$30,000 against Safety Warehouse (2020) for unsolicited texts without unsubscribe.
- [ ] Address-harvesting software and harvested lists are prohibited: https://dia.govt.nz/Spam-Electronic-Address-Harvesting-Software
- [ ] Fair Trading Act 1986: no misleading conduct, substantiate claims, honest pricing. Fair Trading Amendment Bill 2026 (higher civil penalties, unsubstantiated representations moved to civil tier) went to select committee with submissions due 16 July 2026; passage UNVERIFIED. Sources: https://disclosure.legislation.govt.nz/bill/government/2026/299 ; https://www.comcom.govt.nz/news-and-media/news-and-events/2025/stronger-fair-trading-act-a-win-for-consumers-and-rule-abiding-businesses/ ; https://mbie.govt.nz/business-and-employment/consumer-protection/fair-trading-act-changes (seen 2026-11-25).
- [ ] NZ telemarketing and Privacy Act 2020 (IPP 10/11) not researched this session: UNVERIFIED. NZ prices to consumers must be GST-inclusive under Fair Trading Act practice: not verified here.

---
## 2. METHODS RANKED BY HOW LITTLE THE FOUNDER HAS TO DO

Labels: R = peer-reviewed or primary research; D = data from a vendor or consultancy; P = practitioner opinion.

1. **Fixed-price productised offers with a payment link, sold from a landing page (Stripe Payment Links).** Founder effort: build once. Fits $249/$449 video cards. Evidence: mostly P. The consumer-law fit is strong (clear all-in price, no negotiation). No source with conversion data found: UNVERIFIED as to uplift.
2. **Speed-to-lead automation (instant, honest reply to inbound enquiries).** Evidence R/D: Oldroyd, McElheran, Elkington, "The Short Life of Online Sales Leads", HBR, March 2011. Secondary sources report contacting a lead within an hour made qualification about 7x more likely than waiting an extra hour and 60x+ more likely than waiting a day (2,241 US firms; average response 42 hours). I did not read the HBR text; the 5-minute claim is attributed to Oldroyd by CBS. Sources: https://scholarsarchive.byu.edu/facpub/9711 ; https://www.cbsnews.com/news/online-sales-leads-how-long-are-they-hot/ (seen 2026-11-25). Caveat: US 2011 B2B web leads, not restoration trades.
3. **Referral and partner programmes (including affiliates and supplier/insurer partners for the contractor network).** Evidence R: Schmitt, Skiera, Van den Bulte, "Referral Programs and Customer Value", Journal of Marketing 2011; German bank, about 10,000 customers over about 3 years, referred customers had higher retention; a summary reports 25% more profitable; benefit varies by segment. https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Schmitt-Skiera-vandenBulte-2011-Referral-Programs-Customer-Value.pdf (seen 2026-11-25). Caveat: banking, not B2B services. Referral messages still fall under the Spam Act if sent by you; a referred friend's address needs the referrer to send it or the friend to opt in.
4. **Inbound content plus lead magnet funnels (guides, checklists, SEO for restoration terms).** Founder effort: low once built; slow to pay back. Evidence: P in the sources I saw; no rigorous data retrieved: UNVERIFIED as to rates. Legal: the sign-up form is the express-consent capture point.
5. **Free audit or diagnostic offers** (e.g. a free workflow or card review that ends in a fixed-price offer). Evidence: P. Works with the Hormozi value framework (below). Must not imply fake value ("normally $500") unless that price was actually charged.
6. **Warm re-engagement of existing, opted-in contacts.** Only for contacts with express consent or a live relationship; ex-customers are risky per the SpinTel report. Low effort, bounded risk.
7. **Click-to-message ads with an automated first reply** (Meta/WhatsApp-style). Replying to someone who messaged you first is solicited. Platform rules and AU/NZ consent for later marketing broadcasts were not researched: UNVERIFIED.
8. **Webinar or demo funnels.** Higher founder effort (live or recorded content), suitable for the CRM-ERP and field app, not the $249 card. Evidence not retrieved: UNVERIFIED.
9. **Marketplaces and directories** (app stores, supplier directories, course marketplaces). Evidence not retrieved; commission and listing rules not checked: UNVERIFIED.
10. **Cold outbound by an AI agent.** Lowest ranking: highest legal exposure (Spam Act consent, DNCR), highest reputational risk. Only to business addresses where conspicuous publication clearly applies and the message relates to the recipient's role, with human sign-off on the template. Treat as not recommended for v1.

Per offer, suggested primary route: video cards - landing page, Payment Link, referral; courses - lead magnet, email nurture to consented list, partner/association distribution; field app - demo funnel plus contractor-network referrals; contractor network - inbound plus insurer/partner referral; CRM-ERP - free diagnostic plus demo, human-led close (high ticket, agent hands off early). These pairings are my judgment (P), not research findings.

---
## 3. OFFER AND PRICING RULES

- **Value equation (framework, P):** Hormozi, $100M Offers: value rises with dream outcome and perceived likelihood of achievement, falls with time delay and effort/sacrifice. This is a practical framework, not a measured law (secondary summaries: https://www.supersummary.com/100m-offers/section-3-summary/ ; https://medium.com/illumination/alex-hormozis-value-equation-is-a-true-revelation-b887363cc6b6 ; seen 2026-11-25). Use: state the outcome, show proof, give delivery time ("film in X days"), cut customer effort (the customer sends photos and logo; you do the rest).
- **Anchoring and decoys (R):** Huber, Payne, Puto (Journal of Consumer Research, 1982) found a decoy raised the target's choice share in most categories tested. Ariely's Economist classroom demo (about 100 students): 68% chose the web-only option with two choices; after adding a print-only decoy, 16% chose web-only and 84% chose the combined option. A revenue uplift of about 30% appears only in a secondary blog: UNVERIFIED. Source: https://theconversation.com/the-decoy-effect-how-you-are-influenced-to-choose-without-really-knowing-it-111259 (seen 2026-11-25). Caveat: classroom sample; the ethical limit is that the decoy must be a real, purchasable option.
- **Two tiers, $249 and $449:** make the difference concrete and real (what is actually in each). Do not invent a third "was $999" anchor. A real, honestly priced premium tier is a legitimate anchor.
- **Pricing practice (P/D):** Patrick Campbell (Price Intelligently/ProfitWell) advocates willingness-to-pay surveys and testing of features and price sensitivity; Price Intelligently claims 15 million surveys. I did not retrieve specific findings: UNVERIFIED as to figures. Source: https://review.firstround.com/the-price-is-right-essential-tips-for-nailing-your-pricing-strategy/ (seen 2026-11-25; extract).
- **Show prices GST-inclusive** (AU; NZ practice assumed GST-inclusive, UNVERIFIED), with any optional extras clearly separate.
- **Guarantee:** offer a plain, real satisfaction or redo guarantee; do not restrict statutory consumer guarantee rights.
- **Subscriptions or renewals** (courses, CRM-ERP): disclose renewal terms before purchase and provide one-click cancellation now; this becomes law on 1 July 2027.

---
## 4. NEGOTIATION AND OBJECTION PLAYBOOK FOR AN AGENT (small fixed-price services)

Source frame: Chris Voss, Never Split the Difference. Tactical empathy (voice the other person's position), labels ("It sounds like..."), calibrated "how/what" questions (P; secondary summaries only: https://www.scienceofpeople.com/never-split-difference-summary/ ; https://medium.com/@aliceheimanxyz/negotiate-like-a-pro-book-notes-on-never-split-the-difference-by-chris-voss-8e11283cde1d ; seen 2026-11-25). The quote attributions and the tone for chat replies are my adaptation, not tested in written channels.

**Reply structure:** (1) reflect their concern in one sentence; (2) one fact, with the true price including GST; (3) one question that moves them forward; (4) one link or next step. Under 120 words.

**Objection handling**
- "Too expensive": label ("Sounds like the price is the sticking point"), ask "What result would make this worth it for you?", then compare to the cheaper real tier ($249) if it fits. Do not discount.
- "I need to think": agree, ask "What would you want to check?", send a short written summary, set one follow-up (if they agreed to it).
- "What's the difference between the tiers?": answer from the product sheet only.
- "Can I get a discount?": the agent may offer only discounts pre-approved in a written list (code, expiry, conditions, and each real and honoured). Otherwise: "The price is fixed at $X including GST. I can add Y if it helps" only if Y is a real, pre-approved item.
- "Is this a scam / who are you?": give the legal business name, ABN/NZBN, contact page. Nothing evasive.
- "Stop" or "unsubscribe": stop at once, confirm once, add to suppression list (Spam Act: within 5 working days at most; build for instant).

**Agent must never**
- Invent scarcity or deadlines ("only 3 left", "ends tonight") unless a real, system-enforced limit exists.
- Show fake or inflated "was" prices or invented discounts (ACL s18/s29; EconomyBookings-type single-price breaches).
- Quote prices without GST, or add fees after the quote.
- Claim results, testimonials, awards, or compatibility that are not in the approved fact sheet.
- Pretend to be human when sincerely asked (ACL misleading conduct risk; ethical rule; no AU statute on this found: UNVERIFIED).
- Continue after an opt-out, or message people with no consent record.
- Give legal, insurance, safety or restoration technical advice outside approved training content.
- Promise delivery dates the production queue cannot meet.

**Hand to a human when**
- The buyer asks for a custom price, a bulk or multi-site deal, or anything above $449-level fixed offers (the CRM-ERP, field app, network membership).
- Anger, a complaint, a refund or chargeback, a legal or consumer-rights reference, a privacy request (access, correction, deletion), or a mention of a regulator.
- A claim that a message was unsolicited.
- Any contract changes, non-standard payment terms, or procurement paperwork.
- Two objections in a row without progress; sentiment negative; the agent's confidence low.
- Contact is a minor, vulnerable, or in an active disaster (restoration context), where tone matters.
- Regulatory or insurance claims content (the field app and network touch insurers).
Log every handoff with the transcript so the human sees the context.

**Logging:** store each message, consent source, price shown, and offer version for at least the period counsel advises (retention period UNVERIFIED).

---
## 5. UNVERIFIED LIST
1. Spam Act wording on address harvesting and consent burden of proof for AU (not read in primary text).
2. Exact conspicuous-publication guidance on the ACMA page (page fetch timed out; relied on Act Sch 2 and law-firm summaries).
3. Whether ACMA has any AI-voice-specific telemarketing rules after 2017; the vendor claim (vocphone.com) that employer/purpose disclosures apply to AI callers is commercial and unconfirmed.
4. Whether sole traders on mixed-use numbers are DNCR-eligible in practice.
5. Whether a sole trader or small business buyer of the $249/$449 offers counts as a "consumer" under the ACL (unsolicited agreement and guarantee rules).
6. ACL consumer guarantee and unfair contract term details (not fetched this session).
7. Privacy: whether the statutory tort commenced 10 June 2025; current status of the small business exemption; whether a follow-up reply agent triggers the 10 December 2026 ADM disclosure.
8. NZ: UEMA penalty ceiling (NZ$500,000 from a law firm only); Fair Trading Amendment Bill passage; NZ Privacy Act 2020 marketing rules; NZ GST-inclusive pricing rule; NZ telemarketing rules.
9. Unfair Trading Practices Act 2026: exact Royal Assent date (sources differ) and how the "consumer" definition treats small business buyers.
10. HBR lead-response figures (7x, 60x, 5 minutes) are from secondary sources, not the HBR text; Ariely 30% revenue uplift; Schmitt et al. "25% more profitable" from a summary.
11. Evidence for lead-magnet funnels, free audits, click-to-message ads, webinar funnels, marketplaces, and Campbell's pricing figures: no data retrieved.
12. Telstra, Betfair penalty detail beyond headline amount (Betfair $871k from the article title only).
13. Voss quote attributions ("How am I supposed to do that?") rest on one secondary source.
