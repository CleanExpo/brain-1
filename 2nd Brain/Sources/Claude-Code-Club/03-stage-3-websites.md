---
title: "Claude Code Club — STAGE 3 - WEBSITES"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "STAGE 3 - WEBSITES"
lessons: 11
---

# STAGE 3 - WEBSITES

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️ STAGE 3 — Start Here

`[image: course-websites-start-here.png]`

By the end of this phase you will have a **real website, live on the internet, at a link you can text to anyone** — built entirely by describing it in plain English. No code editor, no hosting setup, no "learn HTML first."

Here's the loop you'll repeat the rest of your life as a builder:

#### The Build Loop

- **Describe** the outcome (not the code) → Claude builds it
- **Preview** it live, right next to the chat
- **React** in plain words ("hero's too small", "make the pricing 3 tiers")
- **Repeat** until it's right — then **ship it**
That loop is the entire skill. Everything else in this phase is making each step sharper. Most people overthink this and never start. You're going to have something live today.

> Stuck more than 10 minutes on anything here? Post a screenshot in the community or reach out to **Duncan**. Getting unstuck fast is the real skill.

## 💬 Vague vs. Surgical: The One Skill That Decides

`[image: course-vague-vs-surgical.png]`

> **You'll walk away with:** the difference between a prompt that gets you a $50 template and one that gets you a $20,000-looking site.

The single biggest thing separating people who get junk from people who get stunning results isn't the tool — it's **specificity**. Same Claude, same 30 minutes, wildly different output.

#### Vague (what beginners type)

> "Build me a website for my coaching business."

You'll get a generic, templated thing. Not Claude's fault — you didn't tell it what "good" means to you.

#### Surgical (what gets the $20k look)

> "Build a one-page site for a 1:1 productivity coach. Audience: overwhelmed founders. Tone: calm, premium, lots of whitespace. Hero: a result-focused headline + one 'Book a call' button. Then: 3 outcomes (not features), one testimonial, a simple FAQ, a closing CTA. Palette: deep navy + warm off-white, one amber accent. Type: a confident serif for headings, clean sans for body, generous line height."

Same effort to think it through; 10× the result. The rule: **describe the visitor, the one action you want, the feeling, and the constraints.** Specificity is the leverage.

> Pro move for multi-page sites: build page 1, then prompt "create the About page using the exact same design system, palette, type and components as the homepage — keep it visually consistent." Claude carries the design language across the whole site.

## 🧱 Building Your First Site

> **You'll walk away with:** a real, professionally-designed website running and previewing on your machine — built entirely by talking, in under an hour.

Open Claude Code in a new empty folder. Pick the prompt closest to you below, paste it, and watch it build with a live preview. Then run the loop: look at the preview, say what's wrong in plain words ("bigger hero", "swap section 2 and 3", "warmer colours"), repeat. Don't aim for perfect — aim for live.

#### Watch for

- If something looks off, describe the fix, don't try to "code" it. "The buttons feel cramped" works.
- Ask Claude to show you the preview any time: "open the live preview so I can see it."
- It's normal to go 5–10 rounds. That's not failure — that's the workflow.
The prompts below come pre-loaded with a design bar (fluid mesh-gradient hero, real hierarchy and spacing, subtle motion) and pull your colours and fonts from your [**design.md**](http://design.md) — so your site comes out professional and unlike anyone else's.

**Prompts**

> Build a modern, professionally-designed one-page website for my [business type] called [name]. Audience: [who]. Tone: [2-3 words]. Sections: a hero with an outcome-focused headline + one 'Book now' button, a 3-step how-it-works, a 3-tier pricing block (highlight the middle tier), a short testimonials row, and a contact form. Include a sticky top nav with links to each section that smooth-scroll, and keep the 'Book now' button pinned in the nav. Make it look like a real design studio built it, not generic AI — hit this bar: a flowing CSS mesh-gradient hero with real depth (drifting blurred shapes + a frosted-glass card, never a flat colour block or cartoon); a clear type scale (one display font + one clean body font via Google Fonts, with confident size jumps — a big assured H1); a consistent spacing scale with generous, even section padding (no cramped or awkward gaps); strong visual hierarchy; and a restrained palette (use my [design.md](http://design.md) if I have one, otherwise one accent + neutrals — never a generic purple-to-blue AI gradient). Write real, specific placeholder copy, not lorem. Inline SVG icons — no icon library. Keep the motion subtle and classy at this stage: smooth-scroll, gentle fade-up reveals as sections enter, and soft hover lifts — nothing flashy yet (you'll add signature touches in 'Make It Look Designed' and conversion in 'Build It To Convert'). Keep it FAST and bulletproof: transforms/opacity animations only (no animated noise/blur filters, no auto-scrolling marquees), no external JS libraries, fully visible without JavaScript, a Google Fonts link the only external resource. Mobile-first and smooth on a low-end laptop. One self-contained HTML file. Show me a live preview.

> Build a modern, professionally-designed one-page portfolio site for me — [your name], [what you do]. Sections: a bold intro hero, a 3-project grid (placeholder images ok), a short about, and a contact button. Tone: [2-3 words]. Include a sticky top nav with links to each section that smooth-scroll, and keep a 'Get in touch' button pinned in the nav. Make it look like a real design studio built it, not generic AI — hit this bar: a flowing CSS mesh-gradient hero with real depth (drifting blurred shapes + a frosted-glass card, never a flat block); a clear type scale (one display + one body font via Google Fonts, confident size jumps); a consistent spacing scale with generous even padding (no cramped gaps); strong hierarchy; and a restrained palette (use my [design.md](http://design.md) if I have one, otherwise one accent + neutrals — no generic purple-to-blue AI gradient). Real, specific placeholder copy, not lorem. Inline SVG icons — no icon library. Keep the motion subtle and classy at this stage: smooth-scroll, gentle fade-up reveals, and soft hover lifts on the project cards — nothing flashy yet (signature touches and conversion come in the next two lessons). Keep it FAST and bulletproof: transforms/opacity animations only (no animated noise/blur filters, no auto-scrolling marquees), no external JS libraries, fully visible without JavaScript, a Google Fonts link the only external resource. Mobile-first and smooth on a low-end laptop. One self-contained HTML file. Show me a live preview.

> Build a modern, professionally-designed one-page local-service site for my [business] called [name]. Sections: a bold hero promise, trust badges, 3 benefits (as outcomes, not features), a testimonials row, an FAQ, and a 'Get a quote' form. Tone: [2-3 words]. Include a sticky top nav with links to each section that smooth-scroll, and keep the 'Get a quote' button pinned in the nav. Make it look like a real design studio built it, not generic AI — hit this bar: a flowing CSS mesh-gradient hero with real depth (drifting blurred shapes + a frosted-glass card, never a flat block); a clear type scale (one display + one body font via Google Fonts, confident size jumps); a consistent spacing scale with generous even padding (no cramped gaps); strong hierarchy; and a restrained palette (use my [design.md](http://design.md) if I have one, otherwise one accent + neutrals — no generic purple-to-blue AI gradient). Real, specific placeholder copy, not lorem. Inline SVG icons — no icon library. Keep the motion subtle and classy at this stage: smooth-scroll, gentle fade-up reveals, and soft hover lifts — nothing flashy yet (signature touches and conversion come in the next two lessons). Keep it FAST and bulletproof: transforms/opacity animations only (no animated noise/blur filters, no auto-scrolling marquees), no external JS libraries, fully visible without JavaScript, a Google Fonts link the only external resource. Mobile-first and smooth on a low-end laptop. One self-contained HTML file. Show me a live preview.

## 🎨 Make It Look Designed, Not 'AI'

> **You'll walk away with:** one signature, hand-made touch that takes your site from "clean" to "a real studio made this" — without slowing it down.

Your build is already designed and fast. This is a light, optional **level-up**: add ONE distinctive touch on top of the site you just built — don't rebuild it, just refine.

Run the prompt below, then flip between the before and after and keep what makes it feel more like you. Designed is restraint, not more stuff — if a touch feels like too much, tell Claude to pull it back.

The move: a hand-drawn underline on your headline, a bolder editorial title, and one static "by the numbers" band. Small touches, big "wait, you made this?" payoff — and it stays fast (one-shot or static only, no moving bars).

**Prompts**

> Now add a few distinctive, hand-made touches to the site you just built — don't rebuild it, just refine what's there. Make these specific changes: add a hand-drawn underline swash (an inline SVG squiggle in my accent colour) under the key word in the headline, set to draw itself once on load then stay put; make the headline a touch bigger and bolder for an editorial feel; and add one static "by the numbers" band with big display-font stats (e.g. 900+, 4.9★, 7 days), no animation. Keep it fast and bulletproof: one-shot or no animation, transforms/opacity only, no auto-scrolling bars and no grain/noise filters. Show me the live preview.

## 💸 Build It To Convert, Not Just Look Pretty

`[image: course-build-to-convert.png]`

> **You'll walk away with:** a site that doesn't just look good — it moves visitors toward ONE action and comes alive.

A pretty site that just sits there does nothing. This pass turns the site you built into a high-converting, alive, polished version — without rebuilding it. You're layering on a real hero image, a sticky book-now bar, a $20-off offer above your reviews, a guarantee + FAQ, a one-time "still deciding?" nudge, tasteful motion, and a scroll-progress bar.

Run the prompt below, then judge it: keep what pushes the visitor toward your one action, pull back anything that distracts. It stays fast and bulletproof — transforms/opacity only, no laggy effects.

**Prompt**

> Now turn the site you built into a high-converting, alive, polished version — refine what's there, don't rebuild it.HERO IMAGE: Add a real hero image beside the copy — source a relevant, license-free photo from Unsplash (or use my own if I have one). Always include a graceful fallback (a warm gradient behind it) so a missing image never breaks the layout, and let the booking card float over the image corner.CONVERSION: Add a sticky "book now" bar fixed to the bottom with light urgency ("only 3 slots left this week"); a bold "$20 off your first [service]" offer band right ABOVE the reviews; a risk-reversal guarantee section and an FAQ answering the top 3–4 objections; and a one-time slide-in nudge after the visitor scrolls past pricing ("still deciding? $20 off") that shows once and is dismissible.BRING IT TO LIFE (pick a tasteful mix, varied to fit my brand): subtle motion on the hero background; a gentle pulse + shine on the primary nav button (and make the nav links smooth-scroll to each section); bobbing icons in the How It Works steps; count-up on the stat numbers as they scroll in; draw-on checkmarks in the pricing list; a subtle "breathe" on the featured tier, hover lifts on cards, a sparkle on button hover, a hand-drawn underline on the headline, a gentle parallax on the hero image, and a thin scroll-progress bar at the top.KEEP IT FAST & BULLETPROOF: animate with transforms/opacity only — no expensive filters (animated noise/turbulence, heavy blend modes) and no auto-scrolling marquees; smooth on a low-end laptop. No external JS libraries; the page must work fully without JavaScript (the only external resources are Google Fonts and the hero image, which has a gradient fallback). One self-contained HTML file. Show me the live preview.

## 🌍 Publishing It Live

`[image: course-publishing-live.png]`

> **You'll walk away with:** a real public URL for your site you can text to anyone — your first ship.

This is the step people are taught to fear — servers, domains, SSL, "you need a CS degree." That's gatekeeping. With Claude Code it is **one prompt**. Free hosting (Vercel), a real URL in minutes.

Run the prompt below. If it asks you to sign in somewhere, Claude will walk you through it one click at a time. The moment it's live, **send the link to one person today.** Shipping it to a real human is the rep that matters — not how it looks.

**Prompts**

> Deploy this site to Vercel and give me the live public link. Walk me through any sign-in step one click at a time, in plain English. Confirm it's live by loading the URL.

## 🎯 STAGE 3 — Homework

`[image: course-websites-homework.png]`

Don't move on until you've actually done this — reps beat reading.

- Build **one** real site (yours, a friend's business, or a made-up one).
- Run at least **5 rounds** of the describe → preview → react loop.
- Do the **polish pass** (type, palette, motion, whitespace).
- **Deploy it** and open the live URL on your phone.
- Send the link to **one real person** and screenshot their reply.
> **✅ Done when:** you have a live URL that loads on your phone and one human has seen it.

## ✅ STAGE 3 — Summary

`[image: course-websites-summary.png]`

You just did what people "mean to learn to code" for years and never do: **shipped a real, live website by describing it.** You learned the loop (describe → preview → react → repeat), the specificity principle ($50 vs $20k), the 15-minute design polish, conversion-first structure, and that deployment is one prompt — not a gatekept mystery.

This same loop builds everything in the rest of this course. You're not "learning to code" — you're learning to **direct**.

**Your progress:**- ✅ STAGE 1 — Start Here- ✅ STAGE 2 — Memory- ✅ STAGE 3 — Your First Website- ⬜ STAGE 4 — Landing Pages- ⬜ STAGE 5 — Skills & MCP- ⬜ STAGE 6 — Video & Content- ⬜ STAGE 7 — Agents- ⬜ STAGE 8 — Get Paid- ⬜ STAGE 9 — Scale & Automate

## ✍️ STAGE 3 — Your Mission

`[image: course-websites-mission.png]`

Post your **live site link** in the community, titled **"Phase 3 Mission"**. Add one line: who it's for and the one action it's built to get. Ugly-but-live beats pretty-but-local every time. Tag **Duncan** if you want a teardown.

## 🎯 10 Proven Websites Prompts

These are **10 proven prompts** for Websites — inspired by the top Claude Code builders and real founder breakdowns. They're all different. Copy any one, fill in the **[BRACKETS]**, and send.

## 1. Three Layout Variants FirstFront-end is a visual medium; you must SEE macro layout options to choose well — this mimics the compare-variants workflow of pro design tools.

> I want to build a website for [BUSINESS / PURPOSE]. Don't give me just one layout — build me 3 genuinely different variants (for example editorial, bold/dark, and minimalist). Let me click through all three and see them side by side before we pick a direction and dive into components. Use the front-end design skill.

## 2. Always Invoke the Front-End Design SkillThe same prompt with the design skill produces a polished, branded site vs a generic one — it's the difference between vibe-coded and professional.

> Build me a modern, professional website for [BUSINESS]. Use the front-end design skill — I do not want generic AI-slop design. Pick a distinctive Google Font (never Inter), give cards real visual weight, use premium spacing, and never use a plain white background with a purple/blue gradient.

## 3. Clone a Reference Site's CodeScreenshots alone get you ~50% there; giving Claude the actual source code closes the gap and lets you near-pixel-perfect replicate a $10k design.

> I want to clone the design of a website I admire. I'm pasting in its full HTML, the CSS/JS it links to, full-page screenshots, and the URL: [PASTE HTML + SCREENSHOTS + URL]. Recreate this site's layout and feel as a template — then we'll swap in my own branding, copy, colors and logo so it becomes mine.

## 4. Brand Assets BuildTagging real brand assets directly makes the site feel genuinely branded instead of generic, from a single prompt.

> Build me a modern, professional landing page for [BUSINESS]. Here is my logo @logo.png and my brand guidelines @brand-guidelines.png — make the whole page branded with that logo, those exact colors, and that typography throughout. Use the front-end design skill and spin up a dev server when finished so I can review it.

## 5. Section-by-Section BuildSection-by-section building avoids overwhelm and keeps Claude from losing track of multiple simultaneous changes.

> Let's build this website one section at a time, not all at once. Start with just the hero section. When it's done and I've approved it, we'll move to section one, then section two. For each section, suggest what dynamic element or visual would fit best, then build it. Make only one set of changes per prompt.

## 6. Screenshot Self-Correction LoopClaude can see — visual self-correction produces a far better first version than a blind one-shot; disabling it for animations prevents over-engineering loops.

> After you build this page, run a screenshot loop: take a screenshot of what you built, compare it against the design goal, fix any mismatches, and repeat — do about three build-and-screenshot passes before you even show me V1. Note: if a section has an animated background, do NOT screenshot it — just work in the code and I'll review that part.

## 7. Browser QA the Whole SiteAutomates the laborious manual QA of a site into a self-fixing loop — Claude finds and patches bugs (stale overlays, broken enter-key, missed states) before a customer hits them.

> Spin up a dev server so you can actually run this site, then use a headed browser so I can watch — click through every page, fill in every form field, and test every interaction. Note any bugs or functionality problems, fix the actual site, then re-test. Loop until everything passes.

## 8. Pull a Polished ComponentSmall premium details elevate an entire page; importing a real, vetted component beats hoping Claude invents one.

> I want to upgrade one piece of this page with a more premium component. Here is the code/prompt for a component I copied from a component library ([21st.dev](http://21st.dev) / shadcn / similar): [PASTE COMPONENT CODE]. Work it in precisely behind the hero text (or wherever I specify) and follow the code exactly — small premium flourishes like this make the whole page feel like I actually cared.

## 9. Mobile Optimization PassClaude Code does not auto-optimize for mobile; this commonly-missed step is what breaks deployed sites on phones.

> This site is built and looks good on desktop, but it is NOT optimized for mobile. Open it, switch to a phone-sized viewport, and restructure the layout so it works beautifully on phones — readable text, tappable buttons, no horizontal scroll — without breaking the desktop version. Show me before and after.

## 10. Ship It (GitHub + Vercel)The full free ship pipeline — verify locally, then GitHub + Vercel for one-click deploy and auto-updating production.

> First confirm the site works by opening it on [localhost](http://localhost) for me to review. Then create a new private GitHub repo for it and push the codebase. After that, walk me through connecting the repo to Vercel so it deploys live. Set a rule for this project: we always test on [localhost](http://localhost) until I explicitly say 'push to GitHub.'

📎 **Download:** the full Websites Prompt Pack PDF is attached to this lesson — all 10 prompts, copy-paste ready, in one file.

## 🏆 Show It Off — Ship a Live Site

The fastest way to feel like a builder is to put something **live on the internet** and send the link. No theory — three builds you can ship today, each under 20 minutes. Pick one (or do all three), then post your link in the community.

#### 1. Your One-Page Personal Site (~15 min)

A clean personal homepage — who you are, what you do, links. Deploy it live.

> Build me a one-page personal website for [YOUR NAME]. Include a hero with my name + one-line bio, an 'about' section, and links to [LINKS]. Make it look designed, not generic — pick a bold modern style. Then deploy it to Vercel and give me the live URL.

#### 2. A Site for a Local Business (~20 min)

Pick any local business (real or imagined) with a weak/no website. Build them a better one.

> Build a modern website for a [TYPE OF BUSINESS] called [NAME]. Include hero, services, testimonials, and a contact section. Make it convert — clear calls to action. Deploy it live and give me the URL.

#### 3. Clone a Site You Admire (~15 min)

Take a site you love, screenshot it, and have Claude rebuild it in your style.

> Here's a screenshot of a website I love: [DROP SCREENSHOT]. Rebuild this layout and feel as my own site for [YOUR PURPOSE]. Match the quality, not the exact content. Deploy it live.

#### 🚀 Now post it

Post your live URL in the community with **#built-it**. One link. That's the win.
