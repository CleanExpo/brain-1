---
title: "CJ-08 — Creative direction"
type: framework
stage: "08"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-08 — Creative direction

Synthex turns the CJ-05 analysis (extracted brand tokens, draft `DESIGN.md`, site content, competitors) into a brand persona and two or three distinct visual directions, and lets the client pick one fast by ticking or rejecting cards on their phone. Nexus shows the cards; Synthex makes them and records the answers. The picks are stored as versioned, machine-readable preferences (design tokens plus a "do / don't" list) that bind every later build step, so production cannot drift from what the client chose. "Done" for the client is one short session (target under ten minutes) ending with "This is your direction", a one-page style tile they approved. "Done" for Synthex is a locked `DESIGN.md` and persona record with a version number, the client's approval timestamp, and every tick and rejection stored with its reason. Every card and mock-up uses the client's own, owned photos and logo only (Synthex `.claude/rules/real-images-only.md`); no AI-invented imagery. This builds on the vault plan's Stage D (vision flashcards) and does not replace it.

## What it looks like
1. **Persona first, in words.** The client sees a short draft persona built from their site and answers: who they serve, tone of voice (for example "plain, local, trustworthy"), three words they want people to feel, and words to avoid. One tap each: "Yes, that's us" or "Not quite" with a voice or text correction.
2. **This-or-that warm-up (6 to 10 pairs).** Quick paired cards, one dimension at a time: dark or light, rounded or sharp, photo-led or text-led, calm or bold, serif or sans-serif headings. Each pair is built from the client's real content (their headline, their photo), only the style dimension changes. Swipe or tap to pick; "neither" is allowed.
3. **Two or three style tiles.** From the picks, Synthex renders two or three complete directions as style tiles: colour palette, heading and body type, buttons, a card, a form field, and one hero crop of the client's own photo. Each tile has a one-line rationale ("Keeps your navy, adds a warm accent for bookings").
4. **Tick, reject, or tweak.** For each tile: tick, reject (with a quick reason chip such as "too dark", "too corporate", "colours wrong") or "like this but..." by voice. Rejections are as useful as ticks.
5. **One live mock-up of the chosen direction.** The winning tile is applied to the client's real homepage content as a phone-sized preview (for a website) or a thumbnail, lower-third and end card (for YouTube/video), or a post template (for social). Still the client's own photos only; if they have no suitable photos, the card says so and asks them to upload or book a shoot.
6. **Lock.** The client taps "This is our direction". Nexus records the approval; Synthex freezes the `DESIGN.md` version and emits the binding preferences. Changes after lock go through a change request, not a silent edit.

Service-specific differences: website shows type, buttons, layout density and a homepage preview; YouTube/video shows thumbnail style, captions, lower-thirds and colour grade on the client's own footage stills; social shows post templates and caption voice; SEO-only work needs the persona and tone of voice, not visual tiles.

## How to build it
**Inputs read**
- From CJ-05: brand tokens (colours, fonts, logo), draft `DESIGN.md`, crawled page copy, competitor list, client corrections.
- Owned asset inventory: client-uploaded photos and footage, logo files, plus private references in the Synthex reference library (Supabase private bucket via `POST /api/admin/private-refs`), each with provenance.
- Industry defaults (trained LoRA and owned public references) only where the client's own subject is covered; otherwise BLOCKED.

**Components**
- **Persona generator (Claude).** Writes the persona (audience, tone, voice rules, banned words, allowed claims) from crawled copy and CJ-05 findings. Output is structured JSON, not free prose.
- **Direction generator.** Produces 2 to 3 candidate token sets that differ on deliberate axes (keep current brand / evolve / bold). Colour work can use a palette model (Huemint- or Khroma-style) constrained to keep the client's primary brand colour unless they reject it. Checks WCAG contrast on every text/background pair before showing a card.
- **Card renderer.** A small React page per card using shadcn/ui components themed by the candidate tokens (tweakcn-style theme JSON), screenshotted for the phone or rendered live in the Nexus webview. Imagery is the client's own photos (crop and colour-grade only), or grounded images from `generateImage()` in `lib/services/ai/image-generation.ts`, which blocks with HTTP 422 when no owned references exist.
- **Preference store.** Every card shown and answered: card ID, axis, variant, choice (tick/reject/neither), reason chip, free-text or voice note, response time. These join the existing rank/reject image feedback loop (`image_generations` insights) as training signal.
- **Binding output.** Approved tokens written to `DESIGN.md` (google-labs-code/design.md format: YAML tokens plus prose rationale), linted, and exported via Style Dictionary or the design.md exporter to Tailwind v4 CSS variables and DTCG JSON. A "do / don't" list (from rejection reasons) is appended to the prose section so coding and content agents read it.

**Events**
- In: `analysis.review_ready` (CJ-05), `asset.uploaded`, `client.direction_feedback`.
- Out: `direction.cards_ready`, `direction.locked` (org, DESIGN.md version, approval timestamp, approver identity from Nexus), `direction.blocked` (no owned imagery, or the client rejected every option twice).

**Failure states**
- No owned imagery suitable for the hero: show type-and-colour-only tiles and request uploads; never fill with stock or invented photos.
- Client rejects all tiles twice: stop generating, book a 15-minute call with an operator (taste conflict, not a machine problem).
- Extracted brand colours fail contrast: show the issue on the card and offer an accessible variant, labelled as a change from their current brand.
- Logo is low resolution or missing: flag it; logo redesign is a separate scoped service, not a silent regeneration.

## Who already does it
- **Style Tiles (Samantha Warren's method)** — a deliverable of fonts, colours and interface elements that communicates the essence of a visual brand for the web, meant to start discussion of client preferences; the format for our direction cards — https://styletil.es/ [VERIFIED]
- **Viget** — designs three mood boards per project and the client picks one; they say narrowing down what a client wants now takes less than half the time; copy the "three, no more" limit — https://www.viget.com/articles/behind-the-scenes-mood-boards [VERIFIED]
- **Palantir.net** — runs discovery exercises including Metaphors and "This? or That?" before building style tiles; the agency precedent for our paired warm-up cards — https://www.palantir.net/node/1551 [VERIFIED]
- **Relume** — builds the sitemap, wireframes and a marketing site from a brief, assembling designer-built components ("The AI does the work. You make the calls."); copy "AI assembles from a vetted component library, human decides". Layout and structure only for us; its imagery is not the client's own — https://www.relume.ai/ [VERIFIED]
- **Khroma** — the user picks colours they like to train a neural network that then generates palettes to their taste; the preference-training pattern for colour cards. Colour only, no imagery conflict — https://www.khroma.co/ [VERIFIED]
- **Huemint** — machine-learning colour palettes generated from context, with brand and website templates; useful for generating palette variants around a fixed brand colour. Colour only, no imagery conflict — https://huemint.com/about/ [VERIFIED]
- **Figma Make** — prompt to prototype, starting from design context, Make kits, npm packages and library styles; copy "design system in, prototype out". Generated visuals conflict with the real-images rule; use for layout only — https://www.figma.com/make/ [VERIFIED]
- **Framer AI** — describes a site in a prompt and generates editable pages, sections, copy and visuals, with the human making final design decisions; layout reference only, its generated visuals conflict with the real-images rule — https://www.framer.com/ai/ [VERIFIED]
- **Uizard Autodesigner** — multi-screen editable prototypes from plain text, instant theme generation, and a brand kit to match guidelines; copy one-tap "regenerate theme". Generated visuals conflict with the real-images rule — https://uizard.io/autodesigner/ [VERIFIED]
- **Brandmark** — instant logo generation from hand-crafted fonts, templates or a generative-AI icon; shows how fast a client can be shown options. Generative icons conflict with using the client's owned logo; not for existing brands — https://brandmark.io/ [VERIFIED]
- **Looka** — logo and brand kit generator (fetch returned 403, not read); same conflict as Brandmark for clients with an existing logo — https://looka.com/brand-kit/ [UNCONFIRMED]
- **Google Stitch** — AI UI design tool linked to the DESIGN.md format (the fetched page held only its title) — https://stitch.withgoogle.com/ [UNCONFIRMED]
- **Lovable** — chat-to-app/website builder (fetch returned 403, not read) — https://lovable.dev/ [UNCONFIRMED]

## Open-source candidates
- **google-labs-code/design.md** — the binding format: machine-readable tokens plus prose rationale that coding agents read, with lint and export to Tailwind and DTCG; the locked direction is a DESIGN.md version — Apache-2.0, 28,449 stars, last push 2026-10-16 — https://github.com/google-labs-code/design.md [VERIFIED]
- **style-dictionary/style-dictionary** — define styles once as design tokens and export to CSS, JS, iOS, Android and docs; turns the locked tokens into every build target — Apache-2.0, 4,868 stars, last push 2026-10-20 — https://github.com/style-dictionary/style-dictionary [VERIFIED]
- **jnsahaj/tweakcn** — visual no-code theme editor for shadcn/ui with theme presets; the theme JSON shape and preset idea for rendering direction cards — Apache-2.0, 10,464 stars, last push 2026-09-03 — https://github.com/jnsahaj/tweakcn [VERIFIED]
- **shadcn-ui/ui** — composable, accessible components themed by CSS variables; the component set the cards (and later the build) are rendered with — MIT, 126,147 stars, last push 2026-10-20 — https://github.com/shadcn-ui/ui [VERIFIED]
- **pbakaus/impeccable** — design-language skill for AI harnesses: records product truth in PRODUCT.md and visual systems in DESIGN.md, lists anti-patterns (no nested cards, no bounce easing), and a live mode for visual variants in the browser; use its anti-pattern rules as a gate on our cards — Apache-2.0, 84,395 stars, last push 2026-10-21 — https://github.com/pbakaus/impeccable [VERIFIED]
- **dembrandt/dembrandt** — extracts the client's current tokens (the "keep current brand" direction is built from its output) — MIT, 3,771 stars, last push 2026-10-11 — https://github.com/dembrandt/dembrandt [VERIFIED]
- **tokens-studio/sd-transforms** — Style Dictionary transforms for tokens exported from Tokens Studio (Figma); needed only if an operator edits tokens in Figma. Activity is slowing (last push December 2025) — MIT, 251 stars, last push 2025-12-10 — https://github.com/tokens-studio/sd-transforms [VERIFIED]
- **excalidraw/excalidraw** — virtual whiteboard; a permissive option for an operator-side moodboard canvas — MIT, 134,330 stars, last push 2026-10-21 — https://github.com/excalidraw/excalidraw [VERIFIED]
- **tldraw/tldraw** — infinite canvas SDK for an editable reference board. LICENCE RISK: custom tldraw licence (GitHub shows NOASSERTION); production use needs a licence key from tldraw, so it is source-available, not open source — NOASSERTION (tldraw licence), 51,027 stars, last push 2026-10-21 — https://github.com/tldraw/tldraw [VERIFIED]
- **zhlmi/moodboard-alignment** — agent skill that turns fuzzy aesthetic briefs into confirmable, editable HTML moodboards; small and young, read for ideas only — MIT, 49 stars, last push 2026-06-23 — https://github.com/zhlmi/moodboard-alignment [VERIFIED]

## Community signals
- The author of dembrandt says extraction "won't replace a proper brand guide"; extracted tokens are a starting point the client must confirm, which is why the "keep current brand" tile still needs a tick — https://dev.to/thevangelist/i-built-dembrandt-extract-any-websites-design-system-in-seconds-open-source-2n6d [VERIFIED]
- Design writers report clients are better at saying what they don't like than what they do (search snippet only); supports storing rejection reasons as first-class data — https://webdesignerdepot.com/?p=52067 [UNCONFIRMED]
- Style-tile write-ups describe moodboards as too vague for many clients and style tiles as the middle ground before full mock-ups (search snippet only) — https://webdesign.tutsplus.com/style-tiles-an-alternative-to-full-design-comps--webdesign-7232a [UNCONFIRMED]
- A founder interview in the vault plan notes that skipping taste questions to lift conversion produced sites that looked alike; keep this stage, keep it fast (internal vault note, no public URL checked here). [INFERENCE] (from the vault's Stage D caution line)
- reddit.com-filtered searches for practitioner views on this-or-that and AI moodboards returned no Reddit threads in this run; Reddit opinion is not covered. [INFERENCE] (from site-filtered searches returning only non-Reddit results)

## What we have
- S Prisma `BrandDNA`, `BrandIdentity`, `Persona`, `BrandPreset` and a persona refiner. [UNCONFIRMED]
- S `lib/brand/render-brand-kit.ts`, used for social cuts. [UNCONFIRMED]
- No flashcard or tick-to-choose direction step in either repo (`flashcard`: 0 hits). [VERIFIED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
Flashcards do not exist. Persona data exists, so the gap is the tick-or-reject step and storing each choice as a binding preference. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle
The client can choose a direction by talking, with the cards on screen. On the phone the Nexus voice agent (realtime speech stack such as OpenAI Realtime, ElevenLabs Conversational AI or Vapi/Retell, whichever Nexus standardises on) says "I'll show you two looks; just say left or right", pushes each pair to the app, and records "left", "right", "neither" plus the reason in the client's own words ("too dark, we're a family business"). A small model maps the spoken reason to a reason chip and keeps the raw transcript. For a voice-only call with no screen, the agent describes options in words only for the persona and tone questions, then texts a link for the visual tiles; visual choices are never made blind. The final lock is spoken back ("You've chosen the warm navy look with rounded buttons, shall I lock that in?") and confirmed in the app with one tap, so the approval has a recorded identity.

## Human checkpoint
- **Taste lock: client.** Approving the direction is the client's decision and binds the build; it needs an explicit tap from an identified Nexus user, not an inferred "yes" from a call transcript.
- **Logo or identity change: client, plus operator.** Any change to the client's logo, name treatment or primary brand colour is an identity decision; Synthex may propose but never apply it without explicit client sign-off, and an operator confirms the client owns or has rights to the marks.
- **Imagery: operator until provenance is automatic.** Each photo on a card must be the client's own or properly licensed to them. Uploaded photos need an ownership confirmation at upload; until provenance checks are automatic, an operator spot-checks cards before they are shown. Could be automated later with a guard that rejects any card whose image lacks an owned-reference ID.
- **Repeated rejection: operator.** Two full rounds rejected means a human call; looping the generator wastes spend and the client's patience.
- **Generation spend: founder caps.** Rendering and any grounded image generation run inside the founder-set per-organisation budget; when the cap is hit, the stage stops and says so.
- **Card generation itself: automatic.** Producing persona drafts, palettes and style tiles from the client's own material, within the caps, is safe to automate because nothing is published in the client's name at this stage.

## Sources
1. https://styletil.es/
2. https://www.viget.com/articles/behind-the-scenes-mood-boards
3. https://www.palantir.net/node/1551
4. https://www.relume.ai/
5. https://www.khroma.co/
6. https://huemint.com/about/
7. https://www.figma.com/make/
8. https://www.framer.com/ai/
9. https://uizard.io/autodesigner/
10. https://brandmark.io/
11. https://looka.com/brand-kit/ (403, not read)
12. https://stitch.withgoogle.com/ (title only)
13. https://lovable.dev/ (403, not read)
14. https://github.com/google-labs-code/design.md
15. https://github.com/style-dictionary/style-dictionary
16. https://github.com/jnsahaj/tweakcn
17. https://github.com/shadcn-ui/ui
18. https://github.com/pbakaus/impeccable
19. https://github.com/dembrandt/dembrandt
20. https://github.com/tokens-studio/sd-transforms
21. https://github.com/excalidraw/excalidraw
22. https://github.com/tldraw/tldraw
23. https://github.com/zhlmi/moodboard-alignment
24. https://dev.to/thevangelist/i-built-dembrandt-extract-any-websites-design-system-in-seconds-open-source-2n6d
25. https://webdesignerdepot.com/?p=52067
26. https://webdesign.tutsplus.com/style-tiles-an-alternative-to-full-design-comps--webdesign-7232a
