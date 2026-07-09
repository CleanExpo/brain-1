---
ingest_id: 9c3c3fccae1dff33
title: Hitachi Energy PROMOD V
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-188-02
source_type: official_primary_source
source_date: 2026-07-07
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 73
product_relevance: 0.0
actionability: 0.54
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-07-08T03:23:30.814308+10:00
---

# Hitachi Energy PROMOD V

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-188-02  
Source type: official_primary_source  
Source date: 2026-07-07  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 73  
Product relevance: 0.0  
Actionability: 0.54  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-188-02. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Hitachi Energy is aware of insecure HTTP transmission vulnerability in PROMOD V product versions listed in this document.
- This vulnerability could allow attackers to intercept or manipulate sensitive data in transit, potentially leading to credential theft, session hijacking, or unauthorized access.
- The vulnerability is due to the lack of HTTPS support from 3rd party Digipede server.
- View CVE Details Affected Products Hitachi Energy PROMOD V Vendor: Hitachi Energy Product Version: PROMOD V versions 1.0.10 and prior Product Status: known_affected Remediations Vendor fix Upgrade to version 1.0.11 and enable HTTPS on Digipede server.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Hitachi Energy is aware of insecure HTTP transmission vulnerability in PROMOD V product versions listed in this document. This vulnerability could allow attackers to intercept or manipulate sensitive data in transit, potentially leading to credential theft, session hijacking, or unauthorized access. The following versions of Hitachi Energy PROMOD V are affected: PROMOD V vers:PROMOD_V/ CVSS Vendor Equipment Vulnerabilities v3 7.1 Hitachi Energy Hitachi Energy PROMOD V Reliance on HTTP instead of HTTPS Background Critical Infrastructure Sectors: Energy Countries/Areas Deployed: Worldwide Company Headquarters Location: Switzerland Vulnerabilities Expand All + CVE-2026-10763 PROMOD V is using insecure HTTP communication instead of HTTPS. The vulnerability is due to the lack of HTTPS support from 3rd party Digipede server. View CVE Details Affected Products Hitachi Energy P
