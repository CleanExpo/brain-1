---
title: "14 CFR Part 60: Flight simulation training device initial and continuing qualification and use"
slug: faa-14-cfr-part-60-fstd-qualification
domain: game-development
subtopic: simulator-accreditation
source_type: regulation
institution: "Federal Aviation Administration (via the Electronic Code of Federal Regulations)"
authors: ["US Federal Aviation Administration"]
url: "https://www.ecfr.gov/current/title-14/chapter-I/subchapter-D/part-60"
published: 2024-11-21
retrieved: 2026-10-22
evidence_grade: A1
jurisdiction: [AU, NZ]
game: [regulation, equipment, business-rule]
apprentice_year: 4
grounds: [restoration-world, restoreassist, carsi]
tags: [flight-simulator, qualification, fstd, continuing-qualification, quality-management, accreditation-precedent]
status: draft
---
# 14 CFR Part 60: Flight simulation training device initial and continuing qualification and use

> **Source:** Federal Aviation Administration · regulation · [14 CFR Part 60 on eCFR](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-D/part-60) · retrieved 2026-10-22
> **Evidence grade:** A1 — Current regulation text read via the eCFR full-text feed (section citations shown below). The date is the latest amendment cited in section 60.1 (Amdt. 60-8, 21 November 2024). Appendices were not read in detail.
> **Jurisdiction note:** United States rule. Australia has its own Part 60 under CASA (see [[casa-part-60-synthetic-training-devices]]); nothing here binds an AU or NZ trainer.

## Why this matters
This is the best-developed precedent for accrediting a simulator as a training and checking device. It shows what a regulator wants in order to let a simulated hour count: proof the device behaves like the real thing, repeated checking, and records.

## Key claims
- Part 60 sets the rules for initial and continuing qualification and use of all aircraft flight simulation training devices used to meet training, evaluation or flight experience requirements for crew certification (section 60.1(a)).
- The detailed Qualification Performance Standards sit in appendices: A airplane flight simulators, B airplane flight training devices, C helicopter simulators, D helicopter training devices, E quality management systems, F definitions (section 60.4).
- Initial qualification needs a management representative's signed statement. It confirms that the device's performance and handling represent the aircraft, as judged by a pilot who flew all the listed Operations Tasks, and that the systems and cockpit represent the aircraft. Exceptions must be noted and the names of those who judged kept available (section 60.15(b)).
- A sponsor may not offer a device for required training or evaluation unless it completes the objective tests each year as the standard specifies and a functional preflight check within the preceding 24 hours (section 60.19(a)).
- Continuing qualification evaluations consist of objective and subjective tests. The sponsor schedules them with the regulator at least 60 days before due, and may not use the device if it has not passed an evaluation within the stated time frame (section 60.19(b)).
- Qualification is lost automatically if the device is not inspected as required, is physically moved to a different location, or the master qualification test guide is missing and not replaced within 30 days. Restoration needs a passed evaluation (full or partial, as the FAA office decides) or the office's written advice that none is needed (60.27(b)). Loss also occurs if the device is not used in the approved training program without the 60.7(d)(2) statement (60.27(a)(1)).
- Sponsors must keep the test guide and its amendments, modification records, the last qualification evaluations, objective test results for 2 years, and a discrepancy log for 2 years (sections 60.20, 60.31(a)).
- Section 60.1(c) says falsification rules apply to anyone using a device for required training or flight experience, but it refers to section 60.33, which is shown as Reserved in the current eCFR text, so the operative falsification rule was not located.

## Durable principles
1. A simulator earns credit by being qualified at a stated level, by an outside body, against written tests, and it can lose that qualification.
2. Qualification mixes objective tests (measured performance) with subjective evaluation by expert users.
3. Records and honesty rules (no falsification) are part of the accreditation, not an extra.
4. Moving or changing the device resets trust.

## In the game
- **Scenario qualification pack (our design):** each certificate-grade scenario ships with a "master test guide": the fixed inputs, expected outputs (for example the moisture readings after a set time) and the version. Regression tests re-run it on every build, the equivalent of the annual objective tests. Taught in year 4 of the build (our judgement), when partner recognition is sought.
- **Expert walkthrough record (our design):** a named senior restorer plays the scenario and signs that behaviour, equipment and cues match real practice, with exceptions noted, mirroring the section 60.15(b) statement.
- **Loss of qualification on change (our design):** a physics or rules change to a scenario invalidates its certificate-grade status until it passes the test guide again.
- **Log retention (our design):** keep objective test results and an issue log for at least 2 years, and make falsification of scores a banned act in the player and partner terms (Part 60 does not supply the rule).

## Links
- Source: [14 CFR Part 60 on eCFR](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-D/part-60)
- Related: [[casa-part-60-synthetic-training-devices]], [[hamstra-2014-reconsidering-fidelity]], [[neal-2020-airplane-simulation-transfer-review]], [[adl-xapi-data-specification]], [[iso-iec-17024-2026-scope]], [[cppclo4104-restore-water-damaged-structures]]
