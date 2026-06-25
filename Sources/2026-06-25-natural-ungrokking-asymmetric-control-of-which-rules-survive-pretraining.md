---
ingest_id: 0f1c30f620077d8b
title: Natural Ungrokking: Asymmetric Control of Which Rules Survive Pretraining
source_url: https://arxiv.org/abs/2606.26050v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-24
trust_level: med
product_tags: ['Unite-Group']
suggested_action: feature
priority_score: 65
product_relevance: 0.0
actionability: 0.39
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-25T14:28:22.611542+10:00
---

# Natural Ungrokking: Asymmetric Control of Which Rules Survive Pretraining

Source: https://arxiv.org/abs/2606.26050v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-24  
Trust level: med  
Product tags: Unite-Group  
Priority score: 65  
Product relevance: 0.0  
Actionability: 0.39  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.26050v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Midway through an ordinary pretraining run, a small language model learns the pronoun-gender rule: cued with a girl's name ("Sue cried because"), it resolves the next pronoun to she, generalizing to held-out probes (0.94 by step 925).
- By step 3,500 the same model scores near zero on the same probes, although the rule's evidence is still in the training data.
- We call this within-run reversal natural ungrokking: the corpus decides, with no trace in the loss curve, which learned rules a model keeps.
- Which rules survive is predictable from one corpus statistic: how often the training stream shows the rule winning.

## Suggested Nexus action
- Type: feature
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Midway through an ordinary pretraining run, a small language model learns the pronoun-gender rule: cued with a girl's name ("Sue cried because"), it resolves the next pronoun to she, generalizing to held-out probes (0.94 by step 925). By step 3,500 the same model scores near zero on the same probes, although the rule's evidence is still in the training data. We call this within-run reversal natural ungrokking: the corpus decides, with no trace in the loss curve, which learned rules a model keeps. Which rules survive is predictable from one corpus statistic: how often the training stream shows the rule winning. Across un-intervened runs (two corpora, three budgets, three seeds), support frequency decides a rule's fate; the data-to-parameter ratio only modulates how deeply a doomed rule falls. The same emerge-then-collapse dynamics appear in public Pythia checkpoints, collapse depth ordere
