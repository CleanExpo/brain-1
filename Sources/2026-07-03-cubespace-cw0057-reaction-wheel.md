---
ingest_id: bcc168dc1afdf197
title: CubeSpace CW0057 Reaction Wheel
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-02
source_type: official_primary_source
source_date: 2026-07-02
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 78
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.8
route: ESCALATE_REVIEW
ingested_at: 2026-07-03T05:11:12.473200+10:00
---

# CubeSpace CW0057 Reaction Wheel

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-02  
Source type: official_primary_source  
Source date: 2026-07-02  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 78  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.8  
Route: ESCALATE_REVIEW

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-02. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to upload arbitrary malicious firmware to the device.
- This could allow an attacker with physical access to the product to upload arbitrary malicious firmware to the device without authentication.
- Firmware version 5.0.20 introduces the capability for cryptographically verified secure boot; however, this protection is not enabled by default.
- Users must activate signed‑boot functionality, particularly the fully immutable mode, to achieve full security.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a ESCALATE_REVIEW item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to upload arbitrary malicious firmware to the device. The following versions of CubeSpace CW0057 Reaction Wheel are affected: CW0057 Reaction Wheel CVSS Vendor Equipment Vulnerabilities v3 6.1 CubeSpace CubeSpace CW0057 Reaction Wheel Improper Verification of Cryptographic Signature Background Critical Infrastructure Sectors: Communications Countries/Areas Deployed: Worldwide Company Headquarters Location: South Africa Vulnerabilities Expand All + CVE-2026-13743 CubeSpace CW0057 Reaction Wheel firmware versions prior to 5.0.20 are vulnerable to an Improper Verification of Cryptographic Signature vulnerability. This could allow an attacker with physical access to the product to upload arbitrary malicious firmware to the device without authentication. View CVE Details Affected Products CubeSpace CW0057 
