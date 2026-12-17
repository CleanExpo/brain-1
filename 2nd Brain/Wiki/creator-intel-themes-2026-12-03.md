---
type: wiki
updated: 2026-12-15
tags: [creator-intel, source-ingest, ingested-2026-12-03]
description: "What Phill's 41 followed YouTube creators teach (latest 3 videos each, read 03/12/2026): 7 cross-creator themes ranked for Synthex, CARSI and RestoreAssist"
---

# Creator intelligence: themes across 41 creators (03/12/2026)

**Latest brief:** [[frontier-brief-2026-12-17]] (Anthropic releases, top X posts and this week's methods, 17/12/2026).

**What this is:** each creator's 3 latest long-form videos (up to 03/12/2026) read in full through Exa, one page per creator in `creators/`. Registry: `creators.json` (channel ID, X handle candidate, videos read). Creator statements are UNVERIFIED unless a page marks a fact VERIFIED with the vendor URL. Totals across the pages: 46 VERIFIED tags, 353 UNVERIFIED tags.

**Coordinator re-checks (re-read myself, 03/12/2026):**
- Subagent requests "count toward the same usage limits as your main conversation": https://code.claude.com/docs/en/sub-agents. VERIFIED.
- An AI Overview correlates with a 58% lower click rate for the top result (December 2025 data, 300,000 keywords): https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ (published 04/02/2026). VERIFIED. The older 2025 study said 34.5%.

## Ranked themes

A theme counts when 2 or more creators teach it independently. Each has one recommended update.

| # | Theme | Who teaches it (video) | What we already have | Recommended update |
|---|---|---|---|---|
| 1 | **A separate checker grades the work before it counts.** Scorer or reference per task; another agent or model reviews; count passes over 10 runs before keeping a prompt change. | Cole Medin (KNaiEGPfzhc, I2uKGtp57r8), Julian Goldie (sIpRW9W0p7o: inspector bot sent 12 of 17 pieces back), Eric Tech (1WPump3Eob8), RoboNuggets (nT_oMAIZ3P4), Riley Brown (bkPkPmwCaU0) | gauntlet-loop, Done gate, blind critics | Add "run it 10 times, count passes" as the default prove-mode test for Synthex prompt and skill changes. Cheap and fits the cost law. |
| 2 | **Agents as employees with a role, a goal and a rhythm.** Standing roles (an always-on "Head of Organic SEO" agent with goals and a weekly human check-in), goal-level briefs, event triggers instead of polling. | Ahrefs (8HpWj0E2d_0), Riley Brown (ROCKETS), The Next New Thing (6-5ps7sh9wc), Alex Finn (JxjTNU_nNI8), IndyDevDan (hYIymEMB9x4: small teams under one lead) | scheduled tasks, Pi-Dev-Ops jobs | Write every standing routine in the 7 ROCKETS fields in one list. The two weekly refreshes (models, creators) are the first two. |
| 3 | **Grill the request before building.** Spoken "ramble" intake, four questions (outcome, output, done, good enough), storyboard or spec approved by a human, then build. | Duncan Rogoff (7fQU-3e7zh0), Matt Pocock (jVBlkOF8sHk), Ben AI (tHhlKXpJEHE: storyboard first for video) | /spm, grill-me, define-spec | No new tool. Use the storyboard-approval step for business-card films. It matches doctrine rule 3 (art-direct before any generation). |
| 4 | **Correct once, save it as a skill, then schedule it; fold reviews back in.** Retro over many sessions; monthly rules-file update from review cards. | Leon van Zyl (SkMIF2PeIGI), Matt Pocock (retro), Kevin Stratvert (hvjWxwj---E), Cole Medin (outer loop) | skills, memory, weekly-enhancement-loop | Turn Phill's rank/reject feedback into a monthly rules update per skill. The image feedback loop already does this for images. Extend it to copy. |
| 5 | **Fewer, focused agents; watch the bill.** One well-set-up main agent beats chains of subagents; one task per subagent; per-task cost tracking with caps and a weekly spend review. Parallel swarms only for truly independent jobs, such as one tester per page. | AI LABS (c23zV72oegc), Nate Herk (H2nWsau3ItE), Ben AI (pULHlDNvmd4), Nick Vasilescu (OEqm3w_7ACg) | $20/week cost law | A weekly spend line per standing routine in its refresh note. A parallel tester swarm for our own sites is a candidate for a later trial. |
| 6 | **Win AI search, not only Google blue links.** Clicks fall when an AI Overview shows (58%, VERIFIED). Audit AI-bot access, one positioning sentence, buyer-intent questions, third-party mentions, re-run on a schedule. Read Search Console's generative-AI report. No AI-written programmatic pages without our own data. | Ahrefs (zW8ZndIH0IU, W28rNVnHPtU), Christian Peverelli (gwDGb9z_nHA), Edward Sturm (651-n4atB2w, HbPyb1hQZbU), Neil Patel (1xOqRmzGSYk) | geo-optimization, seo skills | The biggest marketing update. Add the 5-step AI-search audit as a monthly Synthex job for Unite-Group's own sites. The Search Console report is partly verified (blog title only); check it in the account first. |
| 7 | **Risky actions stay with a human.** Merges tiered by risk; payments and auth always human; no one-button production deploys. | Rob Shocks (i4B0969zYDs), AI Engineer (Zo4hSRXD1Ww), RoboNuggets (nT_oMAIZ3P4) | pr-release-gate, merge stays with Phill | Nothing to change. Creators confirm our current rule. Corbin Brown's one-key deploy is not adopted. |

## Weekly update 10/12/2026 (40 new videos, newest per creator)

Ranked. Two or more creators each. All creator statements UNVERIFIED; no vendor page was opened this week.

| # | Change | Who (video) | Recommended update |
|---|---|---|---|
| A | **Theme 6 grows: AI search now has a checklist.** Ask the assistants 5 real buyer questions as a baseline and recheck weekly; audit presence beyond the website (Business Profile, Maps, Apple Maps, Bing Places, reviews, forums, Wikidata); diagnose a traffic drop per page (same query, country, device; did an AI Overview appear?); a few researched comparison pages, never cloned at scale. | Julian Goldie (Jk3IbcAzTpc), Neil Patel (bVddl9oTfYU), Ahrefs (jdcEg6i_Wlw), Lily Ray on Edward Sturm (X8jAk9QC2cw), Convology (8C3bggde2xY) | Fold the 5-question baseline and the presence checklist into the monthly AI-search audit (theme 6). Highest value for CARSI and RestoreAssist local search. |
| B | **New: brief by outcome and proof, check once at the end.** Say the goal, why, what done looks like and what proof to show; do not dictate steps; one final check against the finish line beats a reviewer on every step. | Nate Herk (epWzsTTrEBQ), AI Engineer (GURwzKssTnk), We Are No Code (m12Nmojkd5g), Riley Brown (VwKJVavqmqA) | Matches /spm and the Done gate. Add "proof to show" as a required line in Synthex skill briefs. Nate Herk's cost figures (+23%, +89%) stay UNVERIFIED. |
| C | **New: prune the agent setup when the model changes.** Audit rules files and memory, remove only what the model now does alone, test each removal with and without, keep the main rules file slim with lazy-loaded detail. | Cole Medin (-K91f75tYjU), Ben AI (s5QNBNHzFEw), Duncan Rogoff (Gzwe5lgFwMw), Leon van Zyl (9-aJLUIfKdc) | A candidate prove-mode job (gauntlet-loop) for our own large rules files. Not started; needs an owner. |
| D | **Theme 7 grows: sandbox the agent.** Own micro VM with one shared folder, a proxy that swaps in the real token, network allow lists; secret scanning on commits; ask before installing; back up settings before changes. | NetworkChuck (lOqIh3iZy6U), Rob Shocks (TpQQXLCioDg), ambitious1z (gn-A0beC2Es), RoboNuggets (XGyc4Q7wAVE) | Confirms current rules. Docker Sandboxes is worth a look for agent runs; product facts UNVERIFIED. |
| E | **Theme 4 confirmed: corrections become skills.** | Duncan Rogoff, Kevin Stratvert (aeCZebyhprs), We Are No Code | No change. |

Single-creator but useful: Chase AI (EYzW3slyG24) locks timing on the audio first, renders one clip per beat, and has a fresh sub-agent check rendered frames. The audio-first timing and frame check fit the video gate; the AI-made storyboard stills are not adopted (real-images-only).

Not adopted this week: AI image models (Nano Banana 3, Higgsfield), uncensored models, make-money and trading pitches, a $26,000 hardware purchase, cloning other apps.

## Weekly update 15/12/2026 (40 new videos, newest per creator)

Ranked. Two or more creators each. All creator statements UNVERIFIED; no vendor page was opened this week.

| # | Change | Who (video) | Recommended update |
|---|---|---|---|
| A | **Theme 6 grows: test AI search per engine.** Ask each assistant the same buyer question and compare the sources it cites; results do not carry over between engines. Find the directories each engine cites. Read ChatGPT's query fan-out. Add a competitor-citation teardown. | Julian Goldie (uhiGr_8v6F4), AI LABS (qFO7XklwjQ4), Edward Sturm (M0W4VIUCCg8), Jono Catliff (flj2-nNsN4w), Neil Patel (9U2-gV7y9yA) | Add "per engine" and "which sources does it cite" to the monthly AI-search audit. Highest value for CARSI and RestoreAssist local search. |
| B | **Update C confirmed: prune the rules files at each model change.** Replace "double-check your work" with one real check, such as a test command. Do not force sub-agents. Do not add a reviewer at every step. Treat each removal as a test. | Better Stack (YafF4wKPeJ0), Chase AI (YqFgQoJkxuE), earlier Cole Medin and We Are No Code | Still needs an owner. A prove-mode trial on one large rules file is the first step. |
| C | **New: test models on your own work, and log cost and time.** Use a blind bake-off on the same brief, your own backlog as the test set, and cost per task rather than token price. | Theo (yvVo3eq0UKE), Rob Shocks (EFBh2WjlsSI), Duncan Rogoff (qdVZLppBw9w), Nick Saraev (DmQOx8Hm9FA) | Matches the model registry and gauntlet-loop. Add time and cost columns to the next model comparison. |
| D | **Theme 1 grows: write down what "correct" means first.** Plain rules or numbered requirements, then a separate checker. A passing check proves only that the work matches what was written. | Nate B Jones (AXOGHQcxBY0), AI LABS (qFO7XklwjQ4), AI Revolution (lHpkLmgezHo) | Matches the Done gate. No change. |
| E | **Theme 7 grows: changes land as drafts until a person approves.** Ad changes paused, scheduled drafting tasks that never publish, plans approved before work starts. | Jono Catliff (flj2-nNsN4w), Kevin Stratvert (orWqp7D_asg), Austin Marchese (OopVmTQMh_s), IndyDevDan (rOdwPZjrRAQ) | Confirms current rules. Use "paused draft" as the default for any future Synthex paid-media tool. |
| F | **New: keep a register of every agent and connector.** Record the owner, the data and tools each one can reach, and who may use it. | NetworkChuck (c0Q4TW7bVcY, Vanta sponsor), Austin Marchese (OopVmTQMh_s), Cole Medin (X0dchaShHMQ, Databricks sponsor) | Mostly sponsor material. Worth a one-page register for our own scheduled tasks and MCP connectors. |

Single-creator but useful: ambitious1z (ST1sNxudBU4) tests a field app by running one real job from four seats: owner, office, technician and customer. This fits RestoreAssist testing. Any auth or claims work stays Tier 1.

Not adopted this week: AI-made video and storyboard stills (Chase AI, Riley Brown), cold outbound to scraped business owners (Nate Herk, Australian spam-law risk), colouring-book and make-money pitches, uncensored local models, GPU rental.

## Not adopted across the set

- AI-generated imagery for brand or product visuals (Ben AI, Julian Goldie): conflicts with the real-images-only rule.
- Uncensored models and open generative studios (David Ondrej): same rule.
- One-button production deploys (Corbin Brown): conflicts with the release gates.
- Sponsor claims (Logitech, Stape, TryHackMe, OpenAI partner and others) are marked on each page and never used as fact.

## Known gaps

- Not fully read: Nate Herk A_bVS6B_Ll8 (crawl failed twice), affiliatemarketingdude TAH9UkZMqp4, Matt Pocock jVBlkOF8sHk (final section), Zachary Huang CRHeytFA65g (about 55%), Kent C. Dodds talk on AI Engineer. Some long videos (IndyDevDan, David Ondrej, Cole Medin's livestream) were read by sampled sections or by reader subagents. Each page says which.
- X handles: 14 of 41 channel pages carry an X link; 11 match the creator's name, 3 are likely guests (AI Engineer, Edward Sturm, IndyDevDan). All UNVERIFIED; no X API was called. 27 creators have no X link on their channel page.
- Upload dates: the registry has each feed's dates; most pages show the month only.
- Captions garble names ("Grokbot", model names). Model names in videos are creator claims; the model registry (`../model-intel`) is the source for model facts.
