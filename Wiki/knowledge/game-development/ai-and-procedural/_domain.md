---
title: "AI and procedural content: domain map"
slug: _domain
domain: game-development
status: draft
---
# AI and procedural content: scope and map

## Scope
How Restoration World and the CleanExpo247 hall can generate houses, damage scenarios, staff and client behaviour and tutor dialogue with algorithms and language models without breaking trust: procedural houses (WFC, grammars, learned layouts), generation taxonomies, evaluation of generated content, pacing directors, behaviour trees, LLM-driven characters and their risks, grounding in the vault, and platform and national rules on AI use. 17 notes, retrieved 2026-10-22. Ideas labelled "our design" are untested proposals.

## Five most useful findings
1. **WFC can fail, and a failed run is thrown away.** The algorithm is greedy and non-backtracking; on a contradiction it stops ([[karth-smith-wfc-constraint-solving]], [[gumin-wavefunctioncollapse-readme]]). Houses need a validator and a re-seed loop, and assessment houses may need a complete solver.
2. **Residential layout generation needs small, authored AU/NZ data.** The published method learned from 30 to 50 plans per network and ignores site and client factors ([[merrell-computer-generated-residential-layouts]]); grammars give labelled parts for moisture and fire spread ([[mueller-procedural-modeling-of-buildings]]).
3. **Measure the whole range, not examples.** Sample thousands of outputs and plot emergent metrics to find biases and holes ([[smith-whitehead-expressive-range]]); decide per content type whether it is necessary or optional ([[togelius-search-based-pcg-survey]]).
4. **A director that reads player strain can pace practice, not assessment.** Left 4 Dead raises and lowers event pressure from one intensity number ([[booth-ai-systems-of-left-4-dead]]); assessed runs must stay fixed and identical.
5. **LLM characters are possible but costly and fallible.** Generative agents cost thousands of dollars for 25 agents over two days and embellish memories ([[park-generative-agents]]); models hallucinate and comply too readily ([[gallotta-llms-and-games-survey]], [[ji-hallucination-survey]]). Ground answers in vault notes ([[lewis-retrieval-augmented-generation]]), keep the model away from grades and certificates ([[owasp-llm-top-10-2025]]), and declare AI use on Steam with written guardrails ([[steam-content-survey-ai-disclosure]]).

## Canonical-source shortlist
- Procedural houses: [[merrell-computer-generated-residential-layouts]], [[mueller-procedural-modeling-of-buildings]], [[karth-smith-wfc-constraint-solving]].
- Generation theory and evaluation: [[togelius-search-based-pcg-survey]], [[summerville-pcgml-survey]], [[smith-whitehead-expressive-range]], [[zheng-llm-as-a-judge]].
- NPC and director design: [[booth-ai-systems-of-left-4-dead]], [[colledanchise-behavior-trees]].
- LLM use and risk: [[park-generative-agents]], [[gallotta-llms-and-games-survey]], [[ji-hallucination-survey]], [[lewis-retrieval-augmented-generation]], [[owasp-llm-top-10-2025]].
- Rules: [[steam-content-survey-ai-disclosure]], [[disr-voluntary-ai-safety-standard]].

## Map to the game
Generation pipeline: scenario card to adjacency program to layout (WFC or grammar) to damage overlay to validator to range report. Characters: behaviour trees for staff, pre-baked LLM histories for clients, a few live LLM lines behind guardrails. Assessment mode is deterministic and AI-free in grading.

## Open gaps
- **Utility AI and GOAP:** no primary source on utility-based decision making or goal-oriented action planning was read. The GDC Vault talk page redirected to a maintenance page and the Orkin F.E.A.R. paper link returned 404. Look next: GDC Vault again, Dave Mark's published talks and the F.E.A.R. GOAP paper.
- **Behaviour tree origins in games:** the Halo 2 behaviour tree talk page returned a script-heavy page with no usable text. Look next: GDC Vault or a mirrored PDF.
- **Left 4 Dead talk provenance:** the slides show no event name or date. Look next: GDC or Valve publication listing.
- **Steam policy changes:** secondary reports (search results only, not used) mention Valve rewrote the AI disclosure rules around January 2026, narrowing disclosure of development tools. Look next: Valve's own news post and the current Steamworks page date.
- **Venues and years of three papers:** the Merrell, Mueller and Togelius PDFs were read but the extracted text did not show the venue line, so their publication years are left "undated". Look next: ACM or IEEE records.
- **LLM-specific evidence:** full text of the RAG, LLM-as-judge and hallucination papers was not read, only abstract pages. Look next: the arXiv PDFs.
- **Australian and NZ AI rules:** the Guidance for AI Adoption (21 October 2025) full text, Privacy Act duties for player data in prompts, and New Zealand's approach were not read. Look next: industry.gov.au, OAIC, NZ privacy commissioner.
- **LLM NPC cost today:** only the 2023 token-cost figure from the generative agents paper was read; current per-token prices and on-device models were not checked. Look next: provider pricing pages.
- **Client personality simulation:** no psychology or customer-behaviour source was read for modelling difficult clients. Look next: complaints-handling research and AFCA or fair trading complaint data.
- **Godot 4.7 specifics:** no Godot documentation was read on behaviour trees, navigation or threading for generation. Look next: docs.godotengine.org.
- **Evaluation in training games:** no source on validating generated scenarios for assessment fairness was read. Look next: educational measurement literature on item generation.
