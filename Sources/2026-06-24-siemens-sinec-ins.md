---
ingest_id: b661ce503643f811
title: Siemens SINEC INS
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-174-04
source_type: official_primary_source
source_date: 2026-06-23
trust_level: high
product_tags: ['Synthex', 'Unite-Group']
suggested_action: risk
priority_score: 69
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-06-24T18:21:01.468996+10:00
---

# Siemens SINEC INS

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-174-04  
Source type: official_primary_source  
Source date: 2026-06-23  
Trust level: high  
Product tags: Synthex, Unite-Group  
Priority score: 69  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-174-04. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary SINEC INS before V1.0 SP2 Update 6 is affected by multiple vulnerabilities.
- Siemens has released a new version for SINEC INS and recommends to update to the latest version.
- These payloads are stored and executed when directory listings are retrieved.
- This could allow an authenticated remote attacker to execute arbitrary commands on the underlying operating system with the privileges of the affected service user (sinecins).

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Synthex, Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary SINEC INS before V1.0 SP2 Update 6 is affected by multiple vulnerabilities. Siemens has released a new version for SINEC INS and recommends to update to the latest version. The following versions of Siemens SINEC INS are affected: SINEC INS vers:intdot/ CVSS Vendor Equipment Vulnerabilities v3 8.8 Siemens Siemens SINEC INS Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection'), Path Traversal: '/dir/../filename', Execution with Unnecessary Privileges, Use of a One-Way Hash with a Predictable Salt Background Critical Infrastructure Sectors: Critical Manufacturing, Transportation Systems, Energy, Healthcare and Public Health, Financial Services, Government Services and Facilities Countries/Areas Deployed: Worldwide Company Headquarters Location: Germany Vulnerabilities Expand All + CVE-2026-46746 The application does not properly saniti
