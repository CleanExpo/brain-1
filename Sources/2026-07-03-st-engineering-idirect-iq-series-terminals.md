---
ingest_id: 33e69d297db25182
title: ST Engineering iDirect iQ-Series Terminals
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-01
source_type: official_primary_source
source_date: 2026-07-02
trust_level: high
product_tags: ['Synthex', 'Unite-Group']
suggested_action: risk
priority_score: 70
product_relevance: 0.0
actionability: 0.35
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-07-03T05:11:12.477297+10:00
---

# ST Engineering iDirect iQ-Series Terminals

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-01  
Source type: official_primary_source  
Source date: 2026-07-02  
Trust level: high  
Product tags: Synthex, Unite-Group  
Priority score: 70  
Product relevance: 0.0  
Actionability: 0.35  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-01. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of these vulnerabilities could allow an attacker to gain unauthorized access to device information or cause a denial-of-service condition.
- An unauthenticated attacker with network access can retrieve sensitive device information including the serial number, Device ID (DID), Terminal Private Key identifier (TPK), MAC address, and exact firmware version.
- The DID and TPK are used for satellite network authentication in the iDirect platform, potentially enabling terminal impersonation and network reconnaissance.
- View CVE Details Affected Products ST Engineering iDirect iQ-Series Terminals Vendor: ST Engineering iDirect Product Version:

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Synthex, Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of these vulnerabilities could allow an attacker to gain unauthorized access to device information or cause a denial-of-service condition. The following versions of ST Engineering iDirect iQ-Series Terminals are affected: Evolution iQ‑Series terminals 3315‑Series terminals 9‑Series terminals CVSS Vendor Equipment Vulnerabilities v3 8.1 ST Engineering iDirect ST Engineering iDirect iQ-Series Terminals Missing Authentication for Critical Function, Cross-Site Request Forgery (CSRF) Background Critical Infrastructure Sectors: Communications, Defense Industrial Base, Energy, Government Services and Facilities, Transportation Systems Countries/Areas Deployed: Worldwide Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-38059 The iDirect iQ200 exposes the /api/identity and /api/ REST API endpoints without authentication. 
