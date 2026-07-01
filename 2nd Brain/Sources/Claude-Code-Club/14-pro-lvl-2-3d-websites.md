---
title: "Claude Code Club — PRO LVL 2 - 3D WEBSITES"
source: "https://www.skool.com/claudecodeclub/classroom"
author: "Claude Code Club (David Iya / Duncan Rogoff)"
created: 2026-07-01
tags: [clippings, skool, claude-code-club, research-source]
course: "PRO LVL 2 - 3D WEBSITES"
lessons: 11
---

# PRO LVL 2 - 3D WEBSITES

> Harvested 2026-07-01 from the authenticated Skool classroom for Unite-Group Control Module research. Full lesson text bodies (course videos not transcribable). Sponsored tools (Higgsfield etc.) to be substituted with our stack per memory feedback-skool-substitute-our-stack. Private research source.

## ▶️ Start Here — The $10k Illusion

---

`[image: course-adv-anim-01.png]`

You've seen them: the agency sites, the product launches, the portfolios where the hero seems to move — a liquid shifts as you scroll, a product turns to reveal itself, the whole page feels like a film you're scrubbing through. They look like they cost $10,000 and took a studio a month. This module hands you the machine that builds them, and the secret is going to annoy you with how simple it is.

**It is not 3D. It is not WebGL wizardry. It is not a front-end genius hand-coding physics.** Ninety percent of those "how did they do that" sites are one trick: **a video, rendered long and beautiful, then bound to your scroll.** You scroll down, the video plays forward. You scroll up, it plays back. Your scroll bar becomes the playhead. That's it. That's the illusion. Once you see it, you can't unsee it — and you can build it.

`[image: scroll.gif]`

#### Why we're not teaching you 3D

We built the real 3D version — Babylon, Three.js, the whole rig. It's a performance minefield: heavy, glitchy, melts phones, breaks for half your traffic. (There's a bonus lesson at the end on the rare times it's actually worth it.) The animated-video approach gives you the same jaw-drop with none of the pain: it runs smooth on any phone, it never glitches, and — the part that matters for you — **Claude can build the whole thing from one prompt**, because we packaged the hard parts into a kit.

#### The Site Kit does the engineering; you bring the taste

You're not going to wire scroll listeners or fight codecs. You install the **CCC Site Kit**, describe your brand, and it renders your assets, picks a scroll style, and assembles a finished, animated site. The engine is built and battle-tested. **Your** job is direction and judgment — the thing AI can't do for you.

#### What you'll walk away with

- A live, animated, scroll-driven website for **your own brand** — indistinguishable from our $10k showcase, unmistakably yours
- The one structural truth — **engine + standard × config + assets** — that makes it repeatable
- The **7 scroll styles** and the instinct for which one fits a given product
- The render pipeline (**render long, ship frames**) that makes the motion look expensive
- It **deployed live**, self-contained, on a real URL — no third-party media host, no Cloudinary
> This pairs with **🖥️ Build Your First Site** — do that first if you haven't. This is the cinematic layer on top of knowing how to ship a clean page.

## 🧩 Install the Site Kit, Engine + Config

> **You'll walk away with:** the kit installed and the one mental model that makes the rest of the module click: the part you never touch, and the one file that's entirely yours.

Every animated site in this module is the same two layers. Understand the split and you'll never feel lost: **the engine (you never touch it) and the config (it's all yours).**

#### The two-layer truth

- **Engine + standard**, the scroll wiring, the frame loader, the living-scrub motion, the quality floor. This is the part that took us weeks and that breaks when amateurs hand-roll it. You leave it alone. It guarantees the site is good.
- **Config + assets**, one file, `site.config.mjs`, plus your rendered videos and images. This is where your brand lives: the name, the palette, the copy, the scroll style. You fill this in. It makes the site yours.
The proof this works: our showcase site **NOCTURNE** (a cold-brew brand) was built from one config file and clears the $10k bar, and it was never hand-made. Same engine, different config, completely different site. That's the whole game.

#### Install it

First, answer one question: **are you using the Desktop app or the terminal?** Most beginners are on the Desktop app. Pick your path below and ignore the other one completely - you only need one.

##### 🖥️ If you're using the Desktop app

Do these five things in order. You cannot mess this up.

- Go to [**claudecodeclub.ai/site-kit**](https://www.claudecodeclub.ai/site-kit)
- Click **Download ZIP**. A file lands in your **Downloads** folder. That's all that just happened - a file downloaded.
- **Double-click that ZIP file.** It opens into a normal folder called `site-kit`. ("Unzip" just means double-click.) Leave it in Downloads - you don't need to move it anywhere.
- Open the **Claude Code app**. When it asks you to choose a folder, point it at the `site-kit` folder you just unzipped.
- Paste this and press enter: "Read the README and walk me through building my site."
That's it. Everything in this module happens inside that one folder.

##### ⌨️ If you're using the terminal

Install the kit as a plugin so it's available in any project. Type these two lines, one at a time:

```
/plugin marketplace add iyography/ccc-plugins
/plugin install site-kit@claudecodeclub
```

Then **restart Claude Code** so the plugin loads. Now the command `/build-site` works in any project. (Type `iyography/ccc-plugins` exactly - a marketplace has to be a git repo, not a hosted JSON link.)

#### Look around (two minutes)

Open the folder and notice the split with your own eyes:

- `engine/`, the code you never edit. Glance at it, then forget it.
- `site.config.mjs`, the one file that's yours. Brand name, colors, headlines, chosen style.
- `render.mjs`, `build.sh`, `deploy.sh`, the three commands: make the assets, assemble the site, ship it.
- `reference/`, the catalog of styles and the design laws Claude reads to keep your build on-standard.
> The instinct to build: **never touch the engine; live entirely in the config.** Every "make it darker / change the headline / try a different style" is a config change, not an engineering one.

> **✅ Done when:** the Site Kit is installed (plugin or ZIP), and you can point to the two layers, the engine you never touch and the site.config.mjs that's entirely yours.

**Prompts**

> I've installed the CCC Site Kit. Read the README and the reference/ folder, then explain back to me in plain English: which files are the 'engine' I should never touch, and exactly what lives in site.config.mjs that I control. Then show me the three commands (render, build, deploy) and what each one does. Don't build anything yet, I just want the map.

## 🎞️ The 7 Scroll Styles

`[image: course-adv-anim-03.png]`

> **You'll walk away with:** a menu of the seven signature scroll 'moves' premium sites use — and the instinct to match the right one to your product instead of guessing.

The reason these sites feel different from each other isn't the engine — it's the **scroll style**: the specific way motion responds as you move down the page. The Site Kit ships seven, each a real move you've seen on a site that made you stop. Your job in this lesson is just to recognize them and know which fits what.

#### The seven

- **A — Loop.** The hero plays a seamless, hypnotic loop (a liquid, a flame, a slow orbit) while you scroll past clean sections. Calm, premium, safe. The default when in doubt.
- **B — Scrub.** Your scroll is the playhead — scroll down, the rendered video moves forward frame by frame; scroll up, it reverses. The Apple-product-page feel. Best for a transformation: closed to open, raw to finished.
- **C — Cursor.** The hero reacts to the mouse — a spotlight, a fluid that follows the pointer, a parallax that tilts. Interactive and alive; great for portfolios and playful brands.
- **D — Horizontal.** The page locks and scrolls sideways through panels — a gallery, a timeline, a product lineup. Unexpected, so it reads as crafted.
- **E — Exploded.** Layers peel apart as you scroll — a product separates into its components, a scene reveals its depth. The "wait, what" move. Perfect for anything with parts or a story of construction.
- **F — Push-through.** The camera pushes into the scene — through a doorway, into a product, down a tunnel — so scrolling feels like moving forward in space. Cinematic and immersive.
- **G — Scrollytelling.** Text and media advance in choreographed beats — each scroll reveals the next chapter of a narrative. For brands that need to explain, not just dazzle.

#### How to choose (one question)

**What does your product want to do as the visitor moves?**

- Transform (closed→open, before→after) → **B Scrub** or **E Exploded**
- Just look gorgeous and calm → **A Loop**
- Invite play / react to the person → **C Cursor**
- Show a lineup or a journey → **D Horizontal** or **F Push-through**
- Tell a story in order → **G Scrollytelling**
Don't overthink it — you'll confirm the pick with Claude in the config lesson, and changing styles later is one line. The point now is to **watch the showcase with these seven names in your head** and feel which one your brand wants.

> 🖥️ **Desktop app:** Browse our showcase gallery and, for each site that grabs you, name the move out loud ("that's a scrub… that's exploded"). Training that eye is the real skill — it's what lets you direct Claude precisely.

> **✅ Done when:** you can name all seven scroll styles and, given a product, say which one or two fit it and why — in one sentence each.

**Prompts**

> Here's my brand and what I'm selling: [describe it in 2-3 lines]. Walk me through the 7 Site Kit scroll styles (A loop, B scrub, C cursor, D horizontal, E exploded, F push-through, G scrollytelling) and tell me the ONE that fits my product best and the runner-up — with a one-line reason for each, tied to what my product should do as someone scrolls. Be opinionated; don't list all seven as equal.

See all 7 in motion

### A · Loop

`[image: 05_A-loop_hora.gif]`

---

### B · Scrub

`[image: 02_B-scrub_solstice.gif]`

---

### C · Cursor

`[image: 07_C-cursor_lumen.gif]`

---

### D · Horizontal

`[image: 08_D-horizontal_bose.gif]`

---

### E · Exploded

`[image: 03_E-exploded_aperture.gif]`

---

### F · Push-through

`[image: 10_F-push_vanta.gif]`

---

### G · Scrollytelling

`[image: 11_G-story_crema.gif]`

## 📐 The Standard — 2 Videos, 3 Images, Each Used On

`[image: course-adv-anim-04.png]`

> **You'll walk away with:** the quality floor that separates a $10k site from an obvious template — a rule so specific you can audit any site against it in ten seconds.

Here's the thing nobody tells you about why cheap sites look cheap: **repetition.** The same stock photo three times. The same gradient on every section. The eye clocks the repeat instantly and files the whole thing under "template." Premium sites obey a discipline, and the Site Kit bakes it in. This is **the standard.**

#### The no-duplication spine

A Site Kit build uses exactly **2 videos and 3 images — and each one appears exactly once.** Not "a hero video reused as a background." Not "one image tiled across three cards." Every visual moment is its own bespoke asset, earning its place. That single constraint is most of what makes a site read as expensive: nothing repeats, so nothing feels mass-produced.

- **2 videos:** the hero (the scroll-bound centerpiece) and one supporting motion moment deeper in the page.
- **3 images:** three distinct stills that each carry one section — a detail shot, a context shot, a closing shot.
When you brief Claude, the rule is literal: five unique assets, each placed once. If you ever catch the build reaching for the same asset twice, that's the bug — push back.

#### The living scrub — heroes never freeze

The second half of the standard is motion behavior: **the hero never sits still.** Even at rest — before you've scrolled, or when you pause — it has a subtle, continuous life (a slow drift, a breathing loop). A frozen hero is the tell of an amateur build; a living one feels like a real, rendered film. The engine handles this for you, but you should know it's there, because it's a thing you'll point to and say "that — that's why it looks alive."

#### Why this is the floor, not the ceiling

The standard guarantees the site is good before you've added an ounce of taste. You can't fall below it, because the kit enforces it. Everything you do on top — the palette, the copy, the style — is you raising it from "guaranteed good" to "unmistakably yours." Floor first, then flourish.

> The audit you can now run on any site, including your own: **count the assets, count the repeats.** Five unique, each once, hero alive at rest = on-standard. Same image three times = template.

> **✅ Done when:** you can state the standard from memory — 2 videos + 3 images, each used exactly once, hero alive even at rest — and explain why duplication is the #1 tell of a cheap site.

**Prompts**

> Explain the Site Kit 'standard' back to me and then audit a site against it. The site: [paste a URL or describe one]. Check it on the no-duplication spine (is every visual asset unique and used once, or is anything repeated?) and on motion (does the hero stay alive at rest or does it freeze?). Tell me where it's on-standard and where it slips into 'template' territory.

## 🎬 Render Long, Ship Frames — The Pipeline

`[image: course-adv-anim-05.png]`

> **You'll walk away with:** the production secret behind the motion — how the kit makes a hero that looks like a film studio rendered it, and the one law that keeps scroll buttery instead of stuttering.

Now the engine room: where the moving hero actually comes from. You won't run this by hand much — `/build-site` orchestrates it — but understanding it is what lets you direct it, and it's genuinely clever.

#### The two-tool pipeline

- **Nano Banana Pro** generates the **still** — your hero frame, art-directed to your brand. A single, gorgeous image: the product, the liquid, the scene.
- **Seedance** takes that still and animates it — **image-to-video** — turning the one frame into a few seconds of cinematic motion. Because the video starts from your exact still, it stays perfectly on-brand instead of drifting into AI soup.
That's the magic order: **still first, then motion from the still.** It's why Site Kit heroes look directed, not generated.

#### The META LAW: render long, ship as frames

Here's the rule that separates smooth from janky, and it's the title of the lesson for a reason. You **render the video long and high-quality**, then you **ship it as a sequence of image frames — not a raw .mp4.**

Why? Because scrubbing a raw video file with scroll stutters — video codecs aren't built to jump to an arbitrary frame instantly, so scrubbing backward especially judders. But a folder of **WebP image frames**, swapped one per scroll position, is instant and perfectly smooth in both directions. **Render long, ship frames.** The kit does this conversion for you; just know that "why is it so smooth?" is the answer.

#### The render laws (so your video looks pro, not AI)

When Claude generates your motion, these are the dials that matter — say them out loud in your brief:

- **Lock the camera.** A fixed or smoothly-controlled camera reads as cinema; a wandering one reads as a generated clip.
- **Constant velocity.** Steady motion, no random speed-ups. Scroll-bound motion must be even.
- **Motion blur off.** Blur fights frame-accurate scrubbing — kill it.
- **Sibling prompts for matched videos.** Your two videos should feel like the same film — generate them from related prompts so the palette and mood match, not as two strangers.
- **START = END for loops.** A loop hero must end exactly where it began, or you'll see a visible jump.
> 🖥️ **Desktop app:** You don't need to memorize the tools — just brief the outcome: "a slow, locked-camera hero of [my product], constant motion, no blur, rendered long and shipped as frames." Claude maps that to Nano Banana + Seedance and the frame export.

> **✅ Done when:** you can explain the pipeline in one breath — Nano Banana still → Seedance motion from that still → exported as WebP frames — and say why frames beat a raw mp4 for scroll-scrubbing.

**Prompts**

> Explain how the Site Kit renders my hero, then help me write the render brief for MY brand: [describe the product/scene and the mood]. Cover the pipeline (Nano Banana Pro still → Seedance image-to-video from that still → exported as WebP frames) and apply the render laws to my brief: locked camera, constant velocity, motion blur off, and — if I'm using a loop style — start frame equals end frame. Give me the exact one-paragraph brief I'd hand the kit.

## 🎨 Design Laws — Why It Looks Expensive

`[image: course-adv-anim-06.png]`

> **You'll walk away with:** the handful of design laws that make the difference between 'looks expensive' and 'looks like AI made it' — the taste layer the kit enforces so you don't have to be a designer.

Great motion on a cheap-looking page still looks cheap. The Site Kit ships a set of **design laws** — the same ones our showcase obeys — and reads them on every build so your site clears the visual bar automatically. Know them, because they're also the vocabulary you'll use to push the build further.

#### The color laws

- **Use OKLCH, never raw hex guesses.** OKLCH is a color space where lightness is actually perceptual, so palettes stay balanced and rich instead of muddy. The kit works in it; you just pick a mood.
- **Never pure #000 or #fff.** Pure black and pure white are the instant tell of an amateur build. Premium sites use a near-black and a warm off-white — softer, deeper, more expensive. This one rule alone upgrades a page.
- **One accent, used with restraint.** A single accent color, deployed sparingly, reads as confident. Three accents fighting reads as a template. (Your brand accent goes in the config; the kit holds the discipline.)
- **Theme from a scene.** The strongest palettes are pulled from your hero — the colors already in your rendered image — so the whole page feels like one world instead of a UI bolted onto a photo.

#### The type & copy laws

- **No em dashes in display copy.** A small tell, but a real one in this course's house style — clean punctuation reads as human-edited.
- **Copy earns its place.** Every headline says something specific. "Welcome to the future of X" is slop; a real claim about a real thing is not. The kit won't write your soul for you — that's your taste.

#### The anti-slop bans

The kit actively avoids the AI-website clichés: the generic gradient blob, the three-identical-feature-cards, the stock-photo team grid, the meaningless floating shapes. If you see one creeping in, name it and cut it — "that gradient blob is slop, replace it with [the real thing]."

#### How you actually use this

You don't apply these by hand. You **set the mood in the config** (the kit translates it into OKLCH and a balanced palette), and you **invoke the laws by name** when you push the build: "pull the palette from the hero," "kill the pure black," "one accent only." Knowing the laws is what makes your direction precise.

> The mantra: **the kit guarantees the floor; your taste raises the ceiling.** Theme from the scene, never pure black or white, one accent, copy that means something.

> **✅ Done when:** you can name the core design laws — OKLCH palettes, never #000/#fff, one accent, theme-from-the-scene, no em dashes, anti-slop — and use them as direction when pushing a build.

**Prompts**

> Teach me to direct my Site Kit build with the design laws. My brand mood is: [describe it — e.g. warm and earthy, cold and futuristic, luxe and minimal]. Translate that into a palette direction the kit can use (in OKLCH terms), tell me what my single accent should be and where to use it sparingly, and confirm the near-black / off-white I should use instead of pure #000/#fff. Then list the top 3 AI-website clichés I should make sure my build avoids.

## 🗺️ Pick Your Style + Write Your Config

`[image: course-adv-anim-07.png]`

> **You'll walk away with:** your actual config file written — brand, palette, copy, and chosen scroll style — through a guided interview with Claude, so the build has everything it needs to be yours.

Now you build your site's blueprint. This is the lesson where it stops being theory: you run the kit's interview, pick your style, and fill `site.config.mjs` for your real brand. Everything downstream reads from this one file.

#### Run the interview

The kit's `/build-site` flow keeps it to four questions, on purpose:

- **What is the product or brand, in one line?**
- **Who is it for, and what should they ****feel****?**
- **What's the one thing the hero should show?**
- **What scroll style fits** (from the seven you now know — or "you pick")?
Answer in plain English. Claude proposes a style, a palette pulled toward your mood, and draft copy. You're the director — push back until it's right.

#### What goes in the config

After the interview, `site.config.mjs` holds your whole site as data:

- `brand` — name, tagline, the wordmark text
- `style` — your scroll style (A–G)
- `palette` — the mood the kit turns into OKLCH colors
- `copy` — headlines and section text (real claims, not slop)
- `assets` — the slots for your 2 videos + 3 images (rendered next lesson)

#### Direct, don't settle

This is where taste shows up. If the proposed headline is generic, say so. If the style feels wrong once you see it described against your product, switch it — it's one line. Pull the palette from the scene you're about to render. The config is cheap to change and you'll iterate on it, so get it close now and perfect it after you see the first build.

> 🖥️ **Desktop app:** Run `/build-site` and just talk — answer the four questions conversationally. Ask Claude to show you the filled `site.config.mjs` before moving on, so you can read your whole site as one page of settings.

> ⌨️ **CLI (terminal):** Have Claude write `site.config.mjs` from your answers, then read it back to you field by field. Confirm the style and palette before you spend a single render on assets.

> **✅ Done when:** your site.config.mjs is filled for your real brand — name, chosen scroll style, palette mood, and real (non-slop) copy — and you've reviewed it field by field.

**Prompts**

> Run the Site Kit interview with me for my brand. Ask me the four questions (what it is in one line / who it's for and what they should feel / the one thing the hero shows / which of the 7 scroll styles), then propose a style, a palette mood, and draft headlines. Push me where my answers are vague. When we're agreed, write site.config.mjs and read it back to me field by field so I can approve it before we render anything.

## 🖼️ Render Your Assets, or Use the Stock Pack

> **You'll walk away with:** your five real assets in hand, 2 videos + 3 images for your brand, rendered to the standard, with a zero-cost fallback if you don't have a render key yet.

Config's done; now you make the visuals it points to. Two paths, and **both ship a real site**, pick based on whether you have a [fal.ai](http://fal.ai) render key.

> **What's a "render key"?** It's a `FAL_KEY` from [fal.ai](http://fal.ai) - a paid account that lets the kit generate your custom videos and images. You don't need one to finish this module. No key? Skip straight to **Path B** (the free stock pack) and ship today; you can render bespoke assets later.

#### Path A: render your own (the bespoke route)

This route generates five custom assets themed to your brand - the pipeline from last lesson (Nano Banana stills, Seedance motion, exported as frames). It's what makes the site truly yours.

**🖥️ Desktop app:** just tell Claude "render my 5 assets from my config using my fal key" - it runs the render for you. (Set your `FAL_KEY` once when Claude asks for it.)

**⌨️ Terminal:** run it yourself with your key set:

```
FAL_KEY=your_key node render.mjs
```

#### What it costs

Bespoke rendering runs on [fal.ai](http://fal.ai) and bills per asset, so set expectations before you fire it off. A full set is 2 short videos plus 3 images, which comes to a few dollars total on the kit's default models (Nano Banana for the stills, Seedance for the video). Re-rolling a clip that drifted costs again, so QA each render before you re-run the set. Prices move, so check [fal.ai](http://fal.ai) for the live rates before a big batch.

Want higher quality? You can render the video with **Veo 3** instead of Seedance. It brings noticeably better physics and adds real synced audio, at roughly **$0.40 per second of video, about 3 to 4 times the Seedance cost**. A smart middle path: use Veo 3 only on the hero, where the motion is the whole point, and keep the default for everything else to control spend.

#### Path B: use the stock pack (no key, still ships)

No render key? The kit includes a **stock asset pack** so you're never blocked. Pick the set that fits your mood (**warm / cosmic / ember**) and the kit drops a matched, on-standard set into place. Your site ships today; you can re-render bespoke assets later and swap them in.

**🖥️ Desktop app:** tell Claude "use the stock pack, the warm set, for my site" (swap in cosmic or ember to taste).

**⌨️ Terminal:** run it yourself:

```
./use-stock.sh warm my-slug
```

#### The QA gate, START = END, no drift

Before you build, eyeball your rendered assets against the one quality check that catches most failures:

- **The object is the same at the start and end of the video.** AI video loves to drift: the product morphs, the logo warps, an extra finger appears. For a loop, start frame must equal end frame. For a scrub, the object must stay itself the whole way through.
- **No melting, no warping, no soup.** If a render drifts, re-roll it. It's cheaper than shipping a tell.
- **Five unique assets, each once.** Confirm the standard holds: nothing repeats.
Don't accept a drifty render because it's "close." A single morphing hero undoes the whole illusion. Re-render until START=END and the object holds.

> 🖥️ **Desktop app:** Ask Claude to render the set, then show you each asset and explicitly check the START=END / no-drift rule on the videos before you move to build. Re-roll anything that drifts.

> **✅ Done when:** you have your five assets in place, either bespoke-rendered or from the stock pack, and you've QA'd the videos for START=END and no drift, with nothing repeated.

**Prompts**

> Help me get my Site Kit assets. If I have a FAL_KEY, render my 2 videos + 3 images from my config with the pipeline (Nano Banana still → Seedance motion → frames). If I don't, set me up with the stock pack instead (warm/cosmic/ember, recommend one for my mood). Either way, then QA the result with me: check each video for START=END and no drift/morphing, and confirm all five assets are unique and used once. Flag anything I should re-roll.

## 🚀 Build + Deploy, Self-Contained, No Cloudinary

> **You'll walk away with:** your animated site assembled and live on a real URL, built from your config and assets, then shipped in one command, with no third-party media host to set up.

Everything's ready: config filled, five assets in place. Now you assemble the site and put it on the internet. Pick your path below - **you only need one** - then read the "no media host" reassurance that kills a worry students always have.

#### Build it

##### 🖥️ If you're using the Desktop app

You don't type any commands. Just tell Claude, in plain English:

> "Build my site, then open a local preview so I can scroll through it."

Claude runs the build for you, assembles your finished site, and gives you a preview link to click. Scroll it - the hero moves, the standard holds, it's yours. If anything looks off, say so in plain words and have Claude rebuild.

##### ⌨️ If you're using the terminal

Run the build, then preview it locally:

```
./build.sh
```

This reads your `site.config.mjs`, drops in your assets, wires the engine for your chosen scroll style, and writes a finished site to `dist/<your-slug>/`. Preview it:

```
cd dist && python3 -m http.server 8000   # then open /<your-slug>/
```

Scroll it. The hero moves, the standard holds, it's yours.

#### Iterate by conversation

The whole point of the config layer: changes are a sentence, not an engineering task.

- "Make it darker." → palette tweak, rebuild.
- "Try the exploded style instead." → one line, rebuild.
- "New headline: [text]." → copy change, rebuild.
- "Re-render just the hero, warmer." → one asset, not the whole set.
Only re-render what changed. Everything else is instant.

#### The hosting truth, no Cloudinary, no media host

Here's the worry to put to rest: **you do not need Cloudinary or any third-party video host.** Your built site in `dist/<your-slug>/` is **fully self-contained**, the HTML, the engine, and every video frame and image live in that one folder. The videos play because they ship right next to the page. It deploys like any static site.

#### Ship it

##### 🖥️ If you're using the Desktop app

Tell Claude:

> "Deploy my site live and give me the public URL."

Claude ships it and hands you a real link. Prefer doing it with your own hands and zero setup? Ask Claude where your finished `dist/<your-slug>/` folder is, then drag that folder onto **Netlify Drop** ([app.netlify.com/drop](http://app.netlify.com/drop)) in your browser - it's live in seconds, no account needed.

##### ⌨️ If you're using the terminal

```
./deploy.sh
```

One command pushes your folder live to Vercel. Prefer clicking? Drag the `dist/<your-slug>/` folder onto **Netlify Drop** and it's live in seconds. Either way you get a real public URL, self-contained, fast, animated.

> **Whichever path you took:** open the live URL on your phone and scroll-test it. Smooth on a real device is the bar.

> **✅ Done when:** your animated site is built from your config, you've iterated at least once by conversation, and it's deployed live on a real public URL, self-contained, no third-party media host, smooth on a phone.

**Prompts**

> Build and ship my Site Kit site. Run ./[build.sh](http://build.sh), then help me preview it locally and scroll-test it. I want to iterate by conversation, I'll say things like 'darker' or 'new headline' and you change the config and rebuild, re-rendering only what changed. When I'm happy, deploy it with ./[deploy.sh](http://deploy.sh) (or tell me how to drag dist/<slug> onto Netlify Drop) and give me the live URL. Confirm the build is self-contained, videos included, no Cloudinary, and remind me to check it on my phone.

## 🎯 Mission — Ship Your Animated Site

`[image: course-adv-anim-10.png]`

> **You'll walk away with:** the centerpiece of your whole portfolio — a live, cinematic, scroll-animated website for your own brand, on a real URL, that looks like it cost $10k and is unmistakably yours.

This is the showpiece. Not a demo, not a template — a real animated site you'd put your name on, live on a URL, that makes someone stop scrolling and think how did they do that. You now have everything: the kit, the styles, the standard, the pipeline, the design laws. Go build the thing you'll link at the top of everything.

#### The build

- **Install the kit** and confirm the two layers — engine you never touch, config that's yours. (Lesson 2.)
- **Pick your scroll style** for your product — the move that fits what it should do as people scroll. (Lesson 3.)
- **Write your config** through the interview — brand, palette, real copy, chosen style. (Lesson 7.)
- **Get your five assets** — render bespoke or use the stock pack — and QA for START=END, no drift, nothing repeated. (Lessons 4, 5, 8.)
- **Hold the design laws** — theme from the scene, never pure black/white, one accent, kill the slop. (Lesson 6.)
- **Build, iterate by conversation, and deploy live** — self-contained, real URL, smooth on a phone. (Lesson 9.)

#### The bar

Hold the standard the whole way: **2 videos + 3 images, each used once; a hero that's alive at rest; one confident accent; copy that means something.** The win isn't "more motion" — it's one stunning, living hero set in a clean, fast page that's unmistakably your brand.

#### 🎯 Show it off — lead with the scroll

This is the most visual thing you'll make in the course, so the post is the motion:

- **Post a 10–15s screen recording of the scroll** — open on the living hero, scroll through so the animation plays, end on a clean section. The moving site is the whole proof. A still screenshot cannot sell this; the recording can.
- **Drop the live URL** right under it so people can open it and scroll it on their own phone.
- **Optional title card:** "I Built a $10k Animated Website" + your name + the live link, on a branded frame in your accent color — Claude can generate it.
- **3-line debrief:** the scroll style you chose and why, your favorite asset, and the one design law you leaned on hardest.
- **Tag Duncan** to pressure-test it.
> The flex isn't that it moves. Anyone can drop in a stock animation. The flex is a living, on-brand, self-contained site — rendered to the standard, shipped to a real URL, smooth on every phone — that looks like a studio made it and didn't. Make it the thing you're proudest of in this whole course.

> **✅ Done when:** you've shipped a real, cinematic, scroll-animated website live on a public URL — built on the Site Kit, on-standard (2 videos + 3 images each once, hero alive at rest), unmistakably your brand — and POSTED a 10–15s scroll recording plus the live link, with a 3-line debrief, tagged to Duncan.

**Prompts**

> Be my build partner for a live, $10k-class animated website using the CCC Site Kit, end to end. My brand: [describe it]. Walk me through it as atomic steps and stop for my OK between each: (1) confirm the kit's installed and show me the engine/config split; (2) pick my scroll style from the seven for my product and tell me why; (3) run the interview and write site.config.mjs with real copy; (4) get my 2 videos + 3 images (render with my FAL_KEY, or stock pack) and QA them for START=END, no drift, nothing repeated; (5) hold the design laws — theme from the scene, no pure black/white, one accent, no slop; (6) build, let me iterate by conversation, then deploy live self-contained and verify it's smooth on my phone. Hold the standard throughout. Don't move to the next step until I confirm the current one works.

> Generate a clean title card for my launch post: the text 'I Built a $10k Animated Website', my name [name], and my live link [url], on a simple branded frame using my accent color [hex] with generous whitespace — premium and minimal, so it reads as a real launch.

## 🧊 Bonus — When Real 3D Is Actually Worth It

`[image: course-adv-anim-11.png]`

> **You'll walk away with:** the honest exception to this whole module — the rare cases where true, live 3D beats the animated-video approach, and how to reach for it without the usual pain.

This module taught you the animated-video path because it wins almost every time: same wow, none of the performance pain, buildable from one prompt. But honesty matters, so here's the exception — the handful of cases where **real, live 3D** (an actual interactive scene the visitor can orbit) genuinely beats a rendered video.

#### When real 3D earns it

- **The visitor needs to control the object freely** — spin a sneaker to any angle, configure a product, inspect hardware from all sides. A scrubbed video gives a fixed path; real 3D gives free control. If free orbit is the value, you need 3D.
- **A true configurator** — change the color, swap the parts, and see it update in real time. That's interactive state, not a pre-rendered clip.
- **A spatial concept the user must move through themselves** — data they fly around, an environment they navigate non-linearly.
If your product doesn't need free control or live configuration, the animated video wins — it's lighter, smoother, and safer.

#### How to do it without bleeding (the short version)

If you genuinely need it, the call from our testing is: **use Babylon.js** (`@babylonjs/core`) as your default — it was the most stable, with sane defaults Claude knows well. Use **Spline** if a designer is building the scene visually and you just need to drop it in. Reach for **R3F + drei** only if you're already deep in React. And **avoid raw, hand-rolled Three.js** unless you have a specific reason — it was the single biggest source of glitches we hit.

The non-negotiables if you go 3D: **keep the model light** (low-poly, small file — a 50MB hero is why most 3D sites die), **lazy-load it** so the page paints first, and **always ship a static fallback** (a beautiful pre-rendered image or video) for phones, weak GPUs, and `prefers-reduced-motion` — so nobody gets a black box.

> The instinct: **default to the animated-video Site Kit; reach for real 3D only when free control or live configuration is the actual product.** And when you do, keep it light and always fall back gracefully.

> **✅ Done when:** you can name the specific cases where real 3D beats an animated video — free orbit, live configuration, navigable space — and you know the safe default (Babylon, light models, lazy-load, static fallback) if you ever need it.

**Prompts**

> I'm deciding between the animated-video Site Kit approach and real, live 3D for my site: [describe the product and what the visitor needs to do with it]. Be a skeptic. Does my case actually need free orbit control or a live configurator — the only things that justify real 3D — or would a rendered, scroll-bound video give the same wow with less pain? Give me a verdict. If it's genuinely 3D, tell me to use Babylon.js, keep the model light, lazy-load it, and ship a static fallback, and warn me off raw Three.js.
