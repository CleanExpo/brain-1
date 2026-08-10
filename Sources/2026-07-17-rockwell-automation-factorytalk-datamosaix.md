---
ingest_id: aa5c26bab24641a7
title: Rockwell Automation FactoryTalk DataMosaix
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-09
source_type: official_primary_source
source_date: 2026-07-16
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 81
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.8
route: ESCALATE_REVIEW
ingested_at: 2026-07-17T02:59:14.729744+10:00
---

# Rockwell Automation FactoryTalk DataMosaix

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-09  
Source type: official_primary_source  
Source date: 2026-07-16  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 81  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.8  
Route: ESCALATE_REVIEW

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-197-09. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- View CSAF Summary Successful exploitation of this vulnerability could allow an authenticated attacker to inject malicious scripts on the server.
- The vulnerability stems from improper neutralization of user-supplied input within the Workflows configuration.
- An authenticated attacker with high privileges can inject malicious scripts that are permanently stored on the server.
- This vulnerability can result in the execution of malicious JavaScript when other users access the affected page, potentially allowing for account takeover, credential theft, or redirection to a malicious website.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a ESCALATE_REVIEW item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of this vulnerability could allow an authenticated attacker to inject malicious scripts on the server. The following versions of Rockwell Automation FactoryTalk DataMosaix are affected: DataMosaix Private Cloud CVSS Vendor Equipment Vulnerabilities v3 6.1 Rockwell Automation Rockwell Automation FactoryTalk DataMosaix Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') Background Critical Infrastructure Sectors: Critical Manufacturing, Information Technology Countries/Areas Deployed: Worldwide Company Headquarters Location: United States Vulnerabilities Expand All + CVE-2026-9292 A Stored Cross-Site Scripting security issue exists within FactoryTalk DataMosaix Private Cloud. The vulnerability stems from improper neutralization of user-supplied input within the Workflows configuration. An authenticated attacker with
