---
title: "Game UX and accessibility"
slug: _domain
domain: game-development
subtopic: ux-accessibility
status: draft
---
# Game UX, onboarding and accessibility: scope and map

## Scope
Game UX, onboarding and accessibility for complex management games and adult learners and tradespeople: accessibility guideline sets (Game Accessibility Guidelines, Xbox Accessibility Guidelines, AbleGamers patterns), web accessibility (WCAG 2.2) for the web parts of Restoration World and CleanExpo247, Australian disability discrimination law, tutorials and onboarding in Football Manager and Paradox-style games, cognitive-psychology UX (Celia Hodent), colour-blindness prevalence and playtesting research. Retrieved 2026-10-22. Design ideas are labelled "our design".

## The 5 most useful findings (plain words)
1. **Set numbers, not feelings.** Microsoft's guidance gives exact floors: PC text 18 px at 1080p scalable to 200 percent, contrast 4.5:1 for normal text and 3:1 for large, 7:1 in a high-contrast mode ([[xag-101-text-display]], [[xag-102-contrast]]).
2. **Never use colour alone.** Every important signal, such as water category or a hazard, needs a second cue (shape, text, sound). Up to 8 percent of men of Northern European descent have red-green colour vision deficiency, and many do not know ([[xag-103-additional-channels-and-colour]], [[almustanyir-colour-vision-deficiency-2025]]).
3. **Tutorials pay off when the game is complex.** A 45,000-player study found tutorials raised play time by up to 29 percent in the most complex game and did nothing measurable in simpler ones, which argues for a full guided first job but not for tutorials on every screen ([[andersen-tutorials-games-varying-complexity]]).
4. **Football Manager's answer to depth is layers.** Navigation groups, bookmarks, search, a linked encyclopedia, replayable tutorials, and by the developer's account dedicated tutorial and accessibility teams after seeing newcomers quit in the first hour ([[fm26-mastering-ui-official]], [[fm26-jacobson-interview-onemoregame]]).
5. **The law applies to free services too.** Section 24 of the Disability Discrimination Act 1992 (Cth) covers goods, services and facilities "whether for payment or not"; WCAG 2.2 adds target-size, dragging and authentication rules that a trade-show platform and a certificate wallet will hit ([[dda-1992-goods-services-facilities]], [[wcag-22-recommendation]]).

## Canonical-source shortlist
- Guideline sets: [[game-accessibility-guidelines-full-list]], [[xbox-accessibility-guidelines-overview]], [[able-gamers-apx-patterns]].
- Numbers to build to: [[xag-101-text-display]], [[xag-102-contrast]], [[xag-103-additional-channels-and-colour]], [[xag-107-input]].
- Web and law: [[wcag-22-recommendation]], [[wcag-22-target-size-minimum]], [[wcag-22-accessible-authentication-minimum]], [[dda-1992-goods-services-facilities]].
- Onboarding and research: [[andersen-tutorials-games-varying-complexity]], [[fm26-mastering-ui-official]], [[fm26-jacobson-interview-onemoregame]], [[hodent-gdc-podcast-game-ux]], [[hodent-gdc-masterclass-psychology-game-ux-2021]], [[denisova-playtesting-indie-gur-2024]], [[almustanyir-colour-vision-deficiency-2025]].

## Map to the game
Planned (our design): Restoration World (game client): a settings floor from the XAG numbers, redundant coding on all hazard and category signals, a tiered tutorial with a no-fail practice yard, an in-game encyclopedia plus global search, and a playtest panel drawn from the trade. CleanExpo247: WCAG 2.2 test list for hall and booth pages, keyboard-only booking route, exhibitor content rules for captions and text alternatives, accessible sign-in. Apprentice year: year 1 for player-facing UX and the build-team floor; years 3 and 4 for web, law and the business track.

## Open gaps
- **AU and NZ web policy:** which WCAG version the Australian Government and the NZ Web Accessibility Standard require. The AU Digital Service Standard page timed out; the NZ standard pages returned empty text. Search snippets suggest NZ Standard 1.2 requires WCAG 2.2 and 1.1 required WCAG 2.1, but this was not read on the page and is not used. Look next: digital.govt.nz web accessibility standard pages, digital.gov.au.
- **Australian Human Rights Commission advisory notes:** the World Wide Web Access notes returned HTTP 403 and were not read. A search summary said the Commission recommends WCAG AA and that the 2014 version 4.1 is no longer current; that is unverified. Look next: humanrights.gov.au, a saved copy.
- **Current DDA compilation:** the compilation read is dated 17 October 2023; the register lists one dated October 2026 (C2026C00456) not read. Also not read: ss 5 and 6 (direct and indirect discrimination), the Disability Standards for Education, state discrimination laws, and NZ law (Human Rights Act 1993, Disability Rights).
- **Game accessibility in other XAGs:** XAGs 104 to 106 and 108 onward (audio, subtitles, difficulty, UI navigation, cognitive) were not read. Look next: learn.microsoft.com xbox-accessibility-guidelines pages.
- **Paradox onboarding:** the Victoria 3 developer diary 51 (tutorial) returned HTTP 500 and then a browser check; only a search summary was seen and is not used. Look next: the Paradox forum diary, Crusader Kings III tutorial diaries, GDC talks by Paradox UX staff.
- **Hodent primary talks:** the GDC Vault talk pages are members-only or under maintenance, and no slides were opened. Look next: GDC YouTube 2015 talk, her book The Gamer's Brain (publisher page), her UX Summit sessions.
- **Cognitive load in learning games:** a 2021 review by Skulmowski and Xu in Educational Psychology Review was found by search but the publisher page redirected to a login, so it is not used. Look next: author copies, ResearchGate, Kalyuga and Plass 2009.
- **Playtesting methods:** only one paper's abstract was read. The Games User Research textbook (Drachen, Mirza-Babaei, Nacke 2018), Microsoft Games User Research material and the Desurvire playability heuristics were not opened.
- **Football Manager accessibility settings:** the official FM26 page read says nothing about text size or contrast; a press report of a UI change to larger text and better contrast came from a Korean-language and a German-language article and was not read. FM27 accessibility news (October 2026) was seen only in a search listing. Look next: the Football Manager features pages and release notes.
- **Adult learners:** nothing yet on adult-learning and older-user research, or on the UX of RTO and TAFE online platforms. Look next: AQF and ASQA learner-engagement material, Nielsen Norman Group studies on older adults, and Australian Digital Inclusion Index.
- **Information density in strategy UIs:** no primary source on dense dashboards (Paradox, Civilization, Cities: Skylines). Look next: GDC UX Summit talks, developer diaries.
- **Mobile versus desktop:** only XAG 107 touch-target numbers and WCAG 2.5.8 were read; no data on trade audiences' device use. Look next: ACMA, ABS device-use surveys.
- **AbleGamers pattern detail:** only the landing page was read, not individual pattern pages.
