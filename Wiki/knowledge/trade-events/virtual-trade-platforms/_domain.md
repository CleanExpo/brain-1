---
title: "Virtual trade platforms"
slug: _domain
domain: trade-events
status: draft
---
# Virtual and hybrid trade show platforms: scope and map

## Scope
What worked and failed for virtual and hybrid trade shows and 3D virtual worlds after COVID-19: vendor rise and decline (Hopin, ON24, Cvent), metaverse expos, engagement data, networking, always-on showrooms, accessibility and browser 3D (WebGL, WebGPU, Godot web export). Written for the CleanExpo247 Virtual Trade World and its Disaster Recovery hall, and for Restoration World's business scenarios. Retrieved 2026-10-22. Fifteen notes; vendor marketing pages were not used. Design ideas are labelled "our design". Grade key: the letter is the source type (A official, standards or peer-reviewed; B industry or reference; C trade press); the number is the limitation (1 none material, 2 partial read or scope, 3 abstract only or preliminary).

## The five most useful findings (plain words)
1. **Forward+ will not run in a browser.** Godot's own web export page says Godot 4 targets only WebGL 2.0 with the Compatibility renderer, and WebGPU is not supported yet ([[godot-web-export-docs]], [[mdn-webgpu-api]]). The hall needs a separate, lighter build.
2. **Big virtual-conference products lost customers when in-person returned.** ON24 revenue fell 10% in 2024 and it says some Virtual Conference buyers no longer need large-scale virtual events ([[on24-form-10k-fy2024]]); Hopin's assets sold for $15 million upfront (up to $50 million) against a $7.75 billion peak valuation, per trade press ([[hopin-events-sale-to-ringcentral-2023]]). Cvent's filing frames the future as hybrid ([[cvent-form-10k-fy2022]]).
3. **Networking is where online loses.** In UFI and Explori's 9,000-response survey, 77% of exhibitors and 83% of visitors said face-to-face networking was much better ([[ufi-explori-global-recovery-project-2020]]). In one conference's logs only 20.3% used networking rooms and 19% of invitations became conversations ([[sips-2021-virtual-conference-platform-study]]).
4. **Platforms and metaverse venues get shut or fade.** Mozilla ended Hubs (final day 31 May 2024), Meta announced Workrooms would end on 16 February 2026 (completion not checked), and Decentraland's fashion week reported a 76% attendance fall ([[mozilla-hubs-shutdown-2024]], [[meta-horizon-workrooms-shutdown-2026]], [[decentraland-metaverse-fashion-week-2023]]). Build for a browser, with data export and a self-hostable path.
5. **The virtual layer works best around a live event.** Research frames the virtual fair as a catalyst before and after the physical one, and as a funnel to a flagship live show ([[sarmento-simoes-trade-fairs-engagement-platforms-2019]], [[ufi-explori-global-recovery-project-2020]]). Accessibility rules (captions, keyboard use, orientation reset) are a build requirement ([[w3c-wcag-22]], [[w3c-xr-accessibility-user-requirements]]).

## Map to the game
Hall mechanics: booth position, networking funnel metrics, hybrid event cards, vendor-failure and market-shift scenarios, honest analytics (unique visitors, peak concurrency, return visits), an accessibility publishing check. Tech: Compatibility-renderer web build, feature detection with a 2D fallback.

## Open gaps
- **Australian trade show contraction (unverified):** the vault claim that a major show organiser collapsed in 3/2025 was searched twice (standard and extended) and no report was found. This is a statement about the searches, not about the event. Look next: ASIC insolvency notices, Exhibition and Event Association of Australasia (EEAA) releases, Exhibition News, Business Events News.
- **Hopin sale price primary source:** the RingCentral SEC filing was not opened; the price rests on Skift. Look next: RingCentral 8-K or 10-Q for the third quarter of 2023 on sec.gov.
- **Mozilla's own announcement:** support.mozilla.org page returned a browser challenge; dates rest on Road to VR. Look next: Mozilla blog post of 15 February 2024.
- **Meta primary notice:** Meta's support page was not opened; Workrooms closure rests on Engadget. Not checked whether it ran on schedule.
- **Dumbell and Haddow (2024) on in-person versus virtual conference impacts (Information Research):** surfaced in search but the page could not be opened. Look next: informationr.net volume 29 issue 3.
- **Other vendors:** vFairs, Swapcard, 6Connex and Zoom Events were not covered by a primary or independent source; only vendor pages exist. Look next: Zoom and RingCentral filings, Swapcard or vFairs independent case studies.
- **Cvent filing:** only the first third was read; virtual events revenue, risk factors and MD&A were not. Look next: the same filing from offset 100,000 characters.
- **Hubs and metaverse expo engagement:** no independent per-session data; third-party analytics (a firm named GEEIQ) was seen in a search snippet only and is not used.
- **Matchmaking and buyer rooms:** no peer-reviewed deployment study found (two searches); results were vendor blogs. Look next: ACM CSCW, CHI and CHI PLAY proceedings on conference networking.
- **Lead capture and analytics:** no independent measurement of exhibitor lead outcomes at virtual fairs; vendor figures were not used.
- **Accessibility law in AU and NZ:** how the Disability Discrimination Act 1992 (Cth) and NZ rules apply to a trade hall was not read. Look next: Australian Human Rights Commission and NZ Government accessibility standard.
- **WebGPU in Godot:** the stable docs say unsupported; the roadmap and AU or NZ browser share were not checked. Look next: Godot GitHub proposals, caniuse.
- **WCAG 2.2 detail:** pixel size for 2.5.8 and the list of new criteria were not read.
