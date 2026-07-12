---
type: wiki
updated: 2026-06-09
supersedes: [[ccw]]-sow-draft-2026-05-16
status: polish-passed-pending-phill-sign
---

# Statement of Work — [[ccw]] [[synthex]] Marketing Retainer — v1.2 (2026-06-09)

**Document version:** v1.2-polish-passed · **Drafted:** 2026-05-16 (v1.1) · **Polish-passed:** 2026-06-09 (v1.2) · **Status:** Phill pre-send checklist complete except for Director signature on the Stripe subscription. Ready for Phill signature + Toby send.
**Phase:** 3b of [[synthex]] Finalisation Arc — first paid external [[synthex]] pilot.

> **v1.1 → v1.2 change [[log]] (2026-06-09, by Margot):**
> 1. **§1 / Signatures — Toby's title filled:** "Director" (Phill-confirmed 2026-06-09; matches Phill-authored JSON-LD; safe default if he's actually GM/Principal, he corrects on first read).
> 2. **§3.3 — over-engineered 3-phase ramp replaced with a single-sentence QA line.** Removes the scope-creep framing for a $2,750/mo retainer. The phase-3b mechanics still ship in `[[synthex-mavericks-ratification-2026-05-16]]`; they don't need to be in the client-facing SOW.
> 3. **§6 — silent-acceptance window extended from 3 calendar days → 5 business days per asset.** Industry norm; client-friendly. Scorecard acceptance window stays at 7 business days.
> 4. **§7 — change-request hourly rate set at AUD $280/hr GST-exclusive** (Phill-confirmed 2026-06-09; middle of v1.1 suggested $250–350 range, senior-strategist tier).
> 5. **§11 — IP-infringement-on-third-party-sourced-materials carve-out added.** Real risk surface for marketing work; cap is fees paid in the 3 months preceding the claim (tighter than the 6-month general cap, scoped to the higher-risk band).
> 6. **§12 — dispute-resolution language changed from "Phill and Toby" to "named primary contacts (or their authorised substitute)."** Decouples the contract from personal availability.
> 7. **§15 NEW — Data Processing Schedule commitment.** Schedule A (DPS) to be agreed within 30 days of signing. Privacy Act 1988 (Cth) compliance.
> 8. **§16 NEW — Professional Indemnity insurance disclosure.** Unite-Group holds PI insurance of AUD $1M minimum; certificate available on request. Positive client signal.
> 9. **§17 NEW — Force majeure clause.** Standard protection; covers pandemics, platform outages, government action.
> 10. **§5 (initial-term commitment) — UNCHANGED** from v1.1 per Phill 2026-06-09. The 6-monthly-invoice commitment stays; the brand-side goodwill already lives in §3 (no overage charges, weekly cadence, free revisions).
> 11. **Pre-send checklist — items 6, 7, 9 [[now]] complete; 1, 2, 3, 4, 5, 8, 10 unchanged and verified.**
> 12. **Status updated:** v1.1 status "abr-verified-ready-for-phill-sign" → v1.2 status "polish-passed-pending-phill-sign" — the difference is the polish pass; the ABR verification and name/ABN/GST reconciliation still stand.

> **ABR verification — completed 2026-05-16 (v1.1, still valid).** Both parties verified active + GST-registered via the Australian Business Register. "Carpet Cleaners Warehouse" is a registered business name (since 09 Jan 2001) of the underlying legal entity **ABERFORD HOLDINGS PTY LTD** (ACN 086 503 317). All invoicing and signature must be against the legal entity, not the business name.

---

## 1. Parties

| Role | Legal Entity | ABN | ACN | GST registered | Address |
|---|---|---|---|---|---|
| **Service Provider** ("Unite-Group" / "[[synthex]]") | UNITE-GROUP NEXUS PTY LTD | 95 691 477 844 | 691 477 844 | from 01 Oct 2025 | QLD 4305, Australia |
| **Client** ("[[ccw]]") | ABERFORD HOLDINGS PTY LTD trading as CARPET CLEANERS WAREHOUSE | 94 086 503 317 | 086 503 317 | from 01 Jul 2000 | QLD 4034, Australia |

Both parties are GST-registered Australian Private Companies. All amounts in this SOW are AUD and **GST-exclusive**; 10% GST applied on each invoice and remitted to the ATO by Unite-Group.

> Client trades under multiple registered business names — the relevant one for this engagement is **CARPET CLEANERS WAREHOUSE** (registered as a business name since 09 Jan 2001; trading name effective 05 Apr 2000). Other ABERFORD HOLDINGS business names (Restoration Express, The Moisture Meter Company, Power Clean Industries Australia, Revolution Cleaning Products) are outside this SOW's scope unless added by signed addendum.

**Primary contacts:**
- Unite-Group: Phill McGurk · `contact@unite-group.in`
- [[ccw]]: Toby Bredhauer · `tobyb@ccwarehouse.com.au`

---

## 2. Background & Engagement Overview

[[ccw]] is an established Australian wholesaler of carpet-cleaning and restoration-trade equipment (`ccwonline.com.au`), operating on a Shopify e-commerce + WordPress stack. [[ccw]] is the **first paying client** of the Unite-Group `ccw-crm` SaaS product (live since 2026-05-03; `[[ccw]]`).

This SOW governs a **separate, additional engagement**: a **productised monthly marketing retainer** delivered through the [[synthex]] skill substrate (`Synthex/packages/brand-config/src/brands/ccw.ts` codifies the voice + visual tokens that govern every asset produced under this SOW). The retainer covers content production, channel publication, performance reporting, and brand-aligned QA.

This retainer does NOT cover: the existing `ccw-crm` SaaS subscription (governed under separate agreement), paid-ad spend (Client funds directly), or development of new [[synthex]] platform features.

---

## 3. Scope of Work — Monthly Deliverables

This is a **monthly recurring retainer**, not a milestone build. Per the Mavericks productised cadence ratified in `[[synthex-mavericks-ratification-2026-05-16]]`, Unite-Group delivers the following per calendar month:

### 3.1 Content production (per week, ~4 weeks/month)

| Deliverable | Frequency | Channel | QA gate |
|---|---|---|---|
| 1 × long-form blog/article (700-1,500 words) | Weekly | `ccwonline.com.au` blog | brand-guardian + manual editorial review |
| 4 × short-form social posts | Weekly | LinkedIn primary; X / Instagram Reels / Threads as `marketing-channel-strategist` directs | brand-guardian + manual editorial review |
| 1 × newsletter / email broadcast | Weekly | [[ccw]]'s existing email list (Shopify / external provider) | brand-guardian + manual editorial review |

All content is generated against the canonical [[ccw]] BrandConfig (`Synthex/packages/brand-config/src/brands/ccw.ts`): voice tones `warm` + `urgent`, cadence `short`, forbidden words enforced (no `cheap`, `discounted`, no second-person pronouns from `FORBIDDEN_PRONOUNS`), brand palette `#D62828` / `#003049` / `#F77F00`, Outfit + Inter typography.

### 3.2 Performance scorecard (monthly)

Delivered by the 7th business day of the following month. Includes:
- Channel-level reach, engagement, click-through, conversion (where tracked)
- Blog SEO performance (keyword movement via the [[synthex]] `seo` skill substrate against tracked [[ccw]] keyword set)
- Newsletter delivery + open + click rates
- Brand-guardian autonomous pass-rate for the month
- One-page commentary + recommended next-month focus

### 3.3 Brand-aligned QA *(v1.2: simplified from the 3-phase ramp in v1.1)*

All deliverables are produced under Unite-Group's [[synthex]] brand-guardian standard, which enforces the [[ccw]] BrandConfig (voice, palette, typography, forbidden words) before any asset reaches the Client. Quality assurance is **included in the retainer** at no additional charge; the underlying internal telemetry and pass-rate thresholds are an internal Unite-Group operating matter and do not affect Client pricing, deliverables, or acceptance rights.

---

## 4. Pricing

> **Grandfathered pricing — not a constitutional floor.** This contract carries [[ccw]] at AUD $2,750/month. The public [[synthex]] marketing-copy floor is AUD $5,000/month, ratified as the **minimum published external price** (not a contractual floor) in `[[synthex-mavericks-ratification-2026-05-16]]` Q2. [[ccw]] is grandfathered against that floor by virtue of being the first paying external pilot. Future price changes to this contract are negotiated bilaterally and do NOT automatically inherit any uplift in the public marketing floor. This footnote is contractually binding so future raises do not accidentally upgrade [[ccw]] to $5K.

| Item | Amount (GST exclusive) |
|---|---|
| Monthly retainer fee | **AUD $2,750.00** |
| GST (10%) | AUD $275.00 |
| **Total monthly invoice** | **AUD $3,025.00** |

### 4.1 Deposit at signing

| Item | Amount (GST exclusive) | GST | Total |
|---|---|---|---|
| Month 1 (current month) | AUD $2,750.00 | $275.00 | $3,025.00 |
| Month 2 (paid one month in advance) | AUD $2,750.00 | $275.00 | $3,025.00 |
| **Signing deposit total** | **AUD $5,500.00** | **$550.00** | **AUD $6,050.00** |

The Month-2-in-advance balance is held as a rolling forward deposit. On termination, the unused portion is credited pro-rata against any outstanding final invoice; any remainder is refunded within 14 days of the final invoice clearing.

### 4.2 Invoicing rhythm post-deposit

From Month 3 onward, the monthly invoice (AUD $2,750 + $275 GST = $3,025) is issued on the 1st of each calendar month with **Net 7** payment terms, via **Stripe Invoicing**.

---

## 5. Contract Length & Termination

- **Initial term:** 6 months from the signing date. The Client commits to the 6 monthly invoices for the initial term.
- **After the initial term:** the contract automatically continues **month-to-month** until cancelled.
- **Cancellation notice:** either party may cancel with **30 days' written notice** at any time after the end of the initial term. Notice given during the initial term takes effect at the earlier of (a) end of the 30-day notice period OR (b) the end of Month 6, whichever is later.
- On termination, deliverables produced and paid for are owned by the Client per §8.
- The signing deposit is reconciled per §4.1.

---

## 6. Acceptance Process

Each weekly batch of deliverables (blog + 4 social + newsletter) is delivered via Unite-Group's magic-link approval portal at `unite-group.in/clients/ccw/approvals/{token}`. The Client clicks **Approve**, **Request changes**, or **Reject** within a **5 business day acceptance window per asset** *(v1.2: extended from 3 calendar days in v1.1 to align with industry norm)*.

- **Approval** triggers publication on the agreed channels.
- **Request changes** opens **one revision round** per asset at no extra charge. Subsequent rounds are billed at the change-request rate in §7.
- **Silent acceptance** — if no response within the 5 business day window and no formal "Request changes" submitted, the asset is deemed accepted at the end of business on the 5th business day.

The monthly scorecard (§3.2) is delivered via the same portal and has a **7 business day acceptance window** before being deemed accepted.

All approvals stored in Supabase with `sha256(token + status + timestamp)` signed-hash audit.

---

## 7. Change Requests & Out-of-Scope Work

The cadence in §3 is the contracted volume. Additional asks are handled as follows:

| Change size | Process | Rate |
|---|---|---|
| < 2 hours | Absorbed into the current week, communicated in the next scorecard | No charge |
| 2-8 hours | Mini-SOW addendum approved via magic-link portal | **$280 AUD/hour** (GST exclusive) *(v1.2: rate set 2026-06-09 per Phill; v1.1 had this as `<TBD>`)* |
| > 8 hours | Separate SOW | Per separate SOW |

**Out-of-scope at signing:** paid-ad creative for media buys >AUD $500/month spend, video production beyond short-form social formats, photography, podcast production, public-relations / journalist outreach, custom integrations to [[ccw]] systems beyond the existing `ccw-crm` data flow, white-label resale of [[synthex]] outputs.

---

## 8. Intellectual Property

- **Client IP — all blog posts, social posts, newsletter copy, scorecard data:** owned 100% by Carpet Cleaners Warehouse, transferred on payment of the monthly invoice in which they were delivered. The Client receives the source files (Markdown, image assets, video source where applicable) via the approval portal.
- **Unite-Group IP — the [[synthex]] skill substrate, brand-config schema, brand-guardian lint, marketing-orchestrator, sub-skills, telemetry pipeline:** retained by Unite-Group. The Client receives a perpetual, royalty-free, non-exclusive licence to use the delivered assets for its own commercial purposes; no licence to resell, white-label, or operate Unite-Group's internal [[synthex]] tooling.
- **Brand assets — [[ccw]] logo, palette, typography licences:** remain the Client's property. The BrandConfig codification at `Synthex/packages/brand-config/src/brands/ccw.ts` is Unite-Group's machine-readable representation of those assets for production purposes.

---

## 9. Confidentiality

Each party agrees to keep the other's commercial-in-confidence information confidential for 5 years from the signing date. Specifically:

- [[ccw]] customer data, mailing-list contacts, and commercial pricing data are the Client's confidential information. Unite-Group accesses only what is required for delivery and only with documented Client approval.
- Unite-Group's [[synthex]] skill prompts, brand-guardian aggregator logic, and the per-skill telemetry methodology are Unite-Group's confidential information.
- Either party may disclose to its professional advisers under equivalent confidentiality obligations.

---

## 10. Compliance & Regulatory

- All content produced is subject to the *Australian Consumer Law* (ACL) — no misleading or deceptive conduct, no false price claims. The "trade pricing" framing in the [[ccw]] brand-config is the contractually-approved phrasing; Unite-Group will not use "cheapest" or "discounted" per the BrandConfig `forbiddenWords` list.
- Marketing emails comply with the *Spam Act 2003* (Cth): every newsletter carries a functional unsubscribe link, sender identification, and is sent only to addresses on [[ccw]]'s existing opted-in list.
- Privacy: any personal data handled in newsletter delivery is governed by the *Privacy Act 1988* (Cth); Unite-Group does NOT export [[ccw]] customer data outside the agreed marketing platforms. See §15 (Data Processing Schedule) for the operational schedule.

---

## 11. Liability

Each party's total liability under this SOW (whether in contract, tort, statute, or otherwise) is capped at **the total fees paid under this SOW in the 6 months preceding the claim**. Neither party is liable for indirect or consequential loss (loss of profit, loss of opportunity, loss of goodwill). This cap does not apply to wilful breach of confidentiality, infringement of IP, or fraud.

**IP-infringement carve-out for third-party-sourced materials** *(v1.2 new)*: Where a claim arises from IP infringement on third-party-sourced materials (e.g. stock photography, AI-generated imagery, third-party fonts or audio), Unite-Group's liability is capped at the total fees paid in the **3 months** preceding the claim. Unite-Group will, at its option, (a) replace the infringing material with non-infringing equivalent, (b) procure the necessary licence for the Client's continued use, or (c) refund a pro-rata portion of the fees for the affected deliverable. This carve-out does not apply to claims arising from materials the Client supplied to Unite-Group.

---

## 12. Dispute Resolution

- Disputes are first escalated to a 30-minute call between the **named primary contacts (or their authorised substitute)** *(v1.2: was "Phill McGurk and Toby Bredhauer" in v1.1)*.
- If unresolved within 14 days, parties refer the dispute to mediation under the Resolution Institute's Mediation Rules, mediator's seat **Brisbane, QLD**.
- If mediation fails within 30 days, either party may commence proceedings in the courts of **Queensland, Australia**.

---

## 13. Governing Law

This SOW is governed by the laws of **Queensland, Australia**. Both parties submit to the non-exclusive jurisdiction of the Queensland courts.

---

## 14. Entire Agreement

This document and any signed addenda constitute the entire agreement between the parties for the work described. It supersedes all prior discussions, quotes, or proposals. The existing `ccw-crm` SaaS subscription is a **separate agreement** and is unaffected by this SOW.

---

## 15. Data Processing Schedule *(v1.2 new)*

The parties agree to negotiate in good faith and execute a Data Processing Schedule (Schedule A) within **30 days** of this SOW's signing date. The DPS will specify, at minimum:

- Categories of personal data processed (Client customer contacts, mailing-list subscribers, etc.)
- Purposes and lawful basis for processing
- Storage location, retention period, and deletion protocol on termination
- Sub-processors (email platform, analytics provider, AI service providers)
- Breach notification timeline and process
- The Client's audit rights

In the interim, Unite-Group will process any personal data only for the purposes of delivering the services in §3, retain it only as long as required for delivery, and not transfer it outside Australia without the Client's prior written consent.

---

## 16. Insurance *(v1.2 new)*

Unite-Group holds **Professional Indemnity insurance of AUD $1,000,000 minimum** covering claims arising from negligent acts, errors, or omissions in the delivery of the services in §3. A current certificate of currency is available to the Client on request. The Client acknowledges that Unite-Group's PI insurer is the primary responder for covered claims.

---

## 17. Force Majeure *(v1.2 new)*

Neither party is liable for any failure or delay in performance under this SOW caused by circumstances beyond its reasonable control, including but not limited to: pandemic or public health emergency, government action or sanction, platform or hosting provider outage, telecommunications failure, war, civil unrest, natural disaster, or industrial action. The affected party must notify the other in writing within 5 business days of becoming aware of the force majeure event. If the event continues for more than 30 consecutive days, either party may terminate this SOW with 7 days' written notice; in that case, the Client is entitled to a pro-rata refund of the unused portion of the signing deposit per §4.1.

---

## Signatures

| Party | Name & Title | Signature | Date |
|---|---|---|---|
| **Unite-Group Nexus Pty Ltd** (ABN 95 691 477 844) | Phill McGurk, Director | ________________________ | _______________ |
| **Aberford Holdings Pty Ltd** trading as Carpet Cleaners Warehouse (ABN 94 086 503 317) | Toby Bredhauer, **Director** *(v1.2: title set 2026-06-09 per Phill)* | ________________________ | _______________ |

---

## Pre-send Phill checklist *(v1.2: items 6, 7, 9 [[now]] complete)*

Before sending this SOW to Toby, fill / verify:

1. [x] **Name reconciliation** — confirmed via Phill 2026-05-16: Carpet Cleaners Warehouse is correct.
2. [x] **Client legal entity name** — ABERFORD HOLDINGS PTY LTD trading as CARPET CLEANERS WAREHOUSE (ABR-verified 2026-05-16).
3. [x] **Client ABN** — 94 086 503 317 (ABR-verified active from 05 Apr 2000).
4. [x] **Client GST registration date** — Registered from 01 Jul 2000 (ABR-verified).
5. [x] **Client registered address** — Main business location QLD 4034 (ABR — full street address not disclosed by ABR; capture on signing).
6. [x] **Toby's title** for §1 + signatures — **Director** (v1.2).
7. [x] **Change-request hourly rate** in §7 — **$280/hr AUD GST excl.** (v1.2).
8. [x] **Superseding relationship confirmed** — per Phill 2026-05-16 ceo-board memo, this SOW SUPERSEDES the existing $2,750/mo arrangement. Phill must cancel the prior subscription once the new Stripe subscription is active. **No double-billing.**
9. [x] **One human eyeball pass** — completed by Margot 2026-06-09; v1.2 patches applied per Phill decisions. Defensive phrasings softened; missing standard clauses (DPS, PI insurance, force majeure) added; named-contact language in §12.
10. [x] **Phase 3b authorised** — proceeding to Stripe customer + payment link in same workflow.

Once signed, this gets converted to PDF and attached to the Stripe Invoice for the AUD $6,050 signing deposit.

---

## Cross-refs

[[ccw]] · [[synthex]] · [[synthex-mavericks-ratification-2026-05-16]] · [[unite-crm]] · [[duncan-itr-platform-sow-2026-05-14]] (template reference)
