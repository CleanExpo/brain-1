---
type: outcome
component: nexus-publishing
status: ready-for-human-review
created: 2026-08-13
owners:
  distribution: Synthex
  copy: Nexus Copywriter
  analytics: Synthex Analytics
linear:
  - SYN-1144
  - GP-522
  - RA-7214
---

# Nexus first publishing lane — CARSI sector training + RestoreAssist introduction

## Executive gate

This packet is **ready for human review, not externally published**.

Production evidence on 13/08/2026 shows:

- CARSI LinkedIn has an active connection, but its identity is Phillip McGurk and its scope is `w_member_social`; this does **not** prove CARSI company-page publishing.
- RestoreAssist LinkedIn has the same personal-member identity problem.
- CARSI and RestoreAssist Facebook/Instagram rows are inactive.
- Both YouTube rows have refresh tokens and upload scopes, but their short-lived access tokens had expired and must be refreshed/read back before a new upload.
- There are no queued CARSI/RestoreAssist posts, no platform receipt rows and no ingested platform metric rows in Synthex production.
- Three RestoreAssist YouTube Shorts are independently live and public, but their receipts are not in Synthex:
  - https://youtu.be/7ktJe5ax98c
  - https://youtu.be/3i6O5F1hyyM
  - https://youtu.be/SfkohLuTV1I

**Fail-closed rule:** do not publish a company-page post through a member/personal LinkedIn identity. Do not call any post live until the target platform returns a post ID/URL and the URL is read back.

## Campaign architecture

### CARSI

- Campaign ID: `CARSI_SECTOR_TRAINING_202608`
- Objective: turn sector-specific operational risk into verified course starts and paid enrolments.
- Audiences: mining/resources, hospitals/healthcare, aged care, schools/TAFE/universities, events/venues/hospitality, commercial cleaning/facilities, and carpet-cleaning startups.
- Primary conversion events:
  - `landing_view`
  - `course_view`
  - `enrolment_started`
  - `enrolment_completed`
  - `course_started`
  - `course_completed`
  - `checkout_started`
  - `payment_settled`
- Revenue endpoint: settled payment, not checkout initiation.

### RestoreAssist

- Campaign ID: `RA_FIELD_TO_REPORT_202608`
- Objective: introduce a real Australian restoration workflow and drive qualified 15-day trial starts.
- Audiences: restoration business owners, project managers, assessors, field technicians and office/reporting staff.
- Primary conversion events:
  - `landing_view`
  - `pricing_view`
  - `signup_started`
  - `trial_started`
  - `first_inspection_created`
  - `first_evidence_capture`
  - `first_report_generated`
  - `subscription_started`
  - `payment_settled`

## Channel state and release owner

| Brand | Channel | Current state | Release owner | Release condition |
|---|---|---|---|---|
| CARSI | LinkedIn company page | BLOCKED | Synthex Distribution | Numeric CARSI organisation ID, company-page/admin proof, organisation publishing scope, human approval and company-page receipt |
| CARSI | Facebook | BLOCKED/inactive | Synthex Distribution | Active CARSI Page OAuth, required Page scopes, human approval and receipt |
| CARSI | Instagram | BLOCKED/inactive | Synthex Distribution | Active CARSI professional-account OAuth, content-publish scopes, human approval and receipt |
| CARSI | YouTube | CONNECTION PRESENT, refresh verification required | Synthex Distribution | Refreshed token, CARSI channel identity read-back, rendered video, human approval and upload receipt |
| RestoreAssist | LinkedIn company page | BLOCKED | Synthex Distribution | RestoreAssist company-page identity/admin proof, organisation publishing scope, human approval and receipt |
| RestoreAssist | Facebook | BLOCKED/inactive | Synthex Distribution | Active owned Page OAuth, required Page scopes, human approval and receipt |
| RestoreAssist | Instagram | BLOCKED/inactive | Synthex Distribution | Active owned professional account, content-publish scopes, human approval and receipt |
| RestoreAssist | YouTube | PROVEN HISTORICALLY; refresh verification required | Synthex Distribution | Refreshed token, owned channel read-back, rendered video, human approval and upload receipt |

## CARSI first-release drafts

All drafts use Australian English and avoid unsupported accreditation, certification, customer-outcome, revenue and CEC-hour claims. CARSI credentials are described as CARSI-issued digital credentials, not IICRC certifications.

### CARSI-01 — Healthcare facilities

- Audience: hospital facilities managers, infection-control leads, restoration contractors and cleaning teams.
- Platform: LinkedIn company page first; Facebook variant after Meta connection.
- Source: https://carsi.com.au/courses/introduction-to-drying-health-care-facilities
- Verified offer: free, one-hour, five-module, online/self-paced course with a CARSI-issued digital credential.
- UTM: https://carsi.com.au/courses/introduction-to-drying-health-care-facilities?utm_source=linkedin&utm_medium=organic_social&utm_campaign=carsi_sector_training_202608&utm_content=healthcare_01
- CTA: enrol free.

**Copy**

Water damage inside a healthcare facility is not a standard drying job.

Patient areas, infection-control risks, critical operations and specialised building systems change how the work must be planned and communicated.

CARSI’s free *Introduction to Drying Health Care Facilities* course covers:

- special design considerations;
- healthcare building systems;
- infection-control risks;
- maintaining critical operations; and
- remediation standards.

It is online, self-paced and designed as a one-hour introduction for restoration, cleaning and facility professionals.

Enrol free: [UTM link]

*CARSI issues the completion credential. It is not an IICRC certification.*

- Visual brief: owned real photo of an Australian hospital service corridor or plant-room interface; no patients; documentary treatment; no generated clinical scene.
- Claims restrictions: no patient-safety outcome guarantee; no compliance guarantee; no CEC-hours claim.

### CARSI-02 — Schools, universities and institutional sites

- Audience: school business managers, campus facilities teams, cleaners, maintenance contractors and restoration providers.
- Platform: LinkedIn company page.
- Source: https://carsi.com.au/courses/introduction-to-drying-educational-and-institutional-sites
- Verified offer: free, one-hour, five-module, online/self-paced course with a CARSI-issued digital credential.
- UTM: https://carsi.com.au/courses/introduction-to-drying-educational-and-institutional-sites?utm_source=linkedin&utm_medium=organic_social&utm_campaign=carsi_sector_training_202608&utm_content=education_02
- CTA: enrol free.

**Copy**

A water event in a school or campus can affect far more than classrooms.

Laboratories, shared infrastructure, auditoriums, archives, accessibility needs and campus operations all change the recovery plan.

CARSI’s free *Introduction to Drying Educational and Institutional Sites* course introduces:

- special design features;
- shared infrastructure;
- building-population factors;
- regulatory oversight; and
- practical loss-limitation tactics.

The course is online, self-paced and takes about one hour.

Enrol free: [UTM link]

*CARSI issues the completion credential. It is not an IICRC certification.*

- Visual brief: owned real photo of an empty Australian school corridor, auditorium back-of-house area or facilities plant room; no identifiable children.
- Claims restrictions: no WHS/compliance outcome guarantee; no school approval claim; no CEC-hours claim.

### CARSI-03 — Hotels, venues and event properties

- Audience: hotel engineering teams, venue managers, event-facility operators, cleaning contractors and restorers.
- Platform: LinkedIn company page.
- Source: https://carsi.com.au/courses/introduction-to-drying-hospitality-and-lodging-sites
- Verified offer: free, one-hour, five-module, online/self-paced course with a CARSI-issued digital credential.
- UTM: https://carsi.com.au/courses/introduction-to-drying-hospitality-and-lodging-sites?utm_source=linkedin&utm_medium=organic_social&utm_campaign=carsi_sector_training_202608&utm_content=hospitality_03
- CTA: enrol free.

**Copy**

In hotels and event properties, a water loss affects rooms, bookings, services, contents and reopening decisions at the same time.

CARSI’s free *Introduction to Drying Hospitality and Lodging Sites* course introduces:

- business-operational impacts;
- room and contents considerations;
- structural repair staging;
- reconstructive constraints; and
- remediation clean-up.

It is online, self-paced and designed as a one-hour introduction for facility, cleaning and restoration professionals.

Enrol free: [UTM link]

*CARSI issues the completion credential. It is not an IICRC certification.*

- Visual brief: owned real photo of hotel back-of-house operations, plant room or empty function space; no luxury stock-image treatment.
- Claims restrictions: no revenue-loss figure; no reopening-time promise; no CEC-hours claim.

### CARSI-04 — Commercial cleaning and facilities teams

- Audience: commercial cleaning businesses, facility managers, supervisors and new technicians.
- Platform: LinkedIn company page.
- Source: https://carsi.com.au/courses/introduction-to-basic-carpet-cleaning-and-drying
- Verified offer: $29 AUD one-time payment, lifetime access, 0.5-hour online/self-paced course, team-seat purchase available, CARSI-issued digital credential.
- UTM: https://carsi.com.au/courses/introduction-to-basic-carpet-cleaning-and-drying?utm_source=linkedin&utm_medium=organic_social&utm_campaign=carsi_sector_training_202608&utm_content=commercial_cleaning_04
- CTA: view the course and choose individual or team access.

**Copy**

Carpet maintenance decisions affect appearance, drying time and the risk of secondary damage.

CARSI’s *Introduction to Basic Carpet Cleaning and Drying* gives new technicians and commercial cleaning teams a practical foundation in:

- carpet construction;
- water-damage effects;
- cleaning equipment;
- cleaning products; and
- drying techniques.

The course is online and self-paced, takes about 30 minutes and is available for $29 AUD as a one-time payment with lifetime access. Individual and team purchase options are available.

View the course: [UTM link]

*CARSI issues the completion credential. It is not an IICRC certification.*

- Visual brief: owned real image of a technician performing carpet pre-inspection in a commercial facility; equipment used correctly.
- Claims restrictions: do not repeat the live page’s “CCT-aligned” wording; no certification or CEC claim.

### CARSI-05 — Start a carpet-cleaning business

- Audience: beginners and sole traders considering a carpet-cleaning business.
- Demand signal: verified CARSI enquiry received 12/08/2026 asking where to start learning and building a carpet-cleaning business.
- Platform: LinkedIn company page plus short-form variants after connectors are active.
- Source pathway:
  1. https://carsi.com.au/start-carpet-cleaning-business/no-experience
  2. https://carsi.com.au/courses/cct-commercial-carpet-core
  3. https://carsi.com.au/courses/carpet-cleaning-basics-b66757ce
  4. https://carsi.com.au/start-carpet-cleaning-business/equipment-before-you-buy
- Primary UTM: https://carsi.com.au/start-carpet-cleaning-business/no-experience?utm_source=linkedin&utm_medium=organic_social&utm_campaign=carsi_sector_training_202608&utm_content=start_smart_05
- CTA: follow the education-first pathway.

**Copy**

Thinking about starting a carpet-cleaning business but not sure what to learn—or buy—first?

Start with the work, not the equipment list.

CARSI’s Start Smart pathway puts the steps in a safer order:

1. understand the job and the customer problem;
2. complete the free foundation learning;
3. build carpet-cleaning and drying knowledge;
4. learn the equipment categories before making major purchases; and
5. add practical training when it fits your stage.

Start here: [UTM link]

- Visual brief: owned real photo of a beginner technician reviewing a carpet and equipment checklist; no aspirational wealth imagery.
- Claims restrictions: no earnings, business-success or “become certified” promise.

### CARSI-06 — Mining/resources holding draft

- Audience: mine-site facilities, village/accommodation operators, contract cleaners, maintenance teams and restoration providers.
- Sector source: https://carsi.com.au/industries/mining
- Candidate course: https://carsi.com.au/courses/introduction-to-drying-industrial-and-manufacturing-sites
- Status: **HOLD — product-copy defect**.
- Defect: the industrial/manufacturing course repeatedly refers to healthcare facilities and therefore cannot support credible mining promotion yet.
- Release condition: CARSI product owner corrects and re-verifies the live course body; then Nexus Copywriter writes the mining-specific version from the corrected page.

## RestoreAssist first-release drafts

### RA-01 — Evidence that stays attached to the job

- Audience: restoration owners, assessors and field supervisors.
- Platform: LinkedIn company page after company identity is fixed; founder personal post only if Phill explicitly chooses that channel.
- Source: https://restoreassist.app/features
- UTM: https://restoreassist.app/features?utm_source=linkedin&utm_medium=organic_social&utm_campaign=ra_field_to_report_202608&utm_content=evidence_01
- CTA: see the verified evidence workflow.

**Copy**

A job photo is useful. A job photo with verifiable time, location, device and file integrity is stronger.

RestoreAssist’s guided capture workflow binds uploaded evidence to:

- a SHA-256 hash of the uploaded bytes;
- device-held signing keys;
- capture time and location data;
- structured restoration labels; and
- an audit trail of custody actions.

The purpose is simple: keep field evidence connected to the report it supports.

See how the evidence workflow works: [UTM link]

- Visual brief: real RestoreAssist product screen plus a real field-capture image; redact client/job identifiers.
- Claims restrictions: do not say tamper-proof, legally admissible or insurer-approved.

### RA-02 — Field capture when the signal disappears

- Audience: restoration technicians, project managers and regional operators.
- Platform: LinkedIn company page; YouTube/short-form once a real product capture is rendered and approved.
- Source: https://restoreassist.app/features
- UTM: https://restoreassist.app/features?utm_source=linkedin&utm_medium=organic_social&utm_campaign=ra_field_to_report_202608&utm_content=offline_02
- CTA: review the offline field workflow.

**Copy**

Restoration work does not wait for perfect mobile coverage.

RestoreAssist uses separate offline queues for evidence uploads, inspection writes, inspection drafts, voice notes and room-scan custody records. That separation matters: one stalled queue does not have to stop the rest of the field workflow.

Evidence and inspection queues can resume through Background Sync, with bounded retry behaviour designed to avoid endless silent loops.

Review the field workflow: [UTM link]

- Visual brief: real technician in a basement, car park or concrete plant room using the live app; product UI must be readable and current.
- Claims restrictions: do not claim every feature works fully offline; the source documents different recovery behaviour for different queues.

### RA-03 — A real job as the trial test

- Audience: Australian restoration business owners and reporting staff.
- Platform: LinkedIn company page and owned email after approval.
- Sources:
  - https://restoreassist.app/pricing
  - https://restoreassist.app/signup
- UTM: https://restoreassist.app/signup?utm_source=linkedin&utm_medium=organic_social&utm_campaign=ra_field_to_report_202608&utm_content=trial_03
- CTA: start the 15-day trial using a job already documented elsewhere for comparison.

**Copy**

The fastest way to judge restoration software is to run a real job through it and compare the output with the report you already sent.

RestoreAssist’s current trial includes:

- 15 days of access;
- 50 inspection-report credits;
- no credit card requirement;
- PDF and Excel export; and
- report generation using your own supported AI-provider key.

Start with a completed job, rebuild the inspection and report, then compare the evidence trail and final document side by side.

Start the trial: [UTM link]

- Visual brief: real side-by-side of an anonymised prior report and current RestoreAssist report screen; no invented customer result.
- Claims restrictions: disclose that the user supplies and pays for the AI-provider key; do not claim time savings or acceptance rates.

## Short-form variants

Short-form video is allowed only when a real owned visual source exists. Synthex’s Real Images Only rule applies.

### CARSI hook variants

- Healthcare: “A hospital water loss is not a standard drying job.”
- Education: “A flooded campus can affect laboratories, archives and network infrastructure—not just classrooms.”
- Hospitality/events: “The drying plan and the reopening plan have to work together.”
- Commercial carpet: “Before chemistry or machinery, identify what the carpet is made of.”
- Startup: “Do not make the equipment list your first business plan.”

### RestoreAssist hook variants

- Evidence: “Can this photo still prove where, when and how it was captured?”
- Offline: “What happens to the inspection when the signal drops?”
- Trial: “Do not trial reporting software on a demo job. Use one you already know.”

## Claims ledger

| Claim | State | Source | Restriction |
|---|---|---|---|
| CARSI healthcare course is free, one hour, five modules, online/self-paced | Verified | live course page, 13/08/2026 | No CEC-hours or certification claim |
| CARSI education/institutional course is free, one hour, five modules | Verified | live course page, 13/08/2026 | No compliance guarantee |
| CARSI hospitality/lodging course is free, one hour, five modules | Verified | live course page, 13/08/2026 | No revenue-loss or reopening promise |
| CARSI basic carpet course is $29 AUD, 0.5 hour, lifetime access and team purchase available | Verified | live course page, 13/08/2026 | Do not repeat prohibited CCT-aligned language |
| CARSI issues verifiable digital credentials | Verified on selected live course pages | selected course pages | Must state these are not IICRC certifications |
| Industrial/manufacturing course supports mining promotion | Unverified/held | live page contains cross-sector copy defects | Do not publish until corrected |
| Childcare-specific course is live | False as tested | URL returns Course Not Found | Do not link or promote |
| RestoreAssist trial is 15 days, 50 report credits, no card | Verified | live pricing/features pages, 13/08/2026 | User supplies supported AI-provider key |
| RestoreAssist monthly plan is $99 AUD incl. GST for 50 reports/month | Verified | live pricing page, 13/08/2026 | Optional add-ons and AI-provider charges are separate |
| RestoreAssist has five separate offline queues | Verified | live features page, 13/08/2026 | Do not imply identical offline behaviour across all queues |
| RestoreAssist evidence uses device signing and SHA-256 | Verified | live features page, 13/08/2026 | Do not claim legal admissibility or absolute tamper-proofing |
| RestoreAssist saves four hours or lifts insurer acceptance | Not verified | none accepted | Prohibited until evidenced |

## Analytics and receipts

Every external post receipt must contain:

- campaign ID;
- draft ID;
- brand/org ID;
- target platform;
- target account/page ID and name;
- final UTM URL;
- approval actor and timestamp;
- platform post ID;
- public platform URL;
- publish timestamp;
- first analytics read timestamp;
- conversion-event coverage; and
- settled-revenue reconciliation status.

Synthex must not run performance review conclusions until real post metrics and conversion events are present. Current production evidence contains zero `platform_posts` and zero `platform_metrics` rows for CARSI and RestoreAssist.

## Initial cadence after connectors and approval

- Week 1: CARSI healthcare, RestoreAssist evidence, CARSI education.
- Week 2: CARSI hospitality/events, RestoreAssist offline, CARSI commercial carpet.
- Week 3: CARSI Start Smart, RestoreAssist trial comparison.
- Mining post: held until course QA is repaired.

One LinkedIn post per brand every two to three days initially. No paid spend. Do not increase frequency until real impressions, clicks, course starts, trial starts and settled payments can be read back.

## Stop and scale rules

- Stop immediately for wrong-page publishing, unsupported claims, broken/dead CTA, missing attribution, or absent public receipt.
- Pause a content angle after three attributable posts if it produces zero qualified actions, provided tracking is verified first.
- Scale only after repeated attributable course starts/trial activations and at least one settled-payment path; do not scale on likes alone.
- Treat sector-page traffic without course/trial progression as an information gap, not campaign success.

## Approval gate

Recommended approval phrases after reviewing this packet:

- `approve Nexus CARSI sector batch 1`
- `approve Nexus RestoreAssist batch 1`

Approval means: release only through the verified owned company/channel identity named in the final preflight. It does not authorise paid spend, personal-profile posting, unsupported claims or bypassing the connector gate.
