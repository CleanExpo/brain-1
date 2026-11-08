---
type: wiki
updated: 2026-10-24
---

# Nexus landing page: three looks, judged blind (24/10/2026)

Design discovery for the unite-group.in landing page under the founder's creative direction (light page, one engineered 3D hero, three treatments, founder approves a direction before production; [[founder-website-creative-direction-2026-10-24]] in memory, the pasted master specification in Sources). Run as one workflow on the night of 24/10/2026: one information-architecture agent, one hero-pipeline agent, three designers, one renderer, nine judges (three lenses per look) and one synthesis agent; 16 agents, 0 errors, run id wf_35df3596-ebc. Spec: `.claude/done/spm/2026-10-23-nexus-landing-page/spec.md` (draft on the MacBook until the Mini answers). Register layer: [[website-os-register-L03-design-2026-10-24]].

State note: the verdict and the must-fix list below are REPLACED when a re-judge runs. Events are dated inline.

Founder decision (25/10/2026): Phill approved treatment A, the lens, on one condition: "as long as that then goes into the story and can be visualised". Same morning he corrected the story: "Unite-Group is the Umbrella Company to my empire of businesses. It is the CRM." So the lens is reframed: the businesses are the light coming in, Unite-Group is the lens, and the focal point is Nexus, the one CRM and operating system where every lead, customer and job across the group is run. Not a marketing-agency story and not tied to any one business. Look-development renders (Higgsfield, 25/10) in ~/session-handoffs/unite-group-landing-visuals/ are posters only.

## 1. Where to look

- Design canvas, all six artboards (desktop 1440 wide, phone 390 wide): https://claude.ai/artifact/EwXvV9wPyCRgdfNZSNEpfA (private to Phill; published 24/10/2026 09:15; the canvas page itself was not opened to check the render, by the canvas tool's own rule; the standalone previews were rendered and screenshotted by the workflow).
- Durable files: `~/.local/state/gs/projects/Unite-Group/design-discovery-2026-10-24/` on the MacBook: `project/` (the artboards), `preview/` (standalone pages), `notes/A.md B.md C.md`, `shots/` (six full-page captures), `ia/` (sitemap and wireframe, pipeline and acceptance, synthesis), plus `synthesis.json`, `judged.json`, `designs.json`, `ia.json`, `pipeline.json`, `render.json` extracted from the workflow result.
- Decision card for Phill, now carrying the judges' order: https://claude.ai/artifact/PcGHnAbx79jbZoMZdJ2im2.

## 2. The three looks

All three chose copper #c2410c, taken from the cracked-U glow in the signature film, over the brief's blue, cyan and violet. Copper on white measures 5.18:1 both ways; the live /cards ember #e55a2b measures 3.60:1 and cannot label text or buttons. All three are white pages with one hero band, the founder nav (no Home, pillar dropdown first, one Contact) and the fixed eight-position order from [[google-business-profile-online-only-and-home-page-position-map-2026-10-24]].

| Look | Concept | Hero | Weight and motion |
|---|---|---|---|
| A. Minimal Engineering, "optical assembly" | Scattered searches enter past the left edge, pass through four lens elements (Visibility, Experience, Conversion, Intelligence) and focus on one point, "The call". Labelled "Fig. 1" like an engineering drawing; each callout is a real link to its pillar. | Inline SVG faces in CSS 3D space: objective lens, 96-tooth focus ring with a web-page wireframe etched in its glass, nine-blade iris with a copper aperture, chamfered sensor plate. Explodes on load (3.85 s, no loop), recombines on scroll, three native radio views (Exploded, Assembled, Inside), pointer turns the iris, callouts isolate a layer. | About 40 KB raw, 7 KB gzip, no JavaScript; zero animations under reduced motion; 0 contrast failures across 184 text elements. Pages measured 5,430 px (desktop) and 8,997 px (phone). |
| B. Architectural Intelligence, "parametric pavilion" | Unite Group drawn as one building: a twisting pavilion whose four parts are the pillars (crown, envelope, entrance, foundation and spine). Its one lit part, a copper door, is the only thing you can buy today, the card. | A wireframe building with a scroll-driven twist, per-pillar wireframe drawings and structured data inside the preview. | Heaviest markup: on desktop the H1 sits after about 140 KB of scene markup. Pages 6,100 px and 10,100 px. |
| C. Dimensional Product System, "machined instrument" | Four parts of one instrument (lens, iris, manifold, dial) come apart, and each opens a panel showing the real product: a search answer, a website, the card in copper, a monthly report. | Discs on one spindle that separate on scroll, with product panels. | 0 KB JavaScript; 0 contrast failures across 198 desktop and 183 phone text elements; all 26 animations stop under reduced motion. Pages 6,880 px and 9,900 px. |

Designer notes, assumptions and open questions per look: `notes/A.md`, `notes/B.md`, `notes/C.md` in the durable folder.

## 3. The scoreboard

Nine judges, three per look, each scoring clarity, distinction, accessibility, conversion and practicality out of 10 (50 total) against the founder rules and against Heron AI as the measured bar ([[landing-page-frontend-references-2026-10-23]]). Each judge read the screenshots and the artboards; most also rendered the preview themselves. One C judge warned that the shared Playwright browser crossed captures between judges running at the same time and threw one away.

| Look | Selling lens | Craft lens | Founder-rules lens | Mean of 50 | Rule breaks found |
|---|---|---|---|---|---|
| A | 33 | 33 | 34 | 33.3 (30.7 in the synthesis, which capped the selling judge at 5 saying it had not opened the page; that judge's own record says it rendered, so the cap may be wrong; it does not change the order) | 2: the header links the card page twice; nine "Ask us" lines must read "Coming" |
| B | 35 | 33 | 33 | 33.7 | 3: the hero runs over the H1 at 820 to 1,100 px; crawlable text sits after the 3D markup; the 3D covers controls |
| C | 34 | 32 | 35 | 33.7 | 2 (all three judges: unshipped lines sold rather than marked coming) plus the synthesis finding that four discs on a spindle is the stacked shape the brief ruled out |

Verdict (synthesis, 24/10/2026 09:30): build from A. The scores cannot separate the three; A wins on the rules it keeps, on accessibility, on the lightest hero, and because it is the only look a judge who rendered it rated level with Heron AI (every B and C judge rated those below Heron). A's weakness is distinction (5.7 of 10): it reads as a pale technical drawing. The rendered hero, the must-fix list and the object reference below address that. It stays a preview until it beats Heron in a blind re-judge on the same day as a fresh Heron measurement, each judge in its own browser context.

## 4. Grafts into A

From B: a first-screen sentence that says what is open today and explains the card ("a business card that opens like a film and ends on your logo"); copper means live, so copper never touches a "Coming" item; the secondary action becomes an in-page text link, not a second boxed button; "Coming" on every unshipped line under one quiet sub-label per pillar; a small drawing of each pillar's hero part in its column (the end state of a scroll move where the parts settle into the columns); the 256 px cracked-U emblem in the header and as the Organization logo (`apps/web/public/logos/unite-group-nexus-emblem-256.png` on origin/main 2bfd888ef, PR #1218); structured data inside the preview; "What can I buy today?" as the first answer.

From C: the Conversion layer opens onto the real card frame with both prices, first on phones; the founder line under the hero; honest labels on anything that is a sample; one honest proof sentence instead of three empty rows; the existing LeadForm posting JSON to /api/leads with a home-page option list and its own referral source; the payment step in "How it works".

From the judges: "Order ready-made, $249" and "Order made for you, $449" links to /cards/order; tapping the card frame plays the real four-second film, poster first, captions on, loaded only on tap; carry the drawing style into one more section so "big heading left, paragraph right" does not repeat five times; replace "What is a living business card?" with "What if I don't like it?".

## 5. Must fix before Phill sees a build

1. One card link in the header: top-bar item 2 stays, the copy in the dropdown's Conversion column goes (founder's no-duplicates rule).
2. Relabel the nine "Ask us" lines "Coming"; delete the "quoted on request" legend; keep status tags outside link text; remove the "See the packages" link to /grow; the meta description sells only the card.
3. One contact route above the fold: the boxed "Ask a question" button becomes a text link.
4. "Unite Group" in the H1; the supporting sentence explains the card and says it is the part open today; both prices beside the button.
5. The product on the first screen: the Conversion layer opens onto the real card frame, first on phones.
6. Direct order links to /cards/order under each price (whether the order page can preselect a tier is checked in the build).
7. Proof leads with RestoreAssist 1.0.5 and the card showroom; one honest sentence replaces the three [PROOF TO COME] rows; a slot holds the founder line.
8. Hero presence: scale about 1.4 times, darker graphite edges, a ground shadow, metal and glass shading, each callout anchored to its part.
9. A 900 to 1,200 px breakpoint (fixes the callout clipped at 1,024 px and the 5 px overlap on the lens rim); on phones the rotated lens must still read as a lens, not a column of discs.
10. On phones, each pillar's list opens with one tap so the card section arrives within three screens; "What we do" stays collapsed in the phone menu.
11. Accessibility: smallest type 13 to 14 px; an underline or arrow on links at rest; `lang="en-AU"` (A has "en"); a text description for each view state; dropdown and menu that work without script.
12. WebSite plus Organization structured data typed OnlineBusiness inside the preview: name, site URL, the 256 px logo, legalName as in the footer, area served Australia and New Zealand; no address, LocalBusiness, ratings, reviews or FAQPage; contact details only once the phone and email are real.
13. Film count: the copy says "ten card films" but the showroom holds eleven openers; say "one of the ready-made films" until Phill answers.
14. Two names: the card frame still shows "UNITE-GROUP NEXUS" while the page says "Unite Group"; use a frame from before that wordmark, or Phill confirms both may show.
15. Mark in the canvas which linked pages exist today; the build links no pillar, sub-pillar, Results, About, Resources or Contact page before it exists.
16. Re-render at 1440, 1366, 1280, 1100, 1024, 820, 390 and 360 px; re-judge blind the same day against a fresh Heron measurement with the cap enforced. Below Heron, the canvas is shown as a preview.

## 6. Hero production pipeline (decided, routine engineering)

Hybrid: model the lens in Blender as named parts (one per pillar); render path-traced image-sequence passes (assembled, explode, exposed internals, transparency, a turntable arc) from one locked camera on the page's light background; ship a preloaded poster first; load the frame sequence only on scroll or pointer intent and scrub it on a decorative canvas; two to five alpha layers on CSS transforms for pointer depth; real DOM overlays for the live panels; treatment A's CSS/SVG figure as the reduced-motion, no-JavaScript and crawler fallback from day one. Reasons: it is the only route to the premium product-visualisation look inside the ratified bars (Heron AI 121 KB JS and 1,320 KB first screen; the repo's 250 KB route budget; no new dependency). Image sequence beats scrubbed video because video seeks land on keyframes. Free pointer rotation becomes a pre-rendered turntable arc; a real-time Three.js object (three 0.186.1 at about 185 KB gzip plus React Three Fiber at about 58 KB) is deferred and needs Phill's yes on dependencies. Full note: `ia/pipeline-and-acceptance.md`.

## 7. Open decisions (all on the decision card, never asked one at a time)

The dropdown label "What we do" (was "Solutions"); "video business card" as the product name on the page (buyers search that phrase; "living business card" brings up unrelated brands) while /cards keeps its address; the H1 line and the founder trust line, both public copy in Phill's name; the rendered-frames hero; the Oryzo reference exception (outside the doctrine's 90-day window, object material and light only, never its 14.7 MB weight or layout); plus the earlier items (what the front page sells first, ABN, AI fetchers, online-only confirmation, Stripe receipts and alert channel, SPF, GST check, who replies, phone and email, console access, card order terms, Exa key, secret-shaped transcripts). Decided without asking because they follow his rules: "Unite Group" as the first breadcrumb on inner pages (keeps Home off the site); the one address https://unite-group.in without www; only the two card tiers shown as buyable, everything else "Coming".

## 8. What this adds to the Website Operating System

Layer 3 (design) pieces move from unknown to partial: the chosen treatment, the token source (copper #c2410c, graphite and aluminium greys, Geist and Geist Mono pending the self-hosting decision), the hero pipeline, the accessibility floor (4.5:1 everywhere, reduced motion honoured, keyboard path) and the re-judge rule. Layer 4 (content) gains the must-fix wording rules. Re-render the register after the build writes these back; do not hand-edit the hub.

Doctrine applied: 3.1 story first; 3.2 three concepts, blind critic; 3.7 references first; 3.9 render it and look; 3.10 beat a named reference blind, below the bar it is a preview; 3.13 house look through the brand's own tokens; 3.15 kill slop; 4.12 advertise only what has shipped; 5.2 Stage 1 on a foundation that takes Stage 2.
References followed: Heron AI, https://heronaiapp.com/, measured 23/10/2026 (the bar: LCP 968 ms, CLS 0.024, 121 KB JS); Oryzo, https://oryzo.ai, 23/10/2026 (object ceiling only, flagged outside the 90-day window); the full set in [[landing-page-frontend-references-2026-10-23]].
