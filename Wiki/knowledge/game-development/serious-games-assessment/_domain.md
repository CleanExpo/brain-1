---
title: "Serious games and assessment domain"
slug: _domain
domain: game-development
status: draft
---
# Serious games and assessment: scope and map

## Scope
What an RTO, a certification body or an employer could accept as evidence of competence coming out of a game or simulation, and how to design, log and validate that evidence. Covers evidence-centred design (Mislevy), stealth assessment (Shute), game-based assessment psychometrics (GlassLab), learning analytics format (ADL xAPI), validity frameworks (Messick and Kane, via Cook and Hatala), stakes-based evaluation rules (INACSL), simulator qualification precedents (FAA 14 CFR Part 60 and CASA Part 60), simulator fidelity (Hamstra), meta-analyses of games and simulation (Wouters, Clark, Cook), transfer of training (Neal), and VR trade training (Chan). Retrieved 2026-10-22. Notes carry evidence grades; design ideas are labelled "our design". Sitzmann (2011) and McGaghie are already in game-design and are linked, not repeated: [[sitzmann-simulation-games-meta-analysis]], [[mcgaghie-simulation-deliberate-practice]].

## The 5 most useful findings, in plain words
1. **Write the argument before the game.** The accepted method is to decide the claim ("this person can categorise water and set containment"), then the behaviour that would prove it, then the scenario that provokes the behaviour. Evidence-centred design has exactly these parts and a rule for how many scenarios are enough ([[mislevy-ecd-brief-introduction]], [[shute-2011-stealth-assessment-chapter]]).
2. **Game scores correlate only modestly with real tests.** Published in-game estimates mostly correlate 0.1 to 0.6 with outside measures; two worked studies got 0.18 and 0.36 to 0.40. Of 60 stealth-assessment studies sorted by purpose, 42 were still validation studies and only 4 used the scores to adapt the game ([[rahimi-shute-2023-stealth-assessment-method]], [[stealth-assessment-systematic-review-93-studies]]). So game-only evidence is practice or formative evidence until it is tied to an external measure.
3. **Evidence strength must match the stakes.** The game-assessment white paper and the healthcare simulation standard agree: a certificate-grade decision needs several tasks, a pilot-tested scenario, trained assessors, usually a second rater or recording, defined stop conditions, and prior practice in the same format ([[glasslab-psychometrics-game-based-assessment]], [[inacsl-2021-evaluation-of-learning-and-performance]], [[cook-hatala-2016-validation-primer]]).
4. **The precedent for trusting a simulator is outside qualification, not looks.** Flight simulators are qualified by a regulator against written tests, signed off by expert users, re-checked yearly, kept on record, and lose qualification when moved. Health simulation research says what matters is functional match to the real task, not photorealism ([[faa-14-cfr-part-60-fstd-qualification]], [[casa-part-60-synthetic-training-devices]], [[hamstra-2014-reconsidering-fidelity]]).
5. **Games help, modestly, and design decides how much.** Against ordinary teaching, serious games show small learning gains (d = 0.29, g = 0.33); gains are bigger when blended with other instruction, over several sessions, and in groups. Simulation beats no training by large margins in health education, but most of those studies were weak designs. For VR welding training, only 6 of 42 studies compared with traditional training ([[wouters-2013-serious-games-meta-analysis]], [[clark-2016-digital-games-meta-analysis]], [[cook-2011-simulation-meta-analysis-jama]], [[chan-2022-vr-ar-virtual-welding-review]]).

## Grading convention
Letters are source reliability in the Admiralty sense, not a peer-review flag: A is a regulator or official specification, B is usually reliable (peer-reviewed papers and meta-analyses, and the INACSL association standard), C is unrefereed work (white papers, author-hosted reports, in-progress reviews). Digits are credibility of the content as read.

## Canonical-source shortlist
- Assessment design: [[mislevy-ecd-brief-introduction]], [[shute-2011-stealth-assessment-chapter]], [[rahimi-shute-2023-stealth-assessment-method]].
- Validity and stakes: [[cook-hatala-2016-validation-primer]], [[glasslab-psychometrics-game-based-assessment]], [[inacsl-2021-evaluation-of-learning-and-performance]].
- Data format: [[adl-xapi-data-specification]].
- Accreditation precedent: [[faa-14-cfr-part-60-fstd-qualification]], [[casa-part-60-synthetic-training-devices]].
- Effectiveness and transfer: [[cook-2011-simulation-meta-analysis-jama]], [[wouters-2013-serious-games-meta-analysis]], [[clark-2016-digital-games-meta-analysis]], [[neal-2020-airplane-simulation-transfer-review]], [[chan-2022-vr-ar-virtual-welding-review]].
- Fidelity: [[hamstra-2014-reconsidering-fidelity]].

## Map to the game
Each scenario carries a stakes tier (practice, formative, course-grade, certificate-grade), a competency and evidence map, an xAPI statement stream, and a test guide that is re-run on every build. Certificate-grade attempts need an external-measure link, a second assessor on a replay, and stop conditions. The recognition route (partner RTO assessing, game producing evidence) sits in the training-recognition domain: [[asqa-online-training-assessment]], [[cppclo4104-restore-water-damaged-structures]], [[iso-iec-17024-2026-scope]]. For CleanExpo247, supplier demo challenges stay practice tier unless they meet the certificate tier. All of this is our design built on the sources above; none of it has been tested with an RTO or regulator.

## Open gaps
- **Full texts not read:** Wouters 2013, Clark 2016 and Cook 2011 were read as abstracts only; Hamstra 2014 and Neal 2020 as abstracts; Cook and Hatala 2016 partly. Look next: the journal pages (APA, SAGE, JAMA) for moderator tables and study quality.
- **Standards for Educational and Psychological Testing (2014):** only a description of the open-access files page and secondary summaries were seen. Look next: the PDF on testingstandards.net, Chapter 1 on validity.
- **Original ECD layers paper:** the ETS 2003 PDF link returned 404; the CRESST 2004 reissue was read instead. Look next: Mislevy, Steinberg and Almond 2003 in Measurement.
- **Transfer evidence:** Hays and colleagues' flight simulator review and transfer-effectiveness ratios were not reached. Look next: Military Psychology 1992, DTIC technical reports.
- **Simulator accreditation detail:** the FAA appendices (levels, tolerances), the CASA Part 60 Manual of Standards text and advisory circulars, and EASA and ICAO documents were not read. Look next: casa.gov.au legislation register, EASA CS-FSTD.
- **Health simulation accreditation:** programme accreditation bodies (SSH, Australian and New Zealand simulation bodies) not read. Look next: their standards pages.
- **Adult vocational validation:** none of the stealth-assessment sources read report a validation with adult trade learners. This is a research opportunity as well as a gap.
- **Recognised-game precedent in AU or NZ:** none found in these sources, consistent with the training-recognition domain gap. Look next: ASQA, NZQA and state accreditation registers.
- **xAPI beyond the data format:** the Communication part, profiles and cmi5 were not read. Look next: the xAPI-Communication.md file and the cmi5 specification.
- **Learning-analytics privacy:** Australian Privacy Act and NZ Privacy Act duties for storing player behaviour data, and consent for research use, were not researched. Look next: OAIC and the NZ Privacy Commissioner.
- **Fairness and bias in game-based scores:** differential performance by group, disability access and language were not covered beyond one design recommendation.
- **CleanExpo247:** no source here covers learning analytics or CPD recognition for trade-show content; the vault claim about the domestic show pipeline was not checked in this folder.
