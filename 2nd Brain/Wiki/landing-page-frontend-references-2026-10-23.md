---
type: wiki
updated: 2026-10-24
---

# Landing page front-end references (2026-10-23)

Research for the Unite-Group landing page: what the best recent front ends do, what they cost on a phone, and what to copy or avoid. Read with [[nexus-doctrine]] (house rules) and [[nexus-design-system]] (tokens). Every load-bearing claim has a `Grounded` line. Anything from model knowledge is labelled "model knowledge, unverified". `REPO` means `/Users/phillmcgurk/.claude-worktrees/Unite-Group-nexus-brand` (branch feat/nexus-brand-assets, HEAD a3e576e6e, committed 2026-10-22). `VAULT` means `/Users/phillmcgurk/2nd Brain/2nd Brain`. Research was gathered on 2026-10-23 (AEST) and the page was finished just after midnight, so every Grounded line carries the research date.

## What this means for the Unite-Group landing page

1. Open on the work, not a claim. Heron AI (Site of the Day 2026-10-12) opens on a drawing marked up with building-code callouts; Odyssée (2026-10-08) opens on one headline over film.
2. Treat speed as design. On today's runs the two balanced references painted in under 1.3 s on about 1.1 to 1.3 MB; the heavy ones took 4.6 to 6.8 s.
3. Beat Heron AI on the measures under "The one to beat, and a runner-up". Odyssée is the runner-up for film behind text.
4. Use what the repo has: Next 16.4.2, React 19.3.1, framer-motion, native video, CSS Modules. GSAP, Lenis and Three each need Phill's yes first.
5. No gates, one accent: the copper-orange of the cracked U on the Gun Metal canvas.

## Reference shortlist

Twelve references: eight profiled from live visits (one of them, Oryzo AI, outside the 90-day window and flagged), then four read on Awwwards only. The Renaissance Edition is outside the window and set aside, not counted.

### Method and window

- Window: Awwwards Site of the Day (SOTD) dates from 2026-07-25 to 2026-10-23, which is 90 days. A SOTD date is the award date, not the launch date.
- Eight sites were opened live on 2026-10-23 in headless Chrome 155 (Playwright), DPR 1, no throttling: Heron AI, Odyssée, ESR Bespoke, Lidar Drone Scanning, Emotion Agency, Santioni Spirits, Why Zero and Oryzo AI. Heron AI and Odyssée were run more than once. Cartier returned 403 to headless Chrome and was not opened.
- Fresh runs (Heron AI and Odyssée, final pass) used a new page with the cache disabled. LCP and layout shift came from buffered observers. Bytes came from resource timing after a 3.5 s settle. Cross-origin bytes without Timing-Allow-Origin read as zero, so transfer is a lower bound, and streamed video bytes are not captured.
- Runs differ. Heron desktop LCP read 968 ms and 1,272 ms on two runs today; Odyssée desktop read 448 ms and 740 ms. Compare by re-measuring both sides on the same day, three runs each, and use the median.
- "Carried" means recorded earlier in this task by a single navigate-then-evaluate run and not re-run after a context reset: ESR Bespoke, Lidar, Emotion Agency, Santioni, Why Zero and Oryzo AI.
- The Heron AI and Renaissance Edition Awwwards pages were re-read in the final pass. The other Awwwards fields were read earlier. All Awwwards, dev.to and 925studios text came through a fetch tool that answers from a summarising model, so spot-check a score or a quotation before using it outside this page.
- INP is a field metric and was not measured. Contrast was judged by eye, not measured.

### 1. Heron AI: the bar

- Live: https://heronaiapp.com/ and Awwwards: https://www.awwwards.com/sites/heron-ai
- Builder and date: Bearplus (PRO) and Kenny Ho (PRO) per Awwwards, agency not shown; SOTD 2026-10-12.
- Techniques: GSAP, Webflow and Canvas API (Awwwards technologies). Awwwards also tags it Architecture, Animation, Scrolling, Storytelling, Content architecture, Interaction Design and Footer Design. On my runs: one canvas, no video, and the paint target was a CSS background SVG (bg.svg).
- Why it works for a buyer: it names who it is for (architects, interior designers, landscape architects, engineers, BIM managers, drafters, design leads, small firms) and shows the job on the first screen: a black-and-white building sketch with building-code callouts (IBC 1015.3, IBC 1011.11) and the prompt "Click and drag your mouse to see violations". The H1 says what it is: "An AI agent that works inside your design tools".
- Caveats: Markup 6.60 and Accessibility 6.80 are its lowest developer sub-scores. I did not test a keyboard or touch route to the drag demo. It proves the weight bar, not film, because there is no video on the page.
- Creator's own write-up (lead, body not read): Codrops, "Inside Heron: Designing an AI Agent Without Designing “AI”", https://tympanus.net/codrops/?p=123802. Read it in a normal browser before the build starts.

Grounded 2026-10-23: SOTD 2026-10-12; credits Bearplus (PRO) and Kenny Ho (PRO), agency not shown; technologies GSAP, Webflow, Canvas API; weights Design 40%, Usability 30%, Creativity 20%, Content 10%; SOTD 7.7 (Design 7.75, Usability 7.48, Creativity 7.85, Content 7.81); Dev Award 7.01 (Semantics/SEO 7.00, Animations/Transitions 7.60, Accessibility 6.80, WPO 7.00, Responsive Design 7.00, Markup/Meta-data 6.60) — https://www.awwwards.com/sites/heron-ai (2026-10-12)

Grounded 2026-10-23: h1 "An AI agent that works inside your design tools"; hero is a black-and-white building sketch with IBC callouts and the drag prompt; roles listed from architects to small firms — https://heronaiapp.com/ (live page read 2026-10-23)

Grounded 2026-10-23: At 1440 wide, first load, cache off: LCP 968 ms (a CSS background SVG), CLS 0.024, 1,320 KB, 121 KB JS, 61 requests, 1 canvas, 0 video, one h1, one main, 2 reduced-motion CSS blocks. At 390 wide, second load with warm connections: LCP 224 ms, CLS 0.001, 1,232 KB. An earlier run today read desktop LCP 1,272 ms — https://heronaiapp.com/ (live measurement 2026-10-23)

Grounded 2026-10-23: A Codrops article with the title "Inside Heron: Designing an AI Agent Without Designing “AI”" appears in search results at this URL. Its body was not read: WebFetch returned 403 and headless Chrome received a Cloudflare "Just a moment..." check page, which I did not try to get past. A search-result summary said it covers a technical-drawing visual language, a ten-week scope that ran a little over twelve, and a homepage built around Observe, Advise, Act, Learn instead of a feature list; treat that as unverified — https://tympanus.net/codrops/?p=123802 (no date retrieved)

### 2. Odyssée: the runner-up, film behind text

- Live: https://www.odysseeclinic.com.au/ and Awwwards: https://www.awwwards.com/sites/odyssee
- Builder and date: NIGHTJAR (country not shown; the domain is .com.au); SOTD 2026-10-08.
- Techniques: Next.js, GSAP, Sanity (Awwwards). Eight muted looping videos with posters; at 390 wide the paint target is a Mux thumbnail poster, at 1440 wide it is the H1.
- Why it works for a buyer: a local service business selling one action. H1 "Medical aesthetics for timeless results.", a "Book Consultation" button in the nav, and a section called "Method, not myth." that says how the work is done.
- Caveats: 894 KB of JavaScript on the wire against the repo's own 250 KB per-route budget. Two h1 elements. White nav text over film looked weak on contrast when I viewed it. No reduced-motion CSS block in the stylesheets I could read (script-driven handling not checked). The two videos I inspected are set to `preload="auto"`.

Grounded 2026-10-23: SOTD 2026-10-08; NIGHTJAR; technologies GSAP, Next.js, Sanity; SOTD 7.38 (Design 7.56, Usability 7.21, Creativity 7.17, Content 7.63); Dev Award 7.36 (SEO 6.80, Animations 7.40, Accessibility 7.00, WPO 7.60, Responsive 7.80, Markup 7.40) — https://www.awwwards.com/sites/odyssee (2026-10-08)

Grounded 2026-10-23: h1 "Medical aesthetics for timeless results."; h2 "Why Odyssée?" and "Method, not myth."; nav Menu, Treatments, Book Consultation, Concerns, About; CTAs "Book Consultation" and "Explore treatments" — https://www.odysseeclinic.com.au/ (live page read 2026-10-23)

Grounded 2026-10-23: At 1440 wide: LCP 448 ms (H1), CLS 0, 1,074 KB, 894 KB JS, 91 requests, 8 videos (muted, looping, playsInline, poster), 0 canvas, 2 h1, 1 main, 0 reduced-motion CSS blocks. At 390 wide: LCP 460 ms (a video poster from image.mux.com), CLS 0, 1,073 KB. An earlier run today read desktop LCP 740 ms and 781 KB JS — https://www.odysseeclinic.com.au/ (live measurement 2026-10-23)

### 3. ESR Bespoke: what not to weigh

- Live: https://www.esrbespoke.au/ and Awwwards: https://www.awwwards.com/sites/esr-bespoke
- Builder and date: NIGHTJAR (Nightjar.co; country not shown); SOTD 2026-10-23.
- Techniques: Sanity, After Effects, Figma (Awwwards).
- Why it is here: it is today's Site of the Day and it shows what a phone buyer pays. I did not assess what the business sells.
- Caveats: at 390 wide the page took 6.8 s to paint, moved about 57 MB of media and ran 18 canvases. Accessibility 6.40 is its lowest developer sub-score. Do not copy the media weight.

Grounded 2026-10-23: SOTD 2026-10-23; NIGHTJAR; technologies After Effects, Figma, Sanity; SOTD 7.31 (Design 7.51, Usability 7.04, Creativity 7.24, Content 7.43); Dev Award 7.26 (SEO 7.40, Animations 7.00, Accessibility 6.40, WPO 7.40, Responsive 7.80, Markup 7.00) — https://www.awwwards.com/sites/esr-bespoke (2026-10-23)

Grounded 2026-10-23: At 390 wide: LCP 6,796 ms, about 57 MB media, 18 canvases — https://www.esrbespoke.au/ (live measurement 2026-10-23, carried)

### 4. Lidar Drone Scanning: a 3D object that stayed fast on a phone

- Live: https://drone.riotters.com/ and Awwwards: https://www.awwwards.com/sites/lidar-drone-scanning
- Builder and date: Riotters (country not shown); SOTD 2026-10-06.
- Techniques: Next.js, Three.js, WebGL (Awwwards). On the page: a Draco-compressed drone model (drone.glb, 3.1 MB) and a Rive animation (wasm 792 KB).
- Why it works for a buyer: it shows a 3D drone model instead of describing one, on a stack we already run (Next.js), and it painted in 768 ms at 390 wide.
- Caveats: no h1 on the page. About 6.2 MB at 390 wide. Markup / Meta-data 6.40 is its lowest developer sub-score.

Grounded 2026-10-23: SOTD 2026-10-06; Riotters; technologies WebGL, Three.js, Next.js; SOTD 7.68 (Design 7.67, Usability 7.58, Creativity 7.71, Content 7.93); Dev Award 7.34 (SEO 7.60, Animations 8.40, Accessibility 7.20, WPO 7.40, Responsive 7.00, Markup 6.40) — https://www.awwwards.com/sites/lidar-drone-scanning (2026-10-06)

Grounded 2026-10-23: At 390 wide: LCP 768 ms, CLS 0, about 6.2 MB; drone.glb 3.1 MB; Rive wasm 792 KB; no h1 — https://drone.riotters.com/ (live measurement 2026-10-23, carried)

### 5. Emotion Agency: type and sound, behind a gate

- Live: https://emotion-agency.com/ and Awwwards: https://www.awwwards.com/sites/emotion-agency-1
- Builder and date: Emotion Agency (country not shown); SOTD 2026-10-22.
- Techniques: GSAP, Three.js, Nuxt.js; tagged Typography, Sound-Audio, Storytelling (Awwwards).
- Why it is here: type-led storytelling with sound is the part to learn from (read from its tags). The page opens on an enter-with-audio choice in a lavender glass pill before any content, which is the part to avoid.
- Caveats: LCP 928 ms at 1440 wide (carried); mobile not measured. Accessibility 6.60 is its lowest developer sub-score.

Grounded 2026-10-23: SOTD 2026-10-22; technologies GSAP, Three.js, Nuxt.js; tags Typography, Sound-Audio, Storytelling; SOTD 7.56 (Design 7.58, Usability 7.45, Creativity 7.69, Content 7.6); Dev Award 7.36 (SEO 7.60, Animations 7.80, Accessibility 6.60, WPO 7.40, Responsive 7.40, Markup 7.00) — https://www.awwwards.com/sites/emotion-agency-1 (2026-10-22)

Grounded 2026-10-23: The first screen is an enter-with-audio choice; LCP 928 ms at 1440 wide — https://emotion-agency.com/ (live observation and measurement 2026-10-23, carried)

### 6. Santioni Spirits: the craft ceiling, not a template

- Live: https://santionispirits.com/ and Awwwards: https://www.awwwards.com/sites/santioni-spirits
- Builder and date: Active Theory and plan8 (countries not shown); SOTD 2026-10-05.
- Techniques: WebGL, Sound-Audio, Storytelling (Awwwards tags; no libraries listed).
- Why it is here: the highest scores in the set (SOTD 8.09, Creativity 8.50, Animations 9.40), so it shows the top of the craft.
- Caveats: it opens on an age gate, a legal need for spirits that does not apply to us. My numbers were taken on the gate only, so I make no speed claim. Accessibility 6.60 is its lowest developer sub-score.

Grounded 2026-10-23: SOTD 2026-10-05; Active Theory and plan8; tags WebGL, Sound-Audio, Storytelling; SOTD 8.09 (Design 8.25, Usability 7.54, Creativity 8.5, Content 8.28); Dev Award 7.66 (SEO 7.20, Animations 9.40, Accessibility 6.60, WPO 7.00, Responsive 8.20, Markup 7.40) — https://www.awwwards.com/sites/santioni-spirits (2026-10-05)

Grounded 2026-10-23: The first screen is an age gate; measurements were taken on the gate only — https://santionispirits.com/ (live observation 2026-10-23, carried)

### 7. Why Zero: the canvas-only warning

- Live: https://why.zero.university/ and Awwwards: https://www.awwwards.com/sites/why-zero
- Builder and date: Sindhur Dutta and Zero (country not shown); SOTD 2026-09-07.
- Techniques: GSAP, Three.js, Blender (Awwwards).
- Why it is here: an experience told inside one 3D scene scores well on Creativity (8.16, third highest of the eight). The cost is a gesture gate, 89 characters of readable body text, and no h1 or main landmark.
- Caveats: Semantics / SEO 6.60 and Accessibility 6.60. Inference from the evidence: a page with almost no text gives search and AI answer engines nothing to quote.

Grounded 2026-10-23: SOTD 2026-09-07; Sindhur Dutta and Zero; technologies GSAP, Three.js, Blender; SOTD 7.73 (Design 7.7, Usability 7.46, Creativity 8.16, Content 7.75); Dev Award 7.26 (SEO 6.60, Animations 8.40, Accessibility 6.60, WPO 8.00, Responsive 7.00, Markup 6.80) — https://www.awwwards.com/sites/why-zero (2026-09-07)

Grounded 2026-10-23: Gesture gate on the first screen; 89 characters of body text; no h1; no main — https://why.zero.university/ (live observation and measurement 2026-10-23, carried)

### 8. Oryzo AI: a ceiling for one object (outside the window)

- Live: https://oryzo.ai and Awwwards: https://www.awwwards.com/sites/oryzo-ai
- Builder and date: Lusion (country not shown); SOTD 2026-04-13. This is outside the 90-day window, so it is a visual ceiling and not a current-practice reference.
- Techniques: GSAP, Three.js, WebGL (Awwwards). On the page: a Gaussian splat file in .sog format (3.0 MB).
- Why it is here: it puts one 3D object at the centre of the page, the nearest thing I opened to "data made physical" (doctrine 3.13).
- Caveats: LCP 4,632 ms at 1440 wide, 14.7 MB, and no main landmark. Borrow the idea for one object, not the layout.

Grounded 2026-10-23: SOTD 2026-04-13; Lusion; technologies GSAP, Three.js, WebGL; SOTD 7.86 (Design 7.9, Usability 7.51, Creativity 8.35, Content 7.76); Dev Award 7.87 (SEO 7.60, Animations 8.60, Accessibility 7.00, WPO 8.60, Responsive 7.80, Markup 7.20) — https://www.awwwards.com/sites/oryzo-ai (2026-04-13)

Grounded 2026-10-23: At 1440 wide: LCP 4,632 ms, 14.7 MB, a 3.0 MB .sog splat, no main landmark — https://oryzo.ai (live measurement 2026-10-23, carried)

### Read on Awwwards only (live site not opened)

| Site and URL | Date and builder | Tools (Awwwards) | What I can say |
|---|---|---|---|
| FORMAT, https://format.obys.agency/ | 2026-10-19; Obys (with DES) | CSS, GSAP, Matter.js | SOTD 7.59, Dev Award 7.54. Responsive Design 6.20 is its lowest sub-score, so test phones before copying. Matter.js is a 2D physics library (model knowledge, unverified). |
| ERA Residence, https://www.era-residence.com/ | 2026-08-31; The First The Last | Webflow, GSAP | SOTD 7.61, Dev Award 7.31. Nothing else assessed. |
| Cartier, Le Chœur des Pierres, https://www.cartier.com/en-fr/lechoeurdespierres | 2026-10-20; makemepulse | WebGL | SOTD 7.51, Dev Award 7.84. The live site returned 403 to headless Chrome. |
| Paul Kalkbrenner, https://www.paulkalkbrenner.net/ | 2026-09-02; Holographik and Ilja van Eck | Webflow, After Effects, Figma | SOTD 7.47, Dev Award 7.41. Named-creator credit for Ilja van Eck. |

Grounded 2026-10-23: FORMAT SOTD 2026-10-19; Obys (with DES); technologies CSS, GSAP, Matter.js; SOTD 7.59; Dev Award 7.54 (SEO 7.60, Animations 8.80, Accessibility 7.20, WPO 8.00, Responsive 6.20, Markup 7.60) — https://www.awwwards.com/sites/format (2026-10-19)

Grounded 2026-10-23: ERA Residence SOTD 2026-08-31; The First The Last; technologies Webflow, GSAP; SOTD 7.61; Dev Award 7.31 — https://www.awwwards.com/sites/era-residence (2026-08-31)

Grounded 2026-10-23: Cartier Le Chœur des Pierres SOTD 2026-10-20; makemepulse; technology WebGL; SOTD 7.51; Dev Award 7.84 (the per-criterion mapping on this page was ambiguous, so only totals are quoted) — https://www.awwwards.com/sites/cartier-le-choeur-des-pierres (2026-10-20)

Grounded 2026-10-23: Paul Kalkbrenner SOTD 2026-09-02; Holographik and Ilja van Eck; technologies Webflow, After Effects, Figma; SOTD 7.47 (Design 7.64, Usability 7.26, Creativity 7.45, Content 7.49); Dev Award 7.41 — https://www.awwwards.com/sites/paul-kalkbrenner (2026-09-02)

Set aside, outside the window: The Renaissance Edition (Shopify).

Grounded 2026-10-23: The Renaissance Edition SOTD 2026-02-09; credits Shopify Design (PRO), Danetag, Anton Kolisnyk, nikki-stephens, Damien Mortini, Andy Thelander; tags include 3D, WebGL, Blender, Shopify; SOTD 7.92; Dev Award 8.05; live site https://www.shopify.com/editions/winter2026 — https://www.awwwards.com/sites/the-renaissance-edition (2026-02-09)

Prevalence across the twelve (Awwwards technologies are set by the builders, so they show what was declared, not what shipped): GSAP is listed on 7 (Heron, Odyssée, Emotion, Why Zero, Oryzo, FORMAT, ERA). Three.js or WebGL is listed on 6 (Lidar, Emotion, Santioni, Why Zero, Oryzo, Cartier). Webflow is listed on 3 (Heron, ERA, Kalkbrenner) and Next.js on 2 (Odyssée, Lidar). Half the set is film or DOM led and half is WebGL led, and the two Next.js sites show both approaches work on our stack.

## The one to beat, and a runner-up

The one to beat is Heron AI. Why it and not a higher-scoring site:

- Its first screen is the product doing its job, which is the brief: show the projects, do not describe them.
- It is the lightest high-craft page I measured: about 1.3 MB and 121 KB of JavaScript, one h1, one main, no gate, on a fresh run today.
- Within the window, the sites that out-score it (Santioni 8.09, Why Zero 7.73) each carry a gate. Outside the window, Oryzo AI (7.86) is heavy and The Renaissance Edition (7.92) is set aside.
- It is public at https://heronaiapp.com/, so anyone can re-measure it.

What it does not prove is film: it has no video. For film behind text on a service business, the runner-up is Odyssée. Oryzo AI stays the ceiling for one physical object, flagged as outside the 90-day window.

The jury's performance score is not the performance bar. Oryzo AI has a WPO sub-score of 8.60 yet took 4.6 s and 14.7 MB on my run, and ESR Bespoke has 7.40 yet moved about 57 MB at 390 wide. Use measured numbers.

Grounded 2026-10-23: WPO 8.60 for Oryzo AI against LCP 4,632 ms and 14.7 MB at 1440 wide; WPO 7.40 for ESR Bespoke against about 57 MB at 390 wide. This is an inference from named observations, not a claim about how Awwwards scores WPO — https://www.awwwards.com/sites/oryzo-ai and https://www.awwwards.com/sites/esr-bespoke (2026-04-13 and 2026-10-23; live measurements 2026-10-23)

### Beat criteria (proposed for the coordinator to ratify)

| Measure | Heron AI (2026-10-23) | Landing page must | Check |
|---|---|---|---|
| Paint speed (LCP), 1440 wide, first load | 968 ms; 1,272 ms on an earlier run | At or under Heron's median measured the same day; never over 2.5 s | Observer script or Lighthouse, 3 runs, median |
| Layout shift (CLS) | 0.024 desktop; 0.001 at 390 | 0.024 or lower (web.dev "good" is 0.1) | Same run |
| JavaScript on the wire | 121 KB | 121 KB or lower; repo rule is under 250 KB per route | Resource timing |
| Bytes before first scroll | 1.2 to 1.3 MB | 1.3 MB or lower, with a real film poster in the hero and films loaded on intent | Resource timing |
| Structure | One h1, one main, 2 reduced-motion CSS blocks, no gate | The same, plus a reduced-motion path for every animation and a pause control on any motion over 5 s | DOM check; WCAG 2.2.2 |
| Story | SOTD 7.7 (Design 7.75, Usability 7.48, Creativity 7.85, Content 7.81) | Wins a blind side-by-side judged by a different vendor's model on the same four heads, weighted 40/30/20/10 | Doctrine 3.10 |

The 2.5 s, 0.1 and 200 ms ceilings are web.dev's "good" thresholds for the 75th percentile of real visits. A lab run approximates them. INP needs scripted interaction or field data after launch. If Heron changes or goes offline before judging, use the scores recorded above and Odyssée as the live comparison.

Grounded 2026-10-23: The Site of the Day score is weighted Design 40%, Usability 30%, Creativity 20%, Content 10%; Dev Award sub-scores are Semantics/SEO, Animations/Transitions, Accessibility, WPO, Responsive Design, Markup/Meta-data — https://www.awwwards.com/sites/heron-ai (2026-10-12)

Grounded 2026-10-23: Core Web Vitals "good" is LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less, at the 75th percentile — https://web.dev/articles/vitals (2024-10-31, carried)

Grounded 2026-10-23: A video's poster or first frame can be the LCP element — https://web.dev/articles/lcp (2025-09-04, carried)

Grounded 2026-10-23: First Load JS must stay under 250 KB per route; every route segment needs loading.tsx and error.tsx — REPO/apps/web/.claude/rules/frontend/nextjs.md:69 and :81 (read 2026-10-23)

## Technique menu: Next.js 16, React 19, CSS Modules

Installed in `REPO/apps/web` today: next 16.4.2, react and react-dom 19.3.1, framer-motion 12.43.0. In its dependencies: recharts, d3-force, d3-selection, d3-zoom and @vercel/analytics. Not in its dependencies: gsap, lenis, three, @react-three/fiber, rive, lottie.

| Technique | Cost on Core Web Vitals | Mitigation | In the repo |
|---|---|---|---|
| Film hero, poster first | A video's poster or first frame can be the LCP; a video without dimensions shifts layout; bytes | Reserve the box with `aspect-ratio`; set `poster`; `preload="none"`; `muted` and `playsInline`; start on intersection; pause off-screen; give a pause control | Native. The card tile already does this; 11 clips and 11 posters are in `public/cards/media` (12.7 MB total) |
| Headline as the LCP, film behind it | None while the film waits | Text paints first; self-host fonts with next/font. Odyssée's LCP at 1440 wide was its H1 | Native |
| CSS scroll-driven animation | Cheap on transform and opacity (model knowledge, unverified) | Guard with `@supports (animation-timeline: view())`; fall back to an IntersectionObserver class toggle; run only under `prefers-reduced-motion: no-preference` | Native CSS; MDN marks it Limited availability |
| React `<ViewTransition>` | No library. Needs Chromium 125+ or recent Safari or Firefox, otherwise it does not animate | `::view-transition { pointer-events: none }`; zero durations under reduced motion; the morph plays only when the destination renders in the same commit (prefetched pages) | React 19.3.1 exports it; no flag in next.config.mjs; not yet run in the repo |
| framer-motion reveals | JS bytes against the 250 KB route budget (not measured) | Reveals and layout only, below the fold | Installed 12.43.0 |
| GSAP | New JS (size not measured). Listed on 7 of the 12 references | gsap.com says free for all users; the licence prohibits use in tools that compete with Webflow's visual animation builders. New dependency, needs Phill's yes | Not installed |
| Lenis smooth scroll | Not measured | README v1.3.27: keeps native scroll semantics and honours reduced motion by default. Skip unless the story needs it | Not installed |
| Canvas 2D demo (Heron has one canvas) | Small (model knowledge, unverified) | Keep the LCP element static (Heron's was a CSS background SVG) and draw the canvas after first paint | Native |
| WebGL (Three, React Three Fiber) | Highest: Oryzo AI 4.6 s at 14.7 MB; Lidar painted in 768 ms at 390 wide | Mount on intent from a Client Component with `next/dynamic` and `ssr: false`; `frameloop="demand"`; capped DPR; Draco and KTX2; a poster fallback | Not installed |
| Rive or Lottie | Rive wasm was 792 KB on the Riotters page | At most one hero object; static fallback | Not installed |
| Frame-scrub hero | One still per scroll position, so many images (inference from the method) | Cap the frame count; lazy-load; keep a video poster fallback | Native, needs an asset step |
| Paid video host | Odyssée serves its mobile posters from Mux | A paid service is a spend decision for Phill; self-hosted clips cost nothing extra | Self-hosted today |

House look (doctrine 3.13) against the menu, as inference from the installed dependencies and the cost figures above: kinetic type fits CSS scroll-driven animation or framer-motion with no new dependency; tech screen mockups fit real dashboard components, since recharts and d3 are already installed; chrome and data made physical are the WebGL cases, so plan them as one lazy-mounted object, not a page-wide scene.

Grounded 2026-10-23: "View transitions work in the App Router with no configuration. React 19.3 includes the `<ViewTransition>` component"; works in Chromium 125+ and recent Safari and Firefox; "Without browser support, your application works normally; the transitions do not animate"; the morph plays when the destination renders in the same commit; `::view-transition { pointer-events: none }` and a reduced-motion rule are given — https://nextjs.org/docs/app/guides/view-transitions (last updated 2026-10-15)

Grounded 2026-10-23: An earlier search snippet said the feature needed `experimental.viewTransition` and was not recommended for production in the 16.2.x docs. The current guide says no configuration. Installed Next is 16.4.2 and next.config.mjs has an `experimental` block at line 32 with no viewTransition setting; test it in the repo before relying on either — REPO/apps/web/next.config.mjs:32 (read 2026-10-23)

Grounded 2026-10-23: Installed react 19.3.1, react-dom 19.3.1, next 16.4.2, framer-motion 12.43.0; the string ViewTransition occurs in node_modules/react/cjs/react.production.js (1) and react.development.js (2) — REPO/apps/web/node_modules/react/package.json (read 2026-10-23)

Grounded 2026-10-23: apps/web dependencies include framer-motion, recharts, d3-force, d3-selection, d3-zoom, @vercel/analytics and geist; they do not include gsap, lenis, three, @react-three/fiber, rive or lottie — REPO/apps/web/package.json (read 2026-10-23)

Grounded 2026-10-23: House rules: "No fake-as-real (mock/hardcoded data shown as live)" and "No new dependencies — use what's in the repo." — REPO/apps/web/CLAUDE.md:29 and :31 (read 2026-10-23)

Grounded 2026-10-23: "`ssr: false` is not allowed with `next/dynamic` in Server Components. Please move it into a Client Component." — https://nextjs.org/docs/app/guides/lazy-loading (last updated 2026-03-10)

Grounded 2026-10-23: Give a video width and height or a CSS `aspect-ratio` so the page does not shift; use `poster`; with `autoPlay` also set `muted` and `playsInline`; `preload="none"` is the guide's example value; Vercel Blob, Mux, Cloudinary, ImageKit and next-video are the documented hosting options — https://nextjs.org/docs/app/guides/videos (last updated 2026-08-31)

Grounded 2026-10-23: The existing card tile shows a poster at rest, plays on hover or tap, and sets `preload="none"`, `muted` and `playsInline`; every clip carries the label "AI-generated clip (Higgsfield)" — REPO/apps/web/src/app/cards/edition-tile.tsx:42 to :57 and :79; REPO/apps/web/src/app/cards/editions.ts:62 (read 2026-10-23)

Grounded 2026-10-23: public/cards/media holds 22 files, 12.7 MB on disk; each clip is 0.57 to 1.94 MB; the signature reveal is unite-nexus-u-reveal-h264.mp4 (0.98 MB) with a 0.08 MB poster — REPO/apps/web/public/cards/media (du and ls, 2026-10-23)

Grounded 2026-10-23: CSS scroll-driven animations and `animation-timeline` are marked Baseline "Limited availability" — https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations (2026-10-05) and https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline (2026-09-16; both carried)

Grounded 2026-10-23: `prefers-reduced-motion` is Baseline "Widely available" since January 2020 — https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion (carried)

Grounded 2026-10-23: WCAG 2.2 success criterion 2.2.2 (Level A): motion that starts automatically, lasts more than five seconds and sits beside other content needs a pause, stop or hide control — https://www.w3.org/TR/WCAG22/ (carried)

Grounded 2026-10-23: "GSAP is now 100% free for all users, thanks to Webflow's support." The standard licence (effective 2025-04-30, last modified 2025-05-30) allows commercial use at no charge and prohibits use in tools that compete with Webflow's visual animation builders. The licence text is the vendor's own, so whoever approves the dependency should read it — https://gsap.com/pricing/ (no date shown) and https://gsap.com/standard-license/ (2025-05-30)

Grounded 2026-10-23: Lenis v1.3.27 keeps native scroll semantics and honours reduced motion by default (`respectReducedMotion` true) — https://github.com/darkroomengineering/lenis (README, carried)

Grounded 2026-10-23: The React Three Fiber scaling-performance page was read earlier (undated). The WebGL mitigation list in the table (`frameloop="demand"`, capped DPR, Draco and KTX2, poster fallback) combines that page with general WebGL practice, and I did not keep a per-item mapping, so treat the list as standard practice, not a quotation — https://r3f.docs.pmnd.rs/advanced/scaling-performance (undated, carried)

Grounded 2026-10-23: "The "3D scroll" effect isn't 3D geometry — it's a generated video decomposed into frames (plus still images), scrubbed on scroll." (see [[fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest]]) — VAULT/Wiki/fable-5-cinematic-3d-websites-higgsfield-2026-07-08-ingest.md:16 to :17 (source video published 2026-07-03; page integrated 2026-07-08)

Grounded 2026-10-23: The packaged skill renders "one still-frame per scroll position (not an embedded `<video>`)" (see [[fable-5-animated-website-skill-zapier-mesarich-2026-07-08b-ingest]]) — VAULT/Wiki/fable-5-animated-website-skill-zapier-mesarich-2026-07-08b-ingest.md:23 (source video published 2026-07-06)

Grounded 2026-10-23: "Caution: shaders/games are "experiences," not performant production sites — impressive ceiling, not a delivery standard." (see [[fable-5-25-websites-get-out-of-the-way-saraev-2026-07-08b-ingest]]) — VAULT/Wiki/fable-5-25-websites-get-out-of-the-way-saraev-2026-07-08b-ingest.md:63 to :64 (source video published 2026-07-08)

## Anti-patterns: AI slop and template tells

Thesis from the dev.to piece: "Slop isn't about AI. It's about nobody making the decisions." These are the tells to design against, with what I saw first.

Seen in the eight sites I opened:

1. A gate before the first word: 3 of 8 (Emotion Agency: enter-with-audio choice in a lavender glass pill; Santioni: age gate; Why Zero: gesture gate).
2. Missing page structure: Why Zero (89 characters of body text, no h1, no main landmark), Lidar (no h1), Oryzo AI (no main landmark).
3. Weight a phone feels: ESR Bespoke (6.8 s, about 57 MB at 390 wide) and Oryzo AI (4.6 s, 14.7 MB at 1440 wide).
4. White nav text over film with weak contrast, and two h1 elements on one page (both Odyssée).

Named in the literature (quoted from dev.to unless marked):

| Group | Tell (quoted) | Our rule | Source |
|---|---|---|---|
| Looks | "A purple-to-blue gradient, with a glowing blob behind the headline."; "A centred hero with a little pill badge above it"; "Gradient text on the one word that matters."; "Three feature cards with an outline icon each. Then a bento grid. Then three more cards."; "The same rounded corners and the same soft shadow on every box." | No gradient text, no glow blob, no card grid as the main structure (doctrine 3.13, 3.15) | dev.to |
| Looks | "A small uppercase caption above every single heading, usually in a mono font."; "One default sans-serif for everything, in one weight." | Use tracked mono labels on instrument panels where they name a reading, not above every heading. Choose type on purpose | dev.to |
| Says | "Headlines that could sell anything"; "Adjectives instead of facts: seamless, powerful, stunning, next-level."; the "It's a movement." closer that follows a denial that the product is only a tool; "Everything in threes."; "Emoji as bullet points." | Doctrine 4.6 banned phrases; no emoji | dev.to |
| Claims | "A wall of logos from companies that have never heard of you."; "Testimonials from people who don't exist, with AI headshots."; "A row of big round numbers: 10x faster, 99.9% uptime, 500+ integrations." | Doctrine 4.7 and 4.12; run the claim-verifier before publish; show only real work | dev.to |
| Unchecked | "Light grey text on white that you have to squint at."; "A layout that breaks on a phone, or scrolls sideways."; "No visible focus when you press Tab"; "A white screen for five seconds while 4 MB of animation loads." | Test at 390 wide on a cold load; keyboard pass; contrast check | dev.to |
| Type and colour | Headings "The font: Inter everywhere"; "The color: indigo-to-purple gradients"; "The layout: three rounded cards in a row"; "The copy and icons: confident and weightless" | One accent; type chosen on purpose | 925studios |

Self-check against the live `/cards` page: it already shows two of these tells, a small uppercase mono caption above headings (the hero kicker and the STEP labels) and a three-up row (the three steps). That is fine on an order page. Do not repeat them down the landing page.

Grounded 2026-10-23: Thesis and the Looks, Says, Claims and Unchecked tells quoted above, by Lauri Lännenmäki, "Posted on Oct 13" (year not shown; the site footer reads 2016 to 2026), title "Is your website AI slop? How to tell, and how to fix it" — https://dev.to/laurilllll/is-your-website-ai-slop-how-to-tell-and-how-to-fix-it-1fn5 (Oct 13, year not shown)

Grounded 2026-10-23: 925studios, titled "AI Slop Fonts and Gradients: The Tells That Give Away AI Design", names four tells under the headings quoted above and says "The blue-to-purple gradient is the single loudest AI tell in 2026." with the example headline "Build faster. Ship smarter." The page shows "Jun 14, 2026" while its metadata says "Oct 20, 2026", so its date is unresolved. 925studios is an AI design agency that sells design services, so only the list of tells is used — https://www.925studios.co/blog/ai-slop-design-tells (date conflict, see text)

Grounded 2026-10-23: The live card page has a small uppercase mono caption above its headings (hero kicker and STEP labels) and a three-column steps section — REPO/apps/web/src/app/cards/page.tsx:41, :84 and :81 to :89 (read 2026-10-23)

Grounded 2026-10-23: Three more AI-slop checklists (Developers Digest, TeneX Studio, solodesign.cc) appeared only as search results and were not opened — https://www.developersdigest.tech/blog/ai-design-slop-and-how-to-spot-it, https://tenex.studio/en/blog/ai-slop-8-signs/ and https://solodesign.cc/blog/ai-design-slop-the-tells/ (undated in the results)

## Current register: what the landing page inherits

Four looks coexist in the repo today, so the page has to choose.

| Where | Canvas | Action accent | Type |
|---|---|---|---|
| Command deck (founder route) | Gun Metal `#0e1014`; panels `#191e26`, `#232934` | Candy red `#ff3b5c`, for fills, LEDs and glows only; success `#00d97e` | Syne and JetBrains Mono, scoped to that route |
| `/cards` (public) | `#0b0d10` | Ember orange `#e55a2b`, hover `#cf4b1f`, kickers `#ff8a5c` | Geist (global) with mono caps kickers |
| App-global theme | Cream `#fffdf7` (light) | Green `#16a34a` | Geist Sans and Mono |
| Brand art (cracked U) | Deep navy fog | Copper-orange glow | Wordmark "UNITE-GROUP NEXUS" (image text, not a font) |

`apps/web/CLAUDE.md` also lists an opt-in Daylight paper/indigo register behind the Feel toggle (PR #830); I did not open it.

What to inherit: the Gun Metal canvas; sharp 2 to 4 px radii; and for dashboard panels the deck's own details of bezel corner ticks, a 3 px left swatch and LED states. The deck's tracked uppercase labels (letter-spacing 0.18em to 0.3em) belong on instrument panels, where a label names a reading; as a caption above every heading they are the tell listed above. The deck's text colour `#f4f5f7` and muted `#a7adba` carry documented contrast ratios (17.45, 15.34, 13.38 and 8.46, 7.43, 6.49) in the CSS comments.

Recommendation, for Phill to confirm: one accent on the landing page, the copper-orange of the cracked U. Reasons: the logo that ends all eleven films was made current on 22 Oct; `/cards`, the public page for the card films, already uses ember orange; and the deck restricts candy red to fills, LEDs and glows, not text. Candy red stays inside the product UI.

Two facts to correct rather than copy. `apps/web/CLAUDE.md` still says the deck uses green `#2dbb57` signals, but the deck CSS does not contain that value (it uses `#00d97e` for success and candy red for action since UNI-2769). And Syne and JetBrains Mono load only on the founder route, so a public landing page needs its own font plan (self-hosted woff2 through next/font, as the founder route does) or the global Geist.

Grounded 2026-10-23: Canvas `#0e1014` at line 70; panels `#191e26` and `#232934` at lines 24 and 25; action accent `--deck-cyan: #ff3b5c` "fills, LEDs, glows only" at line 15; success `#00d97e` at line 16; text `#f4f5f7` and muted `#a7adba` with contrast ratios at lines 26 and 27; UNI-2769 comment at line 14; uppercase tracked labels at lines 120 to 174; light variant action accent `#c2410c` at lines 578 to 584; 3 px left swatch at line 211; bezel corner ticks at line 217; `.led` states at lines 250 to 261 — REPO/apps/web/src/app/(founder)/founder/command-centre/command-deck.module.css (read 2026-10-23)

Grounded 2026-10-23: `/cards` uses `bg-[#0b0d10] text-stone-100`, ember orange `#e55a2b` buttons with `#cf4b1f` hover, `#ff8a5c` kickers, a `clamp(2.1rem,5.4vw,3.6rem)` semibold H1 with -0.025em tracking, and Tailwind utility classes (the house rule prefers CSS Modules) — REPO/apps/web/src/app/cards/page.tsx:25, :28, :42, :52, :84 (read 2026-10-23)

Grounded 2026-10-23: The app-global theme loads Geist Sans and Mono and sets cream `#fffdf7` and green `#16a34a` — REPO/apps/web/src/app/globals.css:1, :241, :242, :260, :292, :300 and REPO/apps/web/src/app/layout.tsx:2 to :3 (read 2026-10-23)

Grounded 2026-10-23: Syne and JetBrains Mono are scoped to the founder route, self-hosted from committed woff2 files — REPO/apps/web/src/app/(founder)/founder/command-centre/__tests__/shell-slice1.smoke.test.ts:87 to :89 (read 2026-10-23)

Grounded 2026-10-23: The wiki design system (see [[nexus-design-system]]) names Gun Metal canvas `#0e1014`, Candy Red `#b30000` as primary, Syne and JetBrains Mono, and radii of 2 px and 4 px for the Command Center, and it predates the 22 Oct logo — VAULT/Wiki/nexus-design-system.md:40, :81, :153, :154, :227, :228 (page dated 2026-05-10)

Grounded 2026-10-23: `apps/web/CLAUDE.md` line 46 says "Gun Metal canvas `#0e1014` with green `#2dbb57` signals" and lists the opt-in Daylight register; `git grep` finds `#2dbb57` in 12 or more other files under apps/web/src and not in command-deck.module.css — REPO/apps/web/CLAUDE.md:46 and git grep apps/web/src (2026-10-23)
Grounded 2026-10-24: unchanged at origin/main 2bfd888ef (the Mini home clone): apps/web/CLAUDE.md line 46 still says green `#2dbb57`; command-deck.module.css has no `#2dbb57`, its action accent `--deck-cyan` is `#ff3b5c` at line 15 and `#c2410c` in the second register at line 583, on canvas `#0e1014`; nextjs.md lines 10-11 still say shadcn/ui and Tailwind v3 and core.md line 90 Tailwind v4 — ssh read of /Volumes/Mini Mini 2T Storage/code/Unite-Group

Grounded 2026-10-23: "all ending on the cracked-U logo Phill made current on 22/10/2026" — REPO/apps/web/src/app/cards/editions.ts:3 to :4 (code comment in the worktree at HEAD a3e576e6e, 2026-10-22)

Grounded 2026-10-23: The brand images (opengraph-image.png and unite-nexus-u-reveal-poster.jpg) show a cracked copper-orange glowing U on deep navy fog under the wordmark "UNITE-GROUP NEXUS"; I viewed both earlier today (carried) — REPO/apps/web/src/app/opengraph-image.png and REPO/apps/web/public/cards/media/unite-nexus-u-reveal-poster.jpg (viewed 2026-10-23)

## Sources

Awwwards project pages (publisher Awwwards; date is the Site of the Day date; the pages show no other date):

- Heron AI: https://www.awwwards.com/sites/heron-ai (2026-10-12)
- Odyssée: https://www.awwwards.com/sites/odyssee (2026-10-08)
- ESR Bespoke: https://www.awwwards.com/sites/esr-bespoke (2026-10-23)
- Lidar Drone Scanning: https://www.awwwards.com/sites/lidar-drone-scanning (2026-10-06)
- Emotion Agency: https://www.awwwards.com/sites/emotion-agency-1 (2026-10-22)
- Santioni Spirits: https://www.awwwards.com/sites/santioni-spirits (2026-10-05)
- Why Zero: https://www.awwwards.com/sites/why-zero (2026-09-07)
- Oryzo AI: https://www.awwwards.com/sites/oryzo-ai (2026-04-13)
- FORMAT: https://www.awwwards.com/sites/format (2026-10-19)
- ERA Residence: https://www.awwwards.com/sites/era-residence (2026-08-31)
- Cartier, Le Chœur des Pierres: https://www.awwwards.com/sites/cartier-le-choeur-des-pierres (2026-10-20)
- Paul Kalkbrenner: https://www.awwwards.com/sites/paul-kalkbrenner (2026-09-02)
- The Renaissance Edition (set aside): https://www.awwwards.com/sites/the-renaissance-edition (2026-02-09)

Live sites opened or measured (read 2026-10-23): https://heronaiapp.com/, https://www.odysseeclinic.com.au/, https://www.esrbespoke.au/, https://drone.riotters.com/, https://emotion-agency.com/, https://santionispirits.com/, https://why.zero.university/, https://oryzo.ai. Not opened: https://www.cartier.com/en-fr/lechoeurdespierres (403), https://format.obys.agency/, https://www.era-residence.com/, https://www.paulkalkbrenner.net/, https://www.shopify.com/editions/winter2026.

Creator write-up, lead only: Bearplus on Codrops, https://tympanus.net/codrops/?p=123802 (title seen in search results; date and body not retrieved).

Vendor and standards documents:

- Next.js guide on view transitions: https://nextjs.org/docs/app/guides/view-transitions (2026-10-15)
- Next.js guide on lazy loading: https://nextjs.org/docs/app/guides/lazy-loading (2026-03-10)
- Next.js guide on videos: https://nextjs.org/docs/app/guides/videos (2026-08-31)
- GSAP, pricing: https://gsap.com/pricing/ (no date shown); standard licence: https://gsap.com/standard-license/ (effective 2025-04-30, modified 2025-05-30)
- Google web.dev, Web Vitals: https://web.dev/articles/vitals (2024-10-31); Largest Contentful Paint: https://web.dev/articles/lcp (2025-09-04)
- MDN, CSS scroll-driven animations: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scroll-driven_animations (2026-10-05); `animation-timeline`: https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline (2026-09-16); `prefers-reduced-motion`: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion (Baseline since January 2020)
- W3C, WCAG 2.2, success criterion 2.2.2: https://www.w3.org/TR/WCAG22/ (Level A)
- Lenis README v1.3.27: https://github.com/darkroomengineering/lenis (carried)
- React Three Fiber, scaling performance: https://r3f.docs.pmnd.rs/advanced/scaling-performance (undated, carried)

AI-slop sources:

- Lauri Lännenmäki, DEV Community: https://dev.to/laurilllll/is-your-website-ai-slop-how-to-tell-and-how-to-fix-it-1fn5 (Oct 13, year not shown)
- 925studios: https://www.925studios.co/blog/ai-slop-design-tells (page "Jun 14, 2026"; metadata "Oct 20, 2026")
- Search results only: Developers Digest, TeneX Studio, solodesign.cc (URLs in the grounded line above)

Repo and vault files (read 2026-10-23): the REPO paths and VAULT paths named in the grounded lines; [[nexus-doctrine]] (updated 2026-10-23), [[nexus-design-system]] (updated 2026-05-10), and the three Fable 5 ingest pages dated 2026-07-08.

## Open questions

1. One accent. Recommend copper-orange from the cracked U on Gun Metal, with candy red kept for product UI. Phill to confirm.
2. New dependencies. Recommend none at first: native video, CSS scroll-driven animation with an `@supports` fallback, `<ViewTransition>` and the installed framer-motion cover the plan. Revisit GSAP (free per gsap.com) only if a named effect needs it.
3. Oryzo AI as the ceiling despite the 90-day rule. Recommend using it for one physical object only, flagged as outside the window.
4. A paid video host for long films is a spend decision. The existing 4-second clips are self-hosted and cost nothing extra.
5. Analytics. When I checked the live `/cards` page earlier, `/_vercel/insights/script.js` redirected to `/auth/login` and two preloaded fonts went unused (carried, not re-run). Fix before the landing page depends on field data.
6. `cards/page.tsx` prints `companyAbnLabel()` in the footer and the live page showed "ABN pending" when checked earlier (carried). Run the claim-verifier before a sales page carries it.
7. Fonts. Syne and JetBrains Mono load only on the founder route; the landing page needs a font plan.
8. Styling rule conflict. The repo's rule files still name Tailwind (`nextjs.md` lines 10 and 11: shadcn/ui and Tailwind v3; `core.md` line 90: Tailwind v4), while the brief and doctrine call for CSS Modules. The landing page follows the doctrine; the rule files need updating when next touched, which this research did not do.
9. Where the landing page lives. If it is a route in `apps/web`, it needs `loading.tsx` and `error.tsx`, stays under 250 KB First Load JS, and keeps the "AI-generated clip" label on generated films.
10. Read the Bearplus write-up on Codrops about Heron AI in a normal browser before the build starts. It is the creator's own account of how the reference was made.

### What I could not verify

- Exa web search returned an invalid-key error (401) when tried earlier, so it was not used. X was not searched. Land-book and Lapa Ninja returned 403. Godly redirected to recent.design. The Codrops article "Atelier UI: Mixing WebGL and the DOM in a React UI Library" (2026-10-21) was seen only as a search result and its page returned 403. The Bearplus article on Heron AI is behind the same Cloudflare check, which I did not try to get past.
- A YouTube walkthrough by Ilja van Eck (published 2026-09-30, 18,041 views when read earlier) was seen earlier in this task, but its URL was not retained and three searches (two earlier, one in the final pass) did not recover it. Treat it as a lead, not evidence.
- Cartier's live site (403), FORMAT, ERA Residence and Kalkbrenner were not opened live. Santioni was measured on its age gate only.
- Heron AI cold-mobile LCP: the 224 ms figure is a second load with warm connections. A true cold mobile figure is not measured.
- Odyssée video bytes (streamed through Mux) are not captured by resource timing. Reduced-motion handling in script was not checked.
- ESR Bespoke, Lidar, Emotion Agency, Santioni, Why Zero and Oryzo AI figures are carried from earlier runs, single run each, not re-run.
- INP, real-device Safari and iOS behaviour, and contrast ratios were not measured. framer-motion and GSAP bundle cost were not measured.
- `<ViewTransition>` was not executed in the repo; only its presence in the installed React build was checked. The Next.js 16 release notes were not opened.
- Awwwards Site of the Month status was not checked. Browser version tables for scroll-driven animations were not read.
- The GSAP "free for commercial use" statements come from gsap.com's own pages (vendor claim).
- Quotations from dev.to, 925studios and the Awwwards pages came through a fetch tool that answers from a summarising model, so check against the page before using a quotation outside this wiki.

Doctrine applied: 1 Precedence (doctrine over model defaults; model knowledge labelled), 3.7 References first, 3.8 Follow the frontier, 3.10 Beat a named reference, 3.13 House look, 3.15 Kill AI slop, 4.2 Cite every load-bearing claim, 4.5 Australian English, 4.6 Banned phrases, 4.7 One unverifiable claim fails, 5.8 Open the source before reporting a conclusion

References followed: Bearplus and Kenny Ho (Heron AI), https://heronaiapp.com/, 2026-10-12; NIGHTJAR (Odyssée), https://www.odysseeclinic.com.au/, 2026-10-08; NIGHTJAR (ESR Bespoke), https://www.esrbespoke.au/, 2026-10-23; Riotters (Lidar Drone Scanning), https://drone.riotters.com/, 2026-10-06; Emotion Agency, https://emotion-agency.com/, 2026-10-22; Active Theory and plan8 (Santioni Spirits), https://santionispirits.com/, 2026-10-05; Sindhur Dutta and Zero (Why Zero), https://why.zero.university/, 2026-09-07; Lusion (Oryzo AI, outside window), https://oryzo.ai, 2026-04-13; Obys (FORMAT), https://format.obys.agency/, 2026-10-19; The First The Last (ERA Residence), https://www.era-residence.com/, 2026-08-31; makemepulse (Cartier), https://www.cartier.com/en-fr/lechoeurdespierres, 2026-10-20; Holographik and Ilja van Eck (Paul Kalkbrenner), https://www.paulkalkbrenner.net/, 2026-09-02; Lauri Lännenmäki (dev.to), https://dev.to/laurilllll/is-your-website-ai-slop-how-to-tell-and-how-to-fix-it-1fn5, Oct 13 (year not shown)
