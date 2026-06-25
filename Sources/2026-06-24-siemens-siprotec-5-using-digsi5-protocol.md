---
ingest_id: 6994d602d214f24c
title: Siemens SIPROTEC 5 Using DIGSI5 Protocol
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-174-02
source_type: official_primary_source
source_date: 2026-06-23
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: ops
priority_score: 68
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.5
route: READY_FOR_DRAFT
ingested_at: 2026-06-24T18:24:52.093507+10:00
---

# Siemens SIPROTEC 5 Using DIGSI5 Protocol

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-174-02  
Source type: official_primary_source  
Source date: 2026-06-23  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.5  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-174-02. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary SIPROTEC 5 is vulnerable to arbitrary file uploads by authenticated users using the DIGSI 5 protocol.
- This could allow an attacker to upload malicious configuration files, potentially causing a permanent denial of service condition.
- As a mitigation measure, users of the CP050 and CP150 device models are advised to upgrade to version 9.90 or later.
- For CP300 device models, devices 7ST85 and 7ST86 are advised to upgrade to version 10.00 or later, while the remaining models should upgrade to version 9.90 or later.

## Suggested Nexus action
- Type: ops
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary SIPROTEC 5 is vulnerable to arbitrary file uploads by authenticated users using the DIGSI 5 protocol. This could allow an attacker to upload malicious configuration files, potentially causing a permanent denial of service condition. As a mitigation measure, users of the CP050 and CP150 device models are advised to upgrade to version 9.90 or later. For CP300 device models, devices 7ST85 and 7ST86 are advised to upgrade to version 10.00 or later, while the remaining models should upgrade to version 9.90 or later. These versions introduce an allow-list feature that restricts arbitrary file uploads and reduces the risk associated with this vulnerability. Siemens is preparing fix versions and recommends specific countermeasures for products where fixes are not, or not yet available. The following versions of Siemens SIPROTEC 5 Using DIGSI5 Protocol are affected: SIPROTEC 5 6
