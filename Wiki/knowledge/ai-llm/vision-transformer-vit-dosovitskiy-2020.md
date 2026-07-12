---
title: "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale (Vision Transformer / ViT)"
slug: vision-transformer-vit-dosovitskiy-2020
domain: ai-llm
subtopic: multimodal
source_type: paper
institution: "Google Research (Brain Team)"
authors: ["Alexey Dosovitskiy", "Lucas Beyer", "Alexander Kolesnikov", "Dirk Weissenborn", "Xiaohua Zhai", "Thomas Unterthiner", "Mostafa Dehghani", "Matthias Minderer", "Georg Heigold", "Sylvain Gelly", "Jakob Uszkoreit", "Neil Houlsby"]
url: "https://arxiv.org/abs/2010.11929"
published: 2020
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [vision-transformer, vit, transformers, image-classification, multimodal, patches, attention]
status: verified
---

# An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale (Vision Transformer / ViT)

> **Source:** Google Research · paper · [link](https://arxiv.org/abs/2010.11929) · retrieved 2026-07-12
> **Evidence grade:** A1 — Seminal, ICLR-2021-published, extremely highly cited (Google Research/Brain); reproducible SOTA results across ImageNet, CIFAR-100, VTAB.

## Why this matters
ViT showed that a pure transformer, applied directly to sequences of image patches (no convolutions required), can match or beat state-of-the-art convolutional networks when pretrained on sufficient data. This unified the architecture used for text and vision, making it straightforward to later fuse vision and language into a single transformer-based multimodal model — the architectural basis for most modern multimodal LLMs.

## Key claims
- **Patch-as-token approach.** An image is split into fixed-size patches (e.g., 16x16 pixels), each linearly embedded as a token, and fed through a standard transformer encoder — *Abstract/§3.1.*
- **No convolutional inductive bias needed at scale.** ViT dispenses with CNN-specific inductive biases entirely; with sufficient pretraining data, this lack of inductive bias is compensated for by data scale — *§4.4-4.5.*
- **State-of-the-art transfer results.** When pretrained on large datasets (e.g., JFT-300M) and transferred to ImageNet, CIFAR-100, and VTAB, ViT attains excellent results compared to state-of-the-art CNNs, while requiring substantially fewer compute resources to train — *Abstract, §4.2.*
- **Data scale is the key lever.** ViT underperforms comparable CNNs (e.g., ResNets) when trained on mid-sized datasets, but the gap closes and reverses as pretraining data scale increases — *§4.3-4.4.*
- **Architecture unification with NLP.** Because ViT uses the same transformer architecture as language models, it enables direct architectural fusion with text transformers — a prerequisite for later vision-language and multimodal LLM designs — *§1, §7.*

## Durable principles (the teaching)
1. The transformer architecture is not NLP-specific — it generalizes to other modalities (vision) when the modality is tokenized appropriately (patches).
2. Architectural inductive bias (e.g., convolution's locality assumption) can be substituted for by data scale plus a more general-purpose architecture.
3. A shared architecture across modalities (text transformer + vision transformer) is what makes later "bolt a vision encoder onto an LLM" multimodal designs (e.g., LLaVA-style models) tractable.
4. Compute-efficiency at scale can favor the more general architecture (transformer) over the more specialized one (CNN) once sufficient training data exists.

## Key quotes (fair use — short)
> "A pure transformer applied directly to sequences of image patches can perform very well on image classification tasks." — Abstract

## Applicability
- **Fleet engineering** — Underpins understanding of why modern multimodal LLM vision encoders (feeding image tokens into an LLM context window) work architecturally; relevant when evaluating or building vision-input pipelines (screenshot analysis, document/image ingestion).
- **RestoreAssist / Synthex** — Explains the architecture behind vision-capable models used for site-photo analysis (RA damage assessment) and image-grounded content generation/QA (Synthex media pipeline).

## Links & further reading
- [An Image is Worth 16x16 Words (arXiv:2010.11929)](https://arxiv.org/abs/2010.11929)
- [Hugging Face paper page](https://huggingface.co/papers/2010.11929)
