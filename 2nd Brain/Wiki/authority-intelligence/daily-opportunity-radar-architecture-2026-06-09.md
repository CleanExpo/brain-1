---
type: architecture
updated: 2026-07-10
status: proposed-for-implementation
owner: Margot / Senior Project Manager / Senior Researchers
applies_to:
  - Authority Intelligence Engine
  - MiniMax OAuth
  - Synthex
  - Unite-Hub
  - Disaster Recovery
  - NRPG
  - RestoreAssist
  - CARSI
arr_link:
  - authority_engine_output
  - opex_efficiency
  - autonomous_ops
  - platform_narrative
  - qualified_leads
related:
  - [[exit-thesis]]
  - [[operational-priorities-q2-2026]]
  - [[authority-intelligence/minimax-research-packet-harness-2026-06-09]]
  - [[authority-intelligence/minimax-max-plan-agent-routing-2026-06-09]]
  - [[authority-intelligence/source-inventories/2026-06-09-disaster-recovery-authority-engine]]
source_note:
  - [[Sources/Learn anything with the teach skill]]
---

# Daily Opportunity Radar — Event + Outside-Industry Intelligence Architecture

## Primary target audience

```text
Small to medium business owners in trades.
Under 100 staff nationally OR under AUD $10m/year revenue.
Australia-first, nationally scalable.
```

Target profile: [[authority-intelligence/smb-trades-owner-target-profile-2026-06-09]].

This audience lens overrides generic “business owner” language. The radar should translate events into practical actions for trade owners: cashflow, compliance, payroll, grants, staffing, quoting, documentation, marketing, field operations, local trust and owner bottleneck relief.

## Executive judgement

Daily is the right instinct, but only if the system is **daily collection, thresholded reporting**.

A daily job that speaks every day will become noise. A daily job that silently collects, scores and only escalates material opportunities becomes a professional-association operating advantage.

The winning design is:

```text
Daily source scan
  -> script-first change detection
  -> MiniMax extraction only on meaningful deltas
  -> opportunity score
  -> sector routing
  -> business-owner pathway lesson
  -> high-model review for public claims
  -> Synthex / Unite-Hub / 2nd Brain output queue
```

This becomes the **Daily Opportunity Radar**: a cross-sector intelligence desk that watches industry events and adjacent-world events, then converts them into evidence-led actions for business owners.

## Why this fits the $2B thesis

This is not a content calendar. It is an operating system for manufacturing authority.

| Exit lever | How the radar supports it |
|---|---|
| ARR growth | Finds timely reasons for business owners to engage: grants, regulatory changes, deadlines, events, risk alerts, market shifts, tenders, standards updates |
| Platform narrative | Shows Unite-Hub/Synthex/2nd Brain as one intelligence platform, not six disconnected apps |
| CCW proof case | Can turn supplier events, EOFY trade trends, compliance alerts and local networking events into campaigns for CCW without ad spend |
| Autonomous operations | Daily scan + silent-on-clean + evidence ledger proves Pi-CEO swarm can run an association-style research desk |
| Acquisition story | Acquirer sees a repeatable sector replication machine: sources -> evidence -> education -> community -> offers -> pipeline |

## The teach-skill insight

The `Learn anything with the /teach skill` source adds the missing educational layer:

- A good teacher is **stateful**: it remembers the learner, their mission, progress, gaps and preferences.
- It teaches inside the learner's **zone of proximal development**: not too basic, not overwhelming.
- It stores resources, glossary, lessons, cheat sheets and learning records.
- It moves the learner from knowledge -> skills -> wisdom -> community.

For Unite-Group, the learner is not only a person. The learner can be:

- a business owner;
- a contractor;
- a facility manager;
- a loss adjuster;
- a CARSI compliance audience;
- a RestoreAssist operator;
- a Synthex client;
- a sector community.

So the radar should not merely say “there is an event”. It should generate a **business-owner pathway lesson**:

```text
What happened?
Why does it matter to this owner?
What should they do this week?
What should they avoid?
What source proves it?
What template/script/checklist helps them act?
Which community/event should they join next?
```

That is how this becomes a professional-organisation function rather than a newsfeed.

## What counts as an “event”

The system should define events broadly.

| Event class | Examples | Why it matters |
|---|---|---|
| Industry events | trade shows, webinars, standards meetings, association conferences, training days | community presence, speaking opportunities, authority, lead capture |
| Regulatory events | consultations, law changes, compliance deadlines, licensing updates, standards revisions | creates urgent education and compliance content |
| Business-owner events | grants, tax deadlines, payroll changes, EOFY, procurement rounds, awards, tenders | direct pathway-to-success value for SMEs |
| Adjacent-industry events | insurance, construction, property, cyber, finance, weather, economic indicators | gives our sectors richer insight than competitors who only watch their niche |
| Local/regional events | Ipswich, Brisbane, QLD chambers, councils, expos, meetups | converts national trends into local action |
| Community events | Reddit threads, LinkedIn discussion shifts, Meetup/Eventbrite events, practitioner forums | exposes real questions and language before competitors notice |
| Risk events | cyber alerts, scams, floods, severe weather, product recalls, ACCC warnings | lets Unite-Group become the practical responder |
| Market narrative events | RBA, ABS, insurance market data, labour shortages, insolvency trends | turns content into business-owner strategy, not generic posts |

## Researched source surfaces

Initial external source check completed 2026-06-09. These sources resolved successfully and are suitable candidates for watcher design.

| Source | URL | Signal type | Watch method |
|---|---|---|---|
| business.gov.au Events and training finder | `https://business.gov.au/events` | SME events, workshops, government-backed training | daily scrape / query once stable |
| business.gov.au Grants and programs finder | `https://business.gov.au/grants-and-programs` | grants, funding, support programmes | daily scrape with sector filters |
| Austrade Events | `https://www.austrade.gov.au/en/events` | export, trade, international business events | daily/weekly scrape |
| Department of Industry, Science and Resources News | `https://www.industry.gov.au/news` | industry policy, AI, science, resources, manufacturing | daily scrape / feed candidate |
| ATO Small Business Newsroom | `https://www.ato.gov.au/businesses-and-organisations/small-business-newsroom` | tax, BAS, super, small business deadlines | daily scrape near deadline periods |
| Fair Work Ombudsman Newsroom | `https://www.fairwork.gov.au/newsroom` | wages, awards, payroll, employment law | daily/weekly scrape |
| ACCC News | `https://www.accc.gov.au/media` | consumer law, scams, competition, product safety | daily/weekly scrape |
| Cyber.gov.au Alerts and advisories | `https://www.cyber.gov.au/about-us/view-all-content/alerts-and-advisories` | cyber risk, scams, business security alerts | daily scrape; high urgency |
| Standards Australia News | `https://www.standards.org.au/news` | standards updates, committee activity | weekly scrape; daily during known consultations |
| IICRC News / Standards / Events | `https://iicrc.org/` | restoration standards, certification, education and events | first-party weekly watcher; event-expiry validation |
| RIA News / Events | `https://www.restorationindustry.org/` | restoration education, advocacy, research and events | first-party weekly watcher |
| Bureau of Meteorology | `https://www.bom.gov.au/` | severe-weather, wet-season, cyclone, flood, fire-weather and climate outlook signals | authoritative forecast/alert watcher; localise before action |
| Queensland Government disaster alerts | `https://www.qld.gov.au/emergency/dealing-disasters/disaster-alerts` | QLD preparedness and emergency information | seasonal and incident watcher |
| ATO Key dates | `https://www.ato.gov.au/tax-and-super-professionals/for-tax-professionals/prepare-and-lodge/key-dates` | tax/BAS/super/EOFY deadlines | deadline calendar with 90/60/30/7-day windows |
| ABS Statistics | `https://www.abs.gov.au/statistics` | economic indicators, business conditions, housing, labour | release-calendar watcher |
| RBA Media Releases / Statistics | `https://www.rba.gov.au/media-releases/`, `https://www.rba.gov.au/statistics/` | interest rates, finance, macro narrative | release-day watcher |
| Eventbrite Australia business events | `https://www.eventbrite.com.au/d/australia--sydney/business--events/` | public business events, workshops, networking | city/sector searches |
| Meetup business / tech events | `https://www.meetup.com/find/?keywords=business&source=EVENTS` | local and online community events | query-based scrape; high noise filter |

Observed Meetup signals during research included Brisbane/Sydney business networking, strategy, investment and autonomous-workforce events. That confirms this layer can surface both industry-specific and adjacent-opportunity signals.

## Radar scoring model

Every signal should be scored before it gets a model call or a founder-facing output.

```text
Opportunity Score =
  trade_owner_fit
+ relevance_to_sector
+ urgency
+ business_owner_value
+ authority_arbitrage
+ evidence_quality
+ ARR_or_platform_link
+ community_growth_potential
- noise_risk
- approval_risk
```

`trade_owner_fit` is mandatory for this system:

- `+3` = directly affects trade SMB owners under 100 staff nationally or under AUD $10m/year revenue.
- `+2` = affects SME owners broadly and can be translated cleanly to trades.
- `+1` = adjacent insight with a plausible trade-owner lesson.
- `0` = no owner-action pathway.

A signal should not reach the daily briefing unless it has either trade_owner_fit ≥ 2, urgent risk/compliance relevance, or strong authority value for DR/NRPG/RestoreAssist/CARSI/Synthex.

Suggested scale: each positive field 0–3, each risk field 0–3.

| Score | Action |
|---|---|
| 0–6 | Store silently only |
| 7–10 | Add to weekly opportunity register |
| 11–14 | Generate MiniMax opportunity brief |
| 15+ | Escalate to Margot/Senior PM for action decision |

## Daily output shape

The daily cron should be allowed to run every morning, but it should not speak unless there is a material opportunity.

If no material opportunity:

```text
[SILENT]
```

If material opportunity exists:

```markdown
**Daily Opportunity Radar — dd/mm/yyyy**

- **Top signal:** <event/change/deadline>
- **Who it helps:** <business owner segment>
- **Why it matters:** <plain-English implication>
- **Evidence:** <source + date>
- **Action this week:** <one action>
- **Asset to create:** <white paper/blog/social/Reddit/community/lesson/checklist>
- **Approval gate:** <publish/legal/client/community/spend if any>
```

Hard cap: 3–5 signals. Anything more becomes an analyst dump.

## Business-owner pathway lesson template

Each high-score event becomes a micro-lesson, using the teach-skill pattern.

```markdown
---
type: opportunity-lesson
status: draft-for-review
learner_segment: <e.g. restoration contractor, facility manager, SME owner>
event_source: <source URL/title/date>
sector: <DR / NRPG / RestoreAssist / CARSI / CCW / Synthex / cross-sector>
created: <date>
approval_gate: <none / high-model / human / legal / client>
---

# Opportunity Lesson — <event title>

## Mission
What this business owner is trying to achieve.

## Current level
What they likely already understand.

## Zone of proximal development
The next useful concept/action — not everything.

## What happened
Plain-English summary of the event.

## Why it matters
Commercial implication, not generic explanation.

## Action card
1. Do this.
2. Check this.
3. Avoid this.

## Script / checklist / worksheet
Reusable asset that helps the owner act.

## Evidence
Source rows and caveats.

## Community step
Where to ask questions, attend, comment, or contribute.

## Synthex outputs
- Blog angle:
- Social post angle:
- Reddit/community question:
- White paper row:
- CRM segment / campaign trigger:
```

## Sector routing examples

| Signal | DR / NRPG route | RestoreAssist route | CARSI route | Synthex / CCW route |
|---|---|---|---|---|
| Flood / severe weather warning | emergency prep guide, contractor readiness, local service page | field-report checklist, photo evidence tips | compliance/risk recordkeeping | stock/supply timing, customer advisory |
| ATO EOFY reminder | contractor business checklist | app usage/expense record prompt | compliance checklist | EOFY campaign for CCW without ad spend |
| Cyber.gov.au alert | contractor cyber hygiene for claims data | field-report data protection | compliance risk alert | Synthex client advisory / social pack |
| Standards update | inclusion-gap article, training pathway | report template update | compliance framework update | thought-leadership pack |
| Meetup/Eventbrite business event | community observation / partnership candidate | practitioner interview opportunity | expert network candidate | local business owner content / lead list |

## Research council roles

To make this feel like a professional organisation, assign stable desk roles:

| Role | Daily duty |
|---|---|
| Senior PM | decides whether a signal becomes a mandate, lesson, or silent archive |
| Source Librarian | validates URLs, dates, source type and citation quality |
| Industry Analyst | maps signal to sector-specific implications |
| Adjacent Opportunity Analyst | watches outside-industry events for hidden leverage |
| Business Owner Success Coach | turns signal into a teach-style lesson/action card |
| Community Growth Lead | maps forum, Reddit, Eventbrite, Meetup, LinkedIn and association opportunities |
| Synthex Content Strategist | converts approved signals into campaign/asset briefs |
| Risk / Compliance Reviewer | blocks unsafe legal, compliance, client or reputation claims |

## Cron design recommendation

Do not start with one monolithic “daily research job”. Start with three layers.

### Layer 1 — Daily collector, silent by default

- Runs daily.
- Script-first: fetches known pages/searches, hashes content, detects deltas.
- No LLM if no changed source.
- Writes raw deltas locally.
- Responds `[SILENT]` unless a threshold is crossed.

### Layer 2 — MiniMax opportunity classifier

- Runs only when Layer 1 finds deltas.
- Uses `MiniMax-M2.7-highspeed` for classification and scoring.
- Writes `opportunity-radar/YYYY-MM-DD-<slug>.md`.
- Does not publish or contact anyone.

### Layer 3 — Weekly association agenda

- High-model review once per week.
- Converts the best signals into:
  - white paper briefs;
  - blog/social packs;
  - Reddit/community observation plan;
  - event attendance / speaking / partnership opportunities;
  - business-owner lessons;
  - Linear/board mandates where justified.

## MVP implementation path

1. Create a source registry file for `business.gov.au`, ATO, Fair Work, Cyber.gov.au, Standards Australia, ABS/RBA, Eventbrite, Meetup and sector sources.
2. Build a script-first delta collector that stores page hashes and extracted links.
3. Add score rules so only high-value deltas trigger MiniMax.
4. Generate one daily Opportunity Radar markdown note under the 2nd Brain only when score threshold is met.
5. Add weekly high-model review before anything public enters Synthex.
6. After one week, measure: number of signals collected, MiniMax calls triggered, outputs accepted, assets created, founder interruptions avoided.

## Immediate recommendation

Approve a **7-day pilot** with these boundaries:

- Cadence: daily collection at 7:30am AEST.
- Delivery: silent-on-clean; one short briefing only if score ≥ 15.
- Scope: Disaster Recovery + cross-sector business owner events.
- Sources: government, standards, cyber, business events, grants, Meetup/Eventbrite, plus existing DR source inventory.
- Output: one daily note if material, one weekly Senior PM agenda.
- Gates: no public publishing, no Reddit replies, no client contact, no spending, no production changes.

This is the right next move because it turns daily research into an authority flywheel rather than daily noise.
