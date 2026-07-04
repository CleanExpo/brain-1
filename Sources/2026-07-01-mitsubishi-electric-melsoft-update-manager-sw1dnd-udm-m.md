---
ingest_id: f2536dd6aef8333b
title: Mitsubishi Electric MELSOFT Update Manager SW1DND-UDM-M
source_url: https://www.cisa.gov/news-events/ics-advisories/icsa-26-181-01
source_type: official_primary_source
source_date: 2026-06-30
trust_level: high
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 68
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.65
route: READY_FOR_DRAFT
ingested_at: 2026-07-01T09:32:25.474499+10:00
---

# Mitsubishi Electric MELSOFT Update Manager SW1DND-UDM-M

Source: https://www.cisa.gov/news-events/ics-advisories/icsa-26-181-01  
Source type: official_primary_source  
Source date: 2026-06-30  
Trust level: high  
Product tags: Unite-Group, Synthex  
Priority score: 68  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.65  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
HIGH trust official primary source; use only with citation to https://www.cisa.gov/news-events/ics-advisories/icsa-26-181-01. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- This vulnerability could allow a local attacker to trigger a buffer overflow that may cause the affected product to enter a denial-of-service condition by convincing a legitimate user to decompress a specially crafted archive file using the affected product.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> View CSAF Summary Successful exploitation of these vulnerabilities could allow a local attacker to tamper with or destroy information in the affected product, cause a denial-of-service condition in the affected product, or execute arbitrary code when a specially crafted archive file is decompressed by the 7-Zip component included in MELSOFT Update Manager. The following versions of Mitsubishi Electric MELSOFT Update Manager SW1DND-UDM-M are affected: MELSOFT Update Manager SW1DND-UDM-M >=1.000A| CVSS Vendor Equipment Vulnerabilities v3 8.8 Mitsubishi Electric Mitsubishi Electric MELSOFT Update Manager SW1DND-UDM-M Heap-based Buffer Overflow, NULL Pointer Dereference, Improper Link Resolution Before File Access ('Link Following'), Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') Background Critical Infrastructure Sectors: Critical Manufacturing Countries/Area
