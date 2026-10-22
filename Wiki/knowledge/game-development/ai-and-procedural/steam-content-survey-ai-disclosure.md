---
title: "Steam Content Survey: AI Generated Content disclosure"
slug: steam-content-survey-ai-disclosure
domain: game-development
subtopic: generative-ai-policy
source_type: guidance
institution: "Valve (Steamworks documentation)"
authors: ["Valve"]
url: "https://partner.steamgames.com/doc/gettingstarted/contentsurvey"
published: undated
retrieved: 2026-10-22
evidence_grade: A2
jurisdiction: [AU, NZ]
game: [regulation, business-rule]
apprentice_year: 4
grounds: [restoration-world]
tags: [steam, generative-ai, disclosure, live-generated, pre-generated, guardrails]
status: draft
---
# Steam Content Survey: AI Generated Content disclosure

> **Source:** Valve · guidance · [Steamworks Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey) · retrieved 2026-10-22
> **Evidence grade:** A2 — the platform owner's own developer documentation; no date shown on the page, so it may have been revised since.

## Why this matters
If Restoration World ships on Steam, the AI section of this survey decides what we must declare about generated art, text and live LLM characters, and what guardrails we must describe.

## Key claims
- The AI section covers AI used to create content that ships with the game and is consumed by players, such as artwork, sound, narrative and localisation.
- Efficiency gains from AI development tools are stated as not the focus of this section.
- Pre-Generated AI (content made with AI tools in development and shipped): content must not be illegal or infringing, must be consistent with marketing materials, and is judged in pre-release review like non-AI content.
- Live-Generated AI (content created while the game runs): the same rules apply, and developers must describe the guardrails they put on the AI to stop it generating illegal content.
- Live-Generated AI adult-only sexual content is not permitted at this time.
- If the game connects to a paid live-generated AI service, access and payment must run through a Steam-supported method.
- After build and store page approval, some survey answers cannot be edited without contacting Steam Support.
- Jurisdiction note: US company platform rule; applies to AU and NZ developers who publish on Steam.

## Durable principles
1. Declare AI use honestly and consistently with the store page.
2. A live model needs written guardrails before submission.
3. Keep a record of which assets were AI-made.

## In the game
- **AI asset register, build team year 4 (our design):** tag every shipped image, voice line and text block as hand-made, AI-assisted or AI-generated, so the survey answer is a query, not a memory test.
- **Live-generation scope (our design):** if we ship live LLM clients, write the guardrail statement (topic limits, blocked content, grounding to vault notes) and keep it in the release checklist.
- **Paid LLM features (our design):** if live generation costs us money per call, build the cost into the price or a Steam-supported purchase, as the page requires.

## Links
- Source: [Steamworks Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)
- Related: [[owasp-llm-top-10-2025]], [[gallotta-llms-and-games-survey]], [[disr-voluntary-ai-safety-standard]]
