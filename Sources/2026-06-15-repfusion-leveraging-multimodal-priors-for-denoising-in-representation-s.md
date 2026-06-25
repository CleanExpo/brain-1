---
ingest_id: 295a24e2b1c1a61a
title: RepFusion: Leveraging Multimodal Priors for Denoising in Representation Space
source_url: https://arxiv.org/abs/2606.14700v1
source_type: peer_reviewed_preprint_or_paper
source_date: 2026-06-12
trust_level: med
product_tags: ['Unite-Group', 'Synthex']
suggested_action: content
priority_score: 59
product_relevance: 0.0
actionability: 0.25
compliance_risk: 0.0
route: READY_FOR_DRAFT
ingested_at: 2026-06-15T21:49:34.808366+10:00
---

# RepFusion: Leveraging Multimodal Priors for Denoising in Representation Space

Source: https://arxiv.org/abs/2606.14700v1  
Source type: peer_reviewed_preprint_or_paper  
Source date: 2026-06-12  
Trust level: med  
Product tags: Unite-Group, Synthex  
Priority score: 59  
Product relevance: 0.0  
Actionability: 0.25  
Compliance risk: 0.0  
Route: READY_FOR_DRAFT

## E-E-A-T relevance note
MED trust peer reviewed preprint or paper; use only with citation to https://arxiv.org/abs/2606.14700v1. Claims should be framed as source-backed, not as uncited product promises.

## Claims extracted
- Large language models (LLMs) are widely used in text-to-image (T2I) systems, but they are typically limited to text encoding, while denoising is handled by newly trained generative backbones.
- The emergence of representation autoencoders (RAEs) shifts the generation target toward semantically structured visual representations, creating a latent space that is more compatible with pretrained LLM priors.
- Inspired by multimodal LLMs (MLLMs), where an MLP projector is sufficient to align clean visual representations with a pretrained LLM, we repurpose the MLLM itself as a noisy representation encoder, extending this mechanism from clean to noisy inputs.
- We present RepFusion, which uses the resulting MLLM outputs as the conditioning signal for a diffusion transformer.

## Suggested Nexus action
- Type: content
- Recommendation: Convert this cited source into a READY_FOR_DRAFT item for Unite-Group, Synthex; do not publish or ship without human/product review.

## Source summary excerpt
> Large language models (LLMs) are widely used in text-to-image (T2I) systems, but they are typically limited to text encoding, while denoising is handled by newly trained generative backbones. The emergence of representation autoencoders (RAEs) shifts the generation target toward semantically structured visual representations, creating a latent space that is more compatible with pretrained LLM priors. Inspired by multimodal LLMs (MLLMs), where an MLP projector is sufficient to align clean visual representations with a pretrained LLM, we repurpose the MLLM itself as a noisy representation encoder, extending this mechanism from clean to noisy inputs. We present RepFusion, which uses the resulting MLLM outputs as the conditioning signal for a diffusion transformer. In controlled comparisons at similar inference budgets, RepFusion outperforms baselines that devote comparable capacity to newly
