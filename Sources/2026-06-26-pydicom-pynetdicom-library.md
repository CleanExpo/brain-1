---
ingest_id: a97d2099b0f29f6a
title: pydicom pynetdicom Library
source_url: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-176-01
source_type: official_primary_source
source_date: 2026-06-25
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 68
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-06-26T12:18:08.087044+10:00
---

# pydicom pynetdicom Library

Source: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-176-01  
Source type: official_primary_source  
Source date: 2026-06-25  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-176-01. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability could allow an unauthenticated attacker to write to arbitrary file paths.
- For update information, refer to the github page https://github.com/pydicom/pynetdicom.
- https://github.com/pydicom/pynetdicom Relevant CWE: CWE-22 Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') Metrics CVSS Version Base Score Base Severity Vector String 3.1 9.1 CRITICAL CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability could allow an unauthenticated attacker to write to arbitrary file paths. The following versions of pydicom pynetdicom Library are affected: pynetdicom >=v1.0.0| CVSS Vendor Equipment Vulnerabilities v3 9.1 pydicom pydicom pynetdicom Library Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') Background Critical Infrastructure Sectors: Healthcare and Public Health Countries/Areas Deployed: Worldwide Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-56445 The qrscp application's C-STORE handler uses a specific instance from attacker-supplied DICOM datasets directly in os.path.join() without sanitization, allowing file writes to arbitrary paths. View CVE Details Affected Products pydicom pynetdicom Library Vendor: pydicom Product Version: pydicom pynetdicom: >=v1.0.0|
