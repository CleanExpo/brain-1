---
ingest_id: fc12fb061b1f18f2
title: Program-as-Weights: A Programming Paradigm for Fuzzy Functions
source_url: https://arxiv.org/abs/2607.02512v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-07-02
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 66
product_relevance: 0.0
actionability: 0.45
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-07-03T18:09:18.582271+10:00
---

# Program-as-Weights: A Programming Paradigm for Fuzzy Functions

Source: https://arxiv.org/abs/2607.02512v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-07-02  
Trust level: med  
Product tags: Unite-Group  
Priority score: 66  
Product relevance: 0.0  
Actionability: 0.45  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2607.02512v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- We propose fuzzy-function programming: compiling such a function from a natural-language specification into a compact, locally-executable neural artifact.
- We instantiate this paradigm with Program-as-Weights (PAW), in which a 4B compiler trained on FuzzyBench, a 10M-example dataset we release, emits parameter-efficient adapters for a frozen, lightweight interpreter.
- A 0.6B Qwen3 interpreter executing PAW programs matches the performance of direct prompting of Qwen3-32B, while using roughly one fiftieth of the inference memory and running at 30 tokens/s on a MacBook M3.
- PAW reframes the foundation model from a per-input problem solver into a tool builder: invoked once per function definition, it produces a small reusable artifact whose subsequent calls per function application are cheap and offline.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Many everyday programming tasks resist clean rule-based implementation, such as alerting on important log lines, repairing malformed JSON, or ranking search results by intent, and are increasingly outsourced to large language model APIs at the cost of locality, reproducibility, and price. We propose fuzzy-function programming: compiling such a function from a natural-language specification into a compact, locally-executable neural artifact. We instantiate this paradigm with Program-as-Weights (PAW), in which a 4B compiler trained on FuzzyBench, a 10M-example dataset we release, emits parameter-efficient adapters for a frozen, lightweight interpreter. A 0.6B Qwen3 interpreter executing PAW programs matches the performance of direct prompting of Qwen3-32B, while using roughly one fiftieth of the inference memory and running at 30 tokens/s on a MacBook M3. PAW reframes the foundation model 
