---
title: "General Structured Data Guidelines (Schema Markup Policies)"
slug: google-structured-data-general-guidelines
domain: marketing
subtopic: seo
source_type: documentation
institution: "Google (Search Central)"
authors: ["Google Search Central"]
url: "https://developers.google.com/search/docs/appearance/structured-data/sd-policies"
published: 2026
retrieved: 2026-07-12
evidence_grade: A1
grounds: [synthex, nexus, carsi]
tags: [google, structured-data, schema-org, json-ld, technical-seo]
status: verified
---

# General Structured Data Guidelines (Schema Markup Policies)

> **Source:** Google (Search Central) · documentation · [link](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) · retrieved 2026-07-12
> **Evidence grade:** A1 — primary, official Google documentation; confirmed live with a shown last-updated date of 2026-07-10 UTC, i.e. current at time of retrieval.

## Why this matters
Structured data (schema.org markup) is the primary machine-readable channel through which CARSI and Nexus content communicates entity facts (course details, organization identity, reviews, FAQs) to both classic Google rich results and to LLM-based generative/answer engines increasingly cited in GEO/AEO strategy.

## Key claims
- **JSON-LD is Google's recommended format.** Of the three supported syntaxes (JSON-LD, Microdata, RDFa), Google explicitly recommends JSON-LD as the easiest to implement and maintain at scale.
- **Structured data must truthfully represent visible page content.** Marking up content that isn't actually present, or that is hidden from users, is a policy violation that can trigger a manual action.
- **Required properties are mandatory, not optional.** Each rich-result type documented by Google lists required fields; items missing a required property are ineligible for that rich result regardless of correctness elsewhere.
- **Markup placement matters.** Structured data should be placed on the page it describes, not centralized elsewhere, unless a specific type's documentation says otherwise.
- **Rich-result appearance is never guaranteed.** Google states explicitly that even fully correct, policy-compliant markup does not guarantee a rich result will be shown — it is necessary, not sufficient.
- **Violations carry enforcement consequences.** Structured-data policy violations can result in loss of rich-result eligibility or manual actions, separate from general web-spam penalties.

## Durable principles (the teaching)
1. Structured data is a truthful, machine-readable restatement of on-page content — never a shortcut to claim things the page doesn't actually show.
2. JSON-LD is the pragmatic default for any new implementation; legacy Microdata/RDFa should be migrated where feasible.
3. Completeness (all required properties) is graded as a hard eligibility gate, not a quality nice-to-have.
4. Markup earns visibility eligibility, not visibility itself — ranking and rich-result display remain separate decisions by Google.

## Applicability
- **CARSI (SEO/GEO/AEO)** — Course pages, author bios, and FAQ content should carry Course/Person/FAQPage/Organization JSON-LD that mirrors on-page claims exactly (credentials, CEC hours, designations) — this is also the structured layer generative engines increasingly parse for AEO citation.
- **Synthex / Nexus** — Standardize a JSON-LD component library across Nexus brand sites (Organization, LocalBusiness, Review, Article) so every generated page ships compliant, consistent schema without per-page hand-authoring.

## Links & further reading
- [General Structured Data Guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Intro to How Structured Data Markup Works](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Structured Data Markup Google Search Supports](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
