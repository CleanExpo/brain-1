---
title: "GEO: Generative Engine Optimization (Aggarwal et al., KDD 2024)"
slug: geo-generative-engine-optimization
domain: marketing
subtopic: seo-geo-aeo
source_type: paper
institution: "Princeton University / Georgia Tech / Allen Institute for AI / IIT Delhi (KDD 2024)"
authors: ["Pranjal Aggarwal", "Vishvak Murahari", "Tanmay Rajpurohit", "Ashwin Kalyan", "Karthik Narasimhan", "Ameet Deshpande"]
url: "https://arxiv.org/abs/2311.09735"
published: 2024
retrieved: 2026-07-12
evidence_grade: A1
grounds: [synthex, nexus, carsi]
tags: [geo, aeo, generative-search, llm-citation, content-optimization]
status: verified
---

# GEO: Generative Engine Optimization (Aggarwal et al., KDD 2024)

> **Source:** 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD 2024) · peer-reviewed paper · [link](https://arxiv.org/abs/2311.09735) · retrieved 2026-07-12
> **Evidence grade:** A1 — Peer-reviewed, accepted at a top-tier ACM conference (KDD 2024); introduces a benchmark (GEO-bench) and reports controlled, reproducible experiments — the closest thing to a canonical empirical study on generative-search content optimization.

## Why this matters
This is the source paper that coined "Generative Engine Optimization" and is the empirical basis for how content should be structured to be cited/surfaced by LLM-based answer engines — the core science underneath CARSI's SEO/GEO/AEO search-authority programme.

## Key claims
- **Generative engines (LLM-based search/answer systems) require different optimization than classic keyword-ranked search**, since visibility is measured by citation/inclusion in a synthesized answer, not by a ranked blue-link position.
- **The paper introduces GEO-bench, a large-scale benchmark of diverse user queries across multiple domains with associated web sources**, enabling systematic, repeatable evaluation of optimization tactics.
- **Targeted GEO methods can boost a source's visibility in generative engine responses by up to ~40%** relative to unoptimized content.
- **The most effective tactics identified include adding statistics/data, adding authoritative citations/quotations, and improving fluency/specificity of the content** — "cite sources" and "add statistics" produced some of the largest visibility gains.
- **Optimal tactics vary by domain/query type** — there is no single universal GEO technique; effectiveness is domain-dependent, so content strategy should be tested per content vertical.

## Durable principles (the teaching)
1. Write content that is inherently citable — concrete statistics, named sources, and direct quotations increase the odds an LLM answer engine will surface it.
2. Treat "visibility" as inclusion/citation in a synthesized answer, not just ranking position — the unit of success has changed from clicks to citations.
3. Don't assume one GEO tactic works everywhere — validate tactics per content domain using a benchmark/test approach rather than a single global playbook.
4. Fluency, specificity, and authoritativeness of individual passages matter more in generative search than traditional keyword density signals.

## Applicability
- **Synthex / Nexus** — Should inform content-QA checks in the content-generation pipeline: does a given asset include verifiable statistics, named sources, and quotable passages before publish, to maximise generative-engine citation odds.
- **CARSI (SEO/GEO/AEO)** — This is the primary academic grounding for CARSI's SEO/GEO/AEO initiative (`carsi-seo-geo-aeo-initiative`): CARSI's authority pages should be engineered around citable statistics and authoritative sourcing, and GEO tactics should be validated per content vertical (courses vs. designations vs. franchise pages) rather than applied uniformly.

## Links & further reading
- [GEO: Generative Engine Optimization — arXiv:2311.09735](https://arxiv.org/abs/2311.09735)
- [GEO-bench code and benchmark (GitHub)](https://github.com/GEO-optim/GEO)
