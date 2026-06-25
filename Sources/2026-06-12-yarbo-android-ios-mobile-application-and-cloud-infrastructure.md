---
ingest_id: 603372ab5456834a
title: Yarbo Android/iOS Mobile Application and Cloud Infrastructure
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-162-01
source_type: official_primary_source
source_date: 2026-06-11
trust_level: high
product_tags: ['Synthex', 'Unite-Group']
suggested_action: risk
priority_score: 68
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-06-12T04:32:28.292508+10:00
---

# Yarbo Android/iOS Mobile Application and Cloud Infrastructure

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-162-01  
Source type: official_primary_source  
Source date: 2026-06-11  
Trust level: high  
Product tags: Synthex, Unite-Group  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-162-01. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of these vulnerabilities could allow an attacker to obtain hard-coded credentials, gain access to telemetry data, and potentially send operational commands to the robot fleet.
- These credentials are embedded in the application binary and are readily extractable via APK decompilation.
- The credentials provide access to cloud MQTT brokers carrying real-time telemetry for the entire global Yarbo robot fleet.
- They allow both wildcard subscription to all robot telemetry topics and publishing to any robot's command topic using only the robot's serial number..

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Synthex, Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of these vulnerabilities could allow an attacker to obtain hard-coded credentials, gain access to telemetry data, and potentially send operational commands to the robot fleet. The following versions of Yarbo Android/iOS Mobile Application and Cloud Infrastructure are affected: Yarbo Android/IOS mobile application Cloud MQTT infrastructure vers:all/* CVSS Vendor Equipment Vulnerabilities v3 9.8 Yarbo Yarbo Android/iOS Mobile Application and Cloud Infrastructure Use of Hard-coded Credentials, Missing Authorization Background Critical Infrastructure Sectors: Commercial Facilities Countries/Areas Deployed: Worldwide Company Headquarters Location: China Vulnerabilities Expand All + CVE-2026-10557 The Yarbo Android and iOS applications contain hard-coded MQTT broker credentials that are identical for all users and all devices. These credentials are emb
