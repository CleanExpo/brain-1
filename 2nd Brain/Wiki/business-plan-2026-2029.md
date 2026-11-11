---
type: wiki
updated: 2026-11-03
source: Phill, Cloudroom thread thr_kxffjfkww7, 3 Nov 2026
---

Tracker: Linear UNI-3178. Verbatim working draft v1 as adopted.

Go with full business plan:
Unite-Group Nexus: Business Plan 2026 to 2029
How Unite-Group Nexus Pty Ltd (ABN 95 691 477 844, Brisbane) turns what is already built into cash first, earns real expertise and trust (E-E-A-T) along the way, makes DR and NRPG the leading restoration network in Australia, New Zealand, Japan and South-East Asia, and then copies the Nexus framework into other trades. Working draft v1, prepared Monday 2 Nov 2026, 8:30 PM AEST. Every figure is either cited or marked as an assumption.
On this page
1. Executive summary
2. Vision and mission
3. The Nexus framework
4. Product catalogue
5. Packages and pricing
6. Market and competitors
7. Go-to-market, cash first
8. E-E-A-T plan
9. Operations and the AI bot fleet
10. 12, 24 and 36 month roadmap
11. Financial model
12. Funding: grants and bootstrap
13. Risks
14. Valuation by milestone
15. Open questions for Phill
Sources
Show fewer
How to read this plan
Prices are in Australian dollars and include GST unless a line says "ex GST". Figures with a link come from a source opened while writing this plan. Anything marked "Assumption" is a planning estimate for Phill to confirm or change. DRQ is left out on purpose because it is being wound up. Build status comes from Linear, the Unite-Group code and the live websites as at 2 Nov 2026.
1. Executive summary
Unite-Group Nexus already owns most of what a trade business needs to win and keep work: a website and card system, a CRM, an AI receptionist (Margot), a training school (CARSI), job-reporting software (RestoreAssist), a contractor network (NRPG) and a marketing engine (Synthex). The problem is not a lack of product. It is that too many things are half-switched-on at once, and very little is set up to take money today.
20+
Products and ideas in play
Across 35 Linear projects and 47 code repos
3
Proven earners today
CARSI, DR service work, CCW-CRM ($2,750 a month client)
0
Live card sales recorded
Cards are built, but the order flow broke in production
M3
Base-case break-even
Assumption-led model, Section 11
The plan in one line
Stop building, start charging. For the next 90 days, nothing new gets built unless it unlocks money already waiting. We sell what exists to the people who already know us (CARSI learners, DR and NRPG contractors, CCW customers, expo contacts), and we use every sale to earn proof: reviews, case studies and verified credentials. That proof is the E-E-A-T that later wins Google, AI search, insurers and new countries.
1.
Turn the tills on (weeks 1 to 2): fix card orders in production, make CARSI All-Access ($795 a year) buyable, switch the checked Stripe flows to live, and correct the GST wording on the website.
2.
Sell to warm lists (weeks 2 to 8): a CARSI promotion, a CARSI to RestoreAssist bridge offer, five supplier spotlight slots on DR and NRPG, and cards plus email signatures for every contractor and supplier we already talk to.
3.
Open the NRPG founding 50 (months 2 to 6): a paid membership with pay-per-lead jobs, Margot answering the phone, and RestoreAssist as the reporting standard.
4.
Package the rest (months 3 to 12): $9.99 and $19.99 tools as the cheap front door, Starter at $99 a month, then Local Growth, Website + Found and Lead Machine for owners who want it done for them.
5.
Scale and copy (years 2 to 3): take NRPG and CARSI to New Zealand first, enter Japan and South-East Asia through partners, and license the Nexus framework to a second and third trade.
In the base case (Section 11), monthly revenue reaches about $41k at month 12, $125k at month 24 and $260k at month 36 (ex GST, assumption-led). On cited SaaS valuation ranges, that points to a business worth roughly $1m to $3m in year one, rising to about $8m to $22m by year three if the numbers are hit. Phill's $2 billion target for the trade association (ATIA) stays a long-range goal; this plan is the honest first step towards it.
2. Vision and mission
Vision
Every trade business, in every country we serve, can be found, trusted, booked and paid through one system that it owns.
Mission
Give small trade businesses the same tools, training and trust signals as the big operators, at prices a one-person business can afford, starting with restoration.
Beachhead
Disaster recovery and restoration in Australia, through DR (disasterrecovery.com.au) and the NRPG contractor network (nrpg.business).
Region goal
Number one restoration network in Australia, then New Zealand, Japan and South-East Asia.
Scale goal
Copy the proven Nexus framework (lead, site, CRM, payments, growth) into other trades and services, one industry at a time.
Brand rule
Unite-Group is the umbrella and the CRM. Its public copy stays trade-neutral and leaves out restoration examples. NRPG and DR carry restoration. CARSI provides IICRC-approved CEC hours on approved courses and never claims to issue IICRC certification.
Face and voice
Margot is the face and voice across every brand (HeyGen avatar, ElevenLabs voice). Plain English, no hype.
Values the plan holds to: honest prices with GST shown, no invented results, customers own their data, every claim has proof behind it, and nothing ships to a customer that has not passed its own checks.
3. The Nexus framework
The Nexus framework is the repeatable engine behind every brand. A business plugs into five layers. Once it works for restoration, the same layers can be pointed at a new industry by changing the content, the standards and the supplier list, not the code.
1. Lead
2. Site
Website Creator, Living Business
Card, email signatures, wiki pages
3. CRM
Unite-Group CRM, CCW-CRM for
larger firms, RestoreAssist for job
records
4. Payments
Stripe checkout, subscriptions, lead
fees, comp codes
5. Growth
proof and reviews bring the next lead

| Layer    | What the customer gets                                                                  | Built today                                                                                                                            | Gap to close                                                                                                      |
| -------- | --------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Lead     | Calls answered by Margot, missed calls texted back, jobs routed to the right contractor | DR voice and Stripe epic done (DR-706); DR Twilio line in review (DR-967); NRPG claim flow phases 0 to 3 shipped                       | Voice consent rules (SYN-1377 stays off until approved); AU-compliant SMS (RA-6953)                               |
| Site     | A fast site and card that show price at zero clicks and capture leads                   | Card order and delivery built; /signatures live; site generator merged; Website System stages 1 and 2 in progress (UNI-3172, UNI-3173) | Card migrations missing in production; provisioning (UNI-3143) and client control panel (UNI-3141/3142) not built |
| CRM      | One inbox for every enquiry, with follow-up                                             | Unite-Group CRM; CCW-CRM paying client; RestoreAssist in production                                                                    | One login across brands is not in place yet                                                                       |
| Payments | Pay online, monthly or once                                                             | Stripe flows across CARSI, RA, cards                                                                                                   | Live webhook unverified; CARSI All-Access not buyable (GP-625); NRPG Stripe owner-gated (DR-901, DR-937)          |
| Growth   | Content, search, reviews and training that build trust                                  | Synthex (internal), CARSI 80 courses, Trade Hall live on DR and NRPG (DR-953)                                                          | Synthex has no billing; growth modules need founder prices (UNI-3140)                                             |

The same flow runs inside the Nexus Concierge pattern already in the specs: intent, intake, case, consent, provider match, handoff, follow-up, outcome, credit to the source, then nurture. That is what makes the National Job Supplier idea (Section 4) possible without a new build.
4. Product catalogue
Every offering found in the code, Linear, Drive, the wiki and the live sites, with an honest build status. "Cost to finish" is cash outside existing tools and subscriptions. Most finishing work is bot and founder time, so most cash costs are near zero; where they are not, it says so.

| Offering                                | Problem it solves                                                                   | Who buys                                                                        | Price (GST incl)                                                                                                                            | Build status         | Cost to finish                                                                                                                                             | Revenue model                                                       | Main risk                                                                              |
| --------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Small business tools, $9.99 and $19.99  | Sole traders want one or two cheap tools, not a $99 plan                            | Sole traders and micro firms in any trade                                       | $9.99 a month (Solo) and $19.99 a month (Pro). Assumption                                                                                   | Idea stage           | Low. Bundles pieces already built (signature, card page, review link, enquiry form, visibility check). Assumption: about $0 cash, 2 to 4 weeks of bot time | Monthly subscription; the front door to Starter                     | Low price means high churn; support cost must stay near zero                           |
| Living Business Card                    | Paper cards get lost; most digital cards hide the price and the lead                | Owners and staff of any small business                                          | $249 ready-made, $449 made for you, $199 each extra business or staff card                                                                  | Live, sales unproven | Near $0: apply missing production migrations and verify the live webhook                                                                                   | One-off, plus a renewal price after 12 months (undecided, UNI-3050) | Order flow broke in production; zero sales so far; no NFC or wallet pass yet           |
| Email signatures                        | Inconsistent, unprofessional email footers                                          | Card buyers and their staff                                                     | $22 each (Phill's rule: GST incl; site says plus GST)                                                                                       | Live, sales unproven | $0                                                                                                                                                         | One-off per signature (confirm one-off vs monthly)                  | Small ticket; value is the upsell                                                      |
| Starter plan                            | No time to market the business                                                      | Owners who want help, not software                                              | $99 a month (site says plus GST; needs fixing)                                                                                              | Live, sales unproven | $0 to switch on; fulfilment is AI and template led                                                                                                         | Monthly subscription                                                | Delivery must be mostly automated to keep margin                                       |
| Website Creator (Website System)        | A website that wins jobs, built from the Google Business Profile in days            | Trades that have no site or an old one                                          | Inside Website + Found: about $2,745 setup and $547 a month (from $2,495 + $497 ex GST)                                                     | Partly built         | Bot time on UNI-3141 to UNI-3144 and UNI-3167/3168. Cash: domain and hosting per client, passed through                                                    | Setup fee plus monthly                                              | Too big a build; finish stages 1 and 2 for BRII (client 1) before anything else        |
| CRM                                     | Leads lost in phones and inboxes                                                    | Every package customer; larger suppliers on CCW-CRM                             | Included in Starter and above; CCW-CRM about $2,750 a month for an enterprise client                                                        | Live                 | $0 for the included CRM; ERP clones need engineer time                                                                                                     | Included value; enterprise retainers                                | Key-person risk on the one engineer                                                    |
| Margot AI receptionist and Twilio line  | Missed calls are missed jobs                                                        | Trades that work on the tools all day                                           | Proposed $199 a month plus fair-use minutes. Assumption, benchmarked to Relay $199 and TradieRelay $399 + GST                               | Partly built         | Twilio number and minutes plus voice minutes, passed through. Assumption: under $40 a month per client at low volume; measure in pilot                     | Monthly subscription plus usage                                     | Call recording and consent law; voice must stay off until consent rules are signed off |
| RestoreAssist                           | Slow, inconsistent damage reports that insurers push back on                        | Restoration contractors                                                         | $99 a month for 50 reports; packs $20, $50, $100; nine add-ons at $11 a month; 15-day free trial                                            | Live, sales unproven | $0; finish gating of paid-only report types                                                                                                                | Subscription, packs, add-ons                                        | Paid subscriber count not verified; competition from riivet and job software           |
| DR and NRPG contractor network          | Homeowners and insurers need a vetted contractor fast; contractors need steady jobs | Restoration contractors (members) and suppliers (sponsors)                      | Proposed member $219 a month plus $165 per exclusive lead (from $199 and $150 ex GST, Model A). Supplier spotlight $250 to $500 per 30 days | Partly built         | $0 build cash; legal sign-off on the contractor agreement (DR-891) may cost. Assumption: $1,500 to $3,000                                                  | Membership, lead fees, sponsorships                                 | Lead volume must be real before charging; unfair contract terms law applies            |
| Trade Online Training (CARSI)           | Technicians cannot leave site for a classroom day                                   | Technicians, new starters, employers                                            | Free library; courses from $20; All-Access $795 a year                                                                                      | Live                 | $0; fix the All-Access checkout (GP-625)                                                                                                                   | Course sales, annual pass, team plans                               | Must never blur the IICRC line                                                         |
| Trade Hall (online expo)                | Expos are expensive and short; suppliers need year-round reach                      | Equipment and chemical suppliers, podcasters                                    | Booth $495 a month, podcaster $99, VIP $11 (all plus GST under the current setting)                                                         | Partly built         | $0 build cash; release blockers to clear                                                                                                                   | Monthly booth fees; later commission                                | No paying exhibitor yet; virtual expos have failed before (Hopin)                      |
| Trade Learning Game (Restoration World) | Training is dull and hard to remember                                               | Training buyers, employers, CARSI learners                                      | Proposed CARSI add-on or team licence. Assumption                                                                                           | Partly built         | Bot time; game art may cost later                                                                                                                          | Licence through CARSI; sponsorship                                  | Slow to earn; recommend pausing until cash flows                                       |
| Wiki (trade knowledge wiki)             | Owners cannot find plain, trusted answers; AI search needs trusted sources          | Everyone (free); members get deeper guides                                      | Free public; member depth inside NRPG and CARSI                                                                                             | Partly built         | $0; publish from Phill's existing wiki with review                                                                                                         | Indirect: traffic, trust, leads                                     | Quality control; one wrong claim hurts trust                                           |
| National Job Supplier                   | Jobs from insurers, builders and property managers need a single national supplier  | Insurers, builders, strata and property managers (buyers); NRPG members (doers) | Per-job fee or margin. Assumption: 10% to 15% coordination fee                                                                              | Idea stage           | $0 new build: reuse the NRPG lead network and Concierge flow                                                                                               | Coordination fee per job                                            | Needs insurer and builder panel access; service-level promises                         |
| National Trade Group (ATIA)             | Small trades have no strong voice, no group buying, no shared standards             | Trade businesses in six verticals                                               | Phill's model: dues $799 a firm a year; certification $1,500 a practitioner a year                                                          | Idea stage           | $0 build; legal and governance time                                                                                                                        | Dues, certification, group buying, events                           | Big promise; start with NRPG founding 50 only                                          |
| Synthex (marketing engine)              | Owners have no time to post or write                                                | Internal only (founder rule, confirmed 3 Nov 2026)                              | Not sold                                                                                                                                    | Partly built         | $0 to use internally; Meta approval needed for some features                                                                                               | None, internal                                                      | Platform rules from social networks                                                    |
| Free AI visibility audit                | Owners do not know why they are not found                                           | Every prospect                                                                  | Free                                                                                                                                        | Partly built         | $0                                                                                                                                                         | Lead magnet into tools and packages                                 | Must be accurate                                                                       |
| Reviews and reputation                  | Too few reviews                                                                     | Every customer                                                                  | Inside the $19.99 tools and above                                                                                                           | Partly built         | $0                                                                                                                                                         | Bundled                                                             | Review rules (no gating or incentives)                                                 |
| Quote and booking follow-up             | Quotes go cold                                                                      | Trades that quote                                                               | Inside Starter and above                                                                                                                    | Idea stage           | Bot time                                                                                                                                                   | Bundled                                                             | Spam Act consent                                                                       |
| Supplier spotlight                      | Suppliers want to reach contractors                                                 | Suppliers                                                                       | $250 to $500 per 30 days (5 founding slots)                                                                                                 | Partly built         | $0                                                                                                                                                         | Sponsorship                                                         | Must deliver real reach                                                                |
| CARSI Costing Course                    | Contractors under-price jobs                                                        | Owners and estimators                                                           | $495 + GST                                                                                                                                  | Idea stage           | Course writing time                                                                                                                                        | One-off                                                             | Must cite real costing standards                                                       |
| Restoration AI Skill Pack               | Contractors do not know how to use AI safely                                        | AU and NZ restoration firms                                                     | To be set                                                                                                                                   | Partly built         | $0                                                                                                                                                         | One-off                                                             | Fast-moving topic                                                                      |

Idea-stage items had no matching Linear issue or code under those names. They are mapped to the closest existing assets: Learning Game to Restoration World and the Trade Hall games; National Trade Group to ATIA; National Job Supplier to the NRPG lead network and Concierge flow; the $9.99 and $19.99 tools to modules in the Niche Agentic Products spec (Revenue, Experience and Operations families).
5. Packages and pricing
One simple ladder, so every customer can start small and step up. Each step adds more done-for-you work. All prices include GST. Where the website or code shows ex GST, the GST-inclusive figure is shown and a rounded price is proposed for Phill to approve.

| Step | Package          | What is inside                                                                   | Price (GST incl)                                                                 | Who it is for                       |
| ---- | ---------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ----------------------------------- |
| 1    | Nexus Tools Solo | Email signature, card-lite page, review link, monthly visibility check           | $9.99 a month (assumption)                                                       | Sole traders testing the water      |
| 2    | Nexus Tools Pro  | Solo plus enquiry form, CRM inbox, missed-call text-back, AI reply drafts        | $19.99 a month (assumption)                                                      | Micro firms with a phone that rings |
| 3    | Starter          | Marketing run by Unite-Group with Margot as the face, CRM, monthly content       | $99 a month                                                                      | Owners who want help                |
| 4    | Local Growth     | Google profile, reviews, local search, monthly report                            | $495 setup + $397 a month ex GST (= $544.50 + $436.70). Proposed $549 + $439     | Local service businesses            |
| 5    | Website + Found  | Website Creator build, hosting, search and AI visibility, CRM                    | $2,495 + $497 a month ex GST (= $2,744.50 + $546.70). Proposed $2,749 + $549     | Firms with no site or an old one    |
| 6    | Lead Machine     | Everything above plus Margot reception, quote follow-up, content and ads support | $3,995 + $995 a month ex GST (= $4,394.50 + $1,094.50). Proposed $4,399 + $1,099 | Firms ready to grow                 |

One-off add-ons for any step: Living Business Card ($249 ready-made, $449 made for you, $199 per extra card) and email signatures ($22 each).

| Industry bundle            | Tier                      | What is inside                                                                                        | Price (GST incl)                                                                                                 |
| -------------------------- | ------------------------- | ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| NRPG Contractor            | Associate                 | Directory listing, CARSI free library, member price on cards, Trade Hall visitor pass                 | Free (feeds the funnel)                                                                                          |
| NRPG Contractor            | Member                    | Verified listing, exclusive leads at $165 each, RestoreAssist required, member badge, monthly reports | $219 a month + leads (from $199 + $150 ex GST, Model A)                                                          |
| NRPG Contractor            | Territory                 | Protected postcode area, priority leads at a lower fee, Margot reception                              | $649 a month + $132 per lead (from $590 + $120 ex GST, Model C)                                                  |
| Restoration Pro bundle     | One price                 | NRPG Member + RestoreAssist + CARSI All-Access + Living Card                                          | Proposed $399 a month on a 12-month term. Assumption; separate parts would cost about $384 a month plus the card |
| Supplier                   | Spotlight                 | Featured on DR and NRPG for 30 days                                                                   | $250 to $500 per 30 days                                                                                         |
| Supplier                   | Exhibitor                 | Trade Hall booth + spotlight + CRM                                                                    | Booth $495 a month plus GST today; proposed $549 GST incl                                                        |
| Supplier                   | Enterprise                | CCW-CRM style system built for the supplier                                                           | From $2,750 a month                                                                                              |
| Industry licence (year 2+) | Association or franchisor | The whole Nexus framework rebadged for a new trade                                                    | Assumption: $15,000 setup + $2,200 a month + per-member fee                                                      |

Pricing fixes needed before selling
The live pricing page says Starter is "$99 a month, plus GST" and signatures are "$22 each, plus GST". Phill's rule is that prices include GST. Either change the wording (and accept $9 less per Starter sale after GST), or change Phill's rule for those two items. Trade Hall booth prices are also set "plus tax", and the /grow packages are ex GST. One rule across all brands is simpler and fairer to buyers.
6. Market and competitors

| Market fact                               | Figure                                                                                       | Source                              |
| ----------------------------------------- | -------------------------------------------------------------------------------------------- | ----------------------------------- |
| Businesses in Australia (June 2025)       | 2,729,648, of which 994,178 employ staff                                                     | ABS Counts of Australian Businesses |
| Construction businesses in Australia      | 462,939 (17% of all); 278,687 non-employing; 146,758 with 1 to 4 staff; 89,296 in Queensland | ABS, via Master Builders Q3 2025    |
| Australian SMEs with no online presence   | 39%                                                                                          | MYOB Business Monitor 2025          |
| New Zealand enterprises (Feb 2025)        | 617,330; 97.2% have fewer than 20 staff                                                      | Stats NZ                            |
| Japan SMEs                                | 3.365 million, 99.7% of firms (2021 census)                                                  | Japan SME Agency                    |
| South-East Asia                           | More than 70 million MSMEs, over 97% of firms                                                | ADB and ASEAN                       |
| Insured extreme-weather losses, Australia | A$4.8bn in 2025, up from A$585m in 2024                                                      | Insurance Council of Australia      |
| Australian disaster restoration market    | About US$898m, forecast US$1.33bn to US$1.48bn by 2033 (vendor estimate, treat with care)    | Astute Analytica via GlobeNewswire  |
| Restoration sector deal                   | Johns Lyng Group taken private at A$1.3bn enterprise value (Oct 2025)                        | ASX announcement                    |

Sizing for this plan (assumption): the first serviceable market is Australian trade and service businesses with 0 to 19 staff, which is well over 400,000 firms in construction alone. The base case needs about 2,800 paying accounts by month 36, which is under 1% of Australian construction businesses. That is the right size of ask for a small team with no ad budget.

| Competitor        | What they sell                                      | Price (as published)                                               | Where we win                                                       | Where they win                           |
| ----------------- | --------------------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------ | ---------------------------------------- |
| ServiceM8         | Job management for trades                           | $0, $29, $79, $149, $349 a month incl GST                          | Lead capture, card, website and training in one; restoration depth | Mature, huge install base, app ecosystem |
| Tradify           | Job management                                      | $48 to $62 per user a month ex GST; Instant Website $19 a month    | No per-user tax on small teams; AI reception                       | Brand trust, integrations                |
| riivet            | AI back office for restoration (US, now serving AU) | US$99 per seat a month, 5-seat minimum, $2,500 onboarding          | Local, cheaper entry, training and network attached                | Funded, focused product                  |
| Relay (Leva)      | AI receptionist                                     | $199 a month plus $15 per booked job, capped at $199               | Margot sits inside CRM, card and network                           | Simple single product                    |
| TradieRelay       | AI receptionist for trades                          | From $399 a month + GST                                            | Lower price inside bundles                                         | Specialist                               |
| hipages           | Leads for trades                                    | $139 to $649 a month + GST, credit based, 12-month renewals        | Exclusive leads, no credit maze, member training                   | Huge consumer brand and traffic          |
| Airtasker         | Task marketplace                                    | Tasker fee 12.5% to 20%                                            | Vetted, insured, trained contractors for insurance work            | Volume and brand                         |
| Wix / Squarespace | DIY website builders                                | Wix $21 to $55 a month; Squarespace A$17 to A$109 a month (annual) | Done for you, built from the Google profile, with leads and CRM    | Cheap and familiar                       |
| HubSpot           | CRM and marketing                                   | Starter about A$31 a seat a month ex GST                           | Made for trades, no setup project                                  | Depth and integrations                   |
| Blinq             | Digital business cards                              | Premium $9.99 a month; Business $4.99 to $6.99 per card a month    | One-off price, lead capture included, made-for-you design          | NFC, wallet, self-edit, analytics        |
| WiseStamp         | Email signatures                                    | Pro+ $9 a month; Basic $19 a month + $1 per user                   | One-off $22 with the card                                          | Self-serve editor                        |

What the benchmarks say
Vertical SaaS that adds payments and more products grows faster: multi-product companies show a median net revenue retention of 110% against 105% for single-product ones, and payments add about $4.2k of annual revenue per customer (Stripe and Tidemark 2025 benchmark). Small-business software loses customers fast, typically 3% to 7% a month. That is why this plan bundles, pushes annual terms, and builds payments into every package.
7. Go-to-market, cash first
Rules: no new spend, no paid ads, nothing new built unless it unlocks money already waiting. Phill's time goes on approvals, conversations and demos. Bots do the rest.
1
Weeks 1 to 2: turn the tills on
Apply the missing card migrations in production and test a real $249 order end to end. Make CARSI All-Access buyable (GP-625). Verify the live Stripe webhook. Fix GST wording. Send the CCW invoice on time. Founder approvals needed: each live switch.
2
Weeks 2 to 4: sell to warm lists
CARSI promotion to the existing learner list with a RestoreAssist bridge offer. Offer the five founding supplier spotlight slots (DR-942) to 20 known suppliers. Offer cards and signatures to every contractor and supplier already in contact.
3
November 2026: Melbourne tradeshow pilot
Use the Living Card on the stand (UNI-2986): tap or scan, see the price, buy. Every contact goes into the CRM with consent.
4
Months 2 to 6: NRPG founding 50
Open paid membership once lead volume is proven. Homeowners lodge jobs free. Margot answers the DR line. RestoreAssist is the reporting standard for members.
5
Months 3 to 6: the front door
Launch Nexus Tools Solo and Pro at $9.99 and $19.99, fed by the free AI visibility audit. Every tools customer is invited to Starter after 60 days.
6
Months 4 to 12: done-for-you packages
Finish Website System stages 1 and 2 for BRII, then sell Website + Found and Local Growth. Setup fees fund each build.
7
Month 6 onward: Trade Hall paid booths
Only after one outside supplier pays and renews. Until then, booths are free trials that prove reach.

| Channel                                | Cost                 | Who it reaches                    | First offer                                        |
| -------------------------------------- | -------------------- | --------------------------------- | -------------------------------------------------- |
| CARSI learner list and site            | $0                   | Technicians and owners            | Course promotion, All-Access, RestoreAssist bridge |
| DR and NRPG sites, Margot on the phone | $0                   | Homeowners, contractors, insurers | Free job lodgement; contractor membership          |
| CCW and supplier relationships         | $0                   | Carpet cleaners and suppliers     | Spotlight, booth trial, cards                      |
| Synthex content and Margot videos      | $0 extra             | Owners on social media            | Free visibility audit                              |
| Expos and Business Growth Days         | Existing budget only | Owners in person                  | Living Card on the spot                            |
| Referrals                              | Credit, not cash     | Customer networks                 | One month free per paying referral (assumption)    |

8. E-E-A-T plan
E-E-A-T stands for Experience, Expertise, Authoritativeness and Trust. Google uses it to judge content quality, and AI search tools lean on the same signals. It also happens to be exactly what insurers, members and investors look for. Every sale should leave proof behind.

| Signal            | What we already have                                                     | What we add                                                                                                             | Proof it leaves                                              | When           |
| ----------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | -------------- |
| Experience        | Years of real restoration jobs through DR; CARSI running for years       | Job case studies (with permission) written from RestoreAssist reports; before and after photos; Margot explainer videos | Dated, named case studies on DR and NRPG                     | From month 1   |
| Expertise         | 80 published CARSI courses; IICRC-approved CEC hours on approved courses | Named authors and reviewers on every wiki page; course outlines cited to standards                                      | Author pages, verified credentials (schema.org) for learners | Months 1 to 6  |
| Authoritativeness | NRPG network, Trade Hall, CCW Business Growth Days                       | Public trade wiki; industry calendar; speaking at expos; association partnerships                                       | Links and mentions from industry bodies and media            | Months 3 to 18 |
| Trust             | Clear AUD pricing pages (RestoreAssist publishes a full cost ledger)     | ABN on every site, one GST rule, plain terms, privacy and consent records, neutral review invites                       | Reviews on Google and product pages; no hidden fees          | Weeks 1 to 4   |

Publish the wiki as the hub: short, plain answers to real owner questions, each reviewed by a named expert and linked to a CARSI course or a DR job.
Keep llms.txt and structured data current on every brand so AI assistants quote us correctly.
Ask every paying customer for a review through a neutral invite, never a filtered one.
Never claim results we cannot show. Restoration claims always cite the standard; CARSI never claims to certify.
9. Operations and the AI bot fleet
The business runs as one founder, one engineer and a fleet of AI bots across three computers, with founder approval on anything that spends money, sends under Phill's name or changes live code.

| Part                                        | Role                                                                    | Today                                                  |
| ------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------ |
| Phill (founder)                             | Decisions, approvals, sales conversations, demos, partner relationships | The bottleneck only for spending and hard code changes |
| Rana (engineer)                             | CCW-CRM and enterprise builds                                           | Single point of failure for ERP work                   |
| Margot                                      | Face and voice of every brand: reception, videos, site assistant        | Live on the Mac mini (Telegram, ElevenLabs voice)      |
| Build bots                                  | Code, test and release through gated pipelines                          | Across Mac mini, MacBook and PC                        |
| Orchestration (Pi-Dev-Ops, Mission Control) | Queue, watch and report work                                            | Running; one task in flight at a time                  |
| Synthex                                     | Content and social engine                                               | Internal use, no billing                               |
| Grok Bot                                    | Research, plans, inbox and admin                                        | Live                                                   |

Operating rule for the next 90 days
No more than three builds in flight, all tied to money. Each must have a named customer waiting. Everything else is parked in Linear with a reason.
First hires, paid from revenue only (assumption): a part-time customer success person at about month 9, then a sales and partnerships lead at about month 13 in the base case.
10. 12, 24 and 36 month roadmap

| Window          | Focus                                      | Milestones (base case)                                                                                                                | Country                          |
| --------------- | ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| Months 0 to 3   | Turn on the tills                          | First live card sales; CARSI All-Access buyable; 5 spotlight slots offered; CCW renewed; GST rule fixed                               | Australia                        |
| Months 3 to 12  | NRPG founding 50 and the package ladder    | 30 NRPG members; 40 RestoreAssist subscribers; 200 tools subscribers; 8 growth clients; about $41k a month revenue; RDTI claim lodged | Australia                        |
| Months 12 to 24 | Scale what works, enter NZ                 | 100 NRPG members; 150 RestoreAssist; 700 tools; 1 industry licence; Margot reception at 60 clients; about $125k a month               | Australia and New Zealand        |
| Months 24 to 36 | Second and third industry, Asia by partner | 200 NRPG members; 350 RestoreAssist; 1,500 tools; 2 industry licences; Japan and South-East Asia partner pilots; about $260k a month  | AU, NZ, Japan and SE Asia pilots |

Japan and South-East Asia are entered through local partners (an established restoration firm, distributor or association), not by building a local team. Training and reporting content needs translation and local standards review first. EMDG export grants become realistic once an eligible entity has two years of trading history (Section 12).
11. Financial model
Assumption-led model
Xero could not be read, so current costs and revenue are not verified. Customer counts are net active customers after churn. Revenue is ex GST. Restoration service work billed by Disaster Recovery Pty Ltd is left out. Phill should replace the assumptions with real numbers before this goes to investors.
Base
Conservative
Ambitious
$850k
$0k
$425k
M1
M7
M13
M19
M25
M36
Base break-even, M3
Base break-even, M3
M12 base $41k
M12 base $41k
M36 base $260k
M36 base $260k
Monthly recurring and usage revenue (ex GST, $ thousands) across 36 months. Base is the main line.

| Measure                                                    | Conservative          | Base                  | Ambitious              |
| ---------------------------------------------------------- | --------------------- | --------------------- | ---------------------- |
| Revenue a month at M12                                     | $16.8k                | $46.9k                | $95.5k                 |
| Recurring revenue (ARR) at M12                             | $0.18m                | $0.49m                | $1.01m                 |
| ARR at M24                                                 | $0.47m                | $1.51m                | $4.26m                 |
| ARR at M36                                                 | $0.94m                | $3.12m                | $9.96m                 |
| Break-even month                                           | M10                   | M3                    | M1                     |
| Lowest cumulative cash position                            | -$28k                 | -$3k                  | $0                     |
| Monthly fixed costs (M1 to 6, M7 to 12, Y2, Y3)            | $9k, $11k, $18k, $28k | $9k, $14k, $35k, $70k | $9k, $20k, $60k, $140k |
| Paying accounts at M36 (excluding sponsors and enterprise) | 895                   | 2,800                 | 8,320                  |

NRPG membership and leads
RestoreAssist
Starter and growth packages
Tools $9.99 and $19.99
Margot reception
CARSI All-Access
Trade Hall and sponsors
Enterprise CRM and licences
$0k
$300k
$150k
M12
M24
M36
Base case monthly recurring revenue by line ($ thousands, ex GST). One-off revenue (cards, signatures, courses, setup fees) adds $6k to $18k a month on top.

| Assumption          | Value used                                                                 | Why                                                 |
| ------------------- | -------------------------------------------------------------------------- | --------------------------------------------------- |
| Tools average price | $12.72 ex GST (60% Solo, 40% Pro)                                          | Proposed prices                                     |
| Starter             | $90 ex GST                                                                 | $99 GST incl                                        |
| Growth packages     | $450 a month and $1,200 setup average ex GST                               | Weighted to Local Growth                            |
| RestoreAssist       | $110 a month ex GST including add-ons                                      | $99 plan plus about one add-on                      |
| NRPG                | $199 membership + lead spend of $150 / $225 / $450 a month                 | Model A; needs 1 to 3 real leads per member a month |
| Margot reception    | $181 ex GST                                                                | Proposed $199 GST incl                              |
| Cost of delivery    | 10% to 40% by line (40% for done-for-you, 35% for voice, 15% for software) | Assumption                                          |
| Payment fees        | 2% of revenue                                                              | Assumption, check Stripe statement                  |
| Churn               | Built into net counts; plan for 3% to 5% a month                           | SMB SaaS benchmark 3% to 7%                         |

12. Funding: grants and bootstrap

| Source                                      | What it gives                                                                                                             | Fit for us                                                                                                                                                         | Next step                                                                              |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------- |
| R&D Tax Incentive (RDTI)                    | 43.5% refundable offset for companies under $20m turnover; $20k minimum spend                                             | Strong for the AI and platform work in Unite-Group Nexus (from 1 Oct 2025). Exclude client work such as CCW. Overseas contractor work may need an Overseas Finding | Keep dated build records; register FY2025-26 activities by 30 Apr 2027 with an adviser |
| Export Market Development Grant (EMDG)      | Tier 1 about $20k to $30k a year, matched                                                                                 | Needs two years of trading and $100k to $20m turnover; Round 5 not open                                                                                            | Revisit about Oct 2027 for Unite-Group Nexus, or use an older group entity if eligible |
| Queensland Leveraging AI microcredential    | Free course                                                                                                               | Good for Phill and staff; adds E-E-A-T                                                                                                                             | Apply now                                                                              |
| Queensland small business grants            | Security grant $1.5k to $20k (50% co-contribution, to 23 Apr 2027); Construction Business Advancement Grant $5k (opening) | Fit for DR and NRPG members more than for the platform                                                                                                             | Tell members; apply where the group qualifies                                          |
| Queensland AI adoption programs             | Current rounds target manufacturing and tourism                                                                           | Not a fit today; watch for a general round                                                                                                                         | Watch list                                                                             |
| Instant asset write-off                     | Deduct eligible assets under $20k                                                                                         | Computers and kit                                                                                                                                                  | Talk to the accountant                                                                 |
| Cloud credits (e.g. Microsoft for Startups) | Hosting and AI credits                                                                                                    | Cuts running costs                                                                                                                                                 | Apply                                                                                  |

Bootstrap levers, in order: annual plans paid upfront, founding-member pricing paid upfront, setup fees that fund each website build, supplier sponsorships, enterprise retainers like CCW, and an ATO payment plan if needed. Outside equity is optional, not required, in the base case; it only makes sense for the ambitious case (Asia and a sales team).
13. Risks

| Risk                                                                        | Likelihood | Impact | What we do                                                                                            |
| --------------------------------------------------------------------------- | ---------: | -----: | ----------------------------------------------------------------------------------------------------- |
| Too many builds at once; founder overload                                   |       High |   High | Three money-linked builds at most; pause the game, ATIA expansion and new industries until cash flows |
| Revenue and costs not verified                                              |       High |   High | Connect Xero and live Stripe reporting; report cash received, not pipeline                            |
| Payments broken in production                                               |     Medium |   High | Test real orders end to end before any promotion                                                      |
| Entity and billing mix (cards billed through CARSI Stripe under DR Pty Ltd) |       High | Medium | Bill each product from the right entity; agree with the accountant                                    |
| Lead network promises more jobs than exist                                  |     Medium |   High | Charge per lead delivered; membership only after volume is proven; follow unfair contract terms law   |
| Compliance: calls, SMS, consent, ACL                                        |     Medium |   High | Voice stays off until consent rules are approved; AU-compliant SMS; clear terms                       |
| Training claims (IICRC line)                                                |        Low |   High | CEC hours only on approved courses; never claim certification                                         |
| Security exposure (e.g. client pages without login)                         |     Medium |   High | Close UNI-2735 and the open client page before selling more websites                                  |
| Small-business churn                                                        |       High | Medium | Bundles, annual terms, onboarding by Margot                                                           |
| Well-funded competitors entering (riivet, hipages)                          |     Medium | Medium | Win on network, training and local trust, not features                                                |
| Weather drives restoration demand up and down                               |       High | Medium | Subscriptions and training smooth the gaps between events                                             |
| Key person (Phill, Rana)                                                    |     Medium |   High | Write runbooks; second engineer once revenue allows                                                   |

14. Valuation by milestone
Small private software companies are usually valued as a multiple of annual recurring revenue (ARR). SaaS Capital estimated 4.8 times ARR for bootstrapped private B2B SaaS companies (January 2025). Advisers quote about 4 to 5 times for typical private companies, 7 to 9 times for the best and 2 to 3 times for weaker ones. Phill's wiki notes Australian and New Zealand ranges of 4 to 5.5 times at $0.5m to $1m ARR. Lead fees and done-for-you services usually attract a lower multiple than pure software, so the low end is the safer read for us.

| Milestone (base case)  |    ARR | Weak (2.5x) | Typical (4.5x) | Strong (7x) |
| ---------------------- | -----: | ----------: | -------------: | ----------: |
| Month 12               | $0.49m |       $1.2m |          $2.2m |       $3.4m |
| Month 24               | $1.51m |       $3.8m |          $6.8m |      $10.5m |
| Month 36               | $3.12m |       $7.8m |         $14.0m |      $21.8m |
| Month 36, conservative | $0.94m |       $2.3m |          $4.2m |       $6.6m |
| Month 36, ambitious    | $9.96m |      $24.9m |         $44.8m |      $69.7m |

About the $2 billion goal
Phill's ATIA master plan targets $200m ARR and a $2bn value by June 2028. That needs about 20 times the ambitious case in this plan. Treat it as the long-range direction, not a forecast. The way to earn the right to chase it is to hit the month 12 and month 24 milestones above with verified numbers.
15. Open questions for Phill
1.
GST: should Starter ($99) and signatures ($22) be GST-inclusive as you said? The site and code currently say plus GST. Same question for Trade Hall booths ($495 plus tax) and the /grow packages (ex GST).
2.
Are the $9.99 and $19.99 tools monthly subscriptions, and are you happy with the Solo and Pro contents proposed in Section 5?
3.
Email signatures at $22: one-off per person, or monthly?
4.
What renewal price should the Living Card carry after 12 months (UNI-3050)?
5.
By 'the Wiki', do you mean a public trade knowledge wiki (as planned here), your own ideas wiki, or both?
6.
National Job Supplier: is the buyer insurers, builders and property managers sending jobs to NRPG members (as planned here), or a labour-hire or job-board idea?
7.
National Trade Group: is this ATIA, or a separate group? Which verticals go first after restoration?
8.
Which NRPG pricing model do you choose: A (membership plus per lead), B (tiers) or C (territory)?
9.
Which entity should bill each product (Unite-Group Nexus, Disaster Recovery Pty Ltd, CARSI)?
10.
What are the real monthly running costs and current monthly revenue, so the model can replace its assumptions? Can Xero be connected read-only?
11.
Margot reception price: $199 a month, or a different number?
12.
Is outside investment wanted at all, or bootstrap only?
13.
Which partner should we approach first for New Zealand, Japan and South-East Asia?
14.
Can the Trade Learning Game and ATIA expansion be paused until monthly revenue passes an agreed level (suggest $40k)?
15.
Who signs off the contractor agreement and the voice consent rules, and by when?
Sources
ABS: Counts of Australian Businesses, Jul 2021 to Jun 2025
abs.gov.au
Stats NZ: Business demography, Feb 2025
stats.govt.nz
Japan SME Agency: number of SMEs
chusho.meti.go.jp
ADB: over 71 million MSMEs in Southeast Asia
seads.adb.org
MYOB Business Monitor 2025
myob.com
Insurance Council: 2025 extreme weather costs $4.8bn
insurancecouncil.com.au
Australia disaster restoration market (Astute Analytica)
globenewswire.com
Johns Lyng Group scheme: A$1.3bn enterprise value
asx.com.au
ServiceM8 pricing
servicem8.com
Tradify pricing
tradifyhq.com
riivet: what it is and pricing
riivet.ai
Relay AI receptionist
levasolutions.com.au
TradieRelay
tradierelay.com.au
hipages membership costs
hipages.com.au
Airtasker service fee
airtasker.com
Wix plans
wix.com
Squarespace pricing
squarespace.com
HubSpot pricing in Australia
smescout.com.au
Blinq pricing
blinq.me
WiseStamp pricing
wisestamp.com
Stripe and Tidemark: Vertical and SMB SaaS Benchmark 2025
stripe.com
SMB SaaS churn benchmarks
revmine.ai
SaaS Capital: private SaaS valuations 2025
saas-capital.com
SaaS multiples guide
l40.com
ATO: R&D tax incentive offset rates
ato.gov.au
Austrade: EMDG Tier 1 eligibility
austrade.gov.au
Microcredential: Leveraging AI (QLD)
business.gov.au
RestoreAssist pricing
restoreassist.app
CARSI
carsi.com.au
Unite-Group pricing
unite-group.in
Internal evidence: Linear (teams UNI, RA, GP, SYN, DR; 35 projects), the Unite-Group code (public-pricing.ts, grow/packages.ts, grow/living-card.ts at commit bc41d34f), the Niche Agentic Products Build Spec v2.0 (Drive), Phill's wiki (master plan v3, Trade Hall growth strategy, businesses overview), and the Ecosystem Map, Funding Hunt and NRPG Lead Network canvases.
