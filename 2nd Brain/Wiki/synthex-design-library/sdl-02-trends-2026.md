---
type: wiki
updated: 2026-10-23
sources: 46 (40 fetched directly, 6 known only from search-result summaries and marked UNVERIFIED)
---
# SDL-02 — Web design trends, late 2026 (from galleries and award sites)

Part of the [[sdl-00-hub|Synthex Design Library]]. Research date: 23/10/2026. Method: WebFetch of award galleries, Awwwards site pages, live sites and trend articles. WebFetch returns page **text and markup, not pixels**. Colours come from Awwwards palette chips, which we saw directly. Fonts were **not published** on any Awwwards page we fetched, so no typeface is named here unless a source named it. Visual claims made from markup (grain, scroll effects) are marked *inferred*.

Gaps in what we checked: Land-book, Lapa Ninja and codrops.com returned 403. The FWA page returned only its title. Creative Bloq article bodies were truncated, and the Webflow trends article failed to parse. Their claims appear here only as search-result summaries labelled UNVERIFIED. Codrops was covered through its GitHub organisation instead. Godly (godly.website) now redirects to recent.design, which is a broader motion and branding gallery rather than a website gallery.

---

## 1. Summary: top 10 trends

| # | Trend | One line | Fit for B2B service clients |
|---|---|---|---|
| 1 | **Editorial-first service site** | Calm, photo-led, numbered sections, short declarative headlines, one persistent conversion action | **High** |
| 2 | **Two-colour brand palettes** | Award sites declare 2–3 colours, often a near-black plus one saturated or muted accent | **High** |
| 3 | **Numbered and bracketed section systems** | "01–04", "( Work )", "[ Featured work ]" used as labels and wayfinding | **High** |
| 4 | **Short, poster-stacked display headlines** | Fragmented multi-line statements ending in full stops, replacing hero stock imagery | **High** (with care) |
| 5 | **Interactive tools as hero content** | Calculators, quizzes and estimators that feed straight into the enquiry form | **High** |
| 6 | **Scroll-driven reveals and media zoom** | Images and video that scale, clip or parallax with scroll; more of it now done in plain CSS | **Medium** |
| 7 | **Branded preloaders with progress counters** | "0%→100%" counters, logo animations and day/night toggles | **Low–medium** |
| 8 | **Hover reveals and clip-path image effects** | Images that unmask, duplicate or trail behind the cursor | **Medium** (desktop extras only) |
| 9 | **WebGL and 3D worlds, page transitions between scenes** | Three.js scenes, particles, 3D→2D transitions, sound | **Low** |
| 10 | **Experimental navigation and gesture gates** | Keyboard-driven carousels, hold-to-proceed, 3D city menus | **Low** |

The clearest signal for Unite-Group clients is that the trade and specialist firms that win awards (Fluid Glass, glazing; Banham, security and locksmiths) do so with **restraint plus craft**, not WebGL.

---

## 2. Pattern catalogue

### 2.1 Editorial-first trade and specialist site
**What it is:** A project- or story-led homepage that reads like a magazine. Large real photography alternates with short statements and card grids. A single conversion action ("Get a quote", "Book a Free Survey") stays in the header and repeats.
**Examples:**
- [fluid.glass](https://www.fluid.glass) — glazing specialist, built by Exo Ape. Sections run: hero "Exceptional glazing for those who build with vision", then a product collection of four category cards, the showroom address, project cards that list the products used, and a Google-review carousel (5.0 from 58 reviews). The Awwwards case study describes a branded loader, motion studies on timing and easing, and GSAP ScrollTrigger ([case study](https://www.awwwards.com/fluid-glass-case-study.html)).
- [banham.co.uk](https://www.banham.co.uk/) — London security firm founded in 1926, by SUM Design. Awwwards Nominee 22/10/2026, tagged Minimal, Photographic, Typography and Content architecture ([Awwwards](https://www.awwwards.com/sites/banham-1)). It opens with the survey form, then an eight-tile service grid and a trust strip (Emergency Locksmiths, Insurance Approved, Trusted Since 1926).
- [odysseeclinic.com.au](https://www.odysseeclinic.com.au/) — a clinic in Hunters Hill, NSW, featured on Minimal Gallery. It has a full-bleed portrait hero, four numbered "Why" blocks and a persistent bottom booking bar.

**Fit:** This is the default template for restoration, cleaning, trade and training firms. It sells care and proof, not novelty.
**Hurts when:** The firm has no real photography. Editorial layouts expose stock images immediately.
**Accessibility:** Keep headline contrast at 1.4.3 over photos with a scrim, give review carousels pause controls (2.2.2), and make the persistent CTA bar keyboard-reachable without covering content.

### 2.2 Two-colour palettes
**What it is:** Awwwards palette chips on 2026 winners commonly list just two colours:
- Son Daven: #A89474 / #2C2824 ([Awwwards](https://www.awwwards.com/sites/son-daven))
- Floema: #E9E778 / #241F21 ([Awwwards](https://www.awwwards.com/sites/floema))
- Oryzo AI: #100904 / #FF8539 ([Awwwards](https://www.awwwards.com/sites/oryzo-ai))
- ERA Residence: #B5CEDB / #F8BBCB ([Awwwards](https://www.awwwards.com/sites/era-residence))
- Why Zero: #FFFFFF / #01C654 ([Awwwards](https://www.awwwards.com/sites/why-zero))

**Fit:** High. It gives a trade brand a recognisable colour without a rainbow. A safety-orange or eucalyptus accent on warm near-black reads as considered.
**Hurts when:** The single accent is purple (#9047FF on [Emotion Agency](https://www.awwwards.com/sites/emotion-agency-1), Site of the Day 22/10/2026). That is fine for a WebGL studio but sits too close to the LLM default for our clients.
**Implementation note (guidance, not an observed trend):** We found no gallery source naming OKLCH as a trend. It is still the right tool for agents: perceptually even lightness makes accessible tint scales, and gradients avoid muddy mid-tones ([Uploadcare](https://uploadcare.com/blog/oklch-in-css/); [UX Collective](https://uxdesign.cc/oklch-explained-for-designers-dc6af4433611)). Line25 recommends building accessible-first colour systems with contrast from the start, using Radix Colors or Leonardo ([Line25](https://line25.com/articles/web-design-trends-2026/)).
**Accessibility:** Check that the accent passes 4.5:1 for text. Many accents are only safe for large text or fills.

### 2.3 Numbered and bracketed section systems
**What it is:** Small labels act as an editorial index. Examples include "01 Fast Start / 02 / 03", "( The Studio )", "[ Featured work ]" and "(EST.2017)".
**Examples:**
- [terminal-industries.com](https://terminal-industries.com), with numbered path cards and benefits
- [lamalama.com](https://lamalama.com/), with bracketed eyebrows (SOTM page Jul 2026)
- [noth.in](https://noth.in/), with parenthetical labels (CSSDA WOTD 15/10/2026)
- [leeholmes.uk](https://www.leeholmes.uk/), with "(Work)" and "(Process)" (CSSDA WOTD 14/10/2026)
- [metic.studio](https://metic.studio/en), which numbers its eight services and journal entries (CSSDA WOTD 21/10/2026)

**Fit:** High. It is cheap to build, gives structure to process-heavy services ("01 Assess, 02 Dry, 03 Restore") and looks deliberate.
**Hurts when:** Numbers imply a sequence that does not exist, or labels replace real headings.
**Accessibility:** Labels must not *be* the heading. Keep a real `h2` and mark decorative brackets `aria-hidden`. Don't letter-space labels into "w o r k s" as Nothin' does, because screen readers spell them out.

### 2.4 Poster-stacked display headlines
**What it is:** A short statement broken across lines, often ending in a full stop, used as the hero.
**Examples:**
- ERA Residence: "A place to return to", with stacked words such as "The / space / to"
- [lamalama.com](https://lamalama.com/): "Small team. Big energy. No fluff."
- [metic.studio](https://metic.studio/en): "Pick me up."
- [terminal-industries.com](https://terminal-industries.com): a three-line fragmented statement

Line25 rates oversized hero type as having peaked in 2025 and "normalising" in 2026 ([Line25](https://line25.com/articles/web-design-trends-2026/)). It now marks competence rather than novelty.
**Typography direction:** Creative Bloq's 2026 typography coverage reports expressive serifs and heritage revivals returning while variable fonts keep growing (**UNVERIFIED**, search summary only: [Creative Bloq](https://www.creativebloq.com/design/fonts-typography/breaking-rules-and-bringing-joy-top-typography-trends-for-2026)). Line25 names Fraunces, Cabinet Grotesk and Clash Display as display options.
**Fit:** High when the copy is specific ("Water damage dried in 72 hours."). It fails with vague slogans.
**Accessibility:** Use fluid `clamp()` sizing so 200% zoom doesn't overflow (1.4.4 and 1.4.10). The `h1` must read as one sentence to assistive tech, so use `<br>` or spans rather than separate elements.

### 2.5 Interactive tools as conversion content
**What it is:** A working tool sits on the homepage and hands its result to the lead form.
**Examples:**
- [terminal-industries.com](https://terminal-industries.com): a yard-efficiency calculator (gates, shifts, wages) showing headline savings, then email capture. Site of the Day 03/09/2025 ([Awwwards](https://www.awwwards.com/sites/terminal-industries)).
- [siha.com.au](https://siha.com.au): a three-question routine quiz with a consult fallback. Australian, listed on SiteInspire 07/10/2026.
- [Think Big Studio](https://www.awwwards.com/sites/think-big-studio) (Sydney): a service selector that builds an estimate and carries it into the enquiry form.

**Fit:** Very high for restoration and cleaning. Candidate tools: "Estimate drying time", "What does mould remediation involve?", "Course finder" for training firms.
**Hurts when:** The tool gates the price behind an email, or outputs fake precision.
**Accessibility:** Inputs need labels and announced results (`aria-live`), plus a full keyboard path.

### 2.6 Scroll-driven reveals, media zoom and sticky sections
**What it is:** Video or images that scale as you scroll, text that highlights line by line, and columns that move at different speeds.
**Examples:**
- [Floema](https://www.floema.com/en) "Scroll video zooming" (SOTM page May 2026)
- [Son Daven](https://sondaven.com/en) homepage scroll effect (SOTM page Jun 2026)
- Codrops' October 2026 demos: OnScrollColumnsRows, ElasticGridScroll, ConnectedGrid, 3DCarousel and RotatingOnScrollAnimations ([Codrops GitHub](https://github.com/orgs/codrops/repositories))

**Platform shift:** A 2026 write-up reports that scroll-driven animations and the View Transitions API now work across Chrome, Firefox and Safari ([CoderCops](https://blog.codercops.com/blog/css-view-transitions-scroll-animations-2026)). Chrome announced scroll-triggered animations for Chrome 145 (**UNVERIFIED**, search summary of [Chrome for Developers](https://developer.chrome.com/blog/scroll-triggered-animations)). Agents should prefer CSS `animation-timeline` over a JS scroll library for simple reveals.
**Fit:** Medium. One signature scroll moment per page (a before/after zoom on a restoration job) beats ten.
**Accessibility:** WCAG 2.3.3 (AAA) asks that motion triggered by interaction can be disabled, and names parallax as the classic example. Use `prefers-reduced-motion` (technique C39) ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)). Content must be readable with no animation at all, never hidden until a scroll event fires.

### 2.7 Horizontal and draggable sections
**What it is:** Sideways galleries or timelines inside a vertical page. Really Good Designs lists "mixed scroll directions" as a 2026 trend ([RGD](https://reallygooddesigns.com/web-design-trends-2026/)).
**Examples:**
- ERA Residence's draggable master plan ("Drag to see more") ([era-residence.com](https://www.era-residence.com/))
- Belgrade Arbor's "View from above" horizontal gallery ([belgradearbor.rs](https://belgradearbor.rs/en), Site of the Day)
- Arc Marumo's arrow-key project carousel ([arcmarumo.com](https://www.arcmarumo.com/), CSSDA WOTD 22/10/2026)

**Fit:** Medium for project galleries and job timelines. Low as the main navigation.
**Accessibility:** Provide buttons as well as drag, and visible scroll affordance. Don't hijack the vertical wheel, and don't make keyboard arrows the only way in (2.1.1).

### 2.8 Branded preloaders and progress counters
**What it is:** "0%" counters, logo animations or pixel-art loaders before the page appears. Examples: ERA Residence, Grande Charte ("Préparation de l'expérience" plus a percentage, CSSDA WOTD 18/10/2026, [grandecharte.co](https://grandecharte.co)), Lama Lama's scroll-progress percentage, and Fluid Glass's logo loader.
**Fit:** Low–medium. A sub-second logo transition is fine. A blocking loader on a site where someone is searching "burst pipe emergency" costs leads.
**Accessibility:** Never block content longer than load actually takes. Respect reduced motion, and announce loading state to screen readers.

### 2.9 Hover reveals, clip-path image effects and motion trails
**What it is:**
- Images that unmask on hover (Codrops DoubleImageHoverEffects, 21/10/2026)
- Images that trail the cursor (MotionTrailAnimations, 11/10/2026)
- Base/hover image swaps (Lando Norris helmets, [landonorris.com](https://landonorris.com/), Site of the Year 2025)
- Hover-revealed "View case" overlays ([lamalama.com](https://lamalama.com/))

**Fit:** Medium, as a desktop enhancement on project cards (before/after on hover).
**Hurts when:** Information exists only on hover. Touch users never see it.
**Accessibility:** Mirror every hover with `:focus-visible`. Hover-revealed content must be dismissible and persistent (1.4.13).

### 2.10 WebGL and 3D scenes, scene-to-scene transitions, sound
**What it is:** Three.js and Blender worlds, particles reacting to the mouse, 3D→2D transitions and ambient audio. Examples:
- [Emotion Agency](https://www.awwwards.com/sites/emotion-agency-1): WebGL scenes, a particle cursor, sound
- [Oryzo AI](https://oryzo.ai) by Lusion: a 3D→2D→3D transition (SOTM page Apr 2026)
- [Why Zero](https://why.zero.university/): 3D narrative scroll, an origami waitlist form, game-control map, hold-to-proceed. Listed on the SOTM page for Sep 2026; its own page shows SOTD 07/09/2026.
- [Bruno Simon](https://bruno-simon.com): a drivable world (SOTM page Jan 2026)
- Codrops' CinemaSeatPreview (Three.js/WebGPU)

**Fit:** Low for service firms. These sites target studios, launches and luxury. Figma and Really Good Designs both list 3D and immersive as headline trends ([Figma](https://www.figma.com/resource-library/web-design-trends/)), but no trade or service winner we examined used it.
**Accessibility:** Why Zero's Dev Award gave Accessibility and Semantics/SEO 6.60, its lowest sub-scores, against 8.40 for Animations. Award sites routinely trade accessibility for spectacle. Sound must be opt-in and muted by default (1.4.2).

### 2.11 Experimental navigation and gesture gates
**What it is:** Radial menus, hidden drawers and interactive maps (Figma's "experimental navigation"). Others include Think Big Studio's Sydney 3D city as a menu, Arc's keyboard-only carousel, Metic's "hold a finger on the page", and Why Zero's "hold to proceed".
**Fit:** Low. Unite-Group clients' visitors arrive from Google with a problem. Use a standard top nav with a mega-menu, as Banham, Flowlife and Unify do.
**Accessibility:** Hold-to-proceed and gesture-only paths fail 2.1.1 (keyboard) and 2.5.1 (pointer gestures) unless there is an alternative.

### 2.12 B2B SaaS pattern set: prompt hero, tabs and bento
**What it is:** Shown on [unifygtm.com](https://www.unifygtm.com/), featured on Minimal Gallery:
- a chat-style prompt input as the hero
- role tabs (SDRs, AEs…) each carrying metric callouts
- a six-card bento feature grid
- a looping logo band and a result-card grid

The CSS Agency and Line25 both list bento grids among 2026 trends ([Line25](https://line25.com/articles/web-design-trends-2026/)).
**Fit:** Medium for software clients. For trade firms, role tabs work well when they are "Homeowners / Insurers / Strata managers".
**Accessibility:** Tabs need the ARIA tabs pattern and arrow keys. Bento cards need a logical DOM order, not just visual placement.

### 2.13 Texture, warmth and "anti-AI craft"
**What it is:** A turn towards grain, tactile surfaces, hand-made marks and imperfection as a reaction to polished AI output. Creative Bloq's 2026 graphic and illustration trend pieces frame this as "tactile rebellion" and "messy, meaningful and made by humans" (**UNVERIFIED**, search summaries: [graphic](https://www.creativebloq.com/design/graphic-design/texture-warmth-and-tactile-rebellion-the-big-graphic-design-trends-for-2026), [illustration](https://www.creativebloq.com/art/illustration/messy-meaningful-and-made-by-humans-the-biggest-illustration-trends-for-2026)). Webflow's 2026 list reportedly includes "proprietary visual effects" and "art merged with UI" to fight sameness (**UNVERIFIED**, via [plushcap summary](https://www.plushcap.com/content/webflow/blog/webflow-8-web-design-trends-to-watch-in-2026)).
**Examples (inferred from markup):**
- [How&How](https://how.studio/): textured meteor-surface hero with a debossed logo
- [Unify](https://www.unifygtm.com/): closing CTA on a textured background
- [Nothin'](https://noth.in/): glossy 3D inflatable object cut-outs

**Fit:** Medium–high when the texture is a real photo of materials (timber, plaster, carpet fibre). Low as a generic noise filter.
**Accessibility:** Grain overlays reduce effective contrast, so re-measure text contrast on top of them.

### 2.14 Imagery: real photography and cut-outs over AI art
**What it is:** Every trade and service winner we examined uses real project photography. Examples: Fluid Glass's installations, Warren & Mahoney's 17-image project carousel ([wam.studio](https://wam.studio), on Httpster), Flowlife's black-and-white body photos and product cut-outs on black ([flowlife.com](https://www.flowlife.com/), on Minimal Gallery), and Banham's craft close-ups. Line25 accepts AI imagery only "done right", meaning under consistent art direction.
**Fit:** High. Job-site photography is the single biggest differentiator for restoration firms.
**Accessibility:** Meaningful alt text, and don't put text baked into images.

---

## 3. Fading, or now reads as dated

- **The LLM default look:** Inter or Roboto, purple-to-indigo gradient on white, centred hero with one CTA, a row of three rounded icon cards ([Superdesign](https://www.superdesign.dev/blog/why-ai-design-looks-generic); [noqta, 04/06/2026](https://noqta.tn/en/blog/ai-design-slop-overused-ui-patterns-fix-2026)). The claim that this traces back to Tailwind's `indigo-500` demo colour is commonly repeated but **UNVERIFIED**.
- **noqta's five AI tells (use as a NEVER list):**
  1. the same large border radius on everything
  2. decorative purple-blue glow gradients
  3. letter-spacing applied automatically to every uppercase label
  4. fake "Live" or "New" pulsing badges
  5. a thick coloured border down one side of a rounded card
- **First-wave glassmorphism** (frosted cards, about 2021). Line25 calls it heavy-handed. Its "2.0" form (translucency to show hierarchy) is rated at peak, so expect it to fade next.
- **Neumorphism.** Line25 treats it as a past era. Figma still lists it as a trend, but Figma's page is a broad evergreen explainer, so we treat it as the weaker signal.
- **Kinetic type everywhere.** Line25 rates it "selective use only". Oversized hero type is normalising, so it no longer marks a site as distinctive on its own.
- **Scroll-jacking and heavy JS scroll libraries for simple reveals,** now that native CSS covers most of it.
- **Hover-only information and blocking full-screen loaders on lead-generation sites.**

---

## 4. Example sites worth studying

| Site | Note |
|---|---|
| [fluid.glass](https://www.fluid.glass) | Glazing specialist. The closest analogue to a Unite-Group trade client |
| [banham.co.uk](https://www.banham.co.uk/) | Security and locksmith firm. Editorial-first, survey form first, service tile grid (nominee 22/10/2026) |
| [odysseeclinic.com.au](https://www.odysseeclinic.com.au/) | Australian clinic. Numbered "Why" blocks, persistent booking bar |
| [siha.com.au](https://siha.com.au) | Australian retailer. Quiz-to-consult flow, AUD pricing |
| [terminal-industries.com](https://terminal-industries.com) | Older (SOTD 09/2025). Logistics B2B; ROI calculator as hero content |
| [unifygtm.com](https://www.unifygtm.com/) | B2B SaaS. Role tabs, bento, results cards |
| [wam.studio](https://wam.studio) | Architects (Australasia). Project carousel plus journal list |
| [metic.studio/en](https://metic.studio/en) | One-person agency. Numbered process, priced service cards, lens motif |
| [era-residence.com](https://www.era-residence.com/) | Real estate. Day/night hero toggle, draggable master plan, one primary CTA repeated |
| [belgradearbor.rs/en](https://belgradearbor.rs/en) | Property. "Explore in 3D" as opt-in, location time grid, staged payment plan |
| [lamalama.com](https://lamalama.com/) | Agency. Bracketed labels, confident copy, multi-step contact modal |
| [noth.in](https://noth.in/) | Paris studio. Manifesto copy, inflatable 3D cut-outs, FAQ on the homepage |
| [leeholmes.uk](https://www.leeholmes.uk/) | Freelancer. Process, services, testimonials, FAQ; a clean service-page skeleton |
| [grandecharte.co](https://grandecharte.co) | B2B agency. Multilingual hero, numbered services |
| [how.studio](https://how.studio/) | Branding agency. Textured cinematic case imagery |
| [flowlife.com](https://www.flowlife.com/) | Product retail. Pain-point navigator by body region; analogous to "damage type" pickers |
| [landonorris.com](https://landonorris.com/) | Older (SOTY 2025). Hover swaps, Rive animation, editorial photo strips |
| [sondaven.com/en](https://sondaven.com/en) | Hospitality. Warm two-colour palette, scroll storytelling |
| [floema.com/en](https://www.floema.com/en) | Furniture. Scroll video zoom, mouse-driven 3D material view |
| [oryzo.ai](https://oryzo.ai) | Lusion. Reference for 3D↔2D transitions (study, don't copy) |
| [why.zero.university](https://why.zero.university/) | Education. Gesture gates; shows the accessibility cost |
| [Think Big Studio](https://www.awwwards.com/sites/think-big-studio) | Sydney agency, 3D city navigation. A local "peacock" site, not a client template |
| [arcmarumo.com](https://www.arcmarumo.com/) | Studio. Keyboard-driven retro "media player" UI |
| [razorpay.com/sprint/26](https://razorpay.com/sprint/26) | B2B fintech launch that opens on a giant shoe; a store-walk metaphor ([Awwwards article](https://www.awwwards.com/razorpay-sprint26-the-future-of-payments.html)) |
| [Codrops GitHub](https://github.com/orgs/codrops/repositories) | Current scroll, hover and transition demos (October 2026), MIT-licensed reference code |

---

## 5. Sources (all accessed 23/10/2026)

**Galleries and award listings (fetched)**
1. Awwwards Sites of the Month — https://www.awwwards.com/websites/sites_of_the_month/
2. Awwwards home (SOTD 22/10/2026, trending tags) — https://www.awwwards.com/
3. Awwwards blog, web-design tag (2026 case studies) — https://www.awwwards.com/blog/web-design-tag/
4. Awwwards Business & Corporate — https://www.awwwards.com/websites/business-corporate/
5. Awwwards site pages, fetched individually:
   - Why Zero — https://www.awwwards.com/sites/why-zero
   - ERA Residence — https://www.awwwards.com/sites/era-residence
   - Son Daven — https://www.awwwards.com/sites/son-daven
   - Emotion Agency — https://www.awwwards.com/sites/emotion-agency-1
   - Lama Lama — https://www.awwwards.com/sites/lama-lama
   - Floema — https://www.awwwards.com/sites/floema
   - Oryzo AI — https://www.awwwards.com/sites/oryzo-ai
   - Terminal Industries — https://www.awwwards.com/sites/terminal-industries
   - Banham — https://www.awwwards.com/sites/banham-1
   - Think Big Studio — https://www.awwwards.com/sites/think-big-studio
6. Awwwards, Fluid Glass case study — https://www.awwwards.com/fluid-glass-case-study.html
7. CSS Design Awards (WOTD 13–22/10/2026) — https://www.cssdesignawards.com/
8. SiteInspire — https://www.siteinspire.com/
9. One Page Love — https://onepagelove.com/
10. Minimal Gallery — https://minimal.gallery/
11. Httpster — https://httpster.net/
12. recent.design (Godly redirect) — http://recent.design/?ref=godly
13. Framer Marketplace templates — https://www.framer.com/marketplace/templates/
14. Codrops GitHub organisation — https://github.com/orgs/codrops/repositories

**Live sites visited (fetched):** fluid.glass, banham.co.uk, odysseeclinic.com.au, siha.com.au, terminal-industries.com, unifygtm.com, wam.studio, metic.studio, era-residence.com, belgradearbor.rs, lamalama.com, noth.in, leeholmes.uk, grandecharte.co, how.studio, flowlife.com, landonorris.com, arcmarumo.com. why.zero.university returned only its title, so its details come from the Awwwards page.

**Trend articles and standards (fetched)**
15. Figma, web design trends — https://www.figma.com/resource-library/web-design-trends/
16. Line25, Web Design Trends 2026 (April 2026) — https://line25.com/articles/web-design-trends-2026/
17. Really Good Designs, Web Design Trends 2026 (around late 2025) — https://reallygooddesigns.com/web-design-trends-2026/
18. noqta, AI design slop (04/06/2026) — https://noqta.tn/en/blog/ai-design-slop-overused-ui-patterns-fix-2026
19. W3C, Understanding SC 2.3.3 — https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html

**Known only from search-result summaries (UNVERIFIED)**
- Creative Bloq, typography trends 2026; graphic design trends 2026; illustration trends 2026 (bodies truncated on fetch)
- Webflow, "8 web design trends to watch in 2026" (fetch failed; via plushcap summary)
- Chrome for Developers, scroll-triggered animations (Chrome 145)
- CoderCops, View Transitions and scroll animations 2026
- Superdesign, why AI design looks generic
- Uploadcare and UX Collective on OKLCH (used as implementation guidance only)
- Razorpay Sprint26 Awwwards article (summary only)

**Blocked or empty:** Land-book (403), Lapa Ninja (403), codrops.com (403), FWA (title only), Webflow blog (parse error).
