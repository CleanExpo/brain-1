---
title: "Claude Code Club — STAGE 4 - LANDING PAGES"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "STAGE 4 - LANDING PAGES"
lessons: 13
---

# STAGE 4 - LANDING PAGES

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️  STAGE 4 — Start Here

`[image: course-landing-start-here.png]`

In Phase 3 you shipped a real website by describing it. A website informs — it tells people who you are. A **landing page** is different: it has exactly **one job**, and you can measure whether it did that job. Same Build Loop you already own (describe → preview → react → repeat), sharper intent.

This is the phase where "I made a website" becomes "I made something that gets me leads." Every freelance gig, every offer, every launch in the rest of this course rides on a page that converts.

#### What you'll walk away with

- A live one-page landing page built for a single action
- A working form that actually delivers the lead to you
- The conversion anatomy you'll reuse for every offer forever
- Real reactions from real people — and the skill to iterate from them
> Stuck more than 10 minutes on anything here? Post a screenshot in the community or reach out to **Duncan**. Getting unstuck fast is the real skill — that hasn't changed since Phase 1.

## 🎯 The One Job Rule

`[image: course-one-job-rule.png]`

> **You'll walk away with:** the single mental model that makes every page you build from now on convert better.

A website can have ten goals. A landing page that converts has **one**. The moment a page asks a visitor to do two things, it does neither.

Before you build anything, finish this sentence out loud: "When someone lands here, I want them to ______ — and nothing else." Book a call. Join the free Skool. Drop their email. Buy the thing. One.

#### What beginners get wrong

- They add a nav bar with 6 links — every link is an exit. A landing page usually has **no nav**.
- They stack three different CTAs ("book a call" and "download this" and "follow me"). Pick one.
- They write about themselves instead of the visitor's result.
The test: cover everything except your one button. Does the page still obviously push toward that button? If not, you have a website, not a landing page.

## 🧩 Anatomy Of A Page That Converts

`[image: course-landing-anatomy.png]`

> **You'll walk away with:** a labeled blueprint you can hand Claude for any offer, any niche.

Every high-converting page is the same skeleton. Memorize it once, reuse it forever:

- **Hook headline** — the result the visitor gets, in their words. Not "I'm a productivity coach." Instead: "Get your week back — booked solid without the burnout."
- **The one promise** — one or two lines expanding the headline. What changes for them.
- **Proof** — a number, a testimonial, a logo, a before/after. Something real near the decision.
- **The bridge** — name the objection out loud and kill it ("No long contract. Cancel anytime.").
- **The one CTA, repeated** — the same button in the hero and again at the bottom. Same words both times.
That's it. Promise → proof → bridge → ask. Everything else is decoration. A page "looking nice" sitting on a server does nothing — this skeleton is the difference between "looks pretty" and "converting at 12%."

## ✍️ Write The Offer In Plain English First

`[image: course-write-offer-plain.png]`

> **You'll walk away with:** offer copy a stranger gets in 5 seconds — before you build a single pixel.

The page doesn't convert because of the design. It converts because of the **offer and the words**. Most beginners build the box before they know what goes in it.

Open Claude Code and just talk it out first — no building yet. Use the prompt below. Answer in plain, ugly sentences. Claude will tighten it into a headline, a promise, three benefits, and one CTA line. That copy is your blueprint for the next lesson.

#### What beginners get wrong

- Clever headlines nobody understands. Clear beats clever every time.
- Listing features ("60-min sessions, a workbook, Slack access") instead of outcomes ("stop guessing what to post — leave every week with a plan").
- Burying the price or the ask. If the action is "book a call," say it plainly.
**Prompts**

> Act as a direct-response copywriter. My offer is [describe it in one messy paragraph]. My buyer is [who] and their biggest pain is [pain]. Give me, ready to paste straight into a landing page: one outcome-focused headline that leads with the result (not the product), a 2-line promise, exactly 3 benefits written as results not features, the single biggest objection to kill in one line, and one specific CTA line (a verb + the outcome). Plain English, no hype, no buzzwords — keep each piece short enough to fit a hero.

> Here's my draft copy: [paste]. Rewrite the headline 5 different ways — each leading with a different angle the buyer cares about (speed, money, status, ease, removing risk), all under 10 words. Then tell me which one is strongest for a cold visitor and why, in one sentence.

## 🏗️ Build It With Claude

`[image: course-build-landing.png]`

> **You'll walk away with:** a live landing page built around your one action — in one sitting.

Now you hand Claude the skeleton plus the copy you just wrote and run the Build Loop from Phase 3. Pick the prompt closest to you, paste it, watch the live preview. Then react in plain words: "headline's weak — make it the outcome", "move the CTA above the fold", "the proof is too far from the button".

#### Watch for

- Feed it your real copy from the last lesson — don't let Claude invent a generic offer.
- Demand the CTA appears **above the fold** (visible without scrolling) and at the bottom.
- 5–10 rounds is normal. That's the workflow, not failure — same as Phase 3.
**Prompts**

> Build a modern, professionally-designed one-page landing page for [offer], built around ONE action. Use exactly this copy: headline [paste], promise [paste], 3 benefits [paste]. Keep ONE primary action — a '[action]' button — but include a slim sticky top nav with 2-3 links that smooth-scroll to the sections (how it works · benefits · FAQ) and keep that same '[action]' button pinned in the nav so the one action is always one tap away; also place the CTA in the hero (above the fold) and again at the bottom, same text every time. Sections in order: hook hero, promise, 3 benefits, one testimonial, an objection-killer line, a short FAQ, final CTA. Make it look like a real design studio built it, not generic AI — use my [design.md](http://design.md) for colours and fonts if I have one (otherwise a tasteful palette + a display/body font pairing): strong type hierarchy, generous even spacing, a flowing CSS mesh-gradient hero, a hand-drawn underline on the key headline word, fade-up reveals, draw-on checkmarks on the benefits, count-up on any proof numbers, gentle hover lifts and a sparkle on the CTA. Inline SVG icons — no icon library. Keep it FAST and bulletproof: transforms/opacity animations only (no animated noise/blur filters, no auto-scrolling marquees), no external JS libraries, fully visible without JavaScript, a Google Fonts link the only external resource. Mobile-first and smooth on a low-end laptop. One self-contained HTML file. Show me a live preview.

> Build a modern, professionally-designed waitlist landing page for [product]. A punchy outcome headline, a one-line subhead, 3 'what you get' bullets, and ONE email-capture form as the only action — above the fold — with a one-line privacy reassurance under it and a 'join [N]+ on the list' social-proof line. Include a slim sticky top nav with 2-3 links that smooth-scroll to the sections and keep a 'Join the waitlist' button pinned in the nav. Make it look like a real design studio built it — use my [design.md](http://design.md) for colours and fonts if I have one (otherwise a tasteful palette + display/body pairing): a flowing mesh-gradient hero, a hand-drawn underline on the key word, fade-up reveals, count-up on the social-proof number, a sparkle on the button, gentle hover lifts. Inline SVG icons — no icon library. Keep it FAST and bulletproof: transforms/opacity only (no animated noise/blur filters, no auto-scrolling marquees), no external JS libraries, fully visible without JavaScript, a Google Fonts link the only external resource. Mobile-first and smooth on a low-end laptop. One self-contained HTML file. Show me a live preview.

> Build a modern, professionally-designed lead-magnet landing page offering '[free thing]' in exchange for an email. Sections: a hook headline with the outcome + a short subhead, ONE email field + button as the only action (above the fold), a privacy reassurance, a social-proof line, and a lead-magnet COVER image beside the copy (generate one or use a styled gradient placeholder showing the title — never let a missing image break the layout); then a 3-item 'what's inside' grid with draw-on checkmarks, one testimonial, an objection-killer line, a short FAQ, and a final email CTA. Include a slim sticky top nav with 2-3 links that smooth-scroll to the sections and keep a 'Get the free [thing]' button pinned in the nav. Use my [design.md](http://design.md) for colours and fonts if I have one (otherwise a tasteful palette + display/body pairing): a flowing mesh-gradient hero, a hand-drawn underline on the key word, fade-up reveals, count-up on the social-proof number, a sparkle on buttons, gentle hover lifts. Inline SVG icons — no icon library. Keep it FAST and bulletproof: transforms/opacity only (no animated noise/blur filters, no auto-scrolling marquees), no external JS libraries, fully visible without JavaScript, a Google Fonts link the only external resource. Mobile-first and smooth on a low-end laptop. One self-contained HTML file. Show me a live preview.

## 🪝 Capturing The Lead

`[image: course-capture-the-lead.png]`

> **You'll walk away with:** a form that actually puts the contact in front of you — not a button that does nothing.

The number one landing-page failure: a beautiful form that goes nowhere. A submit button that does nothing is worse than no button — the visitor thinks they're in, and they're gone.

One prompt wires the form to deliver the lead (your email, a Google Sheet, or a webhook) **and** shows the visitor a confirmation so they know it worked. Then you test it yourself before anyone else does.

#### What beginners get wrong

- Shipping without ever submitting their own form once. Always do one test submission.
- No confirmation message — the visitor double-submits or assumes it failed.
- Too many fields. Ask only for what you'll actually use. Usually: name + email. That's it.
**Prompts**

> Wire this page's email form to actually deliver the lead — pick the simplest reliable method and tell me which you used: email it to me at [your email], append to a Google Sheet, or POST to a webhook/form endpoint ([paste if I have one]). Require a valid email and add a hidden honeypot field to block spam bots. On submit, replace the form with a clear 'Thanks — check your inbox' confirmation, and handle failures gracefully (a friendly 'please try again' message, never a dead button). No heavy external libraries. Then tell me, step by step, exactly how to send myself one test submission to confirm it lands.

## 🌍 Ship It Live & Iterate From Real Reactions

`[image: course-ship-and-iterate.png]`

> **You'll walk away with:** a public URL you can text to anyone — and a system for improving it from real behavior, not guesses.

Deployment is the gatekept "you need a CS degree" myth — Phase 3 already broke that for you. It's still one prompt: Claude deploys to free hosting, gives you a live link and an inline preview, and walks any sign-in one click at a time.

But shipping isn't the finish line — it's the **start of iteration**. A page only tells you the truth once a real human hits it. Send the link to 5 people today. Watch what they do, ask what almost stopped them, then feed that back to Claude.

#### What beginners get wrong

- Polishing forever before showing anyone. Ugly-but-live and tested beats pretty-but-local.
- "Improving" the page from their own opinion instead of a real person's reaction.
- Changing five things at once — then not knowing which change helped.
**Prompts**

> Deploy this landing page to the web and give me the live public URL. Use the simplest reliable option (e.g. Vercel or Netlify). Walk me through any sign-in or setup step ONE click at a time in plain English — assume I've never deployed before. Once it's live, confirm by loading the URL yourself, then tell me how to add a custom domain later if I want one.

> A real visitor said: '[paste exactly what almost stopped them]'. Tell me which single section caused that hesitation, rewrite ONLY that section to kill that specific objection — change nothing else — then show me the before and after side by side.

## 🎯 STAGE 4 — Homework

`[image: course-landing-homework.png]`

Reps beat reading. Don't move on until every box below is true:

- Write the offer copy in plain English with Claude before building anything.
- Build **one** real landing page with a single action (yours, a friend's, or a made-up offer).
- Run at least **5 rounds** of the describe → preview → react loop on it.
- Wire the form and **submit a real test** — confirm the lead reached you.
- **Deploy it** and open the live URL on your phone.
- **Post the link in the Skool community** with a screenshot of the page above the fold — the post is your artifact, and the reactions are your research.
> **✅ Done when:** your landing page is live on a public URL, a test submission reached your inbox, and you have one real piece of visitor feedback to iterate on.

## ✅ STAGE 4 — Summary

`[image: course-landing-summary.png]`

You just built something most people never do: a page with a **job**, not just a vibe. You learned the One Job Rule, the convert-anywhere anatomy (hook → promise → proof → bridge → one CTA), writing the offer in plain English before touching design, wiring a form that actually delivers, and that the real work starts after you ship — iterating from real reactions, not your own opinion.

This is the engine under every offer in the rest of the course. You're not "building websites" — you're **directing pages that make something happen**.

**Your progress:**- ✅ STAGE 1 — Start Here- ✅ STAGE 2 — Memory- ✅ STAGE 3 — Your First Website- ✅ STAGE 4 — Landing Pages- ⬜ STAGE 5 — Skills & MCP- ⬜ STAGE 6 — Video & Content- ⬜ STAGE 7 — Agents- ⬜ STAGE 8 — Get Paid- ⬜ STAGE 9 — Scale & Automate

## ✍️  STAGE 4 — Your Mission

`[image: course-landing-mission.png]`

Post your **live landing page link** in the community, titled **"Phase 4 Mission"**. Add two lines: the one action it's built to get, and one real reaction you got from a stranger. Tested-and-live beats pretty-and-theoretical every time. Tag **Duncan** for a conversion teardown.

## 🤝 Get Involved

Drop your page in the feed for a teardown — feedback from people one step ahead is the cheat code. Then go review someone else's Phase 4 page using the anatomy you just learned (hook → promise → proof → bridge → one CTA). Spotting what's missing in someone else's page is how you learn to see it in your own.

## 🎯 10 Proven Landing Pages Prompts

These are **10 proven prompts** for Landing Pages — inspired by the top Claude Code builders and real founder breakdowns. They're all different. Copy any one, fill in the **[BRACKETS]**, and send.

## 1. Conversion Structure BuildVisual quality is now easy; the real differentiator is conversion-focused structure with a single message and one CTA per section.

> Build me a landing page for [PRODUCT / OFFER] using this conversion structure in order: a hero with a hook and one clear value proposition (the thing they get), then a short explainer of what it does, then social proof / testimonials, then the value proposition in more detail, then ONE friction-reducing call-to-action. One message per section — if you ask someone to do more than one thing, they do zero.

## 2. Deep Interview Before BuildingDepth of answers at the interview stage determines landing-page quality — this is exactly why design skills ask ~13 questions.

> Before you build my landing page, interview me deeply. Ask me, one question at a time: who exactly is the customer, a one-line description of the product, what mindset the visitor arrives in, the single primary action I want them to take, the voice and look I want, and the scope (hero-only or full-scroll). Don't start building until you've got real answers to all of them.

## 3. Honest Conversion CritiqueLLMs flatter their own code; a dedicated critique surfaces real conversion-killers like ambiguous CTA priority that you'd otherwise ship.

> Do a brutally honest conversion audit of this landing page. Score it across cognitive load, decoration discipline, and visual hierarchy. Specifically flag any two equal-weight CTAs with ambiguous priority, competing background motion, and multiple clashing visual styles. Then give me 3 concrete fix directions ranked by impact — don't flatter the work.

## 4. Hook Rewrite — Sell the DestinationBuyers care about the end result, not your features or tech; outcome-framed copy converts where feature lists race to the bottom.

> Re-engineer the copy of this landing page for my target customer. I help [WHO] achieve [OUTCOME]. Write a value-based hook at the top, then three sections each addressing one of their biggest pain points (pain point, how we solve it, supporting visual). Then go back through and make all of it about selling the destination, not the journey — sell Maui, not the flights to Maui.

## 5. Flood It With ProofBuyers skim and take the average of what they see; overwhelming proof placed at the decision point removes the trust objection.

> Add a proof section to this landing page placed right before the main CTA. Flood it with credibility — testimonials with real names, result graphs, screenshots, and client logos — then a single clear CTA underneath. Visitors skim, so the sheer visible volume of proof should answer 'why you?' before they ever reach the button.

## 6. Free-Audit Lead Magnet FunnelPeople are far more likely to take a free audit than to buy — the diagnostic warms cold traffic and captures the contact before the sale.

> Instead of selling my offer directly, build a free-diagnostic landing page. The hook addresses the visitor's pain ('Frustrated that [PROBLEM]? Answer 8 quick questions and get a personalized roadmap in under 2 minutes — 100% free'). Capture name and email, store the answers, and set it up so a personalized result can be sent back.

## 7. Interactive ROI CalculatorInteractive calculators convert better than a passive 'contact us' by letting prospects see their own numbers at the decision point.

> Add an interactive ROI / lost-revenue calculator to my landing page as the call-to-action. The value proposition is: 'Find out how much money your [BUSINESS] is losing every month by not having [SOLUTION].' Ask 3-4 inputs ([QUALIFYING METRICS]), then on submit calculate and clearly display a dollar figure. Make it the single focal CTA of that section.

## 8. Multi-Page Onboarding FormA well-scoped one-question-per-page flow boosts completion, and once someone has invested effort answering, the next step feels obvious — higher conversion.

> Build me a form-submission landing page, one question per page, with a progress bar at the top. Page 1 asks first name with an Enter-to-continue button, then last name, then email, then [REMAINING 5-9 ONBOARDING QUESTIONS]. After the final question, show a clean confirmation message. Make it polished and modern, and test that Enter advances each page.

## 9. Hero With Composition PlannedAn image generated without composition planning won't fit your layout — the prompt must reflect the intended text placement.

> Help me plan the hero before generating any image. Decide where the dead space for my headline, nav, and CTA buttons should sit (left, center, or right). Then write me an image prompt for a 16:9 hero background with no text but deliberate empty space for that text block, and a wow factor. Keep the camera angle still so it tiles cleanly behind the copy.

## 10. Test Every InteractionAutomates the laborious QA of form submissions and edge cases so the landing-page iteration loop stays fast and reliable.

> Test every single interaction on this landing page in a headed browser so I can watch. Attack the contact form three ways — the happy path, edge cases, and validation errors. Note every bug, fix the actual page, and re-test until it all passes. Then package this into a reusable 'Form Tester' skill.

## 11. Mine Reddit for the Real Pain PointsThe 3D framework starts with real audience research — sections built from the customer's actual top-3 pain points convert far better than copy invented from assumptions.

> Before writing any copy, research my customer. My ideal customer is [WHO] and my offer is [OFFER]. Use web search to find what this audience actually complains about — on Reddit, in forums, in reviews. Pull their exact words and the 3 problems they mention most. Then build the landing page so each main section directly addresses one of those three pain points, using their language, not mine.

## 12. With-You vs Without-You ComparisonA side-by-side before/after comparison makes the cost of inaction concrete — it sells the gap between where the visitor is and where your offer takes them.

> Add a 'with you vs without you' comparison section to my landing page, placed after the explainer. Two columns: life without [MY OFFER] (the current painful reality) versus life with it. Frame the 'with you' side as a trifecta of gains — new income, time saved, and higher success rate — with specific numbers where I give them: [YOUR NUMBERS]. Make the contrast visual and impossible to skim past.

## 13. Connect the Form to a CRM via WebhookA landing page that doesn't pipe leads anywhere is useless — a webhook to your CRM turns every submission into a tracked, followed-up lead automatically.

> My landing page form needs to send submissions to my CRM. Here is my inbound webhook URL: [WEBHOOK URL FROM GHL / ZAPIER / N8N]. Wire the form so every submission POSTs the data to that URL as JSON. Send these exact fields: [first name, last name, email, plus YOUR FIELDS]. Then run a test submission so I can confirm the data arrives and the field names map correctly.

## 14. VSL Page for Cold TrafficVSL pages built for cold traffic strip away every choice except 'watch then book' — one avatar callout, one mechanism, one CTA is the proven cold-traffic formula.

> Build me a clean video sales letter (VSL) landing page for cold ad traffic. Layout: one short headline calling out [MY AVATAR], my embedded video below it, then four tight text blocks — the unique mechanism (why my approach is different), the X to Y to Z outcome, a flood of proof, and frequently-doubted objections answered. End with ONE single CTA: a [Cal.com](http://Cal.com) / Calendly booking button. No nav bar, no distractions, one path only.

## 15. Personalized Post-Signup DashboardA personalized post-signup dashboard turns a dead-end thank-you page into an instant 'this was built for me' moment — it raises perceived value and primes the next step.

> After someone completes my onboarding form ([8 ONBOARDING QUESTIONS]), I want them to land on a personalized dashboard instead of a generic thank-you page. Store their answers in a database, then build a dashboard with 8 sections that each reflect one of their answers back to them with a tailored recommendation. Generate the SQL to create the table, set up the storage, and build the dynamic dashboard page.

📎 **Download:** the full Landing Pages Prompt Pack PDF is attached to this lesson — all 10 prompts, copy-paste ready, in one file.

## 🏆 Show It Off — Launch a Landing Page

A landing page is the most postable thing you'll build — it has one job and a link anyone can click. Three you can launch today. Pick one, ship it, post the link.

#### 1. A Landing Page for Any Idea (~15 min)

Pick any product or offer idea. Build the page that sells it.

> Build a high-converting landing page for [PRODUCT/OFFER]. Structure it: hook headline, the value, 3 proof points, and ONE clear call to action. One job only. Deploy it live and give me the URL.

#### 2. Clone a Brand's Landing Page (~15 min)

Find a brand's landing page you respect. Rebuild it for your own idea.

> Here's a landing page I want to learn from: [URL or SCREENSHOT]. Rebuild it at the same quality for my offer: [YOUR OFFER]. Keep the conversion structure, swap the content. Deploy it.

#### 3. A 'Coming Soon' Waitlist Page (~10 min)

The fastest possible launch — a page that collects emails for something you'll build.

> Build a 'coming soon' waitlist landing page for [IDEA]. One headline, one sentence of promise, one email capture field. Make it look premium. Deploy it live.

#### 🚀 Now post it

Post your landing page URL in the community with **#built-it** — and tag what its ONE job is.
