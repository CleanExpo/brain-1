---
ingest_id: 5199c1336d490f45
title: Rockwell Automation Flex 5000 Adapter
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-08
source_type: official_primary_source
source_date: 2026-07-16
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 86
product_relevance: 0.0
actionability: 0.72
compliance_risk: 0.8
route: ESCALATE_REVIEW
ingested_at: 2026-07-17T02:16:57.983361+10:00
---

# Rockwell Automation Flex 5000 Adapter

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-08  
Source type: official_primary_source  
Source date: 2026-07-16  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 86  
Product relevance: 0.0  
Actionability: 0.72  
Compliance risk: 0.8  
Route: ESCALATE_REVIEW

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-08. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to cause a denial-of-service condition on the affected product.
- The security issue stems from improper handling of exceptional conditions when processing crafted CIP packets sent to the adapter.
- A power cycle is required to recover the module and associated I/O.
- Mitigation Customers using the affected software, who are not able to upgrade to one of the corrected versions, should use Rockwell Automation's security best practices (https://support.rockwellautomation.com/app/a

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a ESCALATE_REVIEW item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to cause a denial-of-service condition on the affected product. The following versions of Rockwell Automation Flex 5000 Adapter are affected: Flex 5000 Adapter 6.011 (CVE-2026-12659) CVSS Vendor Equipment Vulnerabilities v3 7.5 Rockwell Automation Rockwell Automation Flex 5000 Adapter Double Free Background Critical Infrastructure Sectors: Critical Manufacturing, Information Technology Countries/Areas Deployed: Worldwide Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-12659 A denial-of-service security issue exists in the affected products. The security issue stems from improper handling of exceptional conditions when processing crafted CIP packets sent to the adapter. A power cycle is required to recover the module and associated I/O. View CVE Details Affected Produ
