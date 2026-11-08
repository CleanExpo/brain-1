---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 03: Design (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 42 pieces; known 6, partial 31, unknown 5; unknown on a customer path 3.

## Pieces

### L03-branded-public-error-pages: Design of the public 404 and error pages (branded, honest copy, links to /cards and /grow) (HIGH, unknown, customer path)

- Lives at: apps/web/src/app/not-found.tsx and error.tsx (public variants do not exist; unknown paths redirect to the login)
- Purpose: A mistyped or old link should land on a page that sells, not on a staff login or a page claiming a team was notified.
- State: Unknown on 24/10/2026. No design or copy exists for a public 404 or error page. where_looked: register L05-not-found-behaviour (known: visitors go to login), L05-global-error-page (partial), L03 (no entry), J3 steps 28 and 29 gaps.
- Evidence:
  - Grounded 2026-10-24: J3 step 28 gap says 'Unknown public paths go to the login instead of a 404' and step 29 'the error page claims a notification that is never sent' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[steps 28, 29] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Unknown public path redirects to /auth/login; Error page promises a notification that is never sent
- Customer sees on failure: A login page or a false promise after a crash.
- Fix or owner: Agent: design and build the two pages under the approved light direction; Phill merges.
- Depends on: L03-approved-design-baseline, L05-not-found-behaviour, L05-global-error-page; depended by: L04-error-page-copy-honesty, L05-proxy-public-paths
- Note: added by the completeness critic

### L03-accent-decision: The one accent colour (Phill's decision) (P0, partial, customer path)

- Lives at: Undecided. Candidates in ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md section 2 and ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 298
- Purpose: One action colour that fits the copper mark, reads on white and passes contrast.
- State: Open. Spec candidates: blue, cyan, restrained violet; the references page recommends the cracked U's copper-orange. On white: #1d4ed8 6.70:1, #c2410c 5.18:1, #e55a2b 3.60:1, #ff3b5c 3.48:1, #00f5ff 1.35:1.
- Evidence:
  - Grounded 2026-10-24: candidate accents blue, cyan and restrained violet — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md section 2 (2026-10-24)
  - Grounded 2026-10-24: recommendation for Phill to confirm: one accent, the copper-orange of the cracked U — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 298 (2026-10-24)
  - Grounded 2026-10-24: on white: #1d4ed8 6.70, #c2410c 5.18, #e55a2b 3.60, #ff3b5c 3.48, #00f5ff 1.35, Heron #fa3600 3.76 (to 1) — python3 -I contrast_pair.py (session scratchpad l03-scripts) (2026-10-24)
  - Grounded 2026-10-24: text needs at least 4.5:1; large text (18 point, or 14 point bold) needs 3:1 — https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html (date not shown)
- Check: python3 -I /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/l03-scripts/contrast_pair.py <accent> ffffff — exits 0 at 4.5 for text use; add 3 as a third argument for fills and focus rings (watched failing: no, so not yet a control)
- Failure modes: A bright accent used for text on white fails 4.5:1; Cyan or violet reads as AI default; Accent clashes with the copper mark
- Customer sees on failure: Hard-to-read buttons and links, or a generic-looking site.
- Fix or owner: Phill: choose the one accent from the rendered treatments; agent shows each candidate on white with its ratio
- Depends on: L03-brand-mark, L03-treatment-judging; depended by: L03-public-light-token-set, L03-live-card-contrast-defects, L03-focus-and-keyboard

### L03-accessibility-check-harness: Automated accessibility and visual check harness (P0, partial, not on customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/e2e and apps/web/playwright.config.ts (testDir ./e2e, chromium)
- Purpose: Runs accessibility and look checks on every change so regressions go red.
- State: Playwright exists (32 e2e files). There is no @axe-core/playwright, axe-core, lighthouse, @lhci/cli or web-vitals, and no toHaveScreenshot test. The cards and grow unit tests assert nothing about contrast, motion or roles.
- Evidence:
  - Grounded 2026-10-24: @playwright/test ^1.61.1 in package.json; lockfile resolves 1.64.1 — Unite-Group repo on the Mini at 2bfd888ef, apps/web/package.json and pnpm-lock.yaml (2026-10-22)
  - Grounded 2026-10-24: absent from package.json: @axe-core/playwright, axe-core, lighthouse, @lhci/cli, web-vitals — Unite-Group repo on the Mini at 2bfd888ef, apps/web/package.json (2026-10-22)
  - Grounded 2026-10-24: cards and grow unit tests hold no contrast, reduced, axe or getByRole term; positive control: 66 expect( calls — git grep via ssh unite-mac-mini at 2bfd888ef (2026-10-24)
  - Grounded 2026-10-24: line 31: 'No new dependencies — use what's in the repo.' — Unite-Group repo on the Mini at 2bfd888ef, apps/web/CLAUDE.md (2026-08-14)
- Check: Procedure, not yet run: an e2e spec runs axe on /cards, /cards/order and /grow and fails on any serious issue; it must first go red on the live 3.60:1 button (watched failing: no, so not yet a control)
- Failure modes: Accessibility regressions ship silently; Drift from the approved treatment goes unseen
- Customer sees on failure: Defects like the 3.60:1 button stay live.
- Fix or owner: Phill: yes or no to adding @axe-core/playwright as a dev dependency (CLAUDE.md line 31 bars new ones); agent builds the spec after
- Depends on: Phill's decision on the dev dependency; depended by: L03-accessibility-target, L05 tests

### L03-accessibility-target: Accessibility target above the Awwwards developer median (P0, partial, customer path)

- Lives at: ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md lines 22 and 261; ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md section 9; no repo rule
- Purpose: A measurable bar so every visitor can use the site and it beats the reference sites on access.
- State: The developer accessibility median is 7.00 across seven sites; Heron scored 6.80. These are jury scores we cannot reproduce, so the target must become measured checks: AA contrast, keyboard, focus, target size, reduced motion. Not approved by Phill.
- Evidence:
  - Grounded 2026-10-24: developer accessibility median 7.00 across seven sites (ESR 6.40 to Cartier 8.00) — ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md lines 22 and 261 (2026-10-23)
  - Grounded 2026-10-24: Heron accessibility 6.80 and markup 6.60; reference contrast was judged by eye, not measured — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md (2026-10-24)
  - Grounded 2026-10-24: Deque says the AHRC affirmed WCAG 2.2 AA; a vendor reading, not verified — ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md line 215 (2026-10-23)
  - Grounded 2026-10-24: text needs at least 4.5:1; large text is at least 18 point, or 14 point bold — https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html (date not shown)
- Check: Procedure, not yet run: axe scan with no serious or critical issue, a keyboard walk of every control, and contrast_pair.py on every text pair, all on the approved treatment (watched failing: no, so not yet a control)
- Failure modes: Target stays a jury score nobody can test; Only automated checks run, so keyboard order is missed; Site claims WCAG compliance without a full audit
- Customer sees on failure: Keyboard and low-vision visitors cannot complete an order.
- Fix or owner: agent fix: turn the target into the measured list above; Phill: approve the numbers
- Depends on: L03-accessibility-check-harness; depended by: L03-live-card-contrast-defects, L03-focus-and-keyboard, L05 tests

### L03-approved-design-baseline: Approved design direction (the baseline for build) (P0, partial, customer path)

- Lives at: Not set. To be recorded in the vault and linked from the build spec
- Purpose: The one direction every page is built and checked against.
- State: No approval exists, and the repo and vault give five answers to 'what colour are we'.
- Evidence:
  - Grounded 2026-10-24: completion condition: Phill explicitly approves a direction — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md (2026-10-24)
  - Grounded 2026-10-24: item 12: Candy Red, green, teal, ember orange and green on cream; five answers to 'what colour are we' — ~/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 318 (2026-10-24)
- Check: Procedure, not yet run: a dated record of Phill's approval naming the treatment and accent exists in the vault and is linked from the build spec (watched failing: no, so not yet a control)
- Failure modes: Build starts on an unapproved look; Pages follow different palettes; Approval given from words, not renders
- Customer sees on failure: Pages that look like different companies.
- Fix or owner: Phill: approve one direction from the decision card; agent records it with the date
- Depends on: L03-design-decision-card; depended by: L03-public-light-token-set, L05 front-end build

### L03-blind-side-by-side: Blind side-by-side against the named reference (P0, partial, not on customer path)

- Lives at: Defined in ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 182 and doctrine 3.10; no receipt exists
- Purpose: Proves our page beats Heron, judged by a model that does not know which page is ours.
- State: Defined: a different vendor's model judges matched captures on four heads weighted 40/30/20/10. Never run. Until it passes, the page is a preview, not done.
- Evidence:
  - Grounded 2026-10-24: wins a blind side-by-side judged by a different vendor's model on the same four heads, weighted 40/30/20/10 — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 182 (2026-10-24)
  - Grounded 2026-10-24: every client-facing output is checked against a named reference before it ships — ~/2nd Brain/2nd Brain/Wiki/nexus-os.md (2026-10-24)
  - Grounded 2026-10-24: doctrine 3.10: below the bar it is a 'preview', never 'done' — ~/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md (2026-10-23)
- Check: Procedure, not yet run: matched 1440 and 390 captures of ours and Heron, labels stripped, sent to a different-vendor reviewer; the receipt keeps scores and image hashes (watched failing: no, so not yet a control)
- Failure modes: Same-vendor model judges our own work; Unmatched captures bias the result; No receipt kept
- Customer sees on failure: Nothing directly; an unproven page is called finished.
- Fix or owner: agent fix: run it on the approved treatment through the Codex or Cursor reviewer lane
- Depends on: L03-reference-bar-heron, L03-approved-design-baseline; depended by: L05 release of the home page, L10 governance (evidence rules)

### L03-colour-token-source-of-truth: Colour token source of truth (P0, partial, customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, CSS modules (per apps/web/CLAUDE.md:46), globals.css, .claude/data/design-tokens.json, and raw hex in the cards and grow pages
- Purpose: One home for colour values so every page and every agent uses the same ones.
- State: Split across five homes: deck CSS modules (red #ff3b5c), globals.css (green #16a34a), raw hex on /cards (#e55a2b, #b8431c) and green-700 on /grow, design-tokens.json (teal, marked Locked) and agent files (#00F5FF). None is a light public set.
- Evidence:
  - Grounded 2026-10-24: line 46: the CSS modules are the token source of truth — Unite-Group repo on the Mini at 2bfd888ef, apps/web/CLAUDE.md (2026-08-14)
  - Grounded 2026-10-24: globals.css:260 --unite-accent #16a34a; :300 --color-accent #16a34a — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/globals.css (2026-08-07)
  - Grounded 2026-10-24: raw hex in cards and grow: #e55a2b x11, #b8431c x5, #ff8a5c x3, plus #fbfaf6, #cf4b1f, #0b0d10 — git grep -h -o -E on the Mini at 2bfd888ef (2026-10-23)
  - Grounded 2026-10-24: design-tokens.json primary #0D9488 teal; VAULT-INDEX.md:232 marks it Locked — git grep via ssh unite-mac-mini at 2bfd888ef (2026-06-30)
- Check: ssh unite-mac-mini 'cd "/Volumes/Mini Mini 2T Storage/code/Unite-Group" && git rev-parse --short HEAD && git grep -h -o -E "#[0-9a-fA-F]{6}" -- apps/web/src/app/cards apps/web/src/app/grow' — pass when no hex prints (all colours from tokens) (watched failing: yes)
- Failure modes: Agents pick whichever file they read first; A colour change in one home misses the others; Public pages keep raw hex that no token governs
- Customer sees on failure: Different oranges and greens between /cards, /grow and the new home page.
- Fix or owner: agent fix: after Phill approves a direction, create one public token file and point CLAUDE.md, the agents and the pages at it; merge is Phill's
- Depends on: L03-approved-design-baseline, L03-accent-decision; depended by: L03-public-light-token-set, L03-public-page-family-coherence, L03-token-name-value-mismatch

### L03-design-discovery-package: Design discovery package (12 deliverables) (P0, partial, not on customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery (session scratchpad under /tmp)
- Purpose: Holds the brief, IA, pipeline research and the three treatments so Phill can inspect realistic designs before any build.
- State: At 01:00 on 24/10/2026 it holds BRIEF.md and ia/ (sitemap-and-wireframe.md, pipeline-and-acceptance.md) only. No project/, preview/, notes/, shots/ or support.js yet.
- Evidence:
  - Grounded 2026-10-24: folder holds BRIEF.md (00:30) and ia/ with two files (00:44, 00:45), nothing else — ls -laR /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery (2026-10-24)
  - Grounded 2026-10-24: section 12 lists twelve deliverables; completion condition: Phill explicitly approves a direction — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md (2026-10-24)
  - lead: /tmp is cleared on restart, so the package can vanish before it is copied (memory note, not re-checked today)
- Check: ls -R /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery — pass when project/, preview/ and notes/ hold files for A, B and C (watched failing: yes)
- Failure modes: Package lost on a reboot before it reaches a durable home; Treatments never rendered, so Phill approves from words; Deliverables drift from the spec's twelve
- Customer sees on failure: Nothing directly; the build starts without an approved look, or waits.
- Fix or owner: agent fix: finish the treatments and copy the package to a durable home (vault or a repo branch) before any restart
- Depends on: L03-founder-light-direction, L03-story-and-buyer; depended by: L03-treatment-judging, L03-design-decision-card, L03-mobile-plan

### L03-founder-light-direction: Founder creative direction of 24/10/2026 (light mode, one engineered 3D hero) (P0, partial, customer path)

- Lives at: ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md
- Purpose: Sets the look and order of work for the public site: white ground, one engineered dimensional hero, restrained accents, three treatments approved before any build.
- State: Captured as a v0.1 paste and recorded as founder direction for the look. It supersedes the dark-deck advice for the public site. Not yet turned into tokens, treatments or an approved direction.
- Evidence:
  - Grounded 2026-10-24: light mode, one engineered 3D hero, four dimensions, three treatments approved before build; supersedes the dark-deck advice — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md line 147 (2026-10-24)
  - Grounded 2026-10-24: white backgrounds, one dimensional hero, blue, cyan and restrained violet as candidate accents — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md section 2 (2026-10-24)
  - Grounded 2026-10-24: do not claim literal 4D spatial mathematics without implementing and demonstrating it — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md line 40 (2026-10-24)
  - Grounded 2026-10-24: human approval required for architecture freeze, implementation and publication — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md line 15 (2026-10-24)
- Check: Procedure, not yet run: open spec sections 2, 5, 8 and 9 beside each treatment render at 1440 and 390 and mark every rule met or not met with the screenshot path (watched failing: no, so not yet a control)
- Failure modes: Builders follow the older dark-deck pages instead of this spec; An accent is picked from the candidate list without checking contrast on white; Hero copy implies literal 4D or that all four layers already run
- Customer sees on failure: A dark or off-direction page, or a claim the business cannot back.
- Fix or owner: agent fix: carry each spec rule into the treatment notes and the acceptance list; Phill: approve one direction
- Depends on: L03-nexa-reference-image, L01 business truth (14 candidate products); depended by: L03-treatment-a-minimal-engineering, L03-treatment-b-architectural-intelligence, L03-treatment-c-dimensional-product-system, L03-public-light-token-set

### L03-hero-3d-structure: The 3D hero: one engineered CAD-style structure (P0, partial, customer path)

- Lives at: Planned: position 1 in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md; no model file in the repo
- Purpose: The one dimensional image that carries the story at first view (spec section 5).
- State: Described, not built. The repo holds no .glb, .gltf, .blend, .usdz, .splat, .sog, .riv or .lottie file and no /hero/ path.
- Evidence:
  - Grounded 2026-10-24: no .glb, .gltf, .blend, .usdz, .splat, .sog, .riv, .lottie or /hero/ path; positive control: 10 .woff2 matched — git ls-files on the Mini at 2bfd888ef (2026-10-23)
  - Grounded 2026-10-24: one dimensional hero; hero behaviours in section 5; market the products, not the tools — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md sections 2, 5 and 7 (2026-10-24)
- Check: Procedure, not yet run: render the hero at 1440 and 390, look at it, and compare it blind against Heron's hero; below the bar it is labelled a preview (doctrine 3.10) (watched failing: no, so not yet a control)
- Failure modes: Hero is decoration with no story; Structure implies products that have not shipped; Model-made text or logos appear inside the render
- Customer sees on failure: A pretty but empty opener, or a claim the business cannot back.
- Fix or owner: agent fix: model it once the pipeline is approved
- Depends on: L03-story-and-buyer, L03-hero-pipeline-decision, L03-brand-mark, L03-four-dimensions-model; depended by: L03-hero-assets-and-poster, L03-hero-composition-clearance

### L03-hero-assets-and-poster: Hero files: frames, video, poster and fallback (P0, partial, customer path)

- Lives at: Planned under apps/web/public; none exist. Nearest pattern: apps/web/public/cards/media
- Purpose: The files the page loads for the hero, including a still poster for first paint and for reduced motion.
- State: None exist for the hero. The cards media shows the pattern: 23 files, 13,426,830 B; u-reveal mp4 1,032,845 B with a 136,512 B poster and a 61,762 B 9x16 poster; tiles use preload none and playsInline.
- Evidence:
  - Grounded 2026-10-24: public/cards/media holds 23 files, 13,426,830 B; u-reveal mp4 1,032,845 B; poster.jpg 136,512 B — git ls-tree -l on the Mini at 2bfd888ef (2026-10-23)
  - Grounded 2026-10-24: edition tiles use preload none, playsInline and an aria-label — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/cards/edition-tile.tsx (2026-10-23)
- Check: Procedure, not yet run: every hero file exists, the poster is the LCP element on first load, and video or frames load only after it (watched failing: no, so not yet a control)
- Failure modes: Hero video becomes the LCP element and slows first paint; No poster, so reduced-motion visitors see nothing; Generated frames carry no AI label
- Customer sees on failure: A blank or slow hero.
- Fix or owner: agent fix: make the poster first, then the frames, under the approved pipeline
- Depends on: L03-hero-pipeline-decision, L03-hero-render-toolchain, L03-hero-3d-structure; depended by: L03-hero-weight-budget, L03-reduced-motion-and-fallbacks

### L03-hero-composition-clearance: Hero layout: text kept clear of the structure (P0, partial, customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md position 1
- Purpose: Keeps the headline and button readable at every width.
- State: Rule written: the structure is never placed over the text. Not tested on any render.
- Evidence:
  - Grounded 2026-10-24: structure never placed over the text; primary CTA 'See the living card' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md (2026-10-24)
- Check: Procedure, not yet run: at 1440, 1024, 768 and 390 the H1 and CTA boxes do not overlap the hero canvas (Playwright boundingBox) (watched failing: no, so not yet a control)
- Failure modes: Text over a busy 3D frame fails contrast; Mobile crop pushes the button below the fold
- Customer sees on failure: An unreadable headline or a hidden button on a phone.
- Fix or owner: agent fix: build the Playwright overlap check with the hero
- Depends on: L03-hero-3d-structure, L03-mobile-plan; depended by: L03-accessibility-target

### L03-hero-pipeline-decision: Hero pipeline choice (P0, partial, customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md
- Purpose: Decides how the hero is made and shipped, which sets weight, quality and fallback.
- State: Options: Blender pre-render scrubbed by scroll, real-time three.js or R3F, CSS and SVG only, or hybrid. Recommended: hybrid with CSS and SVG as the shipped fallback; a turntable arc replaces free rotation. Six decisions await Phill.
- Evidence:
  - Grounded 2026-10-24: recommends hybrid (d) with (c) as fallback; everything except free rotation, which becomes a turntable arc — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md (2026-10-24)
  - Grounded 2026-10-24: gzip sizes: three 184,898 B; R3F 57,674 B; Draco wasm 192,420 B — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md (2026-10-24)
  - Grounded 2026-10-24: open: approve the pipeline, free rotation, render machine, Artlist and Higgsfield, the numbers, a Reduce motion toggle — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md (2026-10-24)
  - Grounded 2026-10-24: Heron budget (121 KB JS, LCP under 1 s) is in tension with a real-time 3D hero — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md line 147 (2026-10-24)
- Check: Procedure, not yet run: Phill's dated answers to the six open decisions are written into the pipeline file (watched failing: no, so not yet a control)
- Failure modes: Real-time 3D chosen and blows the weight budget; Paid generation used without his yes; Free rotation promised and not delivered
- Customer sees on failure: A slow first view on a phone, or a hero that differs from what was shown.
- Fix or owner: Phill: approve hybrid (d) and say whether free rotation is needed; any paid render tool (Artlist, Higgsfield) needs his yes
- Depends on: L03-hero-render-toolchain; depended by: L03-hero-3d-structure, L03-hero-weight-budget, L03-motion-system

### L03-hero-weight-budget: Hero weight and speed budget (P0, partial, customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md acceptance targets; nextjs.md:69
- Purpose: Keeps the hero from wrecking load speed against the named bar.
- State: Heron loads 1,320 KB with 121 KB JS, LCP 968 ms (1,272 ms on another run), CLS 0.024. Repo rule: First Load JS under 250 KB. 18 targets are proposed, not approved. three plus Draco wasm alone is about 377 KB gzip.
- Evidence:
  - Grounded 2026-10-24: Heron at 1440, first load: LCP 968 ms, CLS 0.024, 1,320 KB, 121 KB JS — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 45 (2026-10-24)
  - Grounded 2026-10-24: 2.5 s, 0.1 and 200 ms are web.dev 'good' thresholds; INP needs field data — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 184 (2026-10-24)
  - Grounded 2026-10-24: First Load JS < 250KB — Unite-Group repo on the Mini at 2bfd888ef, apps/web/.claude/rules/frontend/nextjs.md:69 (2026-06-30)
  - Grounded 2026-10-24: 18 acceptance targets proposed; 'the numbers' is an open decision — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md (2026-10-24)
  - Grounded 2026-10-24: every page meets measured targets that Phill approved — ~/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md section 3 (2026-10-24)
- Check: Procedure, not yet run: Playwright or Lighthouse at 390 and 1440, three runs, median LCP, CLS and transfer size against the approved numbers, with Heron re-measured the same day (watched failing: no, so not yet a control)
- Failure modes: three plus Draco adds about 377 KB gzip; Hero video pushes mobile LCP past 2.5 s; Late-loading hero shifts the layout
- Customer sees on failure: A slow first view on a phone, so visitors leave before the offer loads.
- Fix or owner: Phill: approve the numbers; agent fix: build the budget check into the e2e suite
- Depends on: L03-hero-pipeline-decision, L03-hero-assets-and-poster; depended by: L05 performance budgets

### L03-live-card-contrast-defects: Live contrast failures on the card pages (P0, known, customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/cards/page.tsx:52, cards/order/enquiry-form.tsx:128, cards/edition-tile.tsx:79; live https://unite-group.in/cards and /cards/order
- Purpose: The buttons and the AI label a buyer relies on must be readable.
- State: Primary buttons are white 15 px semibold on #e55a2b at 3.60:1 (hover #cf4b1f 4.49:1); that is not large text, so both fail 4.5:1. The 11 px AI label is stone-500 on #0b0d10 at 4.05:1 and also fails. Pay buttons on #b8431c pass at 5.44:1.
- Evidence:
  - Grounded 2026-10-24: live /cards serves bg-[#e55a2b] px-7 text-[15px] font-semibold text-white hover:bg-[#cf4b1f] — curl -s https://unite-group.in/cards (2026-10-24)
  - Grounded 2026-10-24: the AI label class text-[11px] tracking-[0.06em] text-stone-500 appears 11 times; stone-500 is oklch(55.3% .013 58.071) — curl of /cards and live CSS 68778e10cdbdb4de.css (2026-10-24)
  - Grounded 2026-10-24: white on #e55a2b FAIL 3.60; on #cf4b1f FAIL 4.49; on #b8431c PASS 5.44; stone-500 on #0b0d10 FAIL 4.05 (to 1) — python3 -I contrast_pair.py (session scratchpad l03-scripts) (2026-10-24)
  - Grounded 2026-10-24: text needs at least 4.5:1; large text is at least 18 point, or 14 point bold — https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html (date not shown)
- Check: curl -s https://unite-group.in/cards | /usr/bin/grep -c 'bg-\[#e55a2b\] px-7' above 0 means the button is live; then python3 -I /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/l03-scripts/contrast_pair.py ffffff e55a2b exits 1 while it fails (watched failing: yes)
- Failure modes: Low-vision buyers miss the main button; The AI label, which the labelling rule depends on, is hard to read; Hover state also fails at 4.49:1
- Customer sees on failure: A faint orange button and a barely readable AI label on the page that takes their money.
- Fix or owner: agent fix: set the button background to #b8431c (5.44:1) or darker and the label to stone-400 (7.51:1) in one PR; merge and production deploy are Phill's
- Depends on: L03-accent-decision; depended by: L06 funnel (card order path), L04 content (labels on generated media)

### L03-public-light-token-set: Public light-mode token set (colour, type, space, radius, motion) (P0, unknown, customer path)

- Lives at: Not found in the repo or the vault. Planned as DTCG tokens built to CSS (frontier harness sketch)
- Purpose: The one token file the public light site is built from.
- State: Does not exist. The deck's Daylight register is a light theme inside the founder command centre, not a public set, and the vault design system is dark only.
- Evidence:
  - Grounded 2026-10-24: tokens as DTCG JSON built to CSS custom properties; PRODUCT.md and DESIGN.md per client — ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md line 312 (2026-10-23)
  - Grounded 2026-10-24: Daylight register: canvas #f5f6f8, text #09090b, --deck-cyan #c2410c, in the founder command centre — Unite-Group repo on the Mini at 2bfd888ef, command-deck.module.css:571-583 (2026-09-27)
  - Grounded 2026-10-24: Gun Metal, dark only; no light register — ~/2nd Brain/2nd Brain/Wiki/nexus-design-system.md (2026-05-10)
- Check: Procedure, not yet run: the token file exists, every public page imports it, and the raw-hex git grep over public page folders prints nothing (watched failing: no, so not yet a control)
- Failure modes: Light site built on dark-deck tokens; Each page invents its own values; Client sites copy our values by hand
- Customer sees on failure: An inconsistent or dark page instead of the approved light look.
- Fix or owner: agent fix: write the set from the approved treatment as one file under apps/web; merge is Phill's
- Depends on: L03-approved-design-baseline, L03-accent-decision, L03-type-system; depended by: L05 front-end build, L03-client-site-design-kit, L03-public-page-family-coherence

### L03-reduced-motion-and-fallbacks: Reduced motion, pause control and poster fallback (P0, partial, customer path)

- Lives at: Live /cards, /cards/order, /grow and CSS 68778e10cdbdb4de.css; Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/globals.css; the planned hero
- Purpose: Visitors who turn motion off, or whose device cannot play it, still get a complete, calm page.
- State: The live pages and their CSS hold no prefers-reduced-motion or motion-reduce rule, and globals.css has none. The deck CSS has one block (line 558). A poster and a Reduce motion toggle are open decisions in the pipeline plan.
- Evidence:
  - Grounded 2026-10-24: 0 prefers-reduced-motion or motion-reduce matches in the live /cards HTML — curl -s https://unite-group.in/cards | /usr/bin/grep -c (2026-10-24)
  - Grounded 2026-10-24: 0 matches in saved live cards, order and grow HTML and CSS 68778e10cdbdb4de.css — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/l03-live (2026-10-24)
  - Grounded 2026-10-24: globals.css has no prefers-reduced-motion rule — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/globals.css (2026-08-07)
  - Grounded 2026-10-24: open decision: a Reduce motion toggle; hybrid plan keeps a CSS and SVG fallback — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md (2026-10-24)
- Check: curl -s https://unite-group.in/cards | /usr/bin/grep -c -e prefers-reduced-motion -e motion-reduce — pass when above 0 (on 24/10/2026 it printed 0) (watched failing: yes)
- Failure modes: Video and hero animate with no way to stop them; Motion-sensitive visitors feel unwell; Hero shows an empty box when video or WebGL fails
- Customer sees on failure: Motion that cannot be stopped, or an empty hero on a weak device.
- Fix or owner: agent fix: add prefers-reduced-motion rules and a poster to every animated element; merge is Phill's
- Depends on: L03-motion-system, L03-hero-assets-and-poster; depended by: L03-accessibility-target

### L03-repo-design-agents-retired-dark-system: Repo agents that enforce the retired dark cyan system (P0, known, not on customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/.claude/agents/ (frontend-designer, design-reviewer, frontend-specialist, senior-fullstack, standards) and .claude/data/design-tokens.json
- Purpose: The agents that design, build and review UI in apps/web, and the token file they treat as truth.
- State: Five agents prescribe #00F5FF cyan. frontend-designer bans any background lighter than #111111, bans Inter and styles focus with outline-none. design-reviewer says design-tokens.json (teal, Locked) is always correct. All of this blocks a light page.
- Evidence:
  - Grounded 2026-10-24: frontend-designer:60 'No background lighter than #111111'; :50 accent #00F5FF; :87 focus:outline-none — git grep via ssh unite-mac-mini at 2bfd888ef (2026-06-12)
  - Grounded 2026-10-24: #00F5FF also at design-reviewer:44 and :54, frontend-specialist:48, senior-fullstack:145, standards:89 — git grep via ssh unite-mac-mini at 2bfd888ef (2026-10-24)
  - Grounded 2026-10-24: design-reviewer:121 says design-tokens.json is always correct; VAULT-INDEX.md:232 marks it Locked — git grep via ssh unite-mac-mini at 2bfd888ef (2026-06-30)
  - Grounded 2026-10-24: #00f5ff on white is 1.35:1 — python3 -I contrast_pair.py (session scratchpad l03-scripts) (2026-10-24)
- Check: ssh unite-mac-mini 'cd "/Volumes/Mini Mini 2T Storage/code/Unite-Group" && git rev-parse --short HEAD && git grep -n -e 00F5FF -e "lighter than" -- apps/web/.claude/agents' — pass when no line prints (watched failing: yes)
- Failure modes: frontend-designer darkens or refuses a white-background page; design-reviewer fails a correct light design for not using #00F5FF; Focus rings removed by outline-none
- Customer sees on failure: A dark cyan page instead of the approved light look, or a build stalled by false review failures.
- Fix or owner: agent fix: rewrite or retire the five agents and the tokens file so they point at the approved public token set; merge is Phill's
- Depends on: L03-approved-design-baseline; depended by: L03-treatment-judging, L05 front-end build, L03-client-site-design-kit

### L03-story-and-buyer: Site story and named buyer (P0, partial, customer path)

- Lives at: ~/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md sections 3 and 7; no story chosen for the 24/10 light direction
- Purpose: Gives the page one idea and one buyer so every position, the 3D hero and the copy serve one point (doctrine 3.1, story first).
- State: Three buyers are named, largely inferred. Three concepts exist (Tenant zero, Four seconds, Not mentioned) with Concept 1 recommended as the spine, but there is no blind critic pick and no Phill approval. They predate the 24/10 light direction.
- Evidence:
  - Grounded 2026-10-24: three buyers named, largely inferred: the tradie with a card in the ute, the local business owner, the restoration firm owner — ~/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 3 (2026-10-24)
  - Grounded 2026-10-24: concepts Tenant zero, Four seconds, Not mentioned; Concept 1 recommended as the spine, pending Phill — ~/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 7 (2026-10-24)
  - Grounded 2026-10-24: doctrine 3.2: write three story concepts and let a blind critic pick one — ~/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md (2026-10-23)
  - Grounded 2026-10-24: proposed hero H1 'Marketing done for you, so your business gets found and chosen.' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md (2026-10-24)
- Check: Procedure, not yet run: three concepts written for the light direction, a different-vendor critic picks one blind, Phill approves; pick and approval stored with dates (watched failing: no, so not yet a control)
- Failure modes: Page assembled from assets with no single idea, so positions pull in different directions; Story picked by the builder rather than a blind critic; Buyer stays inferred, so the copy speaks to nobody in their own words
- Customer sees on failure: A page that lists services with no reason to care, so a tradie leaves within seconds.
- Fix or owner: agent fix: rerun three concepts against the 24/10 light direction and have a different-vendor critic pick blind; Phill: approve the story
- Depends on: L01 business truth (what we sell), L02 audience and search (who buys); depended by: L03-hero-3d-structure, L03-treatment-judging, L04 content (words in every position)

### L03-treatment-judging: Treatment judging and blind pick (P0, partial, not on customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md section 4; doctrine 3.2 and 3.10
- Purpose: Scores A, B and C on real renders and picks a front-runner without builder bias.
- State: Rules written: Playwright renders at 1440 and 390, or scores are capped at 5; one blind comparison sentence against Heron. No render, score or critic verdict exists.
- Evidence:
  - Grounded 2026-10-24: render at 1440 and 390 in Playwright, else scores capped at 5; one blind comparison sentence against Heron — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md section 4 (2026-10-24)
  - Grounded 2026-10-24: Story row: wins a blind side-by-side judged by a different vendor's model, weighted 40/30/20/10 — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 182 (2026-10-24)
- Check: Procedure, not yet run: each treatment's score file cites its 1440 and 390 screenshot paths and a different-vendor critic verdict; a score without both is void (watched failing: no, so not yet a control)
- Failure modes: Builder scores its own work; Scores come from reading code, not renders; Same-vendor model used as the blind critic
- Customer sees on failure: Nothing directly; a weaker direction ships.
- Fix or owner: agent fix: run the renders and send them to a different-vendor reviewer lane (Codex or Cursor, per nexus-os)
- Depends on: L03-treatment-a-minimal-engineering, L03-treatment-b-architectural-intelligence, L03-treatment-c-dimensional-product-system, L03-reference-bar-heron; depended by: L03-design-decision-card, L03-approved-design-baseline

### L03-ai-default-look-risk: Risk of the AI-default look (P1, partial, customer path)

- Lives at: Treatments in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery; live /cards; repo rules
- Purpose: Keeps the site from looking machine-made (doctrine 3.15, kill AI slop).
- State: Named tells: purple-to-blue gradient, Inter everywhere, three cards in a row, near-black with one bright accent. Live /cards already shows two (a mono caps kicker over headings and a three-up STEP row); the brief's skeleton defaults to Inter and #1d4ed8.
- Evidence:
  - Grounded 2026-10-24: tells: purple-to-blue gradient, Inter everywhere, three rounded cards in a row; /cards already shows two tells — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md lines 266-273 (2026-10-24)
  - Grounded 2026-10-24: frontend-design traits: near-black background with a single bright acid-green or vermilion accent — ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md line 301 (2026-10-23)
  - Grounded 2026-10-24: the Nexus deck palette overlaps that cluster: near-black canvas, one red accent, a mono face — ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md line 304 (2026-10-23)
  - Grounded 2026-10-24: artboard skeleton defaults: accent #1d4ed8, hover #1e40af, font 'Inter' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: All three treatments converge on the same AI-default look; The dark one-accent deck look is copied to the public site; Skeleton defaults left in place
- Customer sees on failure: A site that looks like every other AI-built page, which undercuts the agency's craft claim.
- Fix or owner: agent fix: test Impeccable's 62 detectors read-only on the renders and add a blind 'does this look AI-made?' question to judging
- Depends on: L03-treatment-judging; depended by: L03-approved-design-baseline

### L03-brand-mark: Brand mark: the cracked copper U (P1, partial, customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/public/logos/unite-group-nexus-emblem-256.png; src/app/icon.png, apple-icon.png, opengraph-image.png, twitter-image.png (#1218)
- Purpose: The real logo the page composites in; doctrine 3.14 bars model-made logos.
- State: A 256 px raster only: a cracked, glowing copper U with sparks on a dark navy square. No vector, no transparent or light-ground version, no standalone U of 112 px or more. The ground-truth page still calls the logo a cyan lattice, which is stale.
- Evidence:
  - Grounded 2026-10-24: emblem-256.png is 81,342 bytes; icon and social images 332,257 bytes each, added in #1218 — git ls-tree -l on the Mini at 2bfd888ef (2026-10-23)
  - Grounded 2026-10-24: alt text: 'glowing orange U emblem on dark navy' — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/opengraph-image.alt.txt (2026-10-23)
  - Grounded 2026-10-24: viewed: cracked copper U with sparks on a dark navy square — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/l03-live/emblem-256-at-2bfd888ef.png (2026-10-23)
  - Grounded 2026-10-24: open question 13: no standalone cracked-U file of at least 112 px — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md (2026-10-24)
  - Grounded 2026-10-24: calls public/logos/unite-group-nexus-logo.png a cyan lattice; that file changed in #1217 — ~/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 253 (2026-10-24)
- Check: Procedure, not yet run: a vector or 2x raster mark on a transparent or light ground is in the repo and renders crisp at 112 px on white in the treatment screenshots (watched failing: no, so not yet a control)
- Failure modes: Dark navy square pasted onto a white page; Mark upscaled past 256 px and blurs; A model redraws the logo
- Customer sees on failure: A blurry or boxed logo that looks unprofessional.
- Fix or owner: Phill: supply the master or vector logo, or approve a light-ground lockup cut from the real file (doctrine 3.14 bars model-made logos)
- Depends on: Phill (master logo file); depended by: L03-accent-decision, L03-hero-3d-structure, L03-treatment-a-minimal-engineering, L03-treatment-b-architectural-intelligence, L03-treatment-c-dimensional-product-system

### L03-claude-md-design-line: apps/web/CLAUDE.md design line (P1, known, not on customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/CLAUDE.md lines 31, 45 and 46 (last changed 1b1ab744a, 14/08/2026)
- Purpose: Tells every agent working in apps/web which palette, stack and dependency rules to follow.
- State: Line 46 says Gun Metal with green #2dbb57 signals and a paper/indigo Daylight register, but the deck CSS now uses red and orange. Line 45 lists Tailwind CSS. #2dbb57 still appears in 12 files under apps/web/src.
- Evidence:
  - Grounded 2026-10-24: line 46: Gun Metal #0e1014 with green #2dbb57 signals, opt-in Daylight paper/indigo register — Unite-Group repo on the Mini at 2bfd888ef, apps/web/CLAUDE.md (2026-08-14)
  - Grounded 2026-10-24: git grep -c 2dbb57 printed apps/web/CLAUDE.md:1; 12 files under apps/web/src hold 2dbb57 — git grep via ssh unite-mac-mini at 2bfd888ef (2026-10-24)
  - Grounded 2026-10-24: line 31: 'No new dependencies — use what's in the repo.' — Unite-Group repo on the Mini at 2bfd888ef, apps/web/CLAUDE.md (2026-08-14)
- Check: ssh unite-mac-mini 'cd "/Volumes/Mini Mini 2T Storage/code/Unite-Group" && git rev-parse --short HEAD && git grep -c 2dbb57 -- apps/web/CLAUDE.md' — pass when no count line prints (watched failing: yes)
- Failure modes: Agents build with green #2dbb57 because CLAUDE.md says so; Agents trust CLAUDE.md over the CSS and bring back a retired colour
- Customer sees on failure: Off-palette green on new pages.
- Fix or owner: agent fix: rewrite line 46 to point at the approved public token file and the current deck values; merge is Phill's
- Depends on: L03-colour-token-source-of-truth; depended by: every agent session in apps/web, L05 front-end build

### L03-client-site-design-kit: Design kit for client websites (new site and update purchases) (P1, unknown, customer path)

- Lives at: Not found. Planned in ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md lines 306-317
- Purpose: Lets the system design a customer's new or updated site to the same standard (charter purchases 1 and 2).
- State: Does not exist: no client token template, no per-client DESIGN.md or PRODUCT.md, no CSS Modules component kit.
- Evidence:
  - Grounded 2026-10-24: CSS Modules component kit (hero, proof, services, gallery, reviews, FAQ, contact, footer): house kit to be built — ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md line 313 (2026-10-23)
  - Grounded 2026-10-24: purchases: a new website, an update to an existing website, and our own storefront — ~/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md section 0 (2026-10-24)
  - Grounded 2026-10-24: if a step is unknown, the purchase is not offered yet; it is shown as coming — ~/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md section 0 (2026-10-24)
  - Grounded 2026-10-24: DESIGN.md spec version is alpha; Impeccable has 62 detector rules, untested here — ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md lines 295-296 and 373 (2026-10-23)
- Check: Procedure, not yet run: a sample client folder builds from the kit to a page that passes the same contrast, motion and blind-reference checks (watched failing: no, so not yet a control)
- Failure modes: Each client site is designed from scratch, slow and uneven; Client sites inherit our tokens or the AI-default look; Website purchases sold before the kit exists
- Customer sees on failure: A paying client waits, or gets a generic template site.
- Fix or owner: agent fix: build the kit after our own direction is approved; keep website purchases shown as coming until it exists (charter section 0)
- Depends on: L03-public-light-token-set, L03-accessibility-check-harness, L03-repo-design-agents-retired-dark-system; depended by: L06 funnel (website purchases), L08 client management (delivery)

### L03-design-decision-card: Design decision card for Phill (P1, unknown, not on customer path)

- Lives at: Not found. Named in ~/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md build order item 4
- Purpose: One page Phill reads to approve one direction: three renders, one recommendation, the trade-offs.
- State: Missing. No decision card file exists in the session scratchpad.
- Evidence:
  - Grounded 2026-10-24: build order item 4: the design canvas and the decision card for Phill — ~/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md section 6 (2026-10-24)
  - Grounded 2026-10-24: no decision card file found at maxdepth 3 in the session scratchpad — find /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad -maxdepth 3 (2026-10-24)
- Check: Procedure, not yet run: the card shows A, B and C renders at 1440 and 390, one recommendation, and Phill's dated answer (watched failing: no, so not yet a control)
- Failure modes: Phill gets a long report instead of one card; Card shows concepts without real renders
- Customer sees on failure: Nothing directly; the build waits on an approval that was never asked for clearly.
- Fix or owner: agent fix: build the card after judging and publish it privately for Phill
- Depends on: L03-treatment-judging; depended by: L03-approved-design-baseline

### L03-focus-and-keyboard: Focus outlines and keyboard use (P1, partial, customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/globals.css:427-429; cards/edition-tile.tsx (outline #e55a2b); no keyboard test for public pages
- Purpose: Keyboard visitors can see where they are and reach every control.
- State: A global :focus-visible outline exists: 2 px solid #16a34a, offset 2 px. It passes 3:1 as non-text on white (3.30), cream (3.16) and near-black (5.90). Card tiles use an #e55a2b outline (5.40 on #0b0d10). No keyboard walk has run on the public pages.
- Evidence:
  - Grounded 2026-10-24: :focus-visible { outline: 2px solid #16a34a; outline-offset: 2px; } — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/globals.css:427-429 (2026-08-07)
  - Grounded 2026-10-24: #16a34a 3.30 on white, 3.16 on #fbfaf6, 5.90 on #0b0d10; #e55a2b 5.40 on #0b0d10 (to 1, need 3) — python3 -I contrast_pair.py (session scratchpad l03-scripts) (2026-10-24)
  - Grounded 2026-10-24: non-text needs a contrast ratio of at least 3:1 against adjacent colours — https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html (date not shown)
  - Grounded 2026-10-24: 32 e2e files; none covers /cards, /grow, privacy or terms (positive control: 'founder' matches) — Unite-Group repo on the Mini at 2bfd888ef, apps/web/e2e (date not shown)
- Check: Procedure, not yet run: Playwright tabs through /cards, /cards/order and /grow; every control shows a 3:1 outline and the order follows the page (watched failing: no, so not yet a control)
- Failure modes: Green outline clashes with the chosen accent; Focus hidden under a sticky header; Video tiles not reachable by keyboard
- Customer sees on failure: Keyboard users get lost or cannot place an order.
- Fix or owner: agent fix: write the keyboard e2e spec for the public pages
- Depends on: L03-public-light-token-set, L03-accent-decision; depended by: L03-accessibility-target

### L03-four-dimensions-model: Four dimensions: Visibility, Experience, Conversion, Intelligence (P1, partial, customer path)

- Lives at: ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md lines 40 and 67-70; not yet mapped on any page
- Purpose: Groups the offer into four layers the hero and sections can show, without claiming literal 4D.
- State: Defined: Visibility (search, AI answers, local), Experience (sites, content, updates), Conversion (CRM, leads, automation), Intelligence (analytics, agents). The 14 products are candidates until Phill confirms; only living cards are a shipped paid offer.
- Evidence:
  - Grounded 2026-10-24: Visibility: SEO, AEO, GEO, local and AI-assisted discovery; Experience, Conversion and Intelligence at lines 68-70 — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md lines 67-70 (2026-10-24)
  - Grounded 2026-10-24: 14-item catalogue; treat these as catalogue candidates until the business owner confirms commercial availability — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md lines 44-61 (2026-10-24)
  - Grounded 2026-10-24: living cards are the one offer shown end to end: $249 ready-made, $449 made-for-you — ~/2nd Brain/2nd Brain/Wiki/customer-capability-inventory-2026-10-23.md line 15 (2026-10-24)
  - Grounded 2026-10-24: doctrine 4.12: advertise only what has shipped and works — ~/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md (2026-10-23)
- Check: Procedure, not yet run: for each dimension shown, name the shipped product behind it with a live URL; any dimension without one is labelled coming (watched failing: no, so not yet a control)
- Failure modes: Hero implies all four layers run today; A dimension is sold with no product behind it; Copy drifts into literal 4D claims
- Customer sees on failure: Promises the business cannot yet keep, which breaks trust at the first sale.
- Fix or owner: agent fix: map each dimension to shipped products and label the rest as coming; Phill: confirm which products are commercially available
- Depends on: L01 business truth (14 candidate products); depended by: L03-hero-3d-structure, L04 content

### L03-global-scientific-luxury-skill: Global scientific-luxury skill that fires on design work (P1, known, not on customer path)

- Lives at: ~/.claude/skills/scientific-luxury/SKILL.md on the MacBook (file dated 11/10/2026) and on the Mini; the PC was not checked
- Purpose: A design-enforcement skill any Claude session can load.
- State: Its description says it triggers on 'design', 'UI', 'component', 'styling' or when creating React components, and enforces OLED black backgrounds and spectral colours. A light public build that loads it is pushed back to dark.
- Evidence:
  - Grounded 2026-10-24: triggers on design, UI, component, styling; enforces OLED black backgrounds, spectral colours — /Users/phillmcgurk/.claude/skills/scientific-luxury/SKILL.md (2026-10-11)
  - Grounded 2026-10-24: the same trigger line is on the Mini (grep count 1) — ssh unite-mac-mini head -4 ~/.claude/skills/scientific-luxury/SKILL.md (2026-10-24)
- Check: head -4 ~/.claude/skills/scientific-luxury/SKILL.md | /usr/bin/grep -c 'Triggers on "design"' — pass when it prints 0 (trigger narrowed to cockpit work) (watched failing: yes)
- Failure modes: A website session loads it on the word 'design' and darkens the build; It silently contradicts the 24/10 light direction
- Customer sees on failure: A dark page instead of the approved light look.
- Fix or owner: agent fix: narrow the trigger to founder-cockpit work in a skills-library change; a push to that main is a merge, so Phill approves it
- Depends on: L03-approved-design-baseline; depended by: every agent session doing website design

### L03-hero-render-toolchain: Hero render tools on the running machine (P1, partial, not on customer path)

- Lives at: Mac Mini: /Applications/Blender.app (5.2.2), ffmpeg and cwebp in /opt/homebrew/bin. MacBook: none
- Purpose: The tools that turn the model into frames, video and stills.
- State: Installed on the Mini only and not yet run (read-only rule). The MacBook has no Blender, ffmpeg or cwebp. Doctrine 3.11 requires a tool check on the exact machine before the job.
- Evidence:
  - Grounded 2026-10-24: Blender 5.2.2 at /Applications/Blender.app; ffmpeg and cwebp in /opt/homebrew/bin — ssh unite-mac-mini ls and Info.plist read (2026-10-24)
  - Grounded 2026-10-24: no Blender, ffmpeg or cwebp on the MacBook (macOS 26.6.2, Apple M5) — command -v and ls /Applications on the MacBook (2026-10-24)
  - Grounded 2026-10-24: doctrine 3.11: check the tools on the exact surface before a creative job — ~/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md (2026-10-23)
- Check: ssh unite-mac-mini '/Applications/Blender.app/Contents/MacOS/Blender -b --version' prints 5.2.2, then one test frame renders headless (watched failing: no, so not yet a control)
- Failure modes: Blender installed but fails headless over ssh; Mini busy or asleep at render time; Nothing can render on the MacBook
- Customer sees on failure: Nothing directly; the hero is late or falls back to the CSS version.
- Fix or owner: agent fix: run the headless version check and one test frame in a task that allows it
- Depends on: Mac Mini availability; depended by: L03-hero-pipeline-decision, L03-hero-assets-and-poster

### L03-mobile-plan: Mobile design plan (390 px first) (P1, partial, customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (Mobile artboards) and the ia/ folder beside it
- Purpose: Every treatment must work at 390 px, where the judging renders and the speed targets are taken.
- State: Mobile artboards and 390 px renders are required for every treatment, with 44 px tap targets. None exist yet. Heron at 390 on a second load: 224 ms and 1,232 KB; a cold mobile figure was not measured.
- Evidence:
  - Grounded 2026-10-24: each treatment needs a <T>-Mobile.dc.html artboard; rules include 44 px targets — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (2026-10-24)
  - Grounded 2026-10-24: the 224 ms Heron mobile figure is a second load with warm connections; cold mobile not measured — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 379 (2026-10-24)
- Check: Procedure, not yet run: Playwright at 390x844 shows no horizontal scroll, the CTA above the fold and targets of 44 px or more; then a real phone (watched failing: no, so not yet a control)
- Failure modes: Desktop-first hero crops badly on a phone; Hero weight hurts mobile LCP; Tap targets too small
- Customer sees on failure: A cramped or broken page on a phone.
- Fix or owner: agent fix: build mobile artboards with each treatment; a real-phone check needs a device on the fleet
- Depends on: L03-design-discovery-package; depended by: L03-hero-composition-clearance, L05 front-end build

### L03-motion-system: Motion system (easing, durations, choreography) (P1, partial, customer path)

- Lives at: ~/2nd Brain/2nd Brain/Wiki/nexus-design-system.md motion tokens; framer-motion in apps/web; no public motion spec
- Purpose: Motion that guides the eye to the story without slowing the page.
- State: Cockpit tokens exist: ease-out cubic-bezier(0.23,1,0.32,1) at 80, 150 and 300 ms. framer-motion 12.43.0 is installed; gsap, lenis, three, Rive and Lottie are not. There is no motion storyboard for the public hero.
- Evidence:
  - Grounded 2026-10-24: ease-out cubic-bezier(0.23,1,0.32,1); durations 80, 150 and 300 ms — ~/2nd Brain/2nd Brain/Wiki/nexus-design-system.md (2026-05-10)
  - Grounded 2026-10-24: lockfile resolves framer-motion@12.43.0 — Unite-Group repo on the Mini at 2bfd888ef, apps/web/pnpm-lock.yaml:4494 (date not shown)
  - Grounded 2026-10-24: no gsap, lenis, three, @react-three/fiber, rive or lottie in package.json — Unite-Group repo on the Mini at 2bfd888ef, apps/web/package.json (2026-10-22)
  - Grounded 2026-10-24: line 31: 'No new dependencies — use what's in the repo.' — Unite-Group repo on the Mini at 2bfd888ef, apps/web/CLAUDE.md (2026-08-14)
- Check: Procedure, not yet run: a storyboard lists each animated element with trigger, duration and reduced-motion state; Playwright records it at 1440 and 390 (watched failing: no, so not yet a control)
- Failure modes: Motion added for show, not story; A new animation library added against CLAUDE.md line 31 without Phill's yes; Long entrances delay reading
- Customer sees on failure: A slow or distracting page.
- Fix or owner: agent fix: write the storyboard inside the approved treatment
- Depends on: L03-approved-design-baseline, L03-hero-pipeline-decision; depended by: L03-reduced-motion-and-fallbacks, L03-hero-assets-and-poster

### L03-nexa-reference-image: NEXA-style reference image named by the direction (P1, unknown, not on customer path)

- Lives at: Not found. Named in ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md line 15; not attached to the paste
- Purpose: The picture the light-mode direction points at; without it, 'NEXA-style' is read from words only.
- State: Missing. The spec records that it was not attached and not found on the MacBook, and calls NEXA a placeholder name. My own search found no file named like nexa in the main MacBook folders.
- Evidence:
  - Grounded 2026-10-24: image NOT attached to the paste and not found on the MacBook; NEXA is a placeholder name per section 10 — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md line 9 (2026-10-24)
  - Grounded 2026-10-24: no *nexa* file in Downloads, Desktop, Pictures or Documents (maxdepth 4); positive control: older images listed in Downloads — find on the MacBook home folders (2026-10-24)
- Check: find ~/Downloads ~/Desktop ~/Pictures ~/Documents -maxdepth 4 -iname '*nexa*' — pass when it lists the image (on 24/10/2026 it listed nothing) (watched failing: yes)
- Failure modes: Treatments drift from what Phill pictured; All three directions rejected because the reference was never seen
- Customer sees on failure: Nothing directly; a later redesign delays the site.
- Fix or owner: Phill: send the NEXA image, or say to design from the written spec alone
- Depends on: Phill (holds the image); depended by: L03-founder-light-direction, L03-treatment-judging

### L03-public-page-family-coherence: Look of the existing public pages (/cards, /cards/order, /grow) (P1, partial, customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/cards/page.tsx, cards/order/*, grow/page.tsx; live at https://unite-group.in
- Purpose: Pages a customer already reaches must look like the same business as the new home page.
- State: /cards is orange #e55a2b on near-black with mono kickers; /grow is green-700 on cream #fbfaf6. Two palettes, neither the 24/10 light direction. / redirects to login, so there is no public home page yet.
- Evidence:
  - Grounded 2026-10-24: / returns 307 to /auth/login; /cards, /cards/order and /grow return 200 with one h1 and one main each — curl against https://unite-group.in (2026-10-24)
  - Grounded 2026-10-24: CTA bg-[#e55a2b] px-7 text-[15px] font-semibold text-white hover:bg-[#cf4b1f], 'Get your own card' — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/cards/page.tsx:52 (2026-10-23)
  - Grounded 2026-10-24: /grow CTA 'Get a free AI-visibility audit' is bg-green-700 over #fbfaf6 — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/l03-live/grow.html (2026-10-24)
- Check: Procedure, not yet run: screenshot /cards, /grow and the new home at 1440 and 390 side by side; pass when they share the approved tokens, type and accent (watched failing: no, so not yet a control)
- Failure modes: Brand changes colour between the home page and /cards; Two accents compete for the same job
- Customer sees on failure: Pages that look like different companies, which lowers trust at checkout.
- Fix or owner: agent fix: move /cards and /grow onto the public token set after approval; merge and production deploy are Phill's
- Depends on: L03-public-light-token-set; depended by: L06 funnel (card order path), L06 funnel (grow audit path)

### L03-reference-bar-heron: Named reference bar: Heron AI (P1, partial, not on customer path)

- Lives at: https://heronaiapp.com (Awwwards Site of the Day 12/10/2026); measured in ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md
- Purpose: The named site our page must beat blind (doctrine 3.10).
- State: Live (HTTP 200) with its H1 unchanged. A light page: body #fff, text #333, brand #fa3600, primary #282828. SOTD 7.7, Developer 7.01, accessibility 6.80. Odyssée is the runner-up reference.
- Evidence:
  - Grounded 2026-10-24: SOTD 2026-10-12; weights Design 40%, Usability 30%, Creativity 20%, Content 10% — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md line 41 (2026-10-24)
  - Grounded 2026-10-24: heronaiapp.com, odysseeclinic.com.au and the Awwwards Heron page returned 200; H1 unchanged — curl from the MacBook (2026-10-24)
  - Grounded 2026-10-24: --content--brand:#fa3600; --content--primary:#282828; body background-color #fff, color #333 — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/l03-live/heron.css (2026-10-24)
- Check: curl -s -o /dev/null -w '%{http_code}' https://heronaiapp.com returns 200, and Heron is re-measured on the day of the blind comparison (watched failing: no, so not yet a control)
- Failure modes: Heron changes before our comparison, so the bar moves; Jury scores treated as numbers we can repeat
- Customer sees on failure: Nothing directly; a weaker site ships if the bar slips.
- Fix or owner: agent fix: re-measure Heron the same day as the blind comparison, three runs each side
- Depends on: Heron staying live; depended by: L03-blind-side-by-side, L03-treatment-judging, L03-hero-weight-budget

### L03-tailwind-shadcn-rule-files: Repo rule files that prescribe Tailwind and shadcn (P1, known, not on customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/.claude/rules/frontend/nextjs.md:10-11, 67-69, 85; core.md:90; retrieval-first.md:12, 38; skills/orchestration.md:40
- Purpose: Rules agents load when building UI in apps/web.
- State: nextjs.md prescribes shadcn/ui new-york and Tailwind CSS v3 (the repo runs Tailwind ^4.3.2), rounded-sm only and Lucide, with no accessibility, motion or contrast rule. This contradicts the house style of bespoke CSS Modules.
- Evidence:
  - Grounded 2026-10-24: nextjs.md:10 'shadcn/ui (new-york style)'; :11 'Tailwind CSS v3, CSS Variables' — git grep via ssh unite-mac-mini at 2bfd888ef (2026-06-30)
  - Grounded 2026-10-24: anti-pattern: the Tailwind/shadcn default look; the bespoke CSS-Modules command deck is the house style — ~/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md section 3 (2026-10-23)
  - Grounded 2026-10-24: package.json has tailwindcss ^4.3.2 — Unite-Group repo on the Mini at 2bfd888ef, apps/web/package.json (2026-10-22)
  - Grounded 2026-10-24: no accessibility, motion or contrast rule in the 16 rule files under apps/web/.claude/rules — git grep via ssh unite-mac-mini at 2bfd888ef (date not shown)
- Check: ssh unite-mac-mini 'cd "/Volumes/Mini Mini 2T Storage/code/Unite-Group" && git rev-parse --short HEAD && git grep -n -i -e shadcn -e "Tailwind CSS v3" -- apps/web/.claude/rules/frontend/nextjs.md' — pass when no line prints (watched failing: yes)
- Failure modes: Agents produce the shadcn default look Phill dislikes; Agents follow v3 syntax on a v4 install; No rule makes them check contrast or reduced motion
- Customer sees on failure: A generic template look, the AI-default tell.
- Fix or owner: agent fix: rewrite the UI and styling lines to the CSS Modules house style and add accessibility and motion rules; merge is Phill's
- Depends on: L03-approved-design-baseline; depended by: L03-ai-default-look-risk, L05 front-end build

### L03-token-name-value-mismatch: Token names that misstate their colour (P1, known, not on customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, command-deck.module.css:15 and :583; founder-desk.module.css:11 and :35
- Purpose: Names should say what the colour is, so builders choose the right one.
- State: --deck-cyan holds #ff3b5c (red) and #c2410c (orange); --mission-blue holds the same red and orange. The Daylight comment says 'one indigo accent' over an orange value. #2dbb57 is absent from the deck CSS.
- Evidence:
  - Grounded 2026-10-24: --deck-cyan: #ff3b5c at line 15 and #c2410c at line 583 of command-deck.module.css — git grep via ssh unite-mac-mini at 2bfd888ef (2026-09-27)
  - Grounded 2026-10-24: --mission-blue: #ff3b5c at founder-desk.module.css:11 — git grep via ssh unite-mac-mini at 2bfd888ef (2026-10-19)
  - Grounded 2026-10-24: Daylight comment at lines 571-577 says 'one indigo accent' — Unite-Group repo on the Mini at 2bfd888ef, command-deck.module.css (2026-09-27)
  - Grounded 2026-10-24: git grep -c 2dbb57 on command-deck.module.css printed nothing, rc=1 — git grep via ssh unite-mac-mini at 2bfd888ef (2026-10-24)
- Check: ssh unite-mac-mini 'cd "/Volumes/Mini Mini 2T Storage/code/Unite-Group" && git rev-parse --short HEAD && git grep -n -e "--deck-cyan: #ff3b5c" -e "--mission-blue: #ff3b5c" -- apps/web/src' — pass when no line prints (watched failing: yes)
- Failure modes: An agent asked for cyan uses --deck-cyan and gets red; A public page reuses deck tokens by name and inherits the wrong colour
- Customer sees on failure: Founder cockpit only today; on a public page, red or orange where blue or cyan was meant.
- Fix or owner: agent fix: rename to --deck-accent and --mission-accent and correct the comment in one PR; merge is Phill's
- Depends on: L03-colour-token-source-of-truth; depended by: L03-public-light-token-set

### L03-treatment-a-minimal-engineering: Treatment A: Minimal Engineering (P1, partial, not on customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/project/A-Desktop.dc.html, A-Mobile.dc.html, preview/, notes/A.md (all planned)
- Purpose: One of three realistic directions Phill compares before any build (spec section 8).
- State: Named in spec section 8 and briefed: one accent with a reason tied to the mark, desktop and mobile artboards, previews and notes. Not started: no project/ or preview/ file existed at 01:00 on 24/10/2026.
- Evidence:
  - Grounded 2026-10-24: treatment A Minimal Engineering is one of the three treatments — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md section 8 (2026-10-24)
  - Grounded 2026-10-24: each treatment picks one accent tied to the mark; outputs Desktop and Mobile artboards, previews and notes — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (2026-10-24)
  - Grounded 2026-10-24: no project/ or preview/ folder exists yet — ls -laR of the design-discovery folder (2026-10-24)
- Check: Procedure, not yet run: render A-Desktop at 1440 and A-Mobile at 390 in Playwright and look at the screenshots; scores without renders are capped at 5 (BRIEF section 4) (watched failing: no, so not yet a control)
- Failure modes: Artboard keeps the skeleton defaults (accent #1d4ed8, font Inter), which read as AI default; Text placed over the structure; Accent fails contrast on white
- Customer sees on failure: Nothing until chosen; if a weak one is chosen, a generic-looking site.
- Fix or owner: agent fix: build and render the treatment per BRIEF.md
- Depends on: L03-design-discovery-package, L03-accent-decision, L03-brand-mark; depended by: L03-treatment-judging, L03-approved-design-baseline

### L03-treatment-b-architectural-intelligence: Treatment B: Architectural Intelligence (P1, partial, not on customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/project/B-Desktop.dc.html, B-Mobile.dc.html, preview/, notes/B.md (all planned)
- Purpose: One of three realistic directions Phill compares before any build (spec section 8).
- State: Named in spec section 8 and briefed: one accent with a reason tied to the mark, desktop and mobile artboards, previews and notes. Not started: no project/ or preview/ file existed at 01:00 on 24/10/2026.
- Evidence:
  - Grounded 2026-10-24: treatment B Architectural Intelligence is one of the three treatments — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md section 8 (2026-10-24)
  - Grounded 2026-10-24: each treatment picks one accent tied to the mark; outputs Desktop and Mobile artboards, previews and notes — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (2026-10-24)
  - Grounded 2026-10-24: no project/ or preview/ folder exists yet — ls -laR of the design-discovery folder (2026-10-24)
- Check: Procedure, not yet run: render B-Desktop at 1440 and B-Mobile at 390 in Playwright and look at the screenshots; scores without renders are capped at 5 (BRIEF section 4) (watched failing: no, so not yet a control)
- Failure modes: Artboard keeps the skeleton defaults (accent #1d4ed8, font Inter), which read as AI default; Text placed over the structure; Accent fails contrast on white
- Customer sees on failure: Nothing until chosen; if a weak one is chosen, a generic-looking site.
- Fix or owner: agent fix: build and render the treatment per BRIEF.md
- Depends on: L03-design-discovery-package, L03-accent-decision, L03-brand-mark; depended by: L03-treatment-judging, L03-approved-design-baseline

### L03-treatment-c-dimensional-product-system: Treatment C: Dimensional Product System (P1, partial, not on customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/project/C-Desktop.dc.html, C-Mobile.dc.html, preview/, notes/C.md (all planned)
- Purpose: One of three realistic directions Phill compares before any build (spec section 8).
- State: Named in spec section 8 and briefed: one accent with a reason tied to the mark, desktop and mobile artboards, previews and notes. Not started: no project/ or preview/ file existed at 01:00 on 24/10/2026.
- Evidence:
  - Grounded 2026-10-24: treatment C Dimensional Product System is one of the three treatments — ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md section 8 (2026-10-24)
  - Grounded 2026-10-24: each treatment picks one accent tied to the mark; outputs Desktop and Mobile artboards, previews and notes — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (2026-10-24)
  - Grounded 2026-10-24: no project/ or preview/ folder exists yet — ls -laR of the design-discovery folder (2026-10-24)
- Check: Procedure, not yet run: render C-Desktop at 1440 and C-Mobile at 390 in Playwright and look at the screenshots; scores without renders are capped at 5 (BRIEF section 4) (watched failing: no, so not yet a control)
- Failure modes: Artboard keeps the skeleton defaults (accent #1d4ed8, font Inter), which read as AI default; Text placed over the structure; Accent fails contrast on white
- Customer sees on failure: Nothing until chosen; if a weak one is chosen, a generic-looking site.
- Fix or owner: agent fix: build and render the treatment per BRIEF.md
- Depends on: L03-design-discovery-package, L03-accent-decision, L03-brand-mark; depended by: L03-treatment-judging, L03-approved-design-baseline

### L03-type-system: Type system for the public site (P1, partial, customer path)

- Lives at: Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/layout.tsx (Geist Sans and Mono); command-centre/fonts/index.ts (Chakra Petch, Syne, Inter, JetBrains Mono)
- Purpose: Typefaces, sizes and line lengths that read well and avoid the AI-default look.
- State: Public pages inherit Geist from the root layout and /cards adds mono caps kickers. The design brief's skeleton defaults to Inter, a named AI tell. No public type scale exists.
- Evidence:
  - Grounded 2026-10-24: layout.tsx loads GeistSans and GeistMono — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/layout.tsx (2026-10-23)
  - Grounded 2026-10-24: self-hosted Chakra Petch, Syne, Inter and JetBrains Mono — Unite-Group repo on the Mini at 2bfd888ef, apps/web/src/app/(founder)/founder/command-centre/fonts/index.ts (date not shown)
  - Grounded 2026-10-24: artboard skeleton default font 'Inter' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md (2026-10-24)
  - Grounded 2026-10-24: 925studios tell 'The font: Inter everywhere'; /cards uses Geist with mono caps kickers — ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md lines 271 and 290 (2026-10-24)
- Check: Procedure, not yet run: the approved type scale is in the token file; screenshots at 1440 and 390 meet the body size and line length Phill approves, with no mono kicker on every heading (watched failing: no, so not yet a control)
- Failure modes: Inter by default makes the site look machine-made; Mono kickers everywhere repeat the AI tell; Small type fails on phones
- Customer sees on failure: A generic-looking or hard-to-read page.
- Fix or owner: agent fix: propose a type pair inside each treatment; Phill approves it with the direction
- Depends on: L03-approved-design-baseline; depended by: L03-public-light-token-set

### L03-living-card-strip-visual: Living-card film strip on the home page (P2, partial, customer path)

- Lives at: /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md position 3; media in apps/web/public/cards/media
- Purpose: Shows the one shipped paid product, the living business card, as proof on the home page.
- State: Planned at position 3 using the real signature poster. The media exists, and generated clips on /cards carry an 'AI-generated clip (Higgsfield)' label.
- Evidence:
  - Grounded 2026-10-24: position 3 uses the real signature poster — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md (2026-10-24)
  - Grounded 2026-10-24: living cards: 11 film openers, $249 ready-made, $449 made-for-you — ~/2nd Brain/2nd Brain/Wiki/customer-capability-inventory-2026-10-23.md line 15 (2026-10-24)
  - Grounded 2026-10-24: AI label text 'AI-generated clip (Higgsfield)' in 11 px stone-500 — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/l03-live/cards.html (2026-10-24)
- Check: Procedure, not yet run: the strip renders at 1440 and 390 with posters first, video only in view or on tap, and the AI label at 4.5:1 or better (watched failing: no, so not yet a control)
- Failure modes: An autoplaying video strip slows the home page; AI label dropped when clips are reused; Strip shows editions that are not for sale
- Customer sees on failure: A slow strip, or AI clips without a label.
- Fix or owner: agent fix: build it from the existing media after the direction is approved
- Depends on: L03-hero-weight-budget, L03-live-card-contrast-defects; depended by: L06 funnel (card order path)

### L03-shape-spacing-elevation: Shape, spacing and depth tokens (P2, partial, customer path)

- Lives at: ~/2nd Brain/2nd Brain/Wiki/nexus-design-system.md; nextjs.md:68; frontend-designer agent.md:60
- Purpose: Consistent corners, spacing and depth so the page feels engineered rather than assembled.
- State: Conflicting: the vault design system sets radii of 2-4 px (cockpit) and 6-14 px (portal) on a 4 px grid; the repo rule and frontend-designer say rounded-sm only and ban shadows. No public spacing or depth scale exists.
- Evidence:
  - Grounded 2026-10-24: radii Command Center 2-4 px, Client Portal 6-14 px; 4 px grid — ~/2nd Brain/2nd Brain/Wiki/nexus-design-system.md (2026-05-10)
  - Grounded 2026-10-24: frontend-designer:60 bans rounded-md/lg/xl/full, shadow-* and gradient — git grep via ssh unite-mac-mini at 2bfd888ef (2026-06-12)
  - Grounded 2026-10-24: nextjs.md line 68 sets border radius to rounded-sm only — Unite-Group repo on the Mini at 2bfd888ef, apps/web/.claude/rules/frontend/nextjs.md (2026-06-30)
- Check: Procedure, not yet run: the public token file holds one radius, spacing and shadow scale, and screenshots show no off-scale values (watched failing: no, so not yet a control)
- Failure modes: Mixed corner radii across pages; Spacing drifts page to page; A 3D hero sits in a flat page with no depth language
- Customer sees on failure: A page that feels pieced together.
- Fix or owner: agent fix: set the scale in the public token set after approval
- Depends on: L03-approved-design-baseline; depended by: L03-public-light-token-set

## Pieces that should exist but were not found

- NEXA reference image: The 24/10 direction names a light-mode NEXA-style homepage image as its reference. (looked: MacBook Downloads, Desktop, Pictures, Documents (maxdepth 4, name and last 3 days); the spec paste says it was not attached.)
- Public light-mode token file: The light public site needs one token source; CLAUDE.md names CSS modules but they hold the dark deck. (looked: Unite-Group repo at 2bfd888ef (globals.css, command-centre CSS modules, .claude/data); vault nexus-design-system.md.)
- Treatment files A, B and C (project/, preview/, notes/): BRIEF.md and the spec require desktop and mobile artboards, previews and notes per treatment. (looked: Design-discovery folder in the session scratchpad, listed at 01:00 on 24/10/2026.)
- Canvas support.js and the design decision card: The artboards load ./support.js; charter build order item 4 names the decision card. (looked: Design-discovery folder and a maxdepth 3 find across the session scratchpad.)
- Story concepts for the 24/10 light direction, with a blind critic's pick: Doctrine 3.1 and 3.2: story first, three concepts, blind pick. (looked: Ground-truth page section 7 (concepts predate the light direction); design-discovery folder.)
- Hero model, renders and render receipts: The direction requires one engineered 3D hero; doctrine 3.9 says render it and look at it. (looked: git ls-files at 2bfd888ef for 3D and animation file types; design-discovery folder.)
- Motion storyboard for the public page: Spec section 5 lists hero behaviours; reduced-motion states need a defined design. (looked: Design-discovery folder; vault nexus-design-system.md (cockpit tokens only).)
- Vector or light-ground brand mark: A white page needs the mark on a light or clear ground; IA open question 13. (looked: apps/web/public/logos and src/app icons at 2bfd888ef (256 px dark navy raster only).)
- Accessibility spec for public pages with approved numbers: Charter section 3: measured targets Phill approved; spec section 9. (looked: 16 rule files under apps/web/.claude/rules; vault frontier and references pages; pipeline acceptance targets (unapproved).)
- Impeccable detector run on any design: Frontier open question 7: test the 62 detectors before making them a gate. (looked: Frontier page line 373 says untested; no run output in the scratchpad.)
- Blind side-by-side receipt against Heron: Doctrine 3.10 and nexus-os: a named reference beaten blind before shipping. (looked: Vault references page, design-discovery folder, session scratchpad.)
- Same-day Heron re-measure: The references page says compare by re-measuring both sides the same day, three runs each. (looked: References page (23/10 runs only); no 24/10 measurement found.)
- Client-site design kit: Charter purchases 1 and 2 need a repeatable design kit before they are sold. (looked: Frontier harness sketch (kit to be built); Unite-Group repo at 2bfd888ef.)
- Phill's answers on the hero pipeline and acceptance numbers: The pipeline plan lists six open decisions that gate the hero build. (looked: pipeline-and-acceptance.md open decisions; vault pages; no approval record found.)

## Not looked at by this pass

- Blender headless run on the Mini (read-only rule)
- Impeccable detectors (would need npx)
- axe scan, keyboard walk and INP on the live pages (no harness installed; read-only)
- Real iOS or Android phones
- Same-day Heron performance re-measure
- Artlist and Higgsfield generation (no-spend rule)
- Treatment renders (files not written yet)
- Pi-Dev-Ops palette source and the Mobbin note behind the Daylight indigo comment
- apps/web/.claude/skills/custom/scientific-luxury-design/ contents (seen only in SKILLS-INDEX.md)
- The 12 files under apps/web/src that still hold #2dbb57 (counted, not opened)
- The third machine (PC) for the scientific-luxury skill
- Other layer files (L01, L02, L04 to L11) for cross-links
- Done preflight (no project mutation in this step)

## Sources opened

- ~/2nd Brain/2nd Brain/Wiki/website-operating-system-charter-2026-10-24.md
- ~/2nd Brain/2nd Brain/Wiki/nexus-os.md
- ~/2nd Brain/2nd Brain/Wiki/nexus-doctrine.md
- ~/2nd Brain/2nd Brain/Wiki/customer-capability-inventory-2026-10-23.md
- ~/2nd Brain/2nd Brain/Wiki/unite-group-nexus-ground-truth-2026-10-23.md
- ~/2nd Brain/2nd Brain/Wiki/landing-page-frontend-references-2026-10-23.md
- ~/2nd Brain/2nd Brain/Wiki/website-build-frontier-2026-10-23.md
- ~/2nd Brain/2nd Brain/Wiki/nexus-design-system.md
- ~/2nd Brain/2nd Brain/Sources/2026-10-24-ai-marketing-agency-website-master-spec-paste.md
- /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/BRIEF.md
- /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/sitemap-and-wireframe.md
- /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/design-discovery/ia/pipeline-and-acceptance.md
- Unite-Group repo on the Mini at 2bfd888ef: apps/web/CLAUDE.md, src/app/globals.css, src/app/layout.tsx, package.json, pnpm-lock.yaml, playwright.config.ts, e2e/
- Unite-Group repo at 2bfd888ef: command-centre command-deck.module.css, founder-desk.module.css, fonts/index.ts
- Unite-Group repo at 2bfd888ef: src/app/cards (page.tsx, edition-tile.tsx, order/enquiry-form.tsx, order/order-view.tsx, __tests__), src/app/grow (page.tsx, __tests__)
- Unite-Group repo at 2bfd888ef: apps/web/.claude/rules (16 files), agents (frontend-designer, design-reviewer, frontend-specialist, senior-fullstack, standards), data/design-tokens.json, VAULT-INDEX.md
- Unite-Group repo at 2bfd888ef: public/logos/unite-group-nexus-emblem-256.png, src/app/opengraph-image.alt.txt, public/cards/media listing
- https://unite-group.in/ , /cards, /cards/order, /grow and live CSS 68778e10cdbdb4de.css (curl, 24/10/2026)
- https://heronaiapp.com and its stylesheet; https://odysseeclinic.com.au; the Awwwards Heron page (status and H1)
- https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
- /Users/phillmcgurk/.claude/skills/scientific-luxury/SKILL.md (MacBook) and the same path on the Mini
- Mac Mini /Applications/Blender.app Info.plist and /opt/homebrew/bin; MacBook /Applications and PATH
- MacBook Downloads, Desktop, Pictures, Documents (NEXA image search)
