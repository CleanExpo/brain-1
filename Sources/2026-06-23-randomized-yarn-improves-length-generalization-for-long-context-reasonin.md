---
ingest_id: 8985793f9d5be985
title: Randomized YaRN Improves Length Generalization for Long-Context Reasoning
source_url: https://arxiv.org/abs/2606.23687v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-22
trust_level: med
product_tags: ['Unite-Group', 'Synthex']
suggested_action: risk
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.15
route: READY_FOR_DRAFT
ingested_at: 2026-06-23T19:32:41.346121+10:00
---

# Randomized YaRN Improves Length Generalization for Long-Context Reasoning

Source: https://arxiv.org/abs/2606.23687v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-22  
Trust level: med  
Product tags: Unite-Group, Synthex  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.15  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.23687v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Large language models (LLMs) are typically pretrained on short sequences and then extended to work on longer sequences with additional training.
- However, such LLMs still struggle to further generalize to very long sequences.
- We propose Randomized YaRN, a training method that improves length generalization by combining YaRN-based positional extrapolation with randomized positional encoding and a length curriculum.
- During training on short context data, tokens are assigned YaRN positional encodings sampled from a larger position range, exposing the model to out-of-distribution positional representations even on short-context inputs.

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> Large language models (LLMs) are typically pretrained on short sequences and then extended to work on longer sequences with additional training. However, such LLMs still struggle to further generalize to very long sequences. We propose Randomized YaRN, a training method that improves length generalization by combining YaRN-based positional extrapolation with randomized positional encoding and a length curriculum. During training on short context data, tokens are assigned YaRN positional encodings sampled from a larger position range, exposing the model to out-of-distribution positional representations even on short-context inputs. We evaluate Randomized YaRN on two challenging long-context reasoning benchmarks, BABILong and Multi-Round Coreference Resolution (MRCR). When training on data with <8K context, Randomized YaRN consistently improves reasoning performance on context lengths from
