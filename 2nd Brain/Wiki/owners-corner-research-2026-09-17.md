---
type: research
status: active
updated: 2026-09-17
business: carsi
owner: CARSI / Unite Group
research_date: 2026-09-17
human_approval_required: launch, invitations, charging, pricing, public copy, legal/privacy policy, external claims
related:
  - "[[nrpg-owners-forum-program]]"
  - "[[nrpg-owners-forum-session-outlines]]"
  - "[[authority-intelligence/smb-trades-owner-target-profile-2026-06-09]]"
  - "[[18-owners-corner]]"
---

# Owners Corner (CARSI) — research and the ten items, 17/09/2026

> Evidence grades: **Established** (two independent sources or one primary), **Single-sourced**,
> **Contested**, **Unestablished**. Findings about a moving target expire; re-check before any
> public claim. This page authorises nothing: no invitations, charging, pricing or public copy.

## Decisions already made by Phill (17/09/2026)

- Owners Corner lives in **CARSI**.
- It is a **separate owner add-on** with its own entitlement (key `owners_corner`, because `owner`
  already means team owner in CARSI). It sits on top of the yearly membership and is not bundled
  into it.
- Item 1 is framed as **clarity and planning, never "mental health"** in any copy. NASBO and crisis
  lines are always one tap away.
- Item 1 phase 1 context is **CARSI-only**. Gmail and Calendar are phase 2, behind explicit consent,
  read by a component with no memory-write tools.
- **First slice (2 weeks) = owner tier + "Connect your AI" (Sign in with OpenRouter and paste-a-key,
  encrypted server-side) + Running the Business + Getting Paid.**
- The **Owners Playground** is the AI space inside Owners Corner: one agent as project manager, coach
  and assistant, running on the **owner's own AI key**. AI-only coaching, no human coach. It
  generates practice from reviewed lessons only, never new legal, tax or pay rules.
- The Round Table adopts the NRPG Owners Forum design unchanged, plus measurement.
- The Playground cannot ship without five controls: crisis interrupt, warranted disagreement,
  session caps, no training on entries, delete-everything.
- **Price: $99 a month on top of the CARSI yearly membership, first month free to set up and
  start.** The owner also pays their own AI credits. GST treatment is open for the accountant.
- The partner seat is deferred. Full transcript: [[Grills/18-owners-corner]].

## Research findings (research date 17/09/2026)

### Idea 1 — the clarity space (mental health)

**The need is real and the gap just widened.** Established: Treasury 2022 survey found 22% of small
business owners had a doctor-diagnosed mental ill-health condition, 33% in construction; 58% would not
go to a GP or counsellor; 52% would seek help if anonymous. Everymind's Ahead for Business, the only
free digital small-business wellbeing tool, **closed June 2026** (funding ended). Beyond Blue's
NewAccess for Small Business Owners (NASBO) survives to 30/06/2027: free, 6 sessions of low-intensity
CBT, 76% clinically significant improvement.
Sources: treasury.gov.au p2022-345571; asbfeo.gov.au; everymind.org.au; beyondblue.org.au media release 11/02/2026.

**Self-serve alone under-performs.** Single-sourced RCT (Martin et al., JOEM 2020, n=297): self-help
materials alone produced no significant distress reduction; adding a human touchpoint did.

**Journaling evidence is weaker than the popular story.** Contested: Frattaroli 2006 meta-analysis
r=.075 (small); Mogk 2006 RCT-only: no significant psychological effect; writing raises distress
short-term. The defensible claim is the *planning and clarity* half, not "journaling improves mental
health".

**The regulatory line (this decides the product's framing).** Established, TGA guidance 03/02/2026:
software whose *intended purpose* is to screen, monitor or treat a mental-health condition is a
medical device. Escape routes: (a) "record or track without analysis" is not a device; (b) a Digital
Mental Health Tool is excluded only if it follows a recognised Australian clinical guideline and
displays that guideline in-product. **Intended purpose is what the marketing says**, so the word
"mental health" in copy is the regulatory trigger. OAIC: an AI inferring emotional state is a fresh
collection of *sensitive information* requiring consent; APP 1 automated-decision disclosure duty
starts **10/12/2026**. US state law (Illinois, New York, Utah) now defines the norm: a product that
*remembers past conversations* is presumed a "companion AI" and must carry a clinician-reviewed crisis
protocol, hard interrupt to crisis lines, and periodic re-disclosure that it is AI.
Sources: tga.gov.au DMHT conditional-exclusion guidance; oaic.gov.au AI guidance (upd. 17/01/2025); ILGA Public Act 104-0054; Manatt tracker 09/04/2026.

**Personal-context agents leak and can be poisoned.** Established: Agent CI Bench (arXiv 2606.23189,
June 2026): 12 of 15 frontier agents leaked private data on more than half of email/calendar
scenarios, average 67.9%. MemGhost (CSA, July 2026): one crafted inbound email plants durable false
memories, 87.5% success. Mitigation: any reader of untrusted inbound content (email) must have no
memory-write tools. Meta Muse (launched 08/09/2026) is the reference architecture and says plainly
prompt injection is unsolved.

**Sycophancy is the core product risk.** Established: Cheng et al., Science 2026 (n=2,405): AI
affirmed users 49% more than humans; one interaction lowered willingness to repair conflict; warmer
tuning raises sycophancy most when the user is vulnerable; the more context the agent has, the worse
it gets. Single-sourced: "Benevolent Gravity" (AI & Society, 29/08/2026) links 12 deaths since 2023 to
conversational AI, several with safety filters working, and names tone-reading plus persistent memory
as the enabling features.

**Comparators.** Rosebud (US$12.99/mo, memory paywalled), Mindsera (US$14.99/mo), Day One Gold
(US$74.99/yr adds AI). None read the owner's tasks, email or calendar. All published criticism of them
is competitor-authored.

**Design consequences for Owners Corner:** frame as *business clarity and planning*, never as a
mental-health product; a visible route to NASBO and crisis lines (Lifeline 13 11 14, Beyond Blue 1300
22 4636, 000) is the differentiator, not a competitor; no warmth tuning, build warranted disagreement
in; consent for any inferred emotional state; no training on entries; session caps; email/calendar
ingestion is read-only via a component with no memory-write tools, or not at all in phase 1.

### Idea 4 — AI training for owners

Established: Australian SME AI adoption plateaued at 43–44% (National AI Centre pulse, Dec 2025 to
Feb 2026); 65% of non-adopters cite distrust; 19% don't know how to start. NAB (n=700, Q1 2026): the
single strongest confidence-builder is **seeing a working example from a business like theirs (32%)**,
ahead of training (18%) and peer learning (15%); only 7% would look to their bank or adviser;
construction and manufacturing are the least AI-ready. MYOB (n=1,019, Feb–Mar 2026): 72% have no plan
to offer AI training, 62% feel unprepared.

The generic course is about to be free everywhere: ASBAS Digital Solutions Round 3 ($25m, restarted
01/07/2026, "AI" is a named priority, 5 hours of coaching for $110); NAB + National AI Centre program
(21/08/2026); NSW $37m fee-free Small Business Advisory with AI focus (full rollout Feb 2027).
**Defensible position: trade-specific worked examples (restoration, cleaning, plumbing, electrical) plus
the "what never to paste" privacy module.** Generic "AI 101" is a no-go.
Sources: ai.gov.au SME AI Pulse; nab.com.au "Beyond the hype" (21/08/2026); MYOB SMEs and the AI Advantage 2026; business.gov.au ASBAS Round 3; SmartCompany 28/08/2026.

### Not established (idea 1 and 4)
No Australian regulator action on wellbeing-AI claims found; no Lifeline or Beyond Blue partner
referral programme found (worth a direct approach); no Australian survey on preferred AI-training
delivery format; Ahead for Business closure corroborated only by Everymind itself.

### Idea 2 — becoming / running a business owner

**The compliance stack an AU trade owner must carry (established):** ABN/ASIC, GST at $75k, BAS,
PAYG, STP Phase 2, **Payday Super from 01/07/2026**, TPAR by 28 August, state payroll tax; modern
awards, NES, information statements, payslips, 7-year records, Small Business Fair Dismissal Code;
WHS primary duty, **mandatory consultation duty**, psychosocial-risk regulations (NSW WHS Reg 2025
requires the hierarchy of controls for psychosocial hazards), SWMS, high-risk licences; state trade
licensing (QBCC etc.), insurances, ACL guarantees, unfair contract terms, privacy.
Sources: ato.gov.au (upd. 04/09/2026); smallbusiness.fairwork.gov.au self-audit; Safe Work Australia codes (consultation, Feb 2022; psychosocial, 2022); safework.nsw.gov.au 09/11/2025.

**Toolbox talks are one accepted way to discharge the consultation duty, not a duty in themselves**
(Safe Work Australia consultation code). The teachable thing is "prove you consulted", which is a
better module than "run a toolbox talk".

**Everything on offer is entry-shaped.** Self-Employment Assistance (ex-NEIS) is gated to new or
at-risk businesses of 4 or fewer staff; Cert IV BSB40320 is written for new ventures; Master Builders
Qld and HIA sell one-day licence units (BSBESB402, $450 or $50 with CSQ funding). **Nothing is a
continuing curriculum for a trading business of 5 to 100 staff, and nothing rehearses the behaviour.**
Master Builders Qld sells a **$75 partner/spouse seat**, an Australian trade precedent that the admin
partner is a real learner.

### Idea 3 — connection

Already shaped in the vault (see Context). New evidence since July: **no 2025–26 Australian evidence
that peer forums produce measurable business outcomes**; Vistage's "2.2x growth" is vendor
self-report (do not repeat). Action-learning studies show gains in trust, self-awareness and reflective
practice, not implemented change (contested). The single most common non-forum feature across
Vistage, TAB and CEO University is **monthly 1:1 coaching with the facilitator**; the only product
that makes members *measure* something between meetings is CEO University's quarterly Culture Pulse
(eNPS, turnover, psychological safety). Price anchors: TAB $5–12k, EO $3–7k, Vistage $10–17k a year.
**Design consequence:** build the measurement in (one commitment checked next session, a quarterly
pulse) so Owners Corner owns evidence its comparators lack.

### What owners say they need (ranked, 2025–26 surveys)

1. **Getting paid.** ServiceTitan 2026 AU State of the Trades (n>1,000): **57% name billing and
   accounts receivable their number one pain, up 37 points in a year**. Xero: 22.9 days to be paid, 6
   days late, **$15,257 a year** cost per small business; 41% have payments more than 14 days overdue.
2. **Admin time.** OpenAI-commissioned AU SMB survey (Sep 2026, n>1,000): 62% say quoting, invoicing
   and scheduling eat more of the week than the work; 45% of construction respondents lost work to
   slow response; 70% have had no AI instruction; 74% of adopters save at least an hour a week.
3. **Margin and pricing.** ServiceTitan 2025: 75% still price time-and-materials; net margin 6–10%.
4. **Compliance fear.** ASBFEO: payment disputes are 37.6% of new cases (Sep qtr 2025); 21% of SMBs
   spend $5–20k a year on compliance; 2026 "white tape" review of paperwork imposed by big customers.
5. **Succession.** MYOB (Aug 2025): only 24% have a succession plan; 48% of Boomer owners exit
   within 1–5 years. William Buck (03/08/2026): **the 50% CGT discount ends 01/07/2027**; 6–12
   months to become sale-ready. Trade licences are largely non-transferable.
6. **Apprentices.** NCVER: 40.2% four-year trade completion; 60% of leavers go in year one;
   Apprenticeship Support Australia 2026 (n=12,376): top withdrawal reason is an unsupportive boss
   (16%), pay is fourth (9%); 47% of apprentices in 2–10 staff firms are the only one.
7. **Owner mental health in construction.** 21-year coronial study: male construction worker suicide
   25.7 per 100k against 14.3 for other employed males.

Caveats: trade-software vendor surveys (ServiceTitan, Tradify, hipages, Thryv) are marketing research,
graded established only by convergence with Xero and ASBFEO; MYOB figures reached via press release,
verify before publishing.

### Estate plumbing (verified by repo sweep)

- **"Owners Corner" is used nowhere** in any repo or the vault. The name is free.
- **The personal-context agent already exists, single-tenant.** `~/Pi-Dev-Ops/swarm/pilot/`:
  `sources/gmail_source.py`, `linear_source.py`, `margot_source.py`, `wiki_source.py`,
  `canonicaliser.py`, `memory.py` (Supabase per-tenant memory, RLS via `set_app_tenant`),
  `suggester.py`, `composer.py`, `digest.py`; calendar webhook `app/server/routes/webhooks.py`;
  `swarm/wiki_query.py`. Built for tenant `phill`. Multi-tenanting it is the work, not inventing it.
- **Forum prototype code exists.** `CleanExpo/DR-Sandbox` branch `feat/nrpg-livekit-phase0`:
  `forum/contracts.ts`, `state-machine.ts`, `policy.ts`, `livekit/tokens.ts`, smoke test passing with 6
  participants plus Margot audio, transcript-free. Vault decision: do not build on Zoom, use an owned
  LiveKit room (`Wiki/nrpg-owners-forum-platform-market-scan.md`). Unbuilt: room governance, media
  bridge, live orchestration, runtime safety enforcement (`Wiki/nrpg-owners-forum-forward-plan.md`).
- **Owner-training precedent to copy:** `~/CARSI/docs/courses/whs-fundamentals-restoration/` (full
  Australian WHS course, "educational, not legal advice" disclaimer per module) plus drafted business
  courses in `data/CARSI_Marketing_Business_6_Courses.docx` and `data/CARSI_WHS_Compliance_Courses.docx`.
  Lesson unit spec already written: the "business-owner pathway lesson" format in
  `Wiki/authority-intelligence/daily-opportunity-radar-architecture-2026-06-09.md`.
- **Toolbox meetings already shipped** in CARSI (drip cron, `LmsNotification` with `dedupe_key`,
  settings UI, spec `docs/specs/2026-07-02-notifications-drip-recert-scope.md`).
- **Knowledge Desk** (`Outcomes/2026-07-10-nrpg-industry-knowledge-desk.md`) has eight feeds including
  "practical SME AI", which is the AI-training pillar's content source.
- **Closest existing wellbeing surface:** Disaster-Recovery contractor onboarding
  `src/components/contractor/onboarding/step5/MentalHealthSection.tsx`. A private wellbeing journal
  is the only genuinely greenfield component.
- No `OWNER` role exists in any schema; CARSI `LmsRole`/`LmsUserRole` makes adding one trivial, and
  `LmsTeam` already models "a business with staff".

## The ten items

Phill's four, strengthened, then six new ones. Each names the pain it answers, the evidence, and what
in the estate it reuses. Numbers 1 to 4 keep Phill's order.

| # | Item | What it does for the owner | Why (evidence) | Reuses |
|---|---|---|---|---|
| 1 | **The Clear Head** (was "Mental Health") | A private place to write or talk it out. Margot already knows the owner's goals, commitments, courses and past entries, so she does not start from scratch. She turns the mess into a written page, a one-screen visual (priority map or week plan), and a next step. Always shows the door to NASBO and crisis lines. | 22% of owners have a diagnosed condition, 33% in construction; Ahead for Business closed June 2026, so the digital gap is open; self-serve alone under-performs, so pair it with the Round Table and a monthly check-in. Framed as **business clarity and planning**, never as mental health (TGA line). | Margot chat + conversation store, `LmsLessonNote` pattern, Pi-Dev-Ops pilot memory/suggester/composer (multi-tenanted), notifications |
| 2 | **Running the Business** (was "Becoming a business owner") | A continuing pathway, not a one-off licence unit: legal and structure, tax and BAS and Payday Super, awards and pay, WHS and "prove you consulted" (toolbox talks reframed), insurance and evidence, ACL and contracts, media and reputation. Each lesson ends in a checklist, script or template the owner uses that week. | Nothing on the market serves a trading business of 5 to 100 staff; every offer is entry-shaped. | CARSI course engine, `LmsLearningPathway`, WHS course precedent in `docs/courses/whs-fundamentals-restoration/`, drafted business-course docx, toolbox drip cron |
| 3 | **The Owners Round Table** (was "Connection") | The NRPG Owners Forum design adopted under the Owners Corner name: 5 to 10 screened owners, 10 months, 60-minute Margot-run round tables, one commitment per session checked next session, ACCC red list enforced, Phill interrupt-only. | Already shaped, judged 88/100, LiveKit prototype passing. New: build the measurement in, because no comparator can prove outcomes. | Vault forum pages, session template, DR-Sandbox LiveKit Phase 0 code, `LmsTeam` for cohorts |
| 4 | **AI for the Admin Hour** (was "AI Training") | Trade-specific worked examples only: quoting, follow-up, invoicing, scheduling, toolbox notes, customer replies. One bounded use case first, then the "what never to paste" privacy module and an AI policy template. | 32% say a working example from a business like theirs is the top confidence builder; 70% have had no instruction; generic "AI 101" is about to be free from ASBAS, NAB and NSW, so generic is a no-go. | CARSI course engine, Knowledge Desk "practical SME AI" feed, Margot as the in-lesson practice partner |
| 5 | **Getting Paid** | A quote-to-cash system: terms, deposits, progress claims, reminder scripts, dispute path, Payday Super cash planning. Members track days-to-paid. | The number one trade pain in 2026 (57%); $15k a year lost per business. | Course engine + a per-member metric row (feeds item 9) |
| 6 | **Own Your Numbers** | Pricing for margin as an individual exercise: job costing, break-even, labour rate build-up, the time-and-materials trap. Never a group pricing discussion. | 75% still price time-and-materials; net margin 6 to 10%. ACCC red list applies. | Course engine, Margot worksheet tool, item 9 |
| 7 | **Keeping Your Apprentice** | The first 90 days as the owner's job: onboarding, the month-2 danger point, supervisor habits, wellbeing signals. Cross-business apprentice pod as a Round Table task. | Top withdrawal reason is the boss (16%), not pay; 60% of leavers go in year one; 47% are the only apprentice in the firm. | Course engine, `LmsTeam`, Round Table format |
| 8 | **Exit-Ready** | Build a business that sells without you: systems over reputation, licence transfer realities, 6 to 12 month sale-ready plan, family handover track. Capstone of item 2. | Only 24% have a plan; 48% of Boomer owners exit in 1 to 5 years; **CGT discount ends 01/07/2027**, a dated deadline no competitor is using. | Course engine, pathway capstone |
| 9 | **Benchmark Pulse** | Quarterly anonymised metrics: quote win rate, days-to-paid, gross margin band, staff turnover, owner hours, eNPS. Each member sees their trend against the de-identified cohort band. | Solves the "forums can't prove outcomes" hole; Tradify already publishes AU trade benchmarks; CEO University's Culture Pulse is the precedent. Aggregated bands only, never firm-level, to stay inside the ACCC line. | New small model; notifications; Margot reads it into item 1 context |
| 10 | **Tender and Evidence Pack** | A living pack of licences, insurances, SWMS, policies and training records, exportable for tenders and insurer panels. | 21% spend $5 to 20k a year on compliance; ASBFEO's 2026 white-tape review targets exactly this paperwork. | `LmsTeam` records, credentials pages, `dashboard/team/records` |

Cross-cutting option, not a pillar: the **$75 partner seat** (Master Builders Qld precedent).

Items dropped from the candidate list and why: member directory / referral network (vendor claims
only, no evidence, and BNI-shaped which the forum design excludes); chapter socials (retention aid,
not a product).


## Source register (all read 17/09/2026 via Exa)

**Owner mental health and the regulatory line**
- Treasury small business owner mental health survey (2022): https://treasury.gov.au/sites/default/files/2022-12/p2022-345571.pdf
- ASBFEO on owner stress: https://asbfeo.gov.au/media-centre/media-releases/stress-running-business-doesnt-vanish-closing-time
- Everymind / icare small business white paper: http://s3-ap-southeast-2.amazonaws.com/everymind/assets/Uploads/PDF/Small-business/SmallBusinessWhitepaperFINAL.PDF
- Ahead for Business closure (Everymind only, not corroborated): https://everymind.org.au/institute/our-experience/ahead-for-business
- NASBO extended to 30/06/2027: https://www.beyondblue.org.au/about/media/media-releases/renewed-federal-government-support-strengthens-mental-health-assistance-for-small-business-owners
- Martin et al. 2020 RCT, JOEM: https://doi.org/10.1097/jom.0000000000001882
- TGA digital mental health tool conditional exclusion (03/02/2026): https://www.tga.gov.au/resources/guidance/understanding-digital-mental-health-tool-software-conditional-exclusion
- TGA DMHT overview: https://www.tga.gov.au/products/medical-devices/software-and-artificial-intelligence-ai/overview/types-software-based-medical-devices/digital-mental-health-tools-dmhts
- OAIC guidance on commercial AI products: https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products
- OAIC automated decision-making issues paper: https://www.oaic.gov.au/__data/assets/pdf_file/0027/263925/ADM-Issues-Paper.pdf
- Illinois Public Act 104-0054: https://ilga.gov/ftp/Public%20Acts/104/104-0054.htm
- US state AI mental-health law guide (30/07/2026): https://qz.com/state-laws-restricting-ai-mental-health-care-guide-072826
- Manatt Health AI policy tracker (09/04/2026): https://www.manatt.com/insights/newsletters/health-highlights/manatt-health-health-ai-policy-tracker
- Frattaroli 2006 meta-analysis: https://bpb-us-e2.wpmucdn.com/faculty.sites.uci.edu/dist/c/602/files/2019/08/Frattaroli-psych-bulletin-2006.pdf
- Mogk 2006 RCT review: https://pmc.ncbi.nlm.nih.gov/articles/PMC2736499/

**Personal-context agents, sycophancy and harm**
- Agent CI Bench (arXiv 2606.23189): https://arxiv.org/html/2606.23189v1
- MemGhost memory poisoning (CSA, 23/07/2026): https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/07/CSA_research_note_memghost_agent_memory_poisoning_20260723-csa-styled.pdf
- Meta Muse architecture (09/09/2026): https://packetnebula.com/articles/meta-muse-personal-agent-secure-vm-pricing/
- Cheng et al., Science 2026: https://www.science.org/doi/10.1126/science.aec8352
- "Benevolent Gravity", AI & Society (29/08/2026, single-sourced): https://link.springer.com/article/10.1007/s00146-026-03340-y
- Journaling-app pricing (competitor-authored, treat as indicative): https://architectapp.ai/vs/rosebud · https://mindsera.com/articles/best-journaling-apps-in-2026-12-tested-and-compared

**AI training**
- National AI Centre SME AI pulse: https://www.ai.gov.au/news-and-insights/blog/ai-adoption-insights-december-2025-february-2026
- NAB "Beyond the hype": https://www.nab.com.au/content/dam/nab/documents/news/beyond-the-hype-what-smes-want-from-ai.pdf
- NAB announcement (21/08/2026): https://www.nab.com.au/news/technology-ai/australian-businesses-want-ai-training-help--not-hype
- MYOB SMEs and the AI Advantage 2026: https://pages.myob.com/hubfs/2026-MO-MYOB-assets/SMEs-and-the-AI-Advantage.pdf
- ASBAS Digital Solutions: https://business.gov.au/expertise-and-advice/digital-solutions-australian-small-business-advisory-services
- ASBAS Round 3 grant: https://business.gov.au/grants-and-programs/australian-small-business-advisory-services-digital-solutions-round-3
- NSW Small Business Advisory (28/08/2026): https://www.smartcompany.com.au/business-advice/business-connect-replacement-small-business-advisory/

**Running the business, pains, succession, apprentices**
- ServiceTitan 2026 Australian State of the Trades (vendor research): https://www.servicetitan.com/guides/australian-state-of-the-trades-report-2026
- Xero late payment guide (25/08/2026): https://www.xero.com/au/guides/late-payment-small-business-australia/
- ATO before you start a business: ato.gov.au (updated 04/09/2026)
- Fair Work small business self-audit: smallbusiness.fairwork.gov.au
- Safe Work Australia codes (consultation; psychosocial hazards): safeworkaustralia.gov.au
- SafeWork NSW psychosocial code (09/11/2025): safework.nsw.gov.au
- Self-Employment Assistance: dewr.gov.au
- Cert IV BSB40320: training.gov.au
- Master Builders Qld trade contractor course and partner seat: mbqld.com.au
- HIA courses: hia.com.au
- MYOB succession release (13/08/2025): read via press release and aggregators, verify before publishing
- William Buck FY27 Succession & Exit Outlook (03/08/2026)
- NCVER completion rates; Apprenticeship Support Australia National First Year Experience Survey (Aug 2026)

Bare domains above mean the agent read the page but did not return a deep link. Re-open those before
quoting them in any public copy.
