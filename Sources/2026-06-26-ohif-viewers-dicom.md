---
ingest_id: d7143821a2e9b686
title: OHIF Viewers DICOM
source_url: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-176-02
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
ingested_at: 2026-06-26T10:40:34.167691+10:00
---

# OHIF Viewers DICOM

Source: https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-176-02  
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
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-medical-advisories/icsma-26-176-02. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability in a custom integration version could allow an attacker to steal an authenticated clinician's token via a crafted link.
- A global authentication service in OHIF automatically injects the authenticated user's OIDC Bearer token into the resulting requests, sending it to the attacker-controlled server.
- The fix is located at OHIF/Viewers#5985 (master), OHIF/Viewers#5978 (release/3.12).

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability in a custom integration version could allow an attacker to steal an authenticated clinician's token via a crafted link. The following versions of OHIF Viewers DICOM are affected: OHIF DICOM Web Viewer Framework CVSS Vendor Equipment Vulnerabilities v3 8.2 Open Health Imaging Foundation (OHIF) OHIF Viewers DICOM Server-Side Request Forgery (SSRF) Background Critical Infrastructure Sectors: Healthcare and Public Health Countries/Areas Deployed: Worldwide Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-12473 Two data sources (DICOMWebProxy and DICOMJSON) shipped in the default configuration fetch an arbitrary URL parameter without validation. A global authentication service in OHIF automatically injects the authenticated user's OIDC Bearer token into the resulting requests, sending it to the a
