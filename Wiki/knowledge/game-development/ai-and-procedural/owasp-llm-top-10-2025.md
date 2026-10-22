---
title: "OWASP Top 10 for LLM Applications 2025"
slug: owasp-llm-top-10-2025
domain: game-development
subtopic: llm-safety
source_type: guidance
institution: "OWASP GenAI Security Project"
authors: ["OWASP GenAI Security Project"]
url: "https://genai.owasp.org/llm-top-10/"
published: 2025
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [regulation, decision]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [owasp, llm-security, prompt-injection, excessive-agency, unbounded-consumption]
status: draft
---
# OWASP Top 10 for LLM Applications 2025

> **Source:** OWASP GenAI Security Project · guidance · [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) · retrieved 2026-10-22
> **Evidence grade:** B2 — respected industry security body, current-edition list; the landing page gives one-line descriptions only, and the detailed risk pages were not read.

## Why this matters
Any live LLM character or tutor in the game is an attack surface: a player can try to talk it into leaking content, giving wrong rules or running up our bill.

## Key claims
- The current list on the page is the 2025 edition (IDs of the form LLM01:2025).
- LLM01:2025 Prompt Injection: the teaser reads "A Prompt Injection Vulnerability occurs when user prompts alter the..." (truncated on the landing page).
- LLM02:2025 Sensitive Information Disclosure: sensitive data can affect both the LLM and its application.
- LLM06:2025 Excessive Agency: the teaser reads "An LLM-based system is often granted a degree of agency..." (truncated on the landing page).
- LLM09:2025 Misinformation: applications relying on LLM output can be undermined by false or misleading content.
- LLM10:2025 Unbounded Consumption: the teaser reads "Unbounded Consumption refers to the process where a Large Language..." (truncated on the landing page).
- Jurisdiction note: US-based project; not law, but it is the common checklist behind security reviews in AU and NZ.

## Durable principles
1. Treat model output and player input as untrusted.
2. Give the model the minimum authority; it should not be able to write scores or unlock certificates.
3. Cap usage per player.

## In the game
- **No LLM touches assessment results, build team year 4 (our design):** the model can chat but cannot write a grade, unlock a tier or alter the certificate record (Excessive Agency).
- **Token budget per session (our design):** per-player and global caps with a scripted fallback when exceeded (Unbounded Consumption).
- **Persona jailbreak tests (our design):** a standing test set of injection attempts (client told to reveal the answer key) run before every release.

## Links
- Source: [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/)
- Related: [[gallotta-llms-and-games-survey]], [[ji-hallucination-survey]], [[disr-voluntary-ai-safety-standard]], [[steam-content-survey-ai-disclosure]]
