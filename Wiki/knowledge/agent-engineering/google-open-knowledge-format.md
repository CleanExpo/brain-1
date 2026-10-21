---
title: "Open Knowledge Format (OKF)"
slug: google-open-knowledge-format
domain: agent-engineering
subtopic: knowledge-bases
source_type: documentation
institution: "Google Cloud"
authors: ["Sam McVeety","Amir Hormati"]
url: "https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing"
published: 2026-06-12
retrieved: 2026-08-15
evidence_grade: A1
grounds: [carsi, ccw, restoreassist, synthex, nexus, fleet-eng]
tags: [okf, knowledge-base, karpathy, llm-wiki, markdown, yaml-frontmatter, provenance, google]
status: verified
---

# Open Knowledge Format (OKF)

> **Source:** Google Cloud · blog + spec repo · [announcement](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing) · [v0.2](https://cloud.google.com/blog/products/data-analytics/okf-v0-2-adds-trust-signals/) · [repo](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/README.md) · retrieved 2026-08-15
> **Evidence grade:** A1 — first-party announcement by named Google Cloud tech leads, plus the reference implementation.

## Why this matters
**This is the standard that 2nd Brain itself should conform to.** OKF is a vendor-neutral spec for exactly what this vault already is — a directory of markdown files with YAML frontmatter, `index.md` navigation, and link-graph relationships — and it adds the one thing the vault currently lacks a formal scheme for: machine-readable **trust and freshness signals**.

## Key claims
- Definition: "a universal, vendor-neutral format for representing knowledge as plain markdown files with YAML frontmatter." Announced **12 June 2026**.
- **It explicitly cites Karpathy's `llm-wiki.md` gist** (published 4 April 2026, https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) as foundational inspiration, quoting him: *"LLMs don't get bored, don't forget to update a cross-reference, and can touch 15 files in one pass."* It also names AGENTS.md/CLAUDE.md conventions and Obsidian vaults as parallel patterns.
- Structure: directories of markdown docs; **only mandatory frontmatter field is `type`**; optional `title`, `description`, `resource`, `tags`, `timestamp`. Frontmatter is reserved for "the few fields you want to query, filter, or index on."
- Relationships are ordinary markdown links; hierarchy is implied by directory layout; backlinks computed from the reverse link graph.
- Explicitly agent-facing: "An LLM can ingest it verbatim into context"; agents read and update bundles "directly, with no translation."
- **v0.2 (24 July 2026) adds optional, backward-compatible trust signals:** `sources` (provenance), `generated: {by, at}` / `verified: [{by, at}]` (trust tiers: unverified / machine-confirmed / human-reviewed), `stale_after` (freshness), `status: stable|draft|deprecated`, and Attested Computation. Stated principles: *"Trust becomes filterable"*, *"Use absolute dates, not TTLs"*, *"Preserve credibility signals, not scores."*

## Correction to the popular framing
The circulating headline "Google replaced Karpathy's LLM Wiki" **overstates the source**. Google positions OKF as a formalisation of the LLM-wiki pattern and credits Karpathy directly. Third-party coverage splits both ways — compare https://techstrong.ai/articles/google-launches-a-universal-format-for-karpathys-llm-wiki/ (replacement framing) with https://www.marktechpost.com/2026/06/16/google-cloud-introduces-open-knowledge-format-okf-a-vendor-neutral-markdown-spec-for-giving-ai-agents-curated-context/ ("formalizes the LLM-wiki pattern").

## Adoption notes for 2nd Brain
The vault's existing schema (`title/slug/domain/source_type/url/published/retrieved/evidence_grade/status`) is already OKF-shaped. The cheap upgrade is to add `type` (the one required field), `stale_after` on anything version-sensitive, and `verified: [{by, at}]` alongside the existing `evidence_grade` — grade says *how good the source is*, `verified` says *who last checked it and when*. The two are complementary, not duplicative.

## The four-standard division of labour
`llms.txt` (Jeremy Howard, https://llmstxt.org/) = your public docs for others' agents · `AGENTS.md` (https://agents.md/) = repo-local operating instructions · **OKF = your internal knowledge graph with provenance** · Context7 (https://context7.com/) = third-party library docs on demand.

## Related
[[agent-skills-open-standard]] · [[ailabs-channel-2026-08-scan]]
