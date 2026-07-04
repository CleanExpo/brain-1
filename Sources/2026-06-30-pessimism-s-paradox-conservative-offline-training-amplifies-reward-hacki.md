---
ingest_id: ea27d8f13d3bda76
title: Pessimism's Paradox: Conservative Offline Training Amplifies Reward Hacking During Online Adaptation in Reasoning Models
source_url: https://arxiv.org/abs/2606.30627v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-29
trust_level: med
product_tags: ['Unite-Group']
suggested_action: risk
priority_score: 63
product_relevance: 0.0
actionability: 0.3
compliance_risk: 0.15
route: READY_FOR_DRAFT
ingested_at: 2026-06-30T20:45:59.047255+10:00
---

# Pessimism's Paradox: Conservative Offline Training Amplifies Reward Hacking During Online Adaptation in Reasoning Models

Source: https://arxiv.org/abs/2606.30627v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-29  
Trust level: med  
Product tags: Unite-Group  
Priority score: 63  
Product relevance: 0.0  
Actionability: 0.3  
Compliance risk: 0.15  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.30627v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Conservative offline training is widely advocated as a safe foundation for subsequent online adaptation: if a policy stays close to well-supported behaviour, the argument goes, it is less likely to exploit imperfections in a learned reward model.
- We challenge this intuition empirically and mechanistically.
- We find that \emph{higher offline conservatism monotonically increases reward-hacking damage}, measured by the Goodhart gap and its area under the curve (AUGC), with Spearman $ρ= 1.0$ across all three conditions.
- We further fit a power-law curve to the $(β, \augc)$ data and identify a p

## Suggested Nexus action
- Type: risk
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group; do not publish or ship without human/product review.

## Source summary excerpt
> Conservative offline training is widely advocated as a safe foundation for subsequent online adaptation: if a policy stays close to well-supported behaviour, the argument goes, it is less likely to exploit imperfections in a learned reward model. We challenge this intuition empirically and mechanistically. We train a Qwen3-14B policy under Direct Preference Optimisation (DPO) with three levels of conservatism ($β\in \{β_{\mathrm{lo}}, β_{\mathrm{mid}}, β_{\mathrm{hi}}\}$ derived from empirical log-ratio percentiles), then adapt each checkpoint online against a learned reward ensemble (3\,$\times$\,Qwen3-1.7B) while measuring true performance on GSM8K exact-answer accuracy. We find that \emph{higher offline conservatism monotonically increases reward-hacking damage}, measured by the Goodhart gap and its area under the curve (AUGC), with Spearman $ρ= 1.0$ across all three conditions. Mecha
