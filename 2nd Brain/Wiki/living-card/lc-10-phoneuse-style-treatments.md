---
title: "Living Card research 10 — PhoneUse launch-film style, and how each business uses it"
type: wiki
updated: 2026-10-23
tags: [living-card, video, launch-film, restoreassist, style-reference, australian, branding]
---

# Living Card research 10 — the PhoneUse style, made Australian and on-brand

Phill (23/10/2026): find the style of Abdulla Ababakre's PhoneUse launch video and use something similar for the RestoreAssist marketing video, then find "like" videos for the other businesses. Then: **"We are Australian and need to maintain company branding."** So we borrow the *structure and pacing* only. Every frame uses the business's own colours, logo, real product screens, Australian settings, Australian voice and Australian English.

Tags: `[VERIFIED]` = observed this session (file, frame or URL). `[INFERENCE]` = reasoned from named verified material.

## 1. The reference

- Post: https://x.com/abdullababakre/status/2112971597648978044, posted 21/10/2026. 46 s, 1920x1080, 24 fps. 2,068,160 impressions, 3,258 bookmarks, 2,968 likes at capture [VERIFIED: X API, 23/10/2026].
- Downloaded once for frame analysis only. It is not stored in the wiki or the repo, and none of its footage, music or look is reused.

### Beat sheet (frames sampled every 2 s) [VERIFIED: contact sheets]

| Time | What happens | Device |
|---|---|---|
| 0–2 s | Founder to camera, phones on stands behind him, words appear either side of his head | Kinetic captions, person first |
| 2–9 s | White UI scene: big cursor types a request; a phone shows the agent working; a checklist ticks: "Opening the app ✓ Selecting location ✓ Confirming payment" | The product *doing the job*, step by step |
| 10–13 s | Night city, founder walking: "AI agents can already use computers… but the world runs on phones" | The problem, in one line |
| 14 s | Black-and-white lifestyle photo in a rounded card | Emotion beat |
| 16 s | Dot-particle swirl, "introducing PhoneUse" | Category reveal |
| 18–24 s | "They can see notifications", glass notification card; floating app icons | Capabilities, one per line |
| 26–35 s | Four use cases on phone mockups, whip-blur between them | Proof by montage |
| 36–39 s | Floating pill tags: Marketing · App automation · App testing | Who it's for |
| 42–46 s | End card: domain + "Start today" over a phone lock screen | One action |

**Why it works** [INFERENCE: from the beats above and the engagement numbers]: it never explains the technology. It shows a real task being finished, in steps a viewer can tick off themselves. Bright product scenes alternate with dark human scenes, so the eye resets every 4–6 s. There are no hard cuts (an ffmpeg scene check at 0.3 found none) [VERIFIED], only motion carried between scenes. One idea per line, one action at the end.

**Arc to reuse:** problem → name the category → reveal → three capabilities → use cases → who it's for → one action.

## 2. Brand and Australian rules for every film

- **Colours, logo and screens come from the business's own live site and brand kit, never from the reference.** Re-read the site's CSS before each film; this page records only what was read on 23/10/2026.
- **Real product screens only** (captured from the live app or site). Any generated scene goes through `lib/services/ai/image-generation.ts` with owned reference photos. No owned photos means no scene (`.claude/rules/real-images-only.md`).
- **Australian settings:** Australian houses (Queenslander, brick veneer, unit block), Australian weather events (east-coast low, hail, burst pipe), Australian insurers named only with permission, 230 V gear, metric units, AUD, DD/MM/YYYY on screen, Australian English captions.
- **Voice:** an Australian voice (the demo pipeline uses ElevenLabs "Steve – Australian Male" at speed 0.9). Plain, warm and dry, not American hype.
- **Claims:** every on-screen claim must already be on the business's own site and be provable (ACL; see [[lc-09-demo-videos]]). Tick YouTube's altered or synthetic content box.
- **Business, not launch:** the films market each Unite Group business to its own customers. Synthex stays internal; its film is for the group, not for sale.

## 3. RestoreAssist — 45–60 s treatment

**Brand read from https://restoreassist.app on 23/10/2026** [VERIFIED: page CSS and meta]:
- Deep navy `#0B1F3A`, `#1C2E47` (the app's own capture button colour), steel blue `#3B6D8C`, cyan `#06B6D4`, warm tan `#D4A574`, white.
- Site line: "restoration management software for contractors in Australia and New Zealand — field capture, IICRC-aligned reports, scopes, and invoices in one workspace."

**Look.** Navy night scenes for the problem; clean white-and-navy app scenes for the product; the cyan used only for ticks and the moving highlight; the tan for warm human moments. Captions in white on navy, word by word, sitting beside the speaker, never over the face.

| # | Time | Picture | Words on screen / voice |
|---|---|---|---|
| 1 | 0–3 s | A restorer (real team member, filmed on an iPhone) at a flooded Brisbane laundry, torch on. Kinetic words either side. | "Every water job is a race." |
| 2 | 3–9 s | White scene. RestoreAssist on an iPhone mockup. Checklist ticks in cyan: **Job opened ✓ Photos tagged ✓ Moisture readings ✓ Report sent** | "RestoreAssist does the paperwork while you do the job." |
| 3 | 9–13 s | Navy dusk, ute in a driveway, the restorer at 10 pm with a laptop on the tailgate. | "Because the job doesn't end when the drying starts." |
| 4 | 13–15 s | Black-and-white photo card: a homeowner holding a soaked photo album. | (no voice, one soft note) |
| 5 | 15–17 s | Logo reveal on navy; the cyan line draws the mark. | "RestoreAssist." |
| 6 | 17–27 s | Three capabilities, one per line, real app screens: field capture with GPS and time stamp; IICRC-aligned report; scope and invoice. | "Capture it on site. Report it the way the standard expects. Scope and invoice from the same job." |
| 7 | 27–37 s | Use-case montage on phone mockups, whip-blur between: burst pipe, storm roof leak, mould in a bathroom, insurer asks for evidence. | "A burst pipe. A storm leak. Mould. The insurer's question, answered on the spot." |
| 8 | 37–41 s | Floating pill tags in navy and cyan: Water · Fire · Mould · Insurance work | "Built for Australian and New Zealand restorers." |
| 9 | 41–46 s | End card: restoreassist.app over an iPhone lock screen showing a RestoreAssist notification ("Report sent to insurer, 10:42"). | "restoreassist.app" |

**Before production** (owner items): confirm each capability is live in the app today; choose the team member and the site (with the homeowner's written consent); confirm whether insurer names may appear. Film scenes 1, 3 and 4 for real; generate nothing that shows a person.

## 4. Matching style for the other businesses

The full reference catalogue (about 1,000 ads, metadata only) is in [[ad-library/README]]. Starting matches, by structure:

| Business | Brand anchor (read from its own site before production) | Structure to borrow | Why |
|---|---|---|---|
| Disaster Recovery | Its 24/7 emergency message and its own colours | Problem-first night opener → phone call → crew arrives → checklist of the first hour → number/domain end card | The PhoneUse steps work as "what happens after you call" [INFERENCE] |
| CARSI | Its course pages and IICRC CEC provider status | Learner to camera → course on a phone at smoko → module checklist ticking → certificate card → domain | Progress checklists are the product [INFERENCE] |
| NRPG | Its certified-contractor network message | Map of Australia lighting up → "a job comes in" → matched contractor checklist → member tags | Network = use-case montage by state [INFERENCE] |
| NRPG Trade Hall | The hall's own zone list and look | Walk-in POV → zone pills floating → booth demo checklist → "open 24/7" end card | Needs the owner's 10/10 visual acceptance before any rendered hall footage is used |
| Synthex | Internal tool, Unite Group branding | Operator at a desk → one request typed → content, SEO, social and report ticking off → the group's business logos | Internal showcase for the group, not a product launch |
| Unite Group | The group logo and the phoenix motion from Phill's card | Phoenix reveal → each business as a pill → one line about the group | Ties the family together [INFERENCE] |

## Sources

- PhoneUse post and frames: see §1.
- RestoreAssist brand and positioning: https://restoreassist.app (CSS and meta read 23/10/2026); [[restore-assist]] (capture button colour `#1C2E47`).
- Claim and disclosure rules: [[lc-09-demo-videos]].
