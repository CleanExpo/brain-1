---
ingest_id: 7428e34147d42560
title: OFFIS DCMTK Toolkit
source_url: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-181-01
source_type: official_primary_source
source_date: 2026-06-30
trust_level: high
product_tags: ['Synthex', 'Unite-Group']
suggested_action: risk
priority_score: 68
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-07-01T08:52:04.529813+10:00
---

# OFFIS DCMTK Toolkit

Source: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-181-01  
Source type: official_primary_source  
Source date: 2026-06-30  
Trust level: high  
Product tags: Synthex, Unite-Group  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-181-01. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of these vulnerabilities could allow an attacker to write files, access unauthorized information, exhaust memory, or crash affected DCMTK client or server processes.
- View CVE Details Affected Products OFFIS DCMTK Toolkit Vendor: OFFIS Product Version: OFFIS DCMTK: Product Status: known_affected Remediations Mitigation The maintainer was notified of these vulnerabilities and has provided a fix.
- The fix is included in the latest commits and can be obtained in the following snapshot: Vendor fix https://github.com/DCMTK/dcmtk/releases/tag/latest.
- https://github.com/DCMTK/dcmtk/releases/tag/latest Mitigation Users are recommended to

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Synthex, Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of these vulnerabilities could allow an attacker to write files, access unauthorized information, exhaust memory, or crash affected DCMTK client or server processes. The following versions of OFFIS DCMTK Toolkit are affected: DCMTK CVSS Vendor Equipment Vulnerabilities v3 9.8 OFFIS OFFIS DCMTK Toolkit Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal'), Missing Release of Memory after Effective Lifetime, Access of Resource Using Incompatible Type ('Type Confusion') Background Critical Infrastructure Sectors: Healthcare and Public Health Countries/Areas Deployed: Worldwide Company Headquarters Location: Germany Vulnerabilities Expand All + CVE-2026-50003 A malicious or compromised server can make a DCMTK client using bit-preserving C-GET storage mode write files outside the chosen output directory, using both relative (.
