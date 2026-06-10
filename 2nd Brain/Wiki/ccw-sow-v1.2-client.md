# Statement of Work — [[ccw]] [[synthex]] Marketing Retainer

**Effective date:** to be set on signing
**Service Provider:** UNITE-GROUP NEXUS PTY LTD · ABN 95 691 477 844
**Client:** ABERFORD HOLDINGS PTY LTD trading as CARPET CLEANERS WAREHOUSE · ABN 94 086 503 317

This document is a binding Statement of Work between the parties named above. It governs a monthly marketing retainer delivered through [[synthex]], the content-orchestration capability of Unite-Group. The retainer is separate from the existing `ccw-crm` SaaS agreement between the parties.

All amounts in this SOW are AUD and **GST-exclusive**; 10% GST is applied on each invoice and remitted to the ATO by Unite-Group.

---

## 1. Parties
32|
33|| Role | Legal Entity | ABN | ACN | GST registered | Address |
34||---|---|---|---|---|---|
35|| **Service Provider** ("Unite-Group" / "[[synthex]]") | UNITE-GROUP NEXUS PTY LTD | 95 691 477 844 | 691 477 844 | from 01 Oct 2025 | QLD 4305, Australia |
36|| **Client** ("[[ccw]]") | ABERFORD HOLDINGS PTY LTD trading as CARPET CLEANERS WAREHOUSE | 94 086 503 317 | 086 503 317 | from 01 Jul 2000 | QLD 4034, Australia |
37|
38|Both parties are GST-registered Australian Private Companies. All amounts in this SOW are AUD and **GST-exclusive**; 10% GST applied on each invoice and remitted to the ATO by Unite-Group.
39|
40|> Client trades under multiple registered business names — the relevant one for this engagement is **CARPET CLEANERS WAREHOUSE** (registered as a business name since 09 Jan 2001; trading name effective 05 Apr 2000). Other ABERFORD HOLDINGS business names (Restoration Express, The Moisture Meter Company, Power Clean Industries Australia, Revolution Cleaning Products) are outside this SOW's scope unless added by signed addendum.
41|
42|**Primary contacts:**
43|- Unite-Group: Phill McGurk · `contact@unite-group.in`
44|- [[ccw]]: Toby Bredhauer · `tobyb@ccwarehouse.com.au`
45|
46|---
47|
48|## 2. Background & Engagement Overview
49|
50|[[ccw]] is an established Australian wholesaler of carpet-cleaning and restoration-trade equipment (`ccwonline.com.au`), operating on a Shopify e-commerce + WordPress stack. [[ccw]] is the **first paying client** of the Unite-Group `ccw-crm` SaaS product (live since 2026-05-03; `[[ccw]]`).
51|
52|This SOW governs a **separate, additional engagement**: a **productised monthly marketing retainer** delivered through the [[synthex]] skill substrate (`Synthex/packages/brand-config/src/brands/ccw.ts` codifies the voice + visual tokens that govern every asset produced under this SOW). The retainer covers content production, channel publication, performance reporting, and brand-aligned QA.
53|
54|This retainer does NOT cover: the existing `ccw-crm` SaaS subscription (governed under separate agreement), paid-ad spend (Client funds directly), or development of new [[synthex]] platform features.
55|
56|---
57|
58|## 3. Scope of Work — Monthly Deliverables
59|
60|This is a **monthly recurring retainer**, not a milestone build. Per the Mavericks productised cadence ratified in `[[synthex-mavericks-ratification-2026-05-16]]`, Unite-Group delivers the following per calendar month:
61|
62|### 3.1 Content production (per week, ~4 weeks/month)
63|
64|| Deliverable | Frequency | Channel | QA gate |
65||---|---|---|---|
66|| 1 × long-form blog/article (700-1,500 words) | Weekly | `ccwonline.com.au` blog | brand-guardian + manual editorial review |
67|| 4 × short-form social posts | Weekly | LinkedIn primary; X / Instagram Reels / Threads as `marketing-channel-strategist` directs | brand-guardian + manual editorial review |
68|| 1 × newsletter / email broadcast | Weekly | [[ccw]]'s existing email list (Shopify / external provider) | brand-guardian + manual editorial review |
69|
70|All content is generated against the canonical [[ccw]] BrandConfig (`Synthex/packages/brand-config/src/brands/ccw.ts`): voice tones `warm` + `urgent`, cadence `short`, forbidden words enforced (no `cheap`, `discounted`, no second-person pronouns from `FORBIDDEN_PRONOUNS`), brand palette `#D62828` / `#003049` / `#F77F00`, Outfit + Inter typography.
71|
72|### 3.2 Performance scorecard (monthly)
73|
74|Delivered by the 7th business day of the following month. Includes:
75|- Channel-level reach, engagement, click-through, conversion (where tracked)
76|- Blog SEO performance (keyword movement via the [[synthex]] `seo` skill substrate against tracked [[ccw]] keyword set)
77|- Newsletter delivery + open + click rates
78|- Brand-guardian autonomous pass-rate for the month
79|- One-page commentary + recommended next-month focus
80|
81|### 3.3 Brand-aligned QA *(v1.2: simplified from the 3-phase ramp in v1.1)*
82|
83|All deliverables are produced under Unite-Group's [[synthex]] brand-guardian standard, which enforces the [[ccw]] BrandConfig (voice, palette, typography, forbidden words) before any asset reaches the Client. Quality assurance is **included in the retainer** at no additional charge; the underlying internal telemetry and pass-rate thresholds are an internal Unite-Group operating matter and do not affect Client pricing, deliverables, or acceptance rights.
84|
85|---
86|
87|## 4. Pricing
88|
89|> **Grandfathered pricing — not a constitutional floor.** This contract carries [[ccw]] at AUD $2,750/month. The public [[synthex]] marketing-copy floor is AUD $5,000/month, ratified as the **minimum published external price** (not a contractual floor) in `[[synthex-mavericks-ratification-2026-05-16]]` Q2. [[ccw]] is grandfathered against that floor by virtue of being the first paying external pilot. Future price changes to this contract are negotiated bilaterally and do NOT automatically inherit any uplift in the public marketing floor. This footnote is contractually binding so future raises do not accidentally upgrade [[ccw]] to $5K.
90|
91|| Item | Amount (GST exclusive) |
92||---|---|
93|| Monthly retainer fee | **AUD $2,750.00** |
94|| GST (10%) | AUD $275.00 |
95|| **Total monthly invoice** | **AUD $3,025.00** |
96|
97|### 4.1 Deposit at signing
98|
99|| Item | Amount (GST exclusive) | GST | Total |
100||---|---|---|---|
101|| Month 1 (current month) | AUD $2,750.00 | $275.00 | $3,025.00 |
102|| Month 2 (paid one month in advance) | AUD $2,750.00 | $275.00 | $3,025.00 |
103|| **Signing deposit total** | **AUD $5,500.00** | **$550.00** | **AUD $6,050.00** |
104|
105|The Month-2-in-advance balance is held as a rolling forward deposit. On termination, the unused portion is credited pro-rata against any outstanding final invoice; any remainder is refunded within 14 days of the final invoice clearing.
106|
107|### 4.2 Invoicing rhythm post-deposit
108|
109|From Month 3 onward, the monthly invoice (AUD $2,750 + $275 GST = $3,025) is issued on the 1st of each calendar month with **Net 7** payment terms, via **Stripe Invoicing**.
110|
111|---
112|
113|## 5. Contract Length & Termination
114|
115|- **Initial term:** 6 months from the signing date. The Client commits to the 6 monthly invoices for the initial term.
116|- **After the initial term:** the contract automatically continues **month-to-month** until cancelled.
117|- **Cancellation notice:** either party may cancel with **30 days' written notice** at any time after the end of the initial term. Notice given during the initial term takes effect at the earlier of (a) end of the 30-day notice period OR (b) the end of Month 6, whichever is later.
118|- On termination, deliverables produced and paid for are owned by the Client per §8.
119|- The signing deposit is reconciled per §4.1.
120|
121|---
122|
123|## 6. Acceptance Process
124|
125|Each weekly batch of deliverables (blog + 4 social + newsletter) is delivered via Unite-Group's magic-link approval portal at `unite-group.in/clients/ccw/approvals/{token}`. The Client clicks **Approve**, **Request changes**, or **Reject** within a **5 business day acceptance window per asset** *(v1.2: extended from 3 calendar days in v1.1 to align with industry norm)*.
126|
127|- **Approval** triggers publication on the agreed channels.
128|- **Request changes** opens **one revision round** per asset at no extra charge. Subsequent rounds are billed at the change-request rate in §7.
129|- **Silent acceptance** — if no response within the 5 business day window and no formal "Request changes" submitted, the asset is deemed accepted at the end of business on the 5th business day.
130|
131|The monthly scorecard (§3.2) is delivered via the same portal and has a **7 business day acceptance window** before being deemed accepted.
132|
133|All approvals stored in Supabase with `sha256(token + status + timestamp)` signed-hash audit.
134|
135|---
136|
137|## 7. Change Requests & Out-of-Scope Work
138|
139|The cadence in §3 is the contracted volume. Additional asks are handled as follows:
140|
141|| Change size | Process | Rate |
142||---|---|---|
143|| < 2 hours | Absorbed into the current week, communicated in the next scorecard | No charge |
144|| 2-8 hours | Mini-SOW addendum approved via magic-link portal | **$280 AUD/hour** (GST exclusive) *(v1.2: rate set 2026-06-09 per Phill; v1.1 had this as `<TBD>`)* |
145|| > 8 hours | Separate SOW | Per separate SOW |
146|
147|**Out-of-scope at signing:** paid-ad creative for media buys >AUD $500/month spend, video production beyond short-form social formats, photography, podcast production, public-relations / journalist outreach, custom integrations to [[ccw]] systems beyond the existing `ccw-crm` data flow, white-label resale of [[synthex]] outputs.
148|
149|---
150|
151|## 8. Intellectual Property
152|
153|- **Client IP — all blog posts, social posts, newsletter copy, scorecard data:** owned 100% by Carpet Cleaners Warehouse, transferred on payment of the monthly invoice in which they were delivered. The Client receives the source files (Markdown, image assets, video source where applicable) via the approval portal.
154|- **Unite-Group IP — the [[synthex]] skill substrate, brand-config schema, brand-guardian lint, marketing-orchestrator, sub-skills, telemetry pipeline:** retained by Unite-Group. The Client receives a perpetual, royalty-free, non-exclusive licence to use the delivered assets for its own commercial purposes; no licence to resell, white-label, or operate Unite-Group's internal [[synthex]] tooling.
155|- **Brand assets — [[ccw]] logo, palette, typography licences:** remain the Client's property. The BrandConfig codification at `Synthex/packages/brand-config/src/brands/ccw.ts` is Unite-Group's machine-readable representation of those assets for production purposes.
156|
157|---
158|
159|## 9. Confidentiality
160|
161|Each party agrees to keep the other's commercial-in-confidence information confidential for 5 years from the signing date. Specifically:
162|
163|- [[ccw]] customer data, mailing-list contacts, and commercial pricing data are the Client's confidential information. Unite-Group accesses only what is required for delivery and only with documented Client approval.
164|- Unite-Group's [[synthex]] skill prompts, brand-guardian aggregator logic, and the per-skill telemetry methodology are Unite-Group's confidential information.
165|- Either party may disclose to its professional advisers under equivalent confidentiality obligations.
166|
167|---
168|
169|## 10. Compliance & Regulatory
170|
171|- All content produced is subject to the *Australian Consumer Law* (ACL) — no misleading or deceptive conduct, no false price claims. The "trade pricing" framing in the [[ccw]] brand-config is the contractually-approved phrasing; Unite-Group will not use "cheapest" or "discounted" per the BrandConfig `forbiddenWords` list.
172|- Marketing emails comply with the *Spam Act 2003* (Cth): every newsletter carries a functional unsubscribe link, sender identification, and is sent only to addresses on [[ccw]]'s existing opted-in list.
173|- Privacy: any personal data handled in newsletter delivery is governed by the *Privacy Act 1988* (Cth); Unite-Group does NOT export [[ccw]] customer data outside the agreed marketing platforms. See §15 (Data Processing Schedule) for the operational schedule.
174|
175|---
176|
177|## 11. Liability
178|
179|Each party's total liability under this SOW (whether in contract, tort, statute, or otherwise) is capped at **the total fees paid under this SOW in the 6 months preceding the claim**. Neither party is liable for indirect or consequential loss (loss of profit, loss of opportunity, loss of goodwill). This cap does not apply to wilful breach of confidentiality, infringement of IP, or fraud.
180|
181|**IP-infringement carve-out for third-party-sourced materials** *(v1.2 new)*: Where a claim arises from IP infringement on third-party-sourced materials (e.g. stock photography, AI-generated imagery, third-party fonts or audio), Unite-Group's liability is capped at the total fees paid in the **3 months** preceding the claim. Unite-Group will, at its option, (a) replace the infringing material with non-infringing equivalent, (b) procure the necessary licence for the Client's continued use, or (c) refund a pro-rata portion of the fees for the affected deliverable. This carve-out does not apply to claims arising from materials the Client supplied to Unite-Group.
182|
183|---
184|
185|## 12. Dispute Resolution
186|
187|- Disputes are first escalated to a 30-minute call between the **named primary contacts (or their authorised substitute)** *(v1.2: was "Phill McGurk and Toby Bredhauer" in v1.1)*.
188|- If unresolved within 14 days, parties refer the dispute to mediation under the Resolution Institute's Mediation Rules, mediator's seat **Brisbane, QLD**.
189|- If mediation fails within 30 days, either party may commence proceedings in the courts of **Queensland, Australia**.
190|
191|---
192|
193|## 13. Governing Law
194|
195|This SOW is governed by the laws of **Queensland, Australia**. Both parties submit to the non-exclusive jurisdiction of the Queensland courts.
196|
197|---
198|
199|## 14. Entire Agreement
200|
201|This document and any signed addenda constitute the entire agreement between the parties for the work described. It supersedes all prior discussions, quotes, or proposals. The existing `ccw-crm` SaaS subscription is a **separate agreement** and is unaffected by this SOW.
202|
203|---
204|
205|## 15. Data Processing Schedule *(v1.2 new)*
206|
207|The parties agree to negotiate in good faith and execute a Data Processing Schedule (Schedule A) within **30 days** of this SOW's signing date. The DPS will specify, at minimum:
208|
209|- Categories of personal data processed (Client customer contacts, mailing-list subscribers, etc.)
210|- Purposes and lawful basis for processing
211|- Storage location, retention period, and deletion protocol on termination
212|- Sub-processors (email platform, analytics provider, AI service providers)
213|- Breach notification timeline and process
214|- The Client's audit rights
215|
216|In the interim, Unite-Group will process any personal data only for the purposes of delivering the services in §3, retain it only as long as required for delivery, and not transfer it outside Australia without the Client's prior written consent.
217|
218|---
219|
220|## 16. Insurance *(v1.2 new)*
221|
222|Unite-Group holds **Professional Indemnity insurance of AUD $1,000,000 minimum** covering claims arising from negligent acts, errors, or omissions in the delivery of the services in §3. A current certificate of currency is available to the Client on request. The Client acknowledges that Unite-Group's PI insurer is the primary responder for covered claims.
223|
224|---
225|
226|## 17. Force Majeure *(v1.2 new)*
227|
228|Neither party is liable for any failure or delay in performance under this SOW caused by circumstances beyond its reasonable control, including but not limited to: pandemic or public health emergency, government action or sanction, platform or hosting provider outage, telecommunications failure, war, civil unrest, natural disaster, or industrial action. The affected party must notify the other in writing within 5 business days of becoming aware of the force majeure event. If the event continues for more than 30 consecutive days, either party may terminate this SOW with 7 days' written notice; in that case, the Client is entitled to a pro-rata refund of the unused portion of the signing deposit per §4.1.
229|
230|---
231|
232|

---

## Signatures

| Party | Name & Title | Signature | Date |
|---|---|---|---|
| **Unite-Group Nexus Pty Ltd** (ABN 95 691 477 844) | Phill McGurk, Director | ________________________ | _______________ |
| **Aberford Holdings Pty Ltd** trading as Carpet Cleaners Warehouse (ABN 94 086 503 317) | Toby Bredhauer, Director | ________________________ | _______________ |

---

*Issued by Unite-Group Nexus Pty Ltd on 2026-06-09. Counter-signed acceptance is the trigger for the Stripe subscription activation described in §4.1.*
