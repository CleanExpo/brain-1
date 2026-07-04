---
ingest_id: f8fa74a139c7b069
title: Frangoteam FUXA SCADA/HMI
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-181-02
source_type: official_primary_source
source_date: 2026-06-30
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 69
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-07-01T05:18:20.584613+10:00
---

# Frangoteam FUXA SCADA/HMI

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-181-02  
Source type: official_primary_source  
Source date: 2026-06-30  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 69  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-181-02. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability could allow an unauthenticated remote attacker to enumerate all user accounts and role assignments on a FUXA SCADA/HMI instance.
- These requests bypass authentication checks and return sensitive user and role data without credentials.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability could allow an unauthenticated remote attacker to enumerate all user accounts and role assignments on a FUXA SCADA/HMI instance. The following versions of Frangoteam FUXA SCADA/HMI are affected: FUXA SCADA/HMI CVSS Vendor Equipment Vulnerabilities v3 7.5 Frangoteam Frangoteam FUXA SCADA/HMI Authentication Bypass by Spoofing Background Critical Infrastructure Sectors: Critical Manufacturing, Energy, Water and Wastewater Countries/Areas Deployed: Worldwide Company Headquarters Location: Switzerland Vulnerabilities Expand All + CVE-2026-13207 FUXA versions 1.3.1 and prior contain an authentication bypass vulnerability via dot-segment path normalization in the REST API. The API router fails to normalize dot-segment sequences before applying authentication middleware, allowing unauthenticated requests to access protected endpoint
