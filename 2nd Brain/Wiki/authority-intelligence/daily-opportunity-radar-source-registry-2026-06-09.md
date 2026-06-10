---
type: source-registry
updated: 2026-06-09
status: draft-for-pilot
owner: Source Librarian / Senior Researchers
used_by:
  - Daily Opportunity Radar
  - MiniMax Opportunity Classifier
---

# Daily Opportunity Radar — Source Registry v0.1

This registry seeds the 7-day pilot. Sources are read-only. They do not authorise publishing, outreach, spending or claims without review.

| ID | Source | URL | Signal class | Cadence | Default sector route | Notes |
|---|---|---|---|---|---|---|
| GOV-BIZ-EVENTS | business.gov.au Events and training finder | https://business.gov.au/events | SME events / training | daily | cross-sector / Synthex | High business-owner utility; likely high noise, needs filters |
| GOV-BIZ-GRANTS | business.gov.au Grants and programs finder | https://business.gov.au/grants-and-programs | grants / funding | daily | cross-sector / Synthex / CARSI | Strong actionability if matched to owner segment |
| AUSTRADE-EVENTS | Austrade Events | https://www.austrade.gov.au/en/events | export / trade events | weekly | Synthex / cross-sector | Useful for expansion-minded business owners |
| DISR-NEWS | Department of Industry, Science and Resources News | https://www.industry.gov.au/news | policy / AI / science / resources | daily | Synthex / CARSI / cross-sector | Watch for AI, manufacturing, industry grants |
| ATO-SMB | ATO Small Business Newsroom | https://www.ato.gov.au/businesses-and-organisations/small-business-newsroom | tax / BAS / EOFY / super | daily near deadlines, weekly otherwise | CCW / Synthex / cross-sector | High trust, high actionability |
| FAIRWORK-NEWS | Fair Work Ombudsman Newsroom | https://www.fairwork.gov.au/newsroom | payroll / awards / workplace law | daily near changes, weekly otherwise | CARSI / Synthex / cross-sector | High compliance risk; requires review before claims |
| ACCC-NEWS | ACCC News | https://www.accc.gov.au/media | consumer law / scams / product safety | weekly / alert on major issues | CARSI / Synthex / cross-sector | Good authority source; legal/compliance gate |
| CYBER-ALERTS | Cyber.gov.au Alerts and advisories | https://www.cyber.gov.au/about-us/view-all-content/alerts-and-advisories | cyber / scams / business security | daily | Synthex / CARSI / RestoreAssist | High urgency; useful for business-owner protection lessons |
| STANDARDS-NEWS | Standards Australia News | https://www.standards.org.au/news | standards / committees / consultations | weekly | DR / NRPG / CARSI | Strong authority signal; often low frequency |
| ABS-STATS | ABS Statistics | https://www.abs.gov.au/statistics | macro / labour / housing / business indicators | release days / weekly | cross-sector / Synthex | Useful narrative layer for business-owner strategy |
| RBA-MEDIA | RBA Media Releases | https://www.rba.gov.au/media-releases/ | rates / monetary policy | release days | cross-sector / Synthex | Translate to cashflow/business owner implications |
| RBA-STATS | RBA Statistics | https://www.rba.gov.au/statistics/ | finance / economic data | weekly | cross-sector / Synthex | Use only with plain-English caveats |
| EVENTBRITE-BIZ | Eventbrite Australia business events | https://www.eventbrite.com.au/d/australia--sydney/business--events/ | public business events | daily for pilot | Synthex / local community | Needs city filters: Brisbane, Ipswich, Sydney, Melbourne |
| MEETUP-BIZ | Meetup business event search | https://www.meetup.com/find/?keywords=business&source=EVENTS | community / networking / practitioner events | daily for pilot | Synthex / local community | High noise; watch for owner language and event themes |

## First pilot filters

- Geography: Australia, with bias to Ipswich, Brisbane, Queensland and major capitals.
- Audience: small to medium trade business owners under 100 staff nationally OR under AUD $10m/year revenue.
- Sector: Disaster Recovery first, then trade-SME owner opportunities across cleaning, restoration, building, plumbing, electrical, HVAC, pest, roofing, landscaping, supplier/distributor and compliance-sensitive service trades.
- Event window: next 30 days for public events; immediate for cyber/regulatory/tax/payroll/weather alerts.
- Output gate: only score ≥ 15 becomes a daily briefing, and only if the signal has a clear trade-owner action pathway.

## Scoring notes

Prioritise:

1. evidence-backed signals from official sources;
2. events with concrete dates, deadlines or actions;
3. outside-industry events that can help trade business owners succeed;
4. signals that create reusable lessons, checklists, scripts or white paper rows;
5. signals tied to ARR, platform narrative, authority output or autonomous operations.
6. signals that can be explained in under 10 minutes to an owner who is between jobs, quoting, payroll, or site issues.

Suppress:

1. generic networking events with no sector relevance;
2. low-trust scraped claims;
3. duplicate event listings;
4. sources that require paid access or credentials unless already approved;
5. anything that needs legal/compliance review but lacks primary evidence.
