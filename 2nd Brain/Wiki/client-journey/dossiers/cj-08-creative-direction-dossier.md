---
title: "CJ-08 dossier — Creative direction"
type: dossier
stage: "08"
owner_system: "Synthex"
captured: "2026-10-22"
tags: [client-journey, dossier]
---

# CJ-08 dossier — Creative direction

Links: framework [[cj-08-creative-direction]] · hub [[client-journey-map]] · gaps [[cj-gap-register]]

The framework note says what the stage looks like: persona first, then this-or-that pairs, then two or three style tiles built from the client's own photos, then a lock. This dossier turns that into something an engineer can build and a tester can prove. It sets numbered requirements and Given/When/Then tests. It defines a data contract that plugs into SFC v1: the allowed action `draft_flashcards`, the `flashcards` stage, `fulfilment.scope` revisions and `cc_task_events`. It also gives dated vendor facts, four teardowns, the open-source code that does the binding (DESIGN.md, Style Dictionary, DTCG), and a test pack. Inputs come from [[cj-05-analysis-initial-review]], whose brand scan trial is in [[sfc-v1-brand-scan-tools-trial-2026-10-22]]. The locked output binds [[cj-09-production]] and limits what [[cj-11-client-review-revisions]] may change. Card UI patterns are in [[sfc-v1-signup-flashcard-ui-patterns-2026-10-22]], and the reference-to-DESIGN.md workflow is in [[reference-image-to-design-md-impeccable-2026-07-14]].

Two conflicts with the SFC v1 spec must be decided before build. They are written as open items (OPEN-1, OPEN-2), not settled:
- **OPEN-1, the revision rate.** §9.2 says every pick and rejection is a scope revision. §11.1 says a scope revision accepted while the job is `handed_off` or `draft_ready` moves it to `stale`, which needs a founder re-admit. With 6–10 pairs plus tiles, a session would make 15 or more revisions. Suggestion: one scope revision per round (at most 3) plus one at lock, and each single answer recorded as an append-only event.
- **OPEN-2, who may write scope.** §9.1 lets scope change only through the founder-session admission and verification routes. Client picks come from a client session in Nexus, so the spec has no actor for them yet.

## Requirements
1. **R-08-01 (MUST)** The direction session starts only when the job's `allowedActions` contains `draft_flashcards`, and when `checkFulfilment(taskId, 'resume')` returns `ok:true` with every non-optional fact whose `neededBy` ≤ `flashcards` present (`brand_asset_refs`, `interview_answers`). Observable: a refused start writes a `cc_task_events` row with code `missing_fact` or `action_not_allowed`, and no cards are produced.
2. **R-08-02 (MUST)** Every image on every card resolves to an owned-reference ID: a client upload with provenance, a private-bucket reference, or the public manifest. Observable: each card record has `imageRefs[]`, all non-null. A card with any unresolved image is never shown.
3. **R-08-03 (MUST)** Any generated imagery goes through `generateImage()` / `generateBatch()` in Synthex `lib/services/ai/image-generation.ts`. A `blocked: true` result (HTTP 422) becomes a type-and-colour-only tile plus an upload request. It is never replaced with stock or `useReferences:false`. Observable: no `grounded:false` result is ever linked to a card.
4. **R-08-04 (MUST)** The persona card is rendered from structured JSON (audience, tone, voice rules, banned words, allowed claims). The client's answer is stored as `confirm` or `correct`, with the correction text kept in Nexus (class N, `clientOnly`).
5. **R-08-05 (MUST)** Each pair card changes exactly one axis (for example `theme`, `corner`, `imageLead`, `energy`, `headingFamily`). Everything else on the card is identical, including the client's own headline and photo. Observable: `variantA` and `variantB` token sets differ on one key path only.
6. **R-08-06 (MUST)** Every text/background pair on every card meets WCAG 2.2 AA: 4.5:1 for body text and 3:1 for large text and UI components. This is checked before the card is shown. A failing brand colour is shown with an accessible variant labelled as a change from the current brand.
7. **R-08-07 (MUST)** Every answer (`tick`, `reject`, `neither`, `tweak`) is stored with card ID, axis, variant, reason chip (when rejecting), optional free text or voice transcript reference, response time in ms, and actor identity. A rejection without a reason is allowed but flagged `reasonMissing:true`.
8. **R-08-08 (MUST)** Answers are append-only. A changed mind is a new answer that supersedes the old one, never an update in place.
9. **R-08-09 (MUST)** A round produces at most 3 style tiles, and a job has at most 3 rounds (the spec's prescribed `costBound` default; the founder may change it). Observable: a request for round 4 returns `round_cap_reached` and emits `direction.blocked` with reason `escalate_taste`.
10. **R-08-10 (MUST)** If every tile is rejected in two consecutive rounds, generation stops and an operator call is offered (a human checkpoint). No third round is generated automatically.
11. **R-08-11 (MUST, human checkpoint: taste lock)** Only an explicit "This is our direction" tap by an identified Nexus client user locks the direction. A voice "yes" or a transcript never locks. Observable: the lock record carries `approvedBy` (the Nexus user ID), `approvedAt`, `method:'tap'` and `designMdSha256`.
12. **R-08-12 (MUST)** The lock writes a `DESIGN.md` in the google-labs-code format. The prose includes a Do's and Don'ts section built from the rejection reasons. The file passes `design.md lint` with zero errors before the lock is accepted.
13. **R-08-13 (MUST)** The locked `DESIGN.md` is exported to DTCG JSON and Tailwind v4 CSS. Exports are byte-reproducible from the same input at a pinned CLI version. The sha256 of `DESIGN.md` and of each export is stored on the scope revision.
14. **R-08-14 (MUST)** The lock creates a new `fulfilment.scope` revision with a `cc_task_events` row carrying `{revision, sha256}` only, never the payload (SFC §9.1). Later agents in CJ-09 must read tokens only from that revision. Observable: a CJ-09 build citing an older `designMdSha256` fails its checkpoint with `stale_scope`.
15. **R-08-15 (MUST)** After lock, any token change goes through a change request (CJ-11) that produces a new revision. Silent edits are impossible. Observable: `design.md diff` between consecutive locked revisions is attached to every change request.
16. **R-08-16 (MUST, human checkpoint: identity change)** Changing the logo, name treatment or primary brand colour needs a separate explicit client sign-off and an operator rights confirmation. The direction generator may propose this but never applies it.
17. **R-08-17 (MUST, human checkpoint: imagery provenance)** Uploaded photos carry an ownership confirmation captured at upload (`{ownedOrLicensed:true, capturedAt, noticeVersion}`). Until a provenance guard is automatic, an operator approves each round's cards before they reach the client.
18. **R-08-18 (MUST)** Preferences are per client. No picks, rejections or tokens from one organisation are read when generating another organisation's cards. Whether de-identified aggregates may be used across clients is OPEN (SFC W3). The default is no.
19. **R-08-19 (MUST)** `redactSubject(contactId)` tombstones persona corrections, free-text reasons and voice transcripts for that subject while keeping the hashes. Whether it also tombstones card images and every flashcard revision is OPEN (SFC W3). Until that is decided, erasure reports it as "not covered", never as done.
20. **R-08-20 (MUST)** Generation spend for the round (rendering and any grounded image calls) is charged against the organisation's own quota inside a founder-set cap. When the cap is hit the stage stops with `direction.blocked` reason `spend_cap` (a human checkpoint for spend above the cap).
21. **R-08-21 (SHOULD)** Median time from the first card shown to lock is under 10 minutes on a phone. Each card renders in under 2 s at p95 on a 4G profile.
22. **R-08-22 (SHOULD)** The session can be resumed from any card after the client leaves. Answers already given are never re-asked.
23. **R-08-23 (SHOULD)** Service variants: website shows type, buttons, density and a homepage preview. Video/YouTube shows thumbnail, captions, lower-thirds and end card on stills from the client's own footage. Social shows post templates and caption voice. SEO-only jobs get the persona card and no visual tiles.
24. **R-08-24 (MUST)** Card generation is idempotent. Retrying a round with the same inputs returns the same card IDs and does not double-charge spend.
25. **R-08-25 (SHOULD)** The direction-stage APIs are available at 99.5% monthly. When they are unavailable the client sees "We can't load your cards right now", never an empty card deck presented as complete.
26. **R-08-26 (MUST)** The per-job scope history stays bounded (SFC W3: bounded growth of one `jsonb` column). Card bodies and answers live in their own rows or tables. Scope holds only references and hashes. Observable: the scope payload size after 3 rounds is under a fixed limit (suggested 64 KB, an assumption).

## Acceptance tests
1. **AT-08-01 (R-08-01)** Given an admitted job with no `brand_asset_refs`, when the round-1 request is made, then the result is `ok:false, code:'missing_fact'`, one `cc_task_events` row has id `fulfilment:resume:missing_fact:<scopeRev>:<ctxRev>:<bindingRev>`, and zero cards exist.
2. **AT-08-02 (R-08-02, R-08-03)** Given an organisation with zero owned references for its industry subject, when tiles are generated, then `generateImage` returns `blocked:true`, the tile renders type and colour only with the text "Add your own photos to see this look with your work", and no image URL on any card lacks an owned-reference ID.
3. **AT-08-03 (R-08-03)** Given a test that calls the card renderer with a stubbed `useReferences:false` result, when the card is built, then the build fails with `ungrounded_image_refused` (a planted negative control; watch it fail first).
4. **AT-08-04 (R-08-05)** Given a pair card for axis `corner`, when the two token sets are diffed, then exactly one key path differs (`rounded.*`). A planted pair that also changes `colors.primary` is rejected by the generator test.
5. **AT-08-05 (R-08-06)** Given a client brand primary `#FFD400` on white (about 1.4:1), when the "keep current brand" tile is generated, then the card shows the contrast warning and an accessible variant labelled "Changed from your current colour for readability", and `design.md lint` reports the contrast finding on the unmodified version.
6. **AT-08-06 (R-08-07, R-08-08)** Given a client rejects tile B with chip "too dark" and later ticks it, when the answer log is read, then there are two rows in order (`reject`, then `tick` with `supersedes:<firstId>`) and no row has been updated.
7. **AT-08-07 (R-08-09)** Given three rounds completed without a lock, when a fourth round is requested, then the API returns HTTP 409 `round_cap_reached` and `direction.blocked {reason:'escalate_taste'}` is emitted once.
8. **AT-08-08 (R-08-10)** Given every tile rejected in rounds 1 and 2, when round 2 closes, then no round-3 cards are generated, the portal shows "Let's talk this through. Book a 15-minute call", and an operator task exists.
9. **AT-08-09 (R-08-11)** Given a voice call where the client says "yes, lock it in", when the call ends, then the direction status is still `in_review` and the portal shows a pending "Confirm your direction" tap. Lock happens only after the tap, and the record has `method:'tap'`.
10. **AT-08-10 (R-08-12)** Given a locked direction, when `design.md lint` runs on the emitted file, then there are zero errors and a Do's and Don'ts section contains each distinct rejection reason. A planted broken token reference `{colors.missing}` makes the lock fail with `designmd_lint_failed`.
11. **AT-08-11 (R-08-13)** Given the same `DESIGN.md` and pinned CLI version, when export runs twice to `dtcg` and `css-tailwind`, then both outputs have identical sha256 values, and the DTCG file parses with `$value` on every token.
12. **AT-08-12 (R-08-14)** Given a lock, when the scope is read, then `scope.revision` has increased by one, `scope.direction.designMdSha256` equals the recomputed hash of the stored file, and the `cc_task_events` row contains `{revision, sha256}` with no token values.
13. **AT-08-13 (R-08-14, R-08-15)** Given a CJ-09 build request citing the previous `designMdSha256`, when `checkFulfilment(taskId,'handoff')` runs, then it returns `stale_scope` and no build starts.
14. **AT-08-14 (R-08-16)** Given a direction whose tile changes `colors.primary` from the scanned brand value, when the client taps lock, then a second confirmation "This changes your main brand colour" appears, and the lock record has `identityChange:true` plus an operator rights confirmation ID. Without the confirmation ID, the lock returns HTTP 403 `identity_change_unconfirmed`.
15. **AT-08-15 (R-08-17)** Given a photo uploaded without the ownership tick, when a round is generated, then that photo is excluded and listed under "Photos we can't use yet".
16. **AT-08-16 (R-08-18)** Given organisations A and B with seeded answers, when B's round 1 is generated, then the generator's input log shows only B's answers. A planted read of A's preference table in B's context fails the isolation test.
17. **AT-08-17 (R-08-19)** Given `redactSubject(contactId)` for a client with a persona correction and a voice reason, when the stage is read afterwards, then those fields are tombstones, the hashes remain, `checkFulfilment` returns `subject_erased`, and the erasure report lists "card images: not covered (OPEN)".
18. **AT-08-18 (R-08-20, R-08-24)** Given an organisation quota at 1 call below the cap, when a round needing 3 grounded calls is requested twice with the same idempotency key, then exactly one charge is recorded, the round stops with `spend_cap`, and the portal says "We've paused new looks until Unite Group approves more budget". It never shows a partial deck as complete.
19. **AT-08-19 (R-08-25)** Given the cards API returns 503, when the client opens the stage, then the screen shows "We can't load your cards right now" with a retry, and no `direction.locked` or progress event is emitted.
20. **AT-08-20 (R-08-22)** Given a client who answered 5 of 8 pairs and closed the app, when they return through the one-time link, then card 6 is shown first and answers 1–5 are unchanged.
21. **AT-08-21 (R-08-21)** Given the 4G throttling profile, when 20 sessions are replayed, then p95 card render is under 2 s and the median simulated completion time is under 10 minutes (a scripted path, not real users).
22. **AT-08-22 (R-08-26)** Given 3 full rounds, when the scope payload is measured, then it is under the size limit and contains no card bodies, only IDs and hashes.

## Data contract
**Fields (direction record, Synthex, one per job revision)**

| Name | Type | Required | Source | PII |
|---|---|---|---|---|
| `taskId` | uuid (`cc_tasks.id`) | yes | SFC | no |
| `externalRef` | string `sfc:<service>:<submission_id>` | yes | SFC | no |
| `organisationId` | uuid (Synthex org) | yes | binding | no |
| `round` | int 1..3 | yes | generator | no |
| `card.id` | string, deterministic `dir:<taskId>:<round>:<axis>:<variantHash>` | yes | generator | no |
| `card.kind` | enum `persona \| pair \| tile \| mockup` | yes | generator | no |
| `card.axis` | string (pair only) | pair | generator | no |
| `card.tokens` | DTCG JSON fragment | yes | generator | no |
| `card.imageRefs[]` | owned-reference IDs | yes (may be empty for type-only) | reference library | possibly (faces in photos) |
| `card.contrastChecks[]` | `{fg, bg, ratio, pass}` | yes | lint | no |
| `answer.id` | uuid | yes | Nexus | no |
| `answer.value` | enum `tick \| reject \| neither \| tweak \| confirm \| correct` | yes | client | no |
| `answer.reasonChip` | enum (fixed list) | no | client | no |
| `answer.freeText` / `answer.voiceRef` | string / transcript ref | no | client | yes, class N, `clientOnly`, stays in Nexus |
| `answer.responseMs` | int | yes | Nexus | no |
| `answer.actor` | `{kind:'client', nexusUserId}` | yes | Nexus session | yes (ID) |
| `answer.supersedes` | answer id | no | Nexus | no |
| `lock.approvedBy`, `lock.approvedAt`, `lock.method` | id, ISO time, `'tap'` | at lock | Nexus | yes (ID) |
| `lock.designMdSha256`, `lock.exports[]` | sha256, `{format, sha256}` | at lock | Synthex | no |
| `lock.identityChange`, `lock.rightsConfirmationId` | bool, id | at lock | operator | no |
| `upload.ownership` | `{ownedOrLicensed, capturedAt, noticeVersion}` | per upload | client | no |

**Facts used (SFC §9.2):**
- `brand_asset_refs` (S, references only) and `competitors` (S, optional) are read.
- `interview_answers` (N, `clientOnly`) is read only inside Nexus. The persona generator in Synthex receives a redacted summary only once the tested redaction step exists.
- The stage owns no new required fact.

**Events in:**
- `analysis.review_ready` {taskId, scopeRevision, designMdDraftRef, brandTokensRef}, from CJ-05 to CJ-08.
- `asset.uploaded` {organisationId, refId, ownership}, from the Nexus portal to Synthex.
- `client.direction_feedback` {taskId, cardId, answer, idempotencyKey}, from the Nexus portal to Synthex.

**Events out:**
- `direction.cards_ready` {taskId, round, cardIds[], spendAud}, from Synthex to the Nexus portal.
- `direction.locked` {taskId, scopeRevision, designMdSha256, approvedBy, approvedAt}, from Synthex to Nexus, CJ-09 and `cc_task_events`.
- `direction.blocked` {taskId, reason ∈ no_owned_imagery|escalate_taste|spend_cap|round_cap_reached|lint_failed, nextAction}, from Synthex to the operator queue and the portal.

**State transitions this stage owns.** The stage adds no value to `fulfilment.state`. It owns the sub-status `scope.direction.status`: `not_started → cards_ready → in_review → (cards_ready, next round) → locked`. Side states are `blocked` and `escalated`, each carrying `{reason, owner, nextAction, restartCondition}`. The stage should run before the `draft_build` hand-off, because a scope revision accepted while `handed_off` or `draft_ready` makes the job `stale` (§11.1). See OPEN-1 and OPEN-2.

**Idempotency keys:**
- Card generation: `externalRef#scopeRevision#round`.
- An answer: `client.direction_feedback` keyed by `answer.id`, deduplicated with `appendTaskEventOnce`.
- The lock: `externalRef#lock#designMdSha256`, so a double tap produces one revision.

## Vendor and API specifics
- **W3C Design Tokens Community Group format (DTCG)** — a JSON format in which a token is an object with `$value`, aliases are written `{group.token}`, the media type is `application/design-tokens+json`, and the file extension is `.tokens`/`.tokens.json`. The draft fetched is a Community Group draft dated 08/09/2026 that warns implementers off. Pin the exporter version and treat DTCG as an interchange format, not a stable standard — https://www.designtokens.org/tr/drafts/format/ [VERIFIED]
- **Google Stitch DESIGN.md (Google Labs, 21/04/2026)** — open-sourced so agents carry design intent across tools, and so they can validate their choices against WCAG. The post names no licence; the repo's GitHub licence field is Apache-2.0 (see Reference implementation) — https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/ [VERIFIED]
- **`@google/design.md` CLI** — latest tagged release 0.4.0 (27/07/2026), with the spec header reading `version: alpha`. Pin it exactly, and re-run the golden fixtures on any upgrade — https://github.com/google-labs-code/design.md/releases [INFERENCE] (from the `gh api` releases output and `docs/spec.md` read this run)
- **Style Dictionary** — latest release v5.7.0 (16/10/2026). It detects DTCG syntax automatically (`lib/utils/detectDtcgSyntax.js`) — https://github.com/style-dictionary/style-dictionary/releases [INFERENCE] (from `gh api` release and tree output this run)
- **WCAG 2.2 contrast** — 1.4.3 requires 4.5:1 for text (3:1 for large text), and 1.4.11 requires 3:1 for UI components and graphics. These are the numeric gates for R-08-06 — https://www.w3.org/TR/WCAG22/ [VERIFIED]
- **Relume pricing (read 22/10/2026, USD implied)** — "Build with Relume" Free, and Pro from $14/month. Site Builder Starter from $18/month, Pro from $40/month, and Team from $36/month for at least 3 users. The style guide is described as "Colours, typography and spacing tokens", with export to Figma, Webflow and React. Benchmark only; we do not buy it — https://www.relume.ai/pricing [VERIFIED]
- **Framer pricing (read 22/10/2026, $ with no currency shown)** — Free $0 with 500 AI credits, Basic $10/month and Pro $30/month. Agents and other AI features consume credits, and AI localisation costs $20 per locale. Benchmark only — https://www.framer.com/pricing [VERIFIED]
- **Paper pricing (read 22/10/2026, $ with no currency shown)** — Free with 100 MCP tool calls a week, and Pro $16 per editor per month billed yearly with 1M MCP calls a week. Paper's image generation is a model-imagination feature and must stay off for client work — https://paper.design/pricing [VERIFIED]
- **Synthex image pipeline (internal)** — `generateImage()` is at line 1489 of `lib/services/ai/image-generation.ts`, and blocked results are mapped to 422. `ImageGeneration`, `BrandDNA`, `BrandIdentity` and `Persona` exist as Prisma models (Synthex `3f399d12c`). This is the only sanctioned image path — https://github.com/CleanExpo/Synthex [INFERENCE] (from a local grep of the bold-carson worktree at 3f399d12c; the repo URL was not fetched)

## Competitor teardowns

- **Relume (site builder and Style Guide Builder)** — the steps: The user types a brief and clicks Generate Website. Relume builds a sitemap, then wireframes, by assembling components its designers maintain. In the Style Guide tab, AI proposes a concept (colours, typography, UI elements). A "surprise me" button regenerates it. The user can shuffle colours while keeping type, lock heading or body type and shuffle the other, and apply colour schemes per section. The choices flow into Design view and then export to Figma, Webflow or React. Pricing is above (Pro from $14/month). **Copy:** "lock one axis, shuffle the rest". It maps directly to our one-axis pair cards (R-08-05) and makes taste capture fast. **Avoid:** its generated homepage images and AI-suggested palettes, which take no account of the client's existing brand. Our first tile must be "keep current brand", built from the client's scanned tokens and photos. Sources: https://www.relume.ai/ and https://resources.relume.io/resources/docs/concept-creation-using-the-relume-style-guide-builder [UNCONFIRMED]
- **Stitch Fix Style Shuffle (preference capture)** — clients play a thumbs-up/thumbs-down game on single items. Each rating updates their style profile and recommendations live. Dislikes count as much as likes. Since March 2018 there have been about 10 billion interactions, with about 4.5 million new ones a day, distilled into about 10 million coordinates on a style map. The model ("Latent Style") predicts what a client will rate positively and personalises even clients who never played, through similar clients. Crucially, the output feeds a human stylist who makes the final pick. **Copy:** binary, low-effort answers that update a profile in real time, plus a human who makes the final call. That is our tick/reject cards plus the client's own lock. **Avoid:** cross-client similarity learning ("clients like you also liked"). For us that would leak one client's taste into another's direction, so it is OPEN under W3 and off by default (R-08-18). Sources: https://newsroom.stitchfix.com/blog/10-billion-interactions-and-counting-on-style-shuffle/ and https://newsroom.stitchfix.com/blog/how-we-understand-your-personal-style/ [VERIFIED]
- **Framer (AI agent and Wireframer)** — the user describes the site, page or change in chat. The agent creates editable pages, sections, copy and visuals in the project. The user iterates by chat or on the canvas, asks the agent to check contrast, typos, missing alt text and SEO gaps, and publishes on Framer hosting. AI use is metered in credits (500 on Free, more on paid plans). **Copy:** a pre-publish self-check for contrast and alt text, which we run on every card (R-08-06) and again in CJ-10. **Avoid:** generated visuals with no stated provenance. Framer's page does not say where its visuals come from, which conflicts with the real-images-only rule, and its taste capture is free-text prompting rather than structured picks we can store and audit. Source: https://www.framer.com/wireframer/ [VERIFIED]
- **Paper (paper.design)** — a design canvas built on HTML/CSS, so designs export as code. A desktop app connects to agents and repositories through MCP, and agents can sync tokens, styles and components between code and canvas. Pricing: Free (100 MCP calls a week), Pro $16 per editor per month billed yearly. **Copy:** the operator-side idea that the canvas *is* the code, so a style tile approved by the client renders the same tokens the build uses (no hand-off drift). **Avoid:** its built-in image generation for client work, and making a third-party canvas the system of record. The locked `DESIGN.md` revision in our scope stays the only binding copy. Sources: https://paper.design/ and https://paper.design/pricing [VERIFIED]

## Reference implementation

- **google-labs-code/design.md** — Apache-2.0, 28,449 stars, last push 16/10/2026, not archived. The binding format and toolchain. `packages/cli/src/linter/linter/rules/index.ts` lists the 11 default lint rules, including `brokenRefRule`, `contrastCheckRule`, `missingPrimaryRule` and `sectionOrderRule`. `rules/contrast-ratio.ts` (`contrastCheck`) checks component text against background with `WCAG_AA_MINIMUM = 4.5`. That makes it a component-level check only, so we still need our own 3:1 large-text and UI checks. `packages/cli/src/commands/diff.ts` compares two DESIGN.md files token by token (colours, typography, rounded, spacing, components) and sets exit code 1 on a lint regression. It is ready-made evidence for R-08-15 change requests. `commands/export.ts` emits `css-tailwind`, `json-tailwind`, `dtcg` and `css-vars`. `docs/spec.md` defines the section order, ending in "Do's and Don'ts", where our rejection reasons go. Verdict: **adopt**, pinned, with the alpha caveat — https://github.com/google-labs-code/design.md [VERIFIED]
- **style-dictionary/style-dictionary** — Apache-2.0, 4,868 stars, last push 20/10/2026, not archived. `lib/StyleDictionary.js` sets `usesDtcg` through `detectDtcgSyntax` (`lib/utils/detectDtcgSyntax.js`) and builds every platform from one token tree (`buildAllPlatforms`, `exportPlatform`). `lib/utils/convertToDTCG.js` converts legacy tokens. Use it only when a target the design.md exporter lacks is needed (for example native or email CSS). Verdict: **adopt as a secondary exporter** — https://github.com/style-dictionary/style-dictionary [VERIFIED]
- **dembrandt/dembrandt** — MIT, 3,772 stars, last push 11/10/2026. It extracts the current site's colours, type and logo into W3C tokens and an auto DESIGN.md, and its output seeds the "keep current brand" tile. The vault trial found a nonsense radius value in its auto DESIGN.md, so a curation step plus lint is required. Verdict: **adopt for extraction only**, pinned, with the browser pre-installed — https://github.com/dembrandt/dembrandt [VERIFIED]
- **jnsahaj/tweakcn** — Apache-2.0, 10,464 stars, last push 03/09/2026. A visual theme editor for shadcn/ui. Its theme JSON shape is a practical way to render one candidate token set onto real components for a card screenshot. Verdict: **study only** (borrow the theme mapping, not the app) — https://github.com/jnsahaj/tweakcn [VERIFIED]

## Failure modes

| Failure | Detection | What the client sees | Recovery | Owner |
|---|---|---|---|---|
| No owned photos suitable for a hero | `generateImage` returns `blocked:true`; `imageRefs` empty | Type-and-colour tiles plus "Add your own photos to see this look with your work" | Request uploads; book a shoot | Synthex operator |
| Photo of uncertain ownership | Upload missing `ownership` or operator flags it | "Photos we can't use yet" list | Client confirms rights or replaces the photo | Operator |
| Brand colour fails contrast | Card contrast check or `design.md lint` finding | Warning plus accessible variant labelled as a change | Client chooses; an identity change needs R-08-16 | Synthex generator |
| Client rejects everything twice | Two rounds, all `reject` | "Let's talk this through. Book a 15-minute call" | Operator taste call, then a manual round | Operator |
| Round or spend cap reached | `round_cap_reached` / `spend_cap` | "Paused while Unite Group reviews" | Founder raises the cap or an operator steps in | Founder |
| Lint fails at lock | `design.md lint` errors > 0 | "We're finishing your direction" (lock pending) | Fix the tokens; re-lint; the lock retries | Synthex |
| Lock accepted after build hand-off | Job `handed_off` when the lock writes a revision | Status "Updating your build to the new direction" | Job → `stale`; founder re-admits (§11.1) | Founder |
| Stale tokens used in build | `checkFulfilment` returns `stale_scope` | Nothing (internal) | CJ-09 reloads the latest revision | Synthex |
| Voice "yes" taken as approval | Lock record method not `tap` (guard test) | Pending confirm tap shown | Refuse the lock; ask for a tap | Nexus |
| Cards API down | 5xx / timeout | "We can't load your cards right now" plus retry | Retry with backoff; alert after 3 failures | Synthex |
| Cross-client preference leak | Isolation test; generator input log shows another org ID | Nothing, unless caught late | Purge; incident review under X4 | Synthex |
| Erasure request mid-stage | `redactSubject` called | Stage closed; "Your details were removed" | Tombstone; report the uncovered stores honestly | Nexus |

## KPIs

| Metric | Definition | Target (state if assumed) | Where measured |
|---|---|---|---|
| Time to lock | Median minutes from the first card shown to the lock tap | < 10 min (from the framework note; assumed) | `cc_task_events` timestamps |
| Rounds to lock | Mean rounds per locked job | ≤ 1.5 (assumed) | Direction records |
| First-round lock rate | % of jobs locked in round 1 | ≥ 50% (assumed) | Direction records |
| Escalation rate | % of jobs hitting `escalate_taste` | < 10% (assumed) | `direction.blocked` events |
| Reason capture | % of rejects with a reason chip | ≥ 80% (assumed) | Answer rows |
| Post-lock change requests | Direction-level change requests per job in CJ-11 | ≤ 1 (assumed) | CJ-11 revision tasks |
| Grounding integrity | % of shown cards whose images all resolve to owned references | 100% (hard rule) | Card records versus the reference library |
| Accessible tokens | % of locked DESIGN.md files with zero contrast findings | 100% (hard rule) | Lint output stored at lock |
| Client metric link | For the pilot client, days from payment cleared to direction locked. This shortens time to a live landing page, which is the surface for RestoreAssist trial sign-ups or CARSI paid enrolments (candidate metric, not decided) | ≤ 3 days (assumed) | Nexus payment event versus `direction.locked` |

## Australian legal specifics
Not legal advice. Items marked "counsel" need a lawyer before we rely on them.
- **Copyright in client photos (Copyright Act 1968).** For commissioned works other than private or domestic photos, the default is that the creator owns copyright. A client's "own" professional photos may therefore belong to their photographer unless assigned or licensed. The upload ownership tick (R-08-17) and an operator check exist for this reason. The SA Law Handbook states: "In all other cases of commissioned works however, the author owns copyright." — https://lawhandbook.sa.gov.au/ch11s06.php [VERIFIED] (the Australian Copyright Council's G011 sheet was found only as third-party copies). Counsel: the wording of the licence warranty in the service terms.
- **Moral rights.** Photographers keep moral rights (attribution, integrity) even when the client owns copyright. Cropping, recolouring or compositing on tiles and mock-ups could raise integrity issues. Counsel: whether colour grading and crops in deliverables need photographer consent. [UNCONFIRMED] (secondary summaries only this run)
- **Privacy Act 1988 / APPs.** Photos showing identifiable staff or customers are personal information. They are collected for this purpose (APP 3 and 5 notice at upload), stored securely (APP 11) and used only for this client (APP 6), which matches R-08-18. [UNCONFIRMED] (no source cited; the OAIC APP overview read on 22/10/2026 does not describe individual APPs)
- **Automated decisions (APP 1.7–1.9).** From 10/12/2026 privacy policies must describe computer programs that use personal information to make, or substantially and directly inform, decisions that significantly affect individuals. The OAIC guideline was updated 30/09/2026 and reads "computer program" broadly. Ranking a business's style preferences is unlikely to be a significant decision about an individual [INFERENCE], but the X4 disclosure should list it. Counsel: confirm — https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-1-app-1-open-and-transparent-management-of-personal-information [VERIFIED]. See [[cj-x4-privacy-consent-cost]].
- **Australian Consumer Law (s18, misleading or deceptive conduct).** Mock-ups that will become public marketing must not show work, results or "before/after" images that are not genuine. Real-images-only supports this. Counsel: review of the claim wording carried into the persona's "allowed claims". [UNCONFIRMED] (no source cited; the Federal Register page shows the contents only, not Sch 2 s 18)
- **Spam Act 2003.** Reminder nudges to finish the cards go to an existing client about their own job. Whether they count as transactional or as commercial messages needing consent and an unsubscribe is for counsel. Until then, include sender identification and an unsubscribe ([[cj-x2-client-portal-notifications]]). [UNCONFIRMED] (no source cited; the ACMA spam page timed out on 22/10/2026)
- **Trade marks.** The client's logo and name are used only under the client's authority. Logo redesign is a separate scoped service (R-08-16). [UNCONFIRMED] (no trade marks source cited or fetched this run)

## Test pack
**Environments**
- A Synthex preview deployment with a test organisation per persona, the private reference bucket seeded, and the spend quota set low (for example A$2) so cap tests run cheaply. The image provider runs in a recorded or stubbed mode for CI.
- A Nexus preview with the client portal and one-time-link login.
- `@google/design.md` pinned at 0.4.0 and Style Dictionary pinned at 5.7.0 in the test image.

**Fixtures**
- **F1, owned photo set.** Ten client photos with `ownership` records and owned-reference IDs (synthetic photos taken by Unite Group staff of non-identifiable work scenes, rights held by Unite Group).
- **F2, zero-photo organisation**, for the BLOCKED path (AT-08-02).
- **F3, low-contrast brand.** Primary `#FFD400` and a white background (AT-08-05).
- **F4, golden DESIGN.md**, plus a planted broken-reference copy and a planted contrast-failure copy. Watch each fail before trusting the gate (AT-08-10, AT-08-11).
- **F5, seeded answers for two organisations**, used for isolation (AT-08-16).
- **F6, an upload without an ownership tick** (AT-08-15).
- **F7, a recorded voice transcript** saying "yes, lock it in" (AT-08-09).
- **F8, an SFC job** in `admitted` state and another in `handed_off` state, to prove the stale path (AT-08-13 and the hand-off failure mode).
- **F9, a 4G throttling profile** plus a scripted 20-session replay (AT-08-21).

**Synthetic personas (fictional only)**
- **"Harbourside Carpet Care"**: a sole trader in fictional Bayview NSW with a navy and orange brand, 10 owned job photos, picky about "too corporate". Runs the happy path, lock in round 1.
- **"Ridgeback Water Restoration Pty Ltd"**: an existing yellow logo that fails contrast and few usable photos. Runs the contrast and blocked paths.
- **"Saltbush Training Academy"**: a training provider that rejects everything twice. Runs escalation and the operator call.
- **"Kestrel Plumbing"**: SEO-only job. Gets the persona card only, no visual tiles (R-08-23).

**Tests that need a human**
- AT-08-08 (an operator takes the taste call).
- AT-08-14 (an operator gives the rights confirmation).
- AT-08-15 (operator review of the provenance flag).
- The first live pilot lock, which needs an identified real client tap and cannot be simulated for acceptance.

Everything else runs unattended in CI against the fixtures.

## Sources
1. https://www.designtokens.org/tr/drafts/format/
2. https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/
3. https://github.com/google-labs-code/design.md
4. https://github.com/google-labs-code/design.md/releases
5. https://github.com/style-dictionary/style-dictionary
6. https://github.com/style-dictionary/style-dictionary/releases
7. https://github.com/dembrandt/dembrandt
8. https://github.com/jnsahaj/tweakcn
9. https://www.w3.org/TR/WCAG22/
10. https://www.relume.ai/
11. https://www.relume.ai/pricing
12. https://resources.relume.io/resources/docs/concept-creation-using-the-relume-style-guide-builder
13. https://newsroom.stitchfix.com/blog/10-billion-interactions-and-counting-on-style-shuffle/
14. https://newsroom.stitchfix.com/blog/how-we-understand-your-personal-style/
15. https://www.framer.com/pricing
16. https://www.framer.com/wireframer/
17. https://paper.design/
18. https://paper.design/pricing
19. https://lawhandbook.sa.gov.au/ch11s06.php
20. https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-1-app-1-open-and-transparent-management-of-personal-information
21. https://github.com/CleanExpo/Synthex (not fetched; internal code read locally)
