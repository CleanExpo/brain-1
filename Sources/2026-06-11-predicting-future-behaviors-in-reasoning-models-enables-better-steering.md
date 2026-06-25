---
ingest_id: dac485d9cd7ce68b
title: Predicting Future Behaviors in Reasoning Models Enables Better Steering
source_url: https://arxiv.org/abs/2606.11172v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-09
trust_level: med
product_tags: ['Unite-Group']
suggested_action: content
priority_score: 62
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-11T00:25:51.048112+10:00
---

# Predicting Future Behaviors in Reasoning Models Enables Better Steering

Source: https://arxiv.org/abs/2606.11172v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-09  
Trust level: med  
Product tags: Unite-Group  
Priority score: 62  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.11172v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Deployed large reasoning models (LRMs) often behave unexpectedly.
- Test-time steering controls LRM outputs by intervening on their hidden representations, but it can degrade output quality.
- We argue that prior steering work implicitly relies on internal features that detect behavior in already generated text.
- We show that these detection features are poor predictors of future behavioral outcomes, and thus not the natural intervention target.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Deployed large reasoning models (LRMs) often behave unexpectedly. Test-time steering controls LRM outputs by intervening on their hidden representations, but it can degrade output quality. We argue that prior steering work implicitly relies on internal features that detect behavior in already generated text. We show that these detection features are poor predictors of future behavioral outcomes, and thus not the natural intervention target. Instead, we train activation probes to predict future behavior likelihoods from intermediate reasoning steps. These probes predict the most likely behavior with 64%-91% accuracy, revealing a separate type of internal prediction features. Building on these prediction features, we introduce a text-level steering method, Future Probe Controlled Generation. FPCG samples multiple candidate sentences and chooses the best one according to a probe predicting 
