---
type: implementation-note
updated: 2026-06-09
status: active-7-day-pilot
owner: Margot / Senior Project Manager / Senior Researchers
applies_to:
  - Daily Opportunity Radar
  - Authority Intelligence Engine
  - Synthex
  - Unite-Hub
primary_audience: small-to-medium trade business owners under 100 staff nationally or under AUD $10m/year revenue
approval_gate: no public publishing, Reddit/community replies, client contact, spend, legal claims, production changes, merges or irreversible actions
related:
  - [[authority-intelligence/daily-opportunity-radar-architecture-2026-06-09]]
  - [[authority-intelligence/daily-opportunity-radar-source-registry-2026-06-09]]
  - [[authority-intelligence/smb-trades-owner-target-profile-2026-06-09]]
  - [[exit-thesis]]
---

# Daily Opportunity Radar — 7-Day Pilot Implementation

## What was built

A read-only, script-first Daily Opportunity Radar collector was implemented for the 7-day pilot.

Script:

```text
/Users/phill-mac/.hermes/profiles/empire/scripts/daily_opportunity_radar.py
```

State file:

```text
/Users/phill-mac/.hermes/profiles/empire/state/daily_opportunity_radar_state.json
```

Output folder:

```text
/Users/phill-mac/2nd Brain/2nd Brain/Wiki/authority-intelligence/opportunity-radar/daily/
```

Cron job:

```text
Name: Daily Opportunity Radar — 7-day pilot
Schedule: 0 7 * * *
Repeat: 7 times
Mode: no_agent=true
Script: daily_opportunity_radar.py
Delivery: origin
Next run: 2026-06-10 07:00 AEST
```

## Operating rule

The pilot runs daily, but it is **silent-on-clean**.

Default cron behaviour:

1. fetch registered sources;
2. parse candidate links;
3. score signals against the trade-SMB owner profile;
4. compare candidates against the existing state file;
5. write a 2nd Brain note only when material signals cross the threshold;
6. print a short briefing only when material;
7. print nothing when clean, so no-agent cron produces no Telegram noise.

## Current source set

The pilot uses the v0.1 source registry:

- business.gov.au Events;
- business.gov.au Grants and programs;
- Austrade Events;
- Department of Industry, Science and Resources News;
- ATO Small Business Newsroom;
- Fair Work Ombudsman Newsroom;
- ACCC media;
- Cyber.gov.au alerts and advisories;
- Standards Australia News;
- ABS Statistics;
- RBA Media Releases;
- RBA Statistics;
- Eventbrite Brisbane business events;
- Meetup Brisbane business events.

## Scoring model implemented

Every candidate is scored using:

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

The material threshold is currently:

```text
score >= 15
```

The candidate must also have one of:

- trade-owner fit;
- urgent risk/compliance relevance;
- strong authority value.

## Baseline and verification

Verification completed on 09/06/2026:

```text
python3 -m py_compile daily_opportunity_radar.py -> ok
forced dry run -> generated a draft note and stdout briefing
prime baseline -> fetched 10/14 sources and scored 555 candidates
clean no-agent run -> silent_no_agent_ok
cron registration -> verified in jobs.json
```

Known source limitations from testing:

- ATO currently returned HTTP 403 to direct script fetch.
- Fair Work, DISR and Cyber.gov.au timed out during at least one run.
- This does not break the pilot; the job records fetch errors in material notes, and silent clean runs remain silent.

## Safety boundaries

This implementation is read-only except for writing internal 2nd Brain notes, the state file and cron output state.

It must not:

- publish content;
- reply on Reddit or social platforms;
- contact clients;
- spend money;
- make legal/compliance claims as final advice;
- merge, deploy or change production;
- delete source data;
- treat a machine score as final Senior PM judgement.

## How the Senior PM should use outputs

If the job speaks, the Senior PM reviews the signal and decides whether to create one internal asset:

- white paper evidence row;
- blog brief;
- social post angle;
- Reddit/community observation prompt;
- business-owner checklist;
- compliance evidence row;
- grant/event eligibility worksheet;
- Synthex campaign angle.

Public action still requires high-model/human approval.

## Why this matters for the $2B thesis

This is not a newsfeed. It is the first automated proof that Unite-Group can run an association-style intelligence desk across sectors:

```text
sources -> evidence -> owner lesson -> authority asset -> community signal -> Synthex/Unite-Hub routing
```

That supports the platform narrative, autonomous operations proof, ARR growth through authority and the repeatable sector-replication engine needed for the 30/06/2028 acquisition path.
