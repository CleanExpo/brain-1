---
ingest_id: 4d26f99d2110ee50
title: Rockwell Automation 1756-EN2, 1756-EN3, and 1756-ENBT
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-02
source_type: official_primary_source
source_date: 2026-07-16
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 81
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.95
route: ESCALATE_REVIEW
ingested_at: 2026-07-17T02:16:57.982159+10:00
---

# Rockwell Automation 1756-EN2, 1756-EN3, and 1756-ENBT

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-02  
Source type: official_primary_source  
Source date: 2026-07-16  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 81  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.95  
Route: ESCALATE_REVIEW

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-02. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to cause a denial-of-service condition.
- An attacker on the network can exploit this by sending crafted packets to continuously disrupt device connections, though device connections will recover immediately after.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a ESCALATE_REVIEW item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to cause a denial-of-service condition. The following versions of Rockwell Automation 1756-EN2, 1756-EN3, and 1756-ENBT are affected: 1756-EN3 1756-EN2 1756-ENBT V6.006 (CVE-2026-9653) CVSS Vendor Equipment Vulnerabilities v3 7.5 Rockwell Automation Rockwell Automation 1756-EN2, 1756-EN3, and 1756-ENBT Improper Validation of Integrity Check Value Background Critical Infrastructure Sectors: Critical Manufacturing Countries/Areas Deployed: Worldwide Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-9653 A denial-of-service security issue exists across all the 1756-EN2, EN3, and ENBT communication module due to improper validation of CIP Implicit Connection packets. An attacker on the network can exploit this by sending crafted packets to continuously disrupt device conne
