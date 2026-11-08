---
title: "Game production and business domain"
slug: _domain
domain: game-development
status: draft
---
# Game production and business: scope and map

## Scope
What a small team needs to know to build, release and sell Restoration World (a Godot 4.7 strategy and simulation game that trains Professional Restorers and Property Managers in Australia and New Zealand) and to run the CleanExpo247 hall as a business: government funding and tax support, Australian classification, consumer, privacy and spam law, release platforms (Steam, itch.io, Apple, web), LMS delivery standards, playtesting and live operations, business models and market data. Retrieved 2026-10-22. Notes carry evidence grades; design ideas are labelled "our design". Nothing here is legal or tax advice.

## The 5 most useful findings, in plain words
1. **The public-versus-B2B line decides the money.** The Digital Games Tax Offset excludes games made primarily for corporate or institutional purposes ([[dgto-factsheet-2023]]), and the Screen Australia Games Production Fund names training simulations and B2B products as ineligible ([[screen-australia-games-production-fund-guidelines]]). A public Restoration World edition could qualify; an employer-only product cannot. Build them as two editions.
2. **The Forward+ client cannot run in a browser.** Godot 4 web export is WebGL 2.0 with the Compatibility renderer only ([[godot-exporting-for-the-web]]). Any LMS or itch.io web edition is a separate, lighter build, and progress must go to the LMS using SCORM 1.2 or cmi5 ([[scorm-com-elearning-standards-timeline]], [[cmi5-project-overview]]).
3. **Refund rights cannot be contracted away.** The ACCC and the courts treat games sold online as subject to the Australian Consumer Law whatever the seller's home country ([[accc-sony-playstation-penalty-digital-games]]).
4. **Rewards must not be sold as random draws.** Paid loot boxes force a minimum M rating and simulated gambling forces R18+ ([[classification-gambling-like-games-content-2023]]), and a rating belongs to one version of the game ([[australian-classification-classify-once]]). Earned-by-skill rewards avoid both.
5. **Assume the Privacy Act and the new children's code apply.** The small-business exemption has many exceptions ([[oaic-small-business-privacy-act-coverage]]), apprentices can be minors, and the Children's Online Privacy Code is due for registration by 10 December 2026 ([[oaic-childrens-online-privacy-code]]). Marketing needs recorded consent ([[acma-avoid-sending-spam]]).

## Canonical-source shortlist
- Funding and tax: [[dgto-factsheet-2023]], [[screen-australia-games-production-fund-guidelines]], [[vicscreen-digital-games-funding]].
- Law: [[australian-classification-classify-once]], [[classification-gambling-like-games-content-2023]], [[accc-sony-playstation-penalty-digital-games]], [[oaic-small-business-privacy-act-coverage]], [[oaic-childrens-online-privacy-code]], [[acma-avoid-sending-spam]].
- Platforms: [[steam-direct-onboarding-and-fee]], [[steam-playtest-feature-guide]], [[steam-early-access-guide]], [[itch-io-payments-and-revenue-share]], [[apple-app-review-guidelines-business-rules]], [[godot-exporting-for-the-web]].
- LMS delivery: [[cmi5-project-overview]], [[scorm-com-elearning-standards-timeline]].
- Business and market: [[ijsg-business-models-serious-games]], [[igea-agds-fy2025-industry-snapshot]].

## Map to the game
Year 1 of the build: engine and platform limits (web renderer). Playtesting from the first vertical slice. Year 4 for the player-founder: the studio-business track (funding eligibility, licence models, refund terms, consent, release calendar, live-ops cadence). CleanExpo247: consent-based lead capture, no list trading, booth links only to live store pages.

## Open gaps
- **Vertical slice and milestone method:** the GDC Vault talk "The Vertical Slice" (Volition, session 1022328) returned a maintenance page, so no production-method source is used. Look next: GDC Vault when back up, developer postmortems, Screen Australia Trends Report.
- **Small-team scoping and cost data:** no primary source on team size, burn rate or schedule for a game of this size. Look next: IGEA FY2025 FAQ PDF (igea.net/wp-content/uploads/2026/03/FAQ-Australian-game-development-survey-FY2025-results.pdf), Screen Australia Trends Report.
- **Serious-games market size and B2B pricing:** no per-seat, enterprise or subscription price points and no training-games market size were found. The one paper read (abstract only) covers business models, not prices. Look next: IDATE serious games market study, Learning Technologies reports, quotes from LMS vendors, direct buyer interviews.
- **DGTO detail:** the DGTO Guidelines (arts.gov.au publication page returned 503) and Division 378 text were not read, so the meaning of "primarily for institutional purposes" and the stacking rules are untested. Look next: arts.gov.au DGTO Guidelines and Glossary, a provisional certificate application, an ATO ruling.
- **Other state funds:** only VicScreen was read, and not its guidelines. Look next: Screen Queensland, Screen NSW, ScreenWest, Screen Tasmania, Screen Canberra, SA Film Corporation; and NZ Film Commission and NZ Game Developers Association.
- **Consumer law text:** the ACL provisions (Schedule 2, ss 54 to 64) were not read as text, and the consumer definition for corporate licences is unchecked. The legislation.gov.au page returned only a table of contents. Look next: AustLII copy, ACCC consumer guarantees pages, Federal Court judgment ACCC v Valve.
- **Classification detail:** the Guidelines for the Classification of Computer Games 2023 text, the rating for graphic or distressing restoration scenes, and whether an educational or training game is exempt from classification were not read. Look next: classification.gov.au guidelines and exemptions pages, IARC questionnaire.
- **Privacy Act text and tranche 2 reforms:** APP guidelines, notifiable data breach duties and penalties were not read. Look next: OAIC APP guidelines, Privacy Act 1988 on legislation.gov.au.
- **Spam penalties and NZ:** penalty amounts for the Spam Act and New Zealand's Unsolicited Electronic Messages Act 2007 were not read. Look next: ACMA enforcement pages, legislation.govt.nz.
- **New Zealand generally:** NZ classification (Classification Office), Consumer Guarantees Act 1993, Privacy Act 2020 and NZ funding were not covered. Look next: legislation.govt.nz, classificationoffice.govt.nz, nzfilm.co.nz.
- **Platform commissions:** Steam's revenue share, Apple and Google Play commissions, Google Play policies and console programs were not read. Look next: Steamworks documentation (distribution agreement), Apple Developer Program fee pages, Play Console help.
- **LMS market in AU/NZ:** which LMS products used by Australian restoration employers and RTOs accept SCORM 1.2, 2004 or cmi5 is unknown. Look next: vendor documentation, CARSI's own LMS, a partner RTO.
- **Primary-source check of the trade-show pipeline claim:** the vault note that the domestic show pipeline is contracting and that an accreditation and training vacuum followed the collapse of a major organiser in 3/2025 was not verified here. Look next: ASIC and administrator notices, Exhibition and Event Association of Australasia, news from the time. No claim in this folder depends on it.
- **Live operations and playtest method:** only the Steam tools were read, not research on playtesting design or retention. Look next: peer-reviewed games user research, GDC talks, Screen Australia Trends Report.
