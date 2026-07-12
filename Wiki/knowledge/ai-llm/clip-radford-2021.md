---
title: "Learning Transferable Visual Models From Natural Language Supervision (CLIP)"
slug: clip-radford-2021
domain: ai-llm
subtopic: multimodal
source_type: paper
institution: "OpenAI"
authors: ["Alec Radford", "Jong Wook Kim", "Chris Hallacy", "Aditya Ramesh", "Gabriel Goh", "Sandhini Agarwal", "Girish Sastry", "Amanda Askell", "Pamela Mishkin", "Jack Clark", "Gretchen Krueger", "Ilya Sutskever"]
url: "https://arxiv.org/abs/2103.00020"
published: 2021
retrieved: 2026-07-12
evidence_grade: A1
grounds: [fleet-eng, synthex, restoreassist]
tags: [clip, contrastive-learning, image-text, zero-shot, multimodal, embeddings, vision-language]
status: verified
---

# Learning Transferable Visual Models From Natural Language Supervision (CLIP)

> **Source:** OpenAI · paper · [link](https://arxiv.org/abs/2103.00020) · retrieved 2026-07-12
> **Evidence grade:** A1 — Seminal, ICML-2021-published, extremely highly cited (OpenAI); reproducible zero-shot results across ImageNet and 30+ downstream vision benchmarks.

## Why this matters
CLIP introduced contrastive image-text pretraining at scale, learning a shared embedding space for images and natural-language captions from 400M internet (image, text) pairs. It is the foundational technique behind zero-shot image classification, text-to-image retrieval, and the vision encoders used inside most modern multimodal LLMs (including LLaVA-style architectures).

## Key claims
- **Contrastive pretraining task.** CLIP is trained to predict which caption goes with which image (contrastive objective) rather than a fixed classification label set — *Abstract/§2.*
- **Scale.** Trained from scratch on 400 million (image, text) pairs collected from the internet — *§2.1.*
- **Zero-shot transfer.** Natural language is used at inference time to reference learned visual concepts, enabling zero-shot transfer to downstream tasks without task-specific fine-tuning — *§3.*
- **ImageNet result.** Without ever training on a single labeled ImageNet image, CLIP zero-shot matches the accuracy of a fully-supervised ResNet-50 on ImageNet — *§3.2, Abstract.*
- **Broad benchmark coverage.** Evaluated across 30+ diverse computer vision datasets spanning OCR, action recognition in videos, geo-localization, and fine-grained object classification — *§3.3.*
- **Robustness.** CLIP's zero-shot models are substantially more robust to natural distribution shift than standard ImageNet-trained models of comparable accuracy — *§3.4.*

## Durable principles (the teaching)
1. Natural-language supervision (freeform captions) is a far more scalable source of training signal than fixed manually-labeled class taxonomies.
2. A shared embedding space between two modalities (image, text) enables flexible zero-shot tasks that a fixed-label classifier cannot do.
3. Scale of weakly-supervised, web-sourced data can substitute for curated labeled datasets when the pretraining objective is well-chosen.
4. CLIP-style encoders are now a standard, reusable building block — most later vision-language models compose a CLIP-like image encoder with an LLM rather than training vision-language understanding from scratch.

## Key quotes (fair use — short)
> "We demonstrate that the simple pre-training task of predicting which caption goes with which image is an efficient and scalable way to learn... from scratch on a dataset of 400 million (image, text) pairs." — Abstract

## Applicability
- **Fleet engineering** — CLIP-style embeddings underpin image search/retrieval, moderation, and "does this image match this description" checks (e.g., asset QA in the design/media pipeline).
- **RestoreAssist / Synthex** — Relevant to RA's damage-photo classification/retrieval (matching site photos to hazard categories) and Synthex's asset/image tagging and content-image search pipelines.

## Links & further reading
- [Learning Transferable Visual Models From Natural Language Supervision (arXiv:2103.00020)](https://arxiv.org/abs/2103.00020)
- [Hugging Face paper page](https://huggingface.co/papers/2103.00020)
