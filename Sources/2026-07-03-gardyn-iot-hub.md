---
ingest_id: ee117d7e3f5957bf
title: Gardyn IoT Hub
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-03
source_type: official_primary_source
source_date: 2026-07-02
trust_level: high
product_tags: ['Synthex', 'Unite-Group']
suggested_action: risk
priority_score: 69
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-07-03T06:05:26.309013+10:00
---

# Gardyn IoT Hub

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-03  
Source type: official_primary_source  
Source date: 2026-07-02  
Trust level: high  
Product tags: Synthex, Unite-Group  
Priority score: 69  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-183-03. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of these vulnerabilities could allow unauthenticated users to access and control IoT Hub managed devices.
- Access to this key will allow a malicious user to invoke an IoTHub Registry Manager function which returns connection information for all Gardyn Home Kit and Studio devices.
- Access to this key also allows a malicious user to execute arbitrary commands on a specific connected device and may allow the malicious user to pivot to other devices on the user's network.
- Mitigation Gardyn requests that users ensure their

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Synthex, Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of these vulnerabilities could allow unauthenticated users to access and control IoT Hub managed devices. The following versions of Gardyn IoT Hub are affected: Home Firmware Studio Firmware Cloud API CVSS Vendor Equipment Vulnerabilities v3 10 Gardyn Gardyn IoT Hub Use of Hard-coded Credentials, Exposure of Sensitive System Information to an Unauthorized Control Sphere, Improper Neutralization of HTTP Headers for Scripting Syntax Background Critical Infrastructure Sectors: Food and Agriculture Countries/Areas Deployed: United States Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-13768 Gardyn devices expose a privileged iothubowner key. Access to this key will allow a malicious user to invoke an IoTHub Registry Manager function which returns connection information for all Gardyn Home Kit and Studio devices. Acc
