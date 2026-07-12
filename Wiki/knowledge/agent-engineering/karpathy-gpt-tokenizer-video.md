---
title: "Let's Build the GPT Tokenizer"
slug: karpathy-gpt-tokenizer-video
domain: agent-engineering
subtopic: inference
source_type: video
institution: "Independent (Andrej Karpathy, ex-OpenAI/Tesla)"
authors: ["Andrej Karpathy"]
url: "https://www.youtube.com/watch?v=zduSFxRajkE"
published: 2024
retrieved: 2026-07-12
evidence_grade: B2
grounds: [fleet-eng, synthex]
tags: [tokenization, bpe, byte-pair-encoding, inference-efficiency, gpt-tokenizer]
status: verified
---

# Let's Build the GPT Tokenizer

> **Source:** Andrej Karpathy (YouTube) · video/lecture · [link](https://www.youtube.com/watch?v=zduSFxRajkE) · retrieved 2026-07-12
> **Evidence grade:** B2 — highly credible single-author technical lecture (ex-OpenAI founding member, ex-Tesla AI director) with an accompanying open-source reference implementation; not peer-reviewed, but code and claims are independently verifiable and widely corroborated (Simon Willison, fast.ai, Hacker News coverage).

## Why this matters
Tokenization determines the literal units every model reasons over, and is directly upstream of inference cost, context-window budgeting, and cross-model compatibility (different model families use different tokenizers, which matters for any pipeline that compares or routes between models). This is the standard, most-referenced practical walkthrough of how BPE tokenizers are actually built and where they cause silent failures.

## Key claims
- **Tokenizers are a fully separate pipeline stage.** Tokenization has its own training set, its own training algorithm (Byte Pair Encoding), and after training exposes two functions — `encode()` (string → tokens) and `decode()` (tokens → string) — entirely independent of the language model itself.
- **BPE is built by iteratively merging the most frequent adjacent byte/token pair.** The lecture builds a GPT-style BPE tokenizer from scratch, showing how repeatedly merging the most common pair of tokens in a training corpus produces the final vocabulary.
- **Many "LLM weirdness" bugs trace back to tokenization.** Karpathy walks through real failure modes (poor arithmetic, spelling/character-counting errors, non-English/whitespace handling issues, trailing-whitespace bugs) that originate in how the tokenizer splits text, not in the model's reasoning per se.
- **Vocabulary/context accounting depends on tokenizer choice.** Different tokenizers (e.g. GPT-2/GPT-4/tiktoken variants) produce different token counts for the same text, which directly affects context-window usage and per-request cost — a routing-relevant fact when comparing models with different tokenizers.
- **The lecture ships a minimal reference implementation.** The accompanying `minbpe` code repository gives a from-scratch, readable BPE implementation, making the concepts independently reproducible rather than just asserted.

## Durable principles (the teaching)
1. Tokenization is not a cosmetic preprocessing detail — it is a design choice that shapes cost, context budget, and failure modes, and must be understood before optimizing inference spend or comparing models across vendors.
2. Cross-model cost/behavior comparisons are only meaningful when tokenizer differences are accounted for, since "1000 tokens" means different amounts of actual text depending on the model family.
3. Debugging strange model behavior should include checking whether the input is being tokenized in an unexpected way before attributing the failure to the model's reasoning.

## Applicability
- **Fleet engineering (cross-model validation, routing)** — When routing between model families for cost or comparing token-based cost estimates across a cascade, tokenizer differences must be normalized; this lecture is the reference for why raw token counts aren't directly comparable across models.
- **Synthex** — Content-length budgeting, prompt-cost estimation, and context-window planning for the content pipeline should account for tokenizer-specific behavior (e.g. non-English text, special characters) documented here to avoid silent truncation or cost surprises.

## Links & further reading
- [Let's Build the GPT Tokenizer (YouTube)](https://www.youtube.com/watch?v=zduSFxRajkE)
- [Simon Willison's notes on the lecture](https://simonwillison.net/2024/Feb/20/lets-build-the-gpt-tokenizer/)
