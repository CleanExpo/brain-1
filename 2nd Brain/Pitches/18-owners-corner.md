---
type: pitch
component: owners-corner
status: draft
appetite: 2w
sketch: ../Sketches/18-owners-corner.md
grill: ../Grills/18-owners-corner.md
research: "[[owners-corner-research-2026-09-17]]"
rabbit_holes: ["GST treatment of the $99 (accountant)", "partner seat, and whether a partner uses the owner's key", "Gmail/Calendar context (phase 2)", "which games and learning formats come first"]
no_gos: ["CARSI's own AI key paying for any Owners Corner AI use", "AI-generated legal, tax, pay or WHS rules", "'mental health' or therapy wording in product copy", "live charging switched on by an agent (founder flips it)", "any Playground chat going live in this slice", "IICRC or CEC framing on owner courses"]
linear_epic: TBD
created: 2026-09-17
---

# Pitch — Owners Corner, slice 1: the owner tier, "Connect your AI", and the first two paths

## Problem

Trade owners with 5 to 100 staff have nowhere that keeps teaching them after the licence course.
Their number one pain in 2026 is getting paid (57%, ServiceTitan AU 2026). Everything on offer is
built for starting a business, not running one (research page).

Phill wants an AI project manager, coach and assistant for them, the Owners Playground. It must run on
**the owner's own AI account**, so CARSI never pays per chat. That needs a safe way for an owner to
connect their key before any AI feature can exist.

## Price (Phill, 17/09/2026)

**$99 a month, on top of the CARSI yearly membership (A$795 a year), with the first month free to
set up and start.** The owner also pays their own AI credits. So Owners Corner needs two things
active: the yearly membership and the add-on.

## Appetite

**2 weeks.** If it does not fit, fewer course modules get written. The key-connect flow, the
entitlement gate and the add-on checkout are not cut. The checkout was added after the grill set the
appetite, so the course modules are the first thing to shrink.

## Before the build — founder only (one ask)

- **F1.** Confirm the course paths are built as **drafts**. Only you flip a course to published.
- **F2.** Name who reviews the tax, pay and WHS lessons for accuracy before publishing: you, the
  bookkeeper, or an adviser.
- **F3.** Create the $99 monthly Stripe price for Owners Corner and set its ID in the app
  environment. Ask the accountant whether $99 includes GST. Charging stays off until you switch it on.

## What CARSI already has (origin/main @ cded8a81)

- Membership entitlement that fails closed: `src/lib/server/entitlements.ts` (`getEntitlements`,
  `decideMembershipEntitlement`), behind `SUBSCRIPTIONS_ENABLED`.
- OpenRouter client: `src/lib/openrouter/client.ts`, `provider.ts`. It reads only `OPENROUTER_API_KEY`
  today.
- Course engine and pathways: `data/seed/courses-catalog.json`, `scripts/seed-phase2-pathways-quizzes.ts`.
- Onboarding already offers a "Business Owner" persona: `src/components/lms/onboarding-flow.tsx:88`.
- **Name clash:** `'owner'` already means *team owner* in `teams.ts`, `team-member-provision.ts` and
  `team-records.ts`. The new tier must use a different key, **`owners_corner`**.
- I did not find an encryption-at-rest helper in `src/` or `app/` (searched for `createCipheriv`,
  `aes-256-gcm`, `encrypt(`). One must be added.

## The moves

1. **Owners Corner entitlement.** Access needs **both** an active yearly membership **and** an active
   `owners_corner` add-on (trialing counts as active). An admin grant path covers the founding cohort.
   *Verify:* unit tests show four cases. Neither membership is denied. Yearly only is denied. Add-on
   only is denied. Both are allowed. Each is checked on the page and the API.
1b. **The $99 add-on checkout.** A Stripe `mode: 'subscription'` checkout copying
   `app/api/lms/subscription/checkout/route.ts`, with `trial_period_days: 30`. The price comes from a new
   env var, following the pattern in `src/lib/server/org-subscription-price.ts`. The checkout is refused
   unless the yearly membership is active. The trial is once per owner, and the card is taken up front
   like the yearly checkout. A flag keeps it off until Phill switches it on. The webhook updates the
   add-on status with the same out-of-order guard as `LmsSubscription`.
   *Verify:* a route test refuses a user without the yearly membership. A test asserts 30 trial days.
   A test shows a second trial is refused. A replayed or out-of-order webhook test leaves status
   correct.
2. **Encrypted key store.** A new table for the owner's AI connection holds the provider, the
   encrypted key, a key hint of the last 4 characters, timestamps and status. It uses AES-256-GCM with
   a server secret from env. The server refuses to start the feature if that secret is unset, and never
   invents one. Keys are never returned to the browser and never logged.
   *Verify:* a round-trip test; a test that a planted key string never shows in logs or API responses;
   a test that a missing secret fails closed.
3. **Sign in with OpenRouter.** OAuth PKCE (S256). The verifier lives in `sessionStorage`. The server
   route exchanges the code at `https://openrouter.ai/api/v1/auth/keys` and stores the key through
   move 2.
   *Verify:* a route test with the exchange mocked; a wrong-verifier test returns an error and
   stores nothing.
4. **Paste your own key.** OpenRouter, OpenAI, Anthropic or Google. The provider is chosen by the owner
   and never guessed from the key's shape.
   *Verify:* validation tests; the key goes to the store and nowhere else.
5. **"Test my key".** One tiny call on the owner's key reports working, invalid or out of credit in
   plain words. It never falls back to CARSI's key.
   *Verify:* a test proves the CARSI key is never read on this path, by planting a CARSI key and
   asserting it is unused.
6. **Disconnect.** Deletes the stored key immediately.
   *Verify:* the row is gone and the next "test my key" reports not connected.
7. **Owners Corner home.** A member page showing the two paths, plus a Playground card reading
   "Connect your AI" or "Connected (…abcd)". The Playground itself says "coming soon", because its
   five safety blockers are slice 2.
   *Verify:* a reticle flow check, and the non-member path is denied.
8. **Running the Business** and **Getting Paid**, as draft paths. They follow
   `carsi-course-production`: `iicrcDiscipline: null`, `cecHours: 0`, AU English, AUD, metric,
   "educational, not legal or financial advice" in every module, and the owner-lesson format (what it
   means this week, do this, avoid, source, template). Module 1 of each is written in full. The rest
   are outlines if time runs short. Toolbox talks are taught as "prove you consulted".
   *Verify:* `check:iicrc-terminology`, `check:iicrc-compliance`, `check:cec`, `check:au-english`, and
   seed idempotency.

## Done means

`npm run type-check`, lint, unit tests and build pass. The CARSI guards pass. A reticle flow check
covers connecting, testing and disconnecting a key. The release gate's independent review runs on
the exact final commit. Nothing is published, charged live, or sent to real owners.

## Next slices (shaped, not in this pitch)

- **Slice 2: the Owners Playground.** The Clear Head, plans, and generated practice built from
  reviewed lessons. It is gated by five blockers: crisis interrupt (proven by a planted message),
  warranted disagreement, session caps, no training on entries, and delete-everything. Context comes
  from CARSI only.
- **Slice 3: the Round Table.** The NRPG Forum design, plus measurement, after its legal and privacy
  gates.
- Then AI for the Admin Hour, then Own Your Numbers, Keeping Your Apprentice, Exit-Ready, Benchmark
  Pulse, and the Tender and Evidence Pack.
