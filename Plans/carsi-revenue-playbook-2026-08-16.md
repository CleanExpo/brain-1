# CARSI Revenue Playbook — 2026-08-16

Every number in this document was verified today against the cited source. Nothing is estimated
without saying so. Research: IICRC market (iicrc.org + provider sites), AU industry (IBISWorld,
associations, regulators), live search data (Semrush, AU database), and the CARSI repo itself.

---

## 1. The three facts that decide the strategy

**Fact 1 — Search cannot fund this business. The niche is too small in AU.**
Semrush (AU database, retrieved today): carsi.com.au has **119 organic keywords and ~8 organic
visits/month**. And the ceiling is low regardless of ranking: "iicrc cec" **10 searches/mo**,
"iicrc courses" 30, "iicrc certification" 170, "cec courses" 260 (partly other industries),
"carpet cleaning course" 50, "cleaning courses online" 70. If CARSI ranked #1 for every term
above, that is still only a few hundred visits a month. **SEO/AEO is hygiene, not the growth
engine. The growth engine has to be sales, partnerships and owned channels.**

**Fact 2 — The product's core promise is currently empty for the IICRC audience.**
`data/seed/cec-approvals.json` — the licence-critical single source of truth — contains
**zero approvals**. No CARSI course may display CEC hours today. Yet CARSI IS verifiably listed
in the IICRC's official online CEC provider directory ("CLEANING AND RESTORATION SCIENCE
INSTITUTE (CARSI)", contact Phill McGurk — iicrccecevents.org). The pipeline exists:
`npx tsx scripts/generate-cec-submission.ts <slug>` → email CECCourse@iicrcnet.org.
**Until submissions go in, the renewal market cannot buy what it needs from CARSI.**

**Fact 3 — The recurring-revenue machine is built but switched OFF.**
The $795/yr membership is fail-closed behind `SUBSCRIPTIONS_ENABLED`. The go-live script's
remaining steps are administrative: create Stripe Prices, run the Test Clock checklist, set DO
env vars, run `verify-go-live-readiness.mjs` to exit 0. The teams tier ("team comparison —
coming soon" on the live pricing page) does not exist yet — and §4 shows teams is where the
money actually is.

---

## 2. The market, verified

**Demand mechanics (IICRC audience).** Certified technicians need **14 CECs every 4 years**
(Master/Inspector: every 2), renew annually (AU examples $60/$70), and are **suspended** if CECs
lapse (iicrc.org/ausfaqs, iicrccecevents.org). Scale: **60,000+ certified technicians and 6,000
Certified Firms in 22 countries** (IICRC press release, Jan 2025). IICRC itself runs US$9.2M/yr
revenue (ProPublica 990, FY2024) and **does not sell courses** — providers do.

**Competitive position.** Globally, CECs are a commodity: free (Encircle) to US$99–199 for the
full 14 (Learn to Restore, Zack Academy). So credits alone cannot carry premium pricing. But in
Australia the alternatives are **instructor-led courses at AU$699–$1,150** (Coach8, Corestone)
— nobody else sells a self-paced AU-produced library. CARSI's $29–$149 self-paced courses are
roughly **5× cheaper than the local substitutes**, and RTI Learning's US$1,099/yr single /
US$192–259/seat/yr team pricing validates the $795 anchor and a per-seat teams tier.

**The AU industry to sell into.** Commercial cleaning: **$20.1bn market, 44,775 businesses,
209,159 workers, average business 4.6 employees** (IBISWorld 2025/26). Disaster restoration AU:
~US$909M (2024) growing ~5.9%/yr (Astute Analytica — private estimate, flagged). Franchise
groups buy training centrally: **Jim's Cleaning 966 franchises, Cleantastic 900+, VIP 600+,
Jani-King 600+, Steamatic 39 locations/190 staff** (Franchise Buyer; ASX/Johns Lyng).

**Named channel vacuums (verified today).**
- **BSCAA** (cleaning contractors' association, 6 state branches): its online course library is
  offline — "currently refreshing our existing online courses and developing new learning
  opportunities." An association with members and no course engine.
- ~~**RIA Australasia**~~ **RETIRED 19/10/2026 (founder: own industry, no RIA reliance) — kept as market context only, not a channel.** (the restorers' body; Suncorp joined Dec 2024 as first AU insurer): runs a
  formal **Education Partner** position with exactly one occupant (RESP-FIT). Precedent exists;
  the slot is effectively open for restoration training.
- **SCA (strata)**: accredited strata managers need **24 CPD points/24 months**, and **external
  providers can be approved** against SCA's quality standards. Water/mould/make-safe modules map
  directly.
- **QLD property CPD is brand new and mandatory** (2 approved sessions/yr from June 2025;
  declarations from June 2026) — but providers must be RTOs or approved industry bodies, so the
  path is **partner with an RTO/REIQ**, not direct. NSW: 7 hrs/yr via approved providers;
  residential PM requirements "being finalised" — the window to lobby is now.
- **Insurer panels**: CHU's Builder & Restoration Panel requires IICRC accreditation of
  restorers — evidence that IICRC status (which CARSI's audience must maintain) is commercially
  enforced in AU.

---

## 3. What's applied vs what's sitting unshipped (repo audit)

| Live today | Built but not switched on |
|---|---|
| Site + catalogue (80 published courses, from $20) | **$795/yr subscription — staged, OFF** |
| Free library, per-course checkout | **Teams tier — absent ("coming soon")** |
| 8 industry landing pages | **CEC hours — registry empty, zero submissions** |
| CCW roadshow assets, vouchers, attendee offers | Google Ads campaign — authored doc only |
| llms.txt / AEO surfaces, licence guards in CI | LinkedIn campaign — authored doc only |
| Thumbnail/voiceover/demo-video pipelines | 10 industry campaign docs — unshipped |
| | Lead magnets — authored, not deployed |
| | association-partnerships.md — no outreach sent |
| | industry-icp-database.json — unused |

The pattern: **the machine is built; the switches are off and the outreach was never sent.**
The system does not need more ideas. It needs its existing ideas shipped.

---

## 4. The maths of "$1,000s per week"

$2,000/week ≈ $104k/yr. Realistic composition, using verified price points:

| Stream | Unit | Units for $2k/wk | Motion |
|---|---|---|---|
| Teams/franchise seats | ~$120/seat/yr (benchmarked $99–149) | **~4 deals of 200 seats** or ~17 deals of 50 seats — recurring | Direct sales to franchise HQs + associations |
| Individual memberships | $795/yr | ~2.5 new/week, compounding to 130 active | Site + email + CEC hook |
| Course sales | $29–149 | ~70/wk at $29 — unrealistic alone | Feeder, not the engine |
| Association white-label | negotiated | 1 BSCAA-style deal can carry $500–1,500/wk | Partnership |

**Conclusion: the path to $1,000s/week is 5–10 B2B relationships plus a compounding membership
base — not consumer search traffic.** Every seat deal is recurring; one Jim's-division deal
exceeds a year of current organic traffic's plausible revenue.

---

## 5. Build queue (in order; each item names its owner)

**This week — founder (agents draft everything; you approve/send/pay):**
1. **CEC submissions** — agents generate packs for the top 10 courses
   (`generate-cec-submission.ts`); you email CECCourse@iicrcnet.org. Unblocks the entire IICRC
   value prop. (Fees/turnaround unpublished — ask in the same email.)
2. **Flip subscriptions** — create Stripe Prices, run Test Clock checklist, set DO env vars,
   `SUBSCRIPTIONS_ENABLED=true` only at go-live script exit 0.
3. **Send the partnership emails** (drafted, attached): BSCAA, SCA. ~~RIA Australasia~~ RETIRED 19/10/2026 — founder: "We are building our own industry and not going to rely on RIA."
4. **Pick one franchise target** (Jim's Cleaning Group first — 966 franchisees) for a pilot
   offer letter; agents draft it next.

**Next 2 weeks — agents (local session, through the licence guards):**
5. **Teams tier**: seat-based pricing page + Stripe products + admin seat management. Benchmark
   $99–149/seat/yr tiered at 10/50/200 seats. This is the single most valuable build.
6. **Employer proof-pack** (already spec'd in PRODUCT_STRATEGY doc §5): transcript + CEC summary
   PDF — the artefact a franchise HQ buys for compliance evidence.
7. **Email capture + renewal-reminder funnel**: free library → email → "your CECs lapse in N
   months" sequence. The renewal deadline is the purchase trigger; own it.
8. **Ship the authored campaigns** at small budget: Google Ads on the exact-intent terms (tiny
   volume but near-zero competition — CPC $0–3), LinkedIn per the authored doc targeting
   franchise/facility management titles from the ICP database.
9. **AU price-anchoring page**: honest comparison vs $699–$1,150 instructor-led alternatives.

**Then:**
10. RTO partnership for QLD property CPD; SCA provider application; NSW PM-CPD lobbying letter.
11. CCW roadshow → CARSI membership conversion offer (assets already exist).
12. NZ locale pass (SCA and franchise groups span AU+NZ; en-NZ gap already flagged).

---

## 6. How far agents can go (the autonomy envelope)

**Agents do end-to-end, no approval needed per item:** drafting all copy/emails/campaign
creative (through `check:iicrc-terminology` + `check:iicrc-compliance` — non-negotiable),
building the teams tier and proof-pack behind the existing verification gate, generating CEC
submission packs, funnel analytics, renewal-reminder sequences, competitor/price monitoring,
weekly revenue reporting.

**Founder-only (agents prepare, you act):** sending anything external (emails, submissions,
ads), spending money (ad budget, Stripe changes), pricing decisions, signing partnerships,
flipping SUBSCRIPTIONS_ENABLED, and any public claim about CEC hours (licence-critical —
fail-closed by design).

**On "Telegram bots competing to find solutions":** honestly — don't. Idea generation is not
the constraint; §3 shows a backlog of authored, unshipped ideas. Competing bots is more planning
machinery of exactly the kind that consumed the last two days. The useful version of the same
instinct is **one** Telegram bot that makes the system report to you: yesterday's revenue,
funnel counts, drafts awaiting your approval, and the day's three founder actions — so you run
the approval loop from your phone in 10 minutes a day. That is in the build queue as item 13,
after the revenue switches are on.

---

## 7. Success metric

One number, weekly: **recurring weekly revenue (RWR)** = (active memberships × $795 + active
seats × seat price) ÷ 52, plus 4-week rolling course sales. Target ladder: $250/wk (first team
deal) → $1,000/wk (teams tier live + 2 deals) → $2,000/wk (4–5 deals + 50 memberships).
Every session handoff reports RWR movement or names the blocker.

---

## Sources (load-bearing)
IICRC renewal/CEC rules: https://iicrc.org/ausfaqs/ · https://iicrc.org/iicrcfaqs/ ·
https://iicrccecevents.org/ — 60k technicians: IICRC S700 press release (Jan 2025) —
IICRC financials: ProPublica 990 (EIN 91-1456643) — CEC provider route:
https://www.restorationindustry.org/training-courses/ria-continuing-education-credits-cec —
Competitors: learntorestore.com, zackacademy.com, greentrainingusa.com, hub.getencircle.com,
rtilearning.com, coach8.com.au, corestonetraining.com.au — AU market: IBISWorld commercial
cleaning (574), Astute Analytica via GlobeNewswire — Associations: bscaa.com,
restorationindustry.org.au, srcp.org.au, issa.com/oceania, strata.community —
CPD: nsw.gov.au CPD pages, qld.gov.au property CPD pages, REIQ — Insurance: chu.com.au panel,
insuranceNEWS (Suncorp/RIA) — Franchises: franchisebuyer.com.au, jims.net, Johns Lyng ASX —
Seat pricing: rtilearning.com, vendr.com/marketplace/go1, ihasco.co.uk, talentlms.com —
Search data: Semrush AU database, retrieved 2026-08-16.
