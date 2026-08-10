---
ingest_id: 931264ad4973b0f5
title: Rockwell Automation 1715-AENTR EtherNet/IP Adapter
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-195-04
source_type: official_primary_source
source_date: 2026-07-14
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 81
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.8
route: ESCALATE_REVIEW
ingested_at: 2026-07-15T01:38:15.185821+10:00
---

# Rockwell Automation 1715-AENTR EtherNet/IP Adapter

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-195-04  
Source type: official_primary_source  
Source date: 2026-07-14  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 81  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.8  
Route: ESCALATE_REVIEW

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-195-04. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to read or delete files, stop tasks, modify memory, and change I/O states, potentially impacting the confidentiality, integrity, and availability of the device.
- The affected product exposes a network-accessible debug port that does not enforce proper privilege controls, allowing unauthenticated remote access to intrusive command-line interface (CLI) commands.
- If exploited, a threat actor could read or delete files, stop tasks, modify memory, and change I/O states, potentially impacting the confidentiality, integrity, and availability of the device.
- View CVE Details Affected Products Rockwell Automation 1715-AENTR EtherNet/IP Adapter Vendor: Rockwell Automation Product Version: Rockwell Automation 1715-AENTR EtherNet/IP Adapter: Pro

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a ESCALATE_REVIEW item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability could allow an attacker to read or delete files, stop tasks, modify memory, and change I/O states, potentially impacting the confidentiality, integrity, and availability of the device. The following versions of Rockwell Automation 1715-AENTR EtherNet/IP Adapter are affected: 1715-AENTR EtherNet/IP Adapter CVSS Vendor Equipment Vulnerabilities v3 10 Rockwell Automation Rockwell Automation 1715-AENTR EtherNet/IP Adapter Missing Authentication for Critical Function Background Critical Infrastructure Sectors: Energy, Water and Wastewater, Critical Manufacturing Countries/Areas Deployed: Worldwide Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-10577 A security issue exists within the 1715-AENTR EtherNet/IP Adapter. The affected product exposes a network-accessible debug port that does not enfor
