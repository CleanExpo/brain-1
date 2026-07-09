---
ingest_id: 2093b941f3c51a62
title: Siemens Mendix Studio Pro
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-188-04
source_type: official_primary_source
source_date: 2026-07-07
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: ops
priority_score: 68
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.5
route: READY_FOR_DRAFT
ingested_at: 2026-07-08T11:32:20.551997+10:00
---

# Siemens Mendix Studio Pro

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-188-04  
Source type: official_primary_source  
Source date: 2026-07-07  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.5  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-188-04. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Mendix Studio Pro versions before V11.12 are affected by a file parsing vulnerability that could be triggered when the application reads specially crafted malicious project during the build pipeline.
- This could allow an attacker to execute arbitrary code in the context of that user.
- Siemens has released new versions for several affected products and recommends to update to the latest versions.
- Siemens is preparing further fix versions and recommends countermeasures for products where fixes are not, or not yet available.

## Suggested Nexus action
- Type: ops
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Mendix Studio Pro versions before V11.12 are affected by a file parsing vulnerability that could be triggered when the application reads specially crafted malicious project during the build pipeline. This could allow an attacker to execute arbitrary code in the context of that user. Siemens has released new versions for several affected products and recommends to update to the latest versions. Siemens is preparing further fix versions and recommends countermeasures for products where fixes are not, or not yet available. The following versions of Siemens Mendix Studio Pro are affected: Mendix Studio Pro 10.11 vers:all/* Mendix Studio Pro 10.12 vers:all/* Mendix Studio Pro 10.13 vers:all/* Mendix Studio Pro 10.14 vers:all/* Mendix Studio Pro 10.15 vers:all/* Mendix Studio Pro 10.16 vers:all/* Mendix Studio Pro 10.17 vers:all/* Mendix Studio Pro 10.18 vers:all/* Mendix Stu
