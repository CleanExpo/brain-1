---
title: "Progression and rewards domain"
slug: _domain
domain: game-development
status: draft
---
# Progression and rewards: scope and map

## Scope
Levels, stages, challenges, progression and reward systems for Restoration World and the CleanExpo247 hall: motivation theory (self-determination, flow), reward schedules, evidence on gamification, ethical design and Australian rules on loot boxes and simulated gambling, digital credentials (Open Badges 3.0, W3C Verifiable Credentials) as the link from in-game rank to real certificates, and retention metrics. Retrieved 2026-10-22. 14 notes; design ideas are labelled "our design". The apprentice_year on each note is the year the player or the build team first meets the idea, set by judgement: motivation and flow material is year 1 (tutorial and onboarding design), gamification evidence and dark patterns year 2 (stage and reward design), credential standards year 3 (certificate-gated unlocks), retention metrics year 4 (live operation).

## The 5 most useful findings
1. **Keep chance and money apart.** From 22 September 2024 Australian game classification sets a minimum of M for games with chance-linked paid items (loot boxes) and R 18+ for simulated gambling ([[knowledge/game-development/progression-and-rewards/au-games-guidelines-2023-gambling-like-content]]). The government evidence review links loot box and simulated gambling engagement to problem gambling, and says the cause is not proven ([[knowledge/game-development/progression-and-rewards/aifs-loot-box-simulated-gambling-harms-review-2022]]). Every unlock in Restoration World should be earned, shown and never sold at random.
2. **Design for three needs, not for points.** Autonomy, competence and relatedness predict whether players enjoy a game and return ([[knowledge/game-development/progression-and-rewards/ryan-rigby-przybylski-2006-motivational-pull-of-video-games]]). Expected rewards tied to a task can reduce interest ([[knowledge/game-development/progression-and-rewards/ryan-deci-2000-self-determination-theory]]). So the player-designed pathway, mentor and crew features matter more than badge counts.
3. **Gamification helps a little, and design decides how much.** The 2020 meta-analysis found small effects (g = 0.25 to 0.49), better with a game story and team competition combined with collaboration ([[knowledge/game-development/progression-and-rewards/sailer-homner-2020-gamification-of-learning-meta-analysis]]). The 2014 review warns about novelty effects ([[knowledge/game-development/progression-and-rewards/hamari-koivisto-sarsa-2014-does-gamification-work]]).
4. **Time is the hidden price.** Grinding, appointments and pay-to-skip are named dark patterns because players cannot foresee the cost ([[knowledge/game-development/progression-and-rewards/zagal-bjork-lewis-dark-patterns-in-game-design]]). Show expected time at each gate and never put an appointment on the career path.
5. **Rank can become a verifiable credential.** Open Badges 3.0 is built on W3C Verifiable Credentials and has fields for criteria, evidence, alignment to a standard, endorsement and signed proof ([[knowledge/game-development/progression-and-rewards/open-badges-3-0-specification-1edtech]], [[knowledge/game-development/progression-and-rewards/w3c-verifiable-credentials-data-model-2-0]]). Pair that with source-checked real certificates for recognition-of-prior-learning style unlocks. A badge records what the game issuer says; recognition as training is a separate decision (see the training-recognition domain).

## Canonical-source shortlist
- Law and evidence: the classification guidelines explanatory statement and the AIFS review (finding 1).
- Theory: Ryan and Deci 2000; Ryan, Rigby and Przybylski 2006; Sweetser and Wyeth 2005.
- Credential standards: 1EdTech Open Badges 3.0; W3C VC Data Model 2.0.
- Related folders: training-recognition (RPL, micro-credentials, ASQA), game-design, strategy-sim-design.

## Map to the game
Pathway choice and stage design follow SDT and GameFlow; reward design follows the schedule catalogue and the dark pattern checklist; ranks are issued as signed badges aligned to training unit codes; retention is measured by pathway progress, not mobile day-1 return. See also [[rw-four-year-progression]] and [[rw-assessment-mechanics]] in game-design, and [[asqa-rpl-credit-transfer-practice-guide]] in training-recognition.

## Open gaps
- **Csikszentmihalyi primary text:** the 1990 book Flow was not opened; flow is covered through Sweetser and Wyeth 2005 only. Look next: the book via a library, or a Csikszentmihalyi paper on games.
- **Australian classification of the finished game:** whether Restoration World, a training game, needs classification before sale, the exact Schedule 1 wording and the four new definitions (Paid Loot Box, Simulated Gambling and others) were not read. Look next: classification.gov.au Guidelines text and the Classification Board.
- **New Zealand:** NZ rules on loot boxes and classification were not read. Look next: NZ Department of Internal Affairs classification pages.
- **Consumer law and gambling regulators:** state gambling regulators and ACCC treatment of in-game purchases were not searched.
- **AIFS full detail:** only the executive summary of the 2022 review was used; the AIFS longitudinal paper on gaming and gambling cited by the explanatory statement was not opened.
- **Open Badges details:** Appendix B property definitions, the conformance and certification guide, and Badge Connect were not read. Whether Australian RTOs, the USI registry or any AU/NZ body accepts Open Badges 3.0 as evidence was not found. Look next: ASQA and Australian Government digital credentials work.
- **VC details:** securing mechanisms (section 4.12) and privacy (section 8) were not read in full; AU and NZ privacy law for a player credential wallet was not checked.
- **Achievement and skill-tree design:** no primary source on skill trees, unlock structures or achievement design (beyond the Hopson schedules) was found. Look next: GDC Vault talks on progression, and the achievement-design study (Groening and Binnewies 2019) that the meta-analysis cites.
- **Career-mode progression:** no developer postmortem of a career-mode or management-sim progression system (Football Manager, Two Point, Planet Zoo) was opened. Look next: GDC Vault postmortems.
- **Retention for training games:** no published retention benchmark for serious or vocational games was found; the GameAnalytics report excludes genre cuts this cycle, and no benchmark for virtual trade show attendance was found.
- **Hosted copies and dates:** the GameFlow and Hamari PDFs were read from third-party hosts, not the ACM or IEEE sites; the Zagal paper PDF shows no venue or date; the Open Badges and GameAnalytics pages show no original publication date.
- **Other retention sources:** several trade-blog retention articles surfaced in search and were not opened or used.
