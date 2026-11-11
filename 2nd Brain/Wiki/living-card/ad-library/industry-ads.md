---
title: "Industry and category video ads — reference catalogue"
type: reference
captured: "2026-10-23"
tags: [living-card, ad-library, video, restoration, trades-software, training, marketplaces, virtual-events, australia]
---

# Industry and category video ads

Reference catalogue of video ads from the industries around Unite Group's six businesses, collected on 23/10/2026 for Phill's living-card and demo-video work. The style benchmark is Abdulla Ababakre's PhoneUse launch on X (21/10/2026, 46 s): founder to camera, kinetic captions, phone mock-ups of the real product with a ticking step checklist, use-case montage, an "introducing" reveal and an end card showing only the domain. The X launch videos are a separate list in `x-launch-videos.jsonl` in this folder.

Data file: `industry-ads.jsonl` in this folder, one JSON object per line.

## Count

- **291 entries written**, all on YouTube, all deduplicated by URL. [VERIFIED: file has 291 valid JSON lines]
- **124 are Australian or New Zealand brands** (`"au": true`). [VERIFIED]
- By category: field-service and restoration software 76, restoration companies 65, contractor networks and marketplaces 31, training and certification 30, virtual expo and event platforms 19, insurance and claims 19, cleaning and trades 15, SaaS launch films 14, marketing software 10, small-business software 6, agency showreels and case films 6. [VERIFIED: counted from the file]
- By business relevance (an entry can count for more than one): RestoreAssist 100, Disaster Recovery 86, NRPG 56, CARSI 36, Synthex 32, Trade Hall 19, Unite Group 10.

## Method and limits

1. Searched YouTube for about 150 brand and category terms (overseas restorers, Australian restorers, the trades software named in the brief, training providers, marketplaces, event platforms, insurers, agencies). That gave 1,723 distinct videos.
2. Filtered to official brand, franchisee or commissioned-agency channels, 10 seconds to about 9 minutes, and removed tutorials, reviews, webinars, news and exam-prep videos.
3. Picked 315 by hand. Every pick was checked with YouTube oEmbed. 313 returned HTTP 200. 2 returned HTTP 401 (embedding switched off) and were **not written**: a Reztor Restoration brand video and a Paul Davis Canada spot.
4. Dropped another 22 picks before writing, because their descriptions were empty or too thin to tag honestly, or the brand did not fit (a debt-collection "claims" video). 291 were written. A further 9 with no usable description were kept on the title alone; their `basis` field says `title only; not viewed`.
5. Excluded on purpose: Unite Group's own videos (CARSI and National Restoration Professionals both appeared in results), fan and archive re-uploads of TV ads, and news footage.
6. **Nothing was watched.** Titles and uploaders come from oEmbed. Durations and the "published" age come from YouTube search results. `style_tags`, `story_beats` and `why_it_works` are inferred from the title and description snippet, and every entry says so in its `basis` field and its `[INFERENCE]` prefixes. Treat the tags as leads to check when you watch, not as facts.
7. Exact publish dates (`published`) are blank. YouTube watch pages started returning a bot check part-way through, and the check was not bypassed. `published_relative` gives the age as YouTube showed it on 23/10/2026 (for example "1 yr ago").
8. Extra fields beyond the brief: `au`, `uploader` (it differs from the brand when an agency uploaded the film, such as the Johns Lyng films by Visual Production Agency), `published_relative`, `verified` and `basis`.

Overlap: 85 of these 291 URLs also appear in the sibling `web-product-films.jsonl` (checked 23/10/2026); deduplication here is within this file only, as briefed. [VERIFIED]

Not covered: Facebook, Instagram, TikTok and LinkedIn ad libraries, and Vimeo. Australian restorers with no YouTube presence are missing.

## Top 3 references for each business

"What to borrow" covers structure and pacing only. Phill's rule: "We are Australian and need to maintain company branding." So we don't copy any other brand's look, colours, type, mascot or line.

### RestoreAssist (restoration job-management app)

1. **Encircle Hydro Overview** (2:52), https://www.youtube.com/watch?v=GLP6zm5Rm98. Borrow: name the technician's pain, then walk one drying job on the phone one step at a time, with a reading at each step.
2. **DocuSketch: documentation saved $12K** (0:45), https://www.youtube.com/watch?v=VF3jYuaFy0g. Borrow: one real dispute with a dollar figure in the first 5 seconds, then the single screen that settled it. The whole ad is one incident.
3. **How Jobber Works in 60 Seconds** (1:04), https://www.youtube.com/watch?v=YuXZvGGe2SE. Borrow: one owner on camera walks the full job flow in under a minute, cutting between his face and the phone.

### Disaster Recovery (24/7 water, fire and mould restoration)

1. **ServiceMaster Restore Commercial :30** (Canada), https://www.youtube.com/watch?v=7TlKut0HhGA. Borrow: open on the homeowner's own moment (waking to a wet floor) before any brand. The brand arrives only as the answer.
2. **NIBA: How the claims process works** (Australia, 1:50), https://www.youtube.com/watch?v=ESOj4E3qqjc. Borrow: a numbered claim walkthrough in the order the customer lives it. This becomes the "what happens next" video.
3. **Johns Lyng Group: Victorian flood clean-up** (Australia, 2:39), https://www.youtube.com/watch?v=5OrjR_0lztc. Borrow: documentary pacing. Arrive in town, show crews at work, let residents speak. No claims are needed.

### CARSI (online IICRC CEC training)

1. **IICRC: 5 Steps to Master Water Restorer** (1:24), https://www.youtube.com/watch?v=fN9TWmwl8_M. Borrow: show the pathway as a literal ticking list of courses toward one designation.
2. **MasterClass: Gordon Ramsay Teaches Cooking** (1:44), https://www.youtube.com/watch?v=9Ssc4Z--H48. Borrow: the instructor speaks to camera first, then a fast montage of skills, then the curriculum. The teacher is the hook.
3. **Open Universities Australia: siblings studying on a farm** (1:54), https://www.youtube.com/watch?v=9rARuTyp7M0. Borrow: one regional learner's day shows that online study fits real work.

### NRPG (network of certified restoration contractors)

1. **hipages: Redback Tree Services** (Australia, 2:11), https://www.youtube.com/watch?v=teUg_6kQyWQ. Borrow: a growth arc in the member's own words, from "one bloke and a ute" to a crew of 30.
2. **Angi: Anyone Can Be Anything on the Internet** (0:31), https://www.youtube.com/watch?v=GP1Mc92WIiM. Borrow: name the trust problem out loud in the first line, then answer it with vetting.
3. **Master Builders: Make Sure Your Builder Is A Master Builder** (Australia, 0:16), https://www.youtube.com/watch?v=kNGjJycQAQE. Borrow: a 16-second consumer trust-mark message with one instruction: check for the mark.

### NRPG Trade Hall (virtual 24/7 trade expo)

1. **Meet vFairs** (1:33), https://www.youtube.com/watch?v=u5zuHCHqtos. Borrow: count the tools an organiser juggles, then reveal one hall.
2. **Gather Virtual Events** (2:16), https://www.youtube.com/watch?v=JePchzu_USM. Borrow: let the camera move through the space so walking around and bumping into people is the demo.
3. **Jim's Group Trade Day 2023 Suppliers Video** (Australia, 4:22), https://www.youtube.com/watch?v=VQ3O8crplYY. Borrow: an Australian network inviting suppliers to its own trade day, led by the scale of the event. Use the same order to recruit Trade Hall exhibitors.

### Synthex (evidence-led marketing agency software, internal)

1. **Introducing Semrush Toolkits** (0:30), https://www.youtube.com/watch?v=TNwsfWTb1Hw. Borrow: count the chaos ("7 platforms, 14 tabs") in the first 5 seconds, then reveal the single product.
2. **Suncorp Insurance Haven case study** (Australia, 2:15), https://www.youtube.com/watch?v=Pwf50R9flkU. Borrow: the awards case-film order of background, insight, idea and result. This is the shape for showing a client result with evidence. The video is a third-party channel's summary of the campaign.
3. **Notion: Meet Custom Agents** (1:11), https://www.youtube.com/watch?v=yrEic418kjg. Borrow: give the agent a job and a trigger on screen, then show it doing the work. It states the division of labour in one line.

## Australian references

Australian and New Zealand entries worth watching first. All `au: true`; filter the JSONL on `"au": true` for all 124.

- Steamatic Australia TV commercial, https://www.youtube.com/watch?v=5P08W_EuJLk: a national restorer's 30-second spot.
- Steamatic containment time-lapse, https://www.youtube.com/watch?v=Yuu8YfWta_Y: proof footage with no voice.
- Perth Restoration Services flood spot (24 s), https://www.youtube.com/watch?v=WlElgPO-5H4: a short local search-intent ad.
- Reztor "Why Choose Reztor in Brisbane", https://www.youtube.com/watch?v=hEJWt7u8NZk: a Brisbane peer.
- Johns Lyng volunteer video, https://www.youtube.com/watch?v=ySM9sRiubBs: a community story from a listed restorer.
- Australian Cleaning & Restoration Academy, https://www.youtube.com/watch?v=hFxnRRaDWMc: a direct CARSI competitor.
- Jim's Group TVC, https://www.youtube.com/watch?v=S_JCFoWOQjQ: the network formula of many trades, one name and one number.
- ServiceM8 "How ServiceM8 Works", https://www.youtube.com/watch?v=VDq0WBZU1Fs: a step-by-step job lifecycle.
- Simpro, Brisbane & Bayside Garage Doors, https://www.youtube.com/watch?v=ilCKElUlU7g: a Brisbane customer story.
- AroFlo CEO message, https://www.youtube.com/watch?v=uHlVHQti7Ms: a CEO-to-camera product announcement.
- Fergus "Trade business owner? This one's for you", https://www.youtube.com/watch?v=QwfHqq8w_a0: an audience call-out hook.
- Tradify "How Tradify Works", https://www.youtube.com/watch?v=1YrUyGLP5_Y: time saved, then a trial.
- Telstra Business, Storm Electrical (Queensland), https://www.youtube.com/watch?v=2Hd_dVzwfms.
- TAFE Queensland 30-second TVC, https://www.youtube.com/watch?v=c_RRVwfX9wo.
- HIA "You're in Good Hands", https://www.youtube.com/watch?v=XICT-JcPICY: an association member promise.
- Suncorp Haven storm season, https://www.youtube.com/watch?v=vombTdy5Np0: Queensland storm-season messaging.
- Solo by MYOB, https://www.youtube.com/watch?v=6rFgyGdj0ik: a plain-language Australian app launch.

## Australian advertising-law sensitivities noticed

These are flags for Unite Group's own ads, not findings against the brands listed. Not legal advice. The legal references are [UNCONFIRMED: from general knowledge, not re-fetched this session; prior sessions found accc.gov.au refuses scripted fetches]. Australian Consumer Law s18 (misleading or deceptive conduct) and s29 (false or misleading representations, including testimonials) apply to all of the following.

- **Superlatives and "number one" claims.** Examples in this set are descriptions saying "Australia's most trusted…" (Steamatic), "#1 place…" (hipages) and "#1 field documentation platform" (Encircle), plus a Reztor title, "Australia's #1 Restoration Company", which was not written because oEmbed refused it. Use these only with current, documented proof.
- **Numbers.** Examples are "cut admin by over 50%" (Fergus), "30% more efficient" (Albi), "save 10+ hours/week" (Tradify) and "a job lead every 25 seconds" (hipages). Any number we use needs a source we can produce.
- **Before-and-after footage.** Examples are the Jim's kitchen makeover, Paul Davis "flooded to restored" and CompanyCam's before-and-after camera. Show real jobs, unaltered, with typical results. Don't present a best case as normal.
- **Testimonials.** There are many, from ServiceMaster Restore, Tradify, ServiceM8, Oneflare and hipages. They must be genuine customers, not edited to change meaning, and any payment or discount must be disclosed. Disaster Recovery must not script what a customer "says".
- **"24/7" and speed claims.** Examples are "there in minutes" and "24/7 emergency response". Only claim what the roster and response times actually deliver.
- **Award claims.** MYOB cites a Canstar Blue award. Name the award, its year and its scope.
- **Insurance content.** Claims-process explainers (NIBA, Go To Court Lawyers) are general information. A Disaster Recovery version should not read as advice on cover.

## Related

- [[living-card-map]], the Living Card research hub
- [[lc-09-demo-videos]], demo-video production practice
- [[lc-10-phoneuse-style-treatments]], PhoneUse-style treatments
- [[x-launch-videos]] and [[web-product-films]], the sibling ad-library lists
