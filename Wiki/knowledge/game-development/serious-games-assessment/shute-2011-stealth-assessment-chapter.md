---
title: "Stealth Assessment in Computer-Based Games to Support Learning (Shute 2011)"
slug: shute-2011-stealth-assessment-chapter
domain: game-development
subtopic: stealth-assessment
source_type: paper
institution: "Florida State University; Information Age Publishing (Computer Games and Instruction)"
authors: ["Valerie J. Shute"]
url: "https://myweb.fsu.edu/vshute/pdf/shute%20pres_h.pdf"
published: 2011
retrieved: 2026-10-22
evidence_grade: B2
jurisdiction: [AU, NZ]
game: [curriculum, decision, staff-skill]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [stealth-assessment, shute, evidence-centered-design, bayesian-network, flow, game-based-assessment]
status: draft
---
# Stealth Assessment in Computer-Based Games to Support Learning (Shute 2011)

> **Source:** Florida State University · paper (book chapter, pp. 503-523) · [Shute 2011 chapter, author copy](https://myweb.fsu.edu/vshute/pdf/shute%20pres_h.pdf) · retrieved 2026-10-22
> **Evidence grade:** B2 — Chapter read in full from the author's own site. Edited book chapter, so lighter review than a journal paper, and the two worked examples are models, not validated studies.
> **Jurisdiction note:** US research. Schools-age examples; the method transfers to adult vocational play but this chapter does not test that.

## Why this matters
This is the founding statement of stealth assessment: score a player from what they do during play, without a test screen. It is the main route to getting assessment evidence out of a game without breaking immersion.

## Key claims
- The author says she first used the term "stealth assessment" formally in 2005 at an AERA symposium (p. 503).
- Stealth assessment is woven into the learning environment, gathers performance data continuously, and stores inferences in a dynamic learner model. It aims to support flow and to cut test anxiety while "not sacrificing validity and reliability" (pp. 504-505).
- It rests on evidence-centered design, with three models: a competency model (what to assess), an evidence model (what behaviour reveals it) and a task model (what tasks elicit that behaviour). For games she uses the term "action model" for the task model, because action sequences, not single answers, carry the evidence (pp. 510-511).
- Traditional tests treat each answer as an independent data point, whereas actions in a game depend on earlier actions, so classical scoring does not fit. Bayesian networks are her chosen tool to update competency beliefs from action sequences (pp. 509-512).
- Two worked examples: systems thinking in Quest Atlantis: Taiga Park, and creative problem solving in The Elder Scrolls IV: Oblivion. In the Oblivion example the novelty and efficiency indicator values (0 to 1) came from two game experts, who gave very similar estimates that were averaged (pp. 516-517). The chapter says the models were being validated through expert review, not against a criterion test (p. 505).
- Named challenges: choosing the grain size of the competency model; tracing individual contribution in collaborative quests; subjective scoring of written products; and balancing free exploration against structured data collection (p. 518).
- Competency estimates can be shown to the player as progress bars and used to select the next quest (p. 519).

## Durable principles
1. Decide the competencies first, then list the in-game actions that count as evidence, then write the rules that turn actions into belief.
2. Evidence from a sequence of actions is dependent evidence. Score it with a model built for that, not by adding up right answers.
3. Too coarse a competency model gives vague evidence; too fine a model costs more than it returns.
4. If the player cannot tell they are being assessed, a bad score cannot punish them for anxiety. Show the evidence to the assessor and learner afterwards.

## In the game
- **Hidden assessment layer (our design):** every decision in a water or fire scenario (category call, PPE, containment before extraction, dispose versus dry) is logged as an indicator that feeds a per-skill belief. The player sees skill bars on the staff screen, as the chapter suggests for progress indicators. Year 2 for the build team (our judgement).
- **Grain size rule (our design):** start with 6 to 10 competency nodes per scenario family, not one per clause of a standard, then split a node only when the data show it is hiding differences.
- **Exploration versus evidence (our design):** open scenario starts are allowed, but certificate-track scenarios fix a minimum set of must-see decisions so the assessor gets comparable evidence.
- **Caution for certificates:** the chapter does not show criterion validity for either example, so no "certified" claim can lean on it alone; see [[rahimi-shute-2023-stealth-assessment-method]] for the validation step.

## Links
- Source: [Shute 2011 chapter, author copy](https://myweb.fsu.edu/vshute/pdf/shute%20pres_h.pdf)
- Related: [[mislevy-ecd-brief-introduction]], [[rahimi-shute-2023-stealth-assessment-method]], [[stealth-assessment-systematic-review-93-studies]], [[glasslab-psychometrics-game-based-assessment]], [[rw-assessment-mechanics]]
