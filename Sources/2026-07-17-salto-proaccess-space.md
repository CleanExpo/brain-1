---
ingest_id: 932f77c26fd4ebdf
title: SALTO ProAccess Space
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-07
source_type: official_primary_source
source_date: 2026-07-16
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 79
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.8
route: ESCALATE_REVIEW
ingested_at: 2026-07-17T06:17:29.964216+10:00
---

# SALTO ProAccess Space

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-07  
Source type: official_primary_source  
Source date: 2026-07-16  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 79  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.8  
Route: ESCALATE_REVIEW

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-07. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability allows an authenticated attacker to escalate privileges and access spaces outside their assigned partition, within the same Salto ProAccess Space installation or system.
- Exploitation requires valid authenticated operator credentials and the partition feature to be enabled; installations without partitioning are not affected.
- View CVE Details Affected Products SALTO ProAccess Space Vendor: SALTO Product Version: SALTO ProAccess Space: Product Status: known_affected Remediations Mitigation Users of SALTO ProAccess using the tenancy feature should upgrade to version 6.13.
- Vendor fix To further enhance security after applying the update: 1.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a ESCALATE_REVIEW item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability allows an authenticated attacker to escalate privileges and access spaces outside their assigned partition, within the same Salto ProAccess Space installation or system. Exploitation requires valid authenticated operator credentials and the partition feature to be enabled; installations without partitioning are not affected. The following versions of SALTO ProAccess Space are affected: ProAccess Space CVSS Vendor Equipment Vulnerabilities v3 6.5 SALTO SALTO ProAccess Space Authorization Bypass Through User-Controlled Key Background Critical Infrastructure Sectors: Commercial Facilities, Critical Manufacturing Countries/Areas Deployed: Worldwide Company Headquarters Location: Spain Vulnerabilities Expand All + CVE-2026-11889 SALTO ProAccess Space software using the tenancy feature / logical partition is vulnerable to a privil
