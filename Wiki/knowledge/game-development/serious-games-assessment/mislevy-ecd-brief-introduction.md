---
title: "A Brief Introduction to Evidence-Centered Design (CSE Report 632)"
slug: mislevy-ecd-brief-introduction
domain: game-development
subtopic: assessment-design
source_type: paper
institution: "CRESST, UCLA (with Educational Testing Service authors)"
authors: ["Robert J. Mislevy", "Russell G. Almond", "Janice F. Lukas"]
url: "https://cresst.org/wp-content/uploads/R632.pdf"
published: 2004-05
retrieved: 2026-10-22
evidence_grade: C2
jurisdiction: [AU, NZ]
game: [curriculum, decision, scenario]
apprentice_year: 2
grounds: [restoration-world, restoreassist, carsi]
tags: [evidence-centered-design, ecd, assessment-design, student-model, evidence-model, task-model, simulation-assessment]
status: draft
---
# A Brief Introduction to Evidence-Centered Design (CSE Report 632)

> **Source:** CRESST, UCLA · paper · [A Brief Introduction to Evidence-Centered Design](https://cresst.org/wp-content/uploads/R632.pdf) · retrieved 2026-10-22
> **Evidence grade:** C2 — Full report read. Research-centre technical report by the framework's authors; the PDF carries no peer-review statement, so it is graded below the peer-reviewed items.
> **Jurisdiction note:** US source on test design. The method is jurisdiction-neutral; an AU RTO would still apply the Standards for RTOs on top.

## Why this matters
A certificate-grade game needs a written argument that links what the player does on screen to a claim about what they can do on a job site. This report is the plain-language statement of how to build that argument before building the game.

## Key claims
- The report treats an assessment as an evidentiary argument: reason from what students say, do or make to inferences about what they know or can do more broadly (Overview).
- The Conceptual Assessment Framework (CAF) names the design objects: student model, evidence models, task models, assembly model and presentation model, plus the delivery model (six in all, Figure 1 and the glossary).
- A student model holds variables for the knowledge and skills to be measured. They are unobservable, so belief about them is held as a probability distribution that is updated as evidence arrives (section "What Are We Measuring: The Student Model").
- An evidence model has two parts and tells you how to update belief about the student-model variables from the work product of a task (section "How Do We Measure It: The Evidence Model").
- A task model describes a family of tasks to be written, not one task. Tasks are made by filling in its variables and authoring the presentation material (section "Where Do We Measure It: The Task Model").
- The assembly model sets how accurately each student-model variable must be measured (targets) and how tasks must be balanced across the domain (constraints) (section "How Much Do We Need to Measure: The Assembly Model").
- The delivery side is four processes: activity selection, presentation, response processing and summary scoring, all writing to a results database (Figure 2).
- The worked simulation example is DISC, a dental hygiene problem-solving prototype. Its student model has six knowledge areas plus an overall proficiency, and each simulated-patient scenario informs two to four of them. The report states the prototype had no assembly model at that time (Figure 4 and the assembly model section).

## Durable principles
1. Decide the claim first, then the evidence that would support it, then the task that would produce the evidence. Build the scenario last.
2. One scenario template produces many scenarios. Authors vary task-model variables, not the measurement logic.
3. Evidence from one play-through is weak. The assembly model is where you decide how many and which tasks are enough for the claim you want to make.
4. Keep the evidence rules separate from the game code so an assessor can read and challenge them.

## In the game
- **Student model for a restorer (our design):** one competency node per trade skill (water category call, containment, drying plan, moisture mapping, scope writing, WHS), each held as a probability, not a pass/fail flag. Taught to the build team in year 2 (our judgement), because the water scenarios in year 2 are the first assessable ones.
- **Task model as a scenario template (our design):** a "water loss" template whose variables are building type, water category, time since loss, occupant traits and equipment on the truck. Each Restoration World scenario is a filled-in template, so difficulty is a variable, not a hand-tuned level.
- **Assembly rule (our design):** a certificate-grade attempt draws a balanced set of scenarios across categories and building types and stops only when the target precision is met. This is the "how much is enough" rule an RTO partner would ask to see.
- **CleanExpo247 hall (our design):** a supplier demo theatre that issues a product-competency badge could use the same four processes, with the supplier writing the task model and the hall owning the scoring record.

## Links
- Source: [A Brief Introduction to Evidence-Centered Design](https://cresst.org/wp-content/uploads/R632.pdf)
- Related: [[shute-2011-stealth-assessment-chapter]], [[rahimi-shute-2023-stealth-assessment-method]], [[glasslab-psychometrics-game-based-assessment]], [[cook-hatala-2016-validation-primer]], [[cppclo4104-restore-water-damaged-structures]], [[rw-assessment-mechanics]]
