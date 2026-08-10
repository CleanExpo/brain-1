---
ingest_id: bcc256bd902ff112
title: ABB Ability Edgenius
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-195-02
source_type: official_primary_source
source_date: 2026-07-14
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 68
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-07-15T05:39:46.029048+10:00
---

# ABB Ability Edgenius

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-195-02  
Source type: official_primary_source  
Source date: 2026-07-14  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-195-02. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary ABB is aware of public reports of a vulnerability CVE‑2026‑31431 (Copy Fail) in the product versions listed as affected in the advisory.
- An update is available that resolves a publicly reported vulnerability.
- CVE‑2026‑31431 (Copy Fail) is a Linux kernel vulnerability that may allow a locally authenticated user or compromised container workload to gain elevated (root) privileges on affected systems.
- The issue originates in the Linux kernel’s cryptographic subsystem and impacts kernels used by most major Linux distributions released since 2017.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary ABB is aware of public reports of a vulnerability CVE‑2026‑31431 (Copy Fail) in the product versions listed as affected in the advisory. An update is available that resolves a publicly reported vulnerability. CVE‑2026‑31431 (Copy Fail) is a Linux kernel vulnerability that may allow a locally authenticated user or compromised container workload to gain elevated (root) privileges on affected systems. Once root access is obtained, the attacker can effectively gain complete control of the system The following versions of ABB Ability Edgenius are affected: Ability Edgenius >=3.2.0.0| =3.2.0.0| =3.2.0.0| CVSS Vendor Equipment Vulnerabilities v3 7.8 ABB ABB Ability Edgenius Incorrect Resource Transfer Between Spheres Background Critical Infrastructure Sectors: Critical Manufacturing Countries/Areas Deployed: Worldwide Company Headquarters Location: Switzerland Vulnerabilities 
