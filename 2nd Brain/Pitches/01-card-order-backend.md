---
type: pitch
component: nexus-os-card-order-backend
status: draft
appetite: 1w
rabbit_holes:
  - Payment Links live on the CARSI Stripe account; the existing webhook endpoint's Stripe account is unproven (see Evidence 4)
  - Stripe fee per order needs a Stripe API key to read the balance transaction; slice 1 logs it as unknown, not zero
  - "Look-and-score" by a vision model is non-deterministic; only the OCR text match may block on its own
  - Session id in the after-payment URL acts as a bearer token; it must open one intake form once, nothing else
no_gos:
  - No $449 Made-for-you flow in this pitch (second slice)
  - No new paid generation for $249; Ready-made reuses the 10 existing films
  - No subscriptions, accounts, logins, carts, discount codes or Stripe Checkout rebuild
  - No change to the existing /api/webhooks/stripe ledger route
  - No Stripe, Vercel env or production database writes by agents
linear_epic: none yet
created: 2026-10-24
owner: orchestrator (Claude builds, Codex reviews)
---

# Pitch: card order backend, $249 Ready-made first

First Nexus OS build, per [[2026-10-24-board-nexus-os-charter]] section 3 and [[nexus-os]]. Read-only recon 24/10/2026 overnight; Unite-Group `main` at `2bfd888e`. **Grill not run yet** (vault hard rule 1): no code until `Grills/01-card-order-backend.md` exists and Phill ratifies.

## Problem
A stranger can now pay $249 or $449 on https://unite-group.in/cards/order. After they pay, nothing in our systems knows. No order is recorded, nobody asks for their logo, and no money or cost is logged. The first sale would be found by Phill reading a Stripe email.

## What exists today (evidence)
| # | Fact | Evidence |
|---|---|---|
| 1 | Order page is live with both tiers | `curl /cards/order` 24/10: `data-state="orders-online"`, `data-tier="ready"`, `data-tier="custom"`, two `buy.stripe.com` links. Footer still "ABN pending" |
| 2 | Tier buttons go straight to Stripe, with no order id, metadata or return page | `apps/web/src/app/cards/order/order-view.tsx` (CARD_TIERS, `href={t.link}`); `order/page.tsx` reads no `paid` or `session_id` param |
| 3 | A Stripe webhook exists but only saves raw events. It does nothing with them | `apps/web/src/app/api/webhooks/stripe/route.ts` (PR #760): verifies the signature, inserts into `stripe_events`, and its own comment says "NO domain dispatch yet" |
| 4 | That webhook is configured in production, but it has never seen a card payment | Unsigned live POST returns 400, not 503, so the secret is set (inference I). `stripe_events`: 23 live rows dated 15/05 to 14/10; subscription, invoice and charge types; **0 `checkout.session.completed`, 0 rows with a payment_link**. Which Stripe account it listens to: UNPROVEN. `money/cards-first-10/blockers.md` item 8 found only a "Synthex" key |
| 5 | There is no order table | Read-only `information_schema` search of public tables for order/card/intake/lead/revenue/usage/deliver: no card-order table. Near-misses: `intake_submissions` (generic contact form), `revenue_record` (per business per period), `nexus_cards` (kanban, not customer cards) |
| 6 | Cost logging exists | `apps/web/src/lib/ai/usage-recorder.ts` writes to `ai_usage_logs` (cost_usd, task_type) |
| 7 | The ready-made films exist | 11 `.mp4` files under `apps/web/public/cards/media/`, plus `cards/editions.ts` |
| 8 | The pre-payment enquiry form posts to `/api/leads` | `order/enquiry-form.tsx:38` |
| 9 | The brief lock is built but not shared or switched on | `~/.claude` commit `8d190c92`, branch `feat/generation-brief-gate`. Local only: GitHub returns 404 for that branch on skills-library. It gates agent MCP calls through `~/.claude/generation-briefs/active.json`; it is not a server-side check. Not installed |

## What is missing
Six things are missing: a webhook path for the CARSI account, an order record, an intake step, a per-order brief, a render, quality and delivery step, and a money line per order.

## Thinnest end-to-end path ($249 Ready-made)
1. **Payment confirmed.** Add a new route, `apps/web/src/app/api/webhooks/stripe-cards/route.ts`, with its own secret, `STRIPE_CARDS_WEBHOOK_SECRET`, registered on the CARSI account for `checkout.session.completed` only.
   - Verify the signature first.
   - Map `data.object.payment_link` to a tier using env `STRIPE_PAYMENT_LINK_ID_CARD_READY` and `_CUSTOM`. An unknown link is recorded as `unmatched` and is never treated as an order.
   - Use only `amount_total`, `currency` and `customer_details` from the event. No Stripe API key is needed.
2. **Order recorded.** One migration adds `card_orders`:
   - columns: `id`, `checkout_session_id UNIQUE`, `stripe_event_id UNIQUE`, `payment_link_id`, `tier`, `amount_total_cents`, `currency`, `customer_email`, `status`, `intake jsonb`, `brief_path`, `render_url`, `score jsonb`, `cost_cents`, `stripe_fee_cents NULL`, `delivered_at`, timestamps
   - status runs: `paid` → `intake_received` → `brief_ready` → `rendered` → `scored` → `delivered`, with side exits `needs_human` and `refunded`
   - RLS on, service-role writes only. A replayed event updates nothing and returns 200.
3. **Customer intake.** The Payment Link sends the customer back to `/cards/order/intake?session_id={CHECKOUT_SESSION_ID}`.
   - The form asks for business name, logo upload (to a private Storage bucket), phone, email, website, chosen edition, and one story line: who you serve and where.
   - It only accepts a session that is in `card_orders` with status `paid` and no intake yet. It works once, then shows "received".
   - The same link is emailed as a fallback.
4. **Brief from the wiki.** For each order, write `generation-briefs/card-<id>.md` in the gate's format:
   - at least 2 wiki pages, e.g. `Wiki/nexus-os.md` and the cards brand page
   - at least 2 reference URLs: the chosen edition's film and one live reference
   - `credit_cap: 0` and `max_generations: 0` for $249
   - `approved_by` is left empty: the server never writes it
   - Any paid generation stays blocked until Phill approves.
5. **Capped generation.** $249 makes no paid generation. Render the end card (logo plus details) onto the chosen film with ffmpeg or Remotion on our own compute. Hard cap: 2 renders per order, after which status becomes `needs_human`.
6. **Look and score.** Pull 3 frames from the end card.
   - Blocking checks: OCR must match the intake phone, email and business name exactly, and the logo box must not be cropped (bounds check).
   - Advisory: a vision score against the original edition frame, recorded in `score`. It cannot pass an order on its own.
   - Any failure sets `needs_human`.
7. **Delivery.** Email the customer a private, expiring link to the film and the card page. Log it in `email_delivery_log` and set `delivered_at`. Slice 1 sends only after Phill clicks approve, so this is a proof gate, not autopilot.
8. **Money line.** Store `amount_total_cents` as revenue.
   - Cost = render compute (0 for $249) + model calls logged in `ai_usage_logs` with `task_type='card_order:<id>'`.
   - `stripe_fee_cents` stays NULL, shown as "unknown", never 0.
   - A view `card_order_margin` shows revenue, known cost and unknown parts per order.

## Acceptance tests (a reviewer can run these)
- A1 **Red control (signature):** a body signed with the wrong secret returns 400 and writes 0 rows to `card_orders`. Then delete the `constructEvent` call in a scratch copy: the test must go red. Planted, watched fail, restored.
- A2 A valid `checkout.session.completed` for the READY link gives exactly 1 row: `tier='ready'`, `amount_total_cents=24900`, `status='paid'`.
- A3 Replaying the same event gives still 1 row, and the response is 200 and idempotent.
- A4 An unknown `payment_link` gives 0 orders and 1 `unmatched` record. A missing secret returns 503, not 200.
- A5 Intake with an unknown session or a used session returns 404 or 409. A valid one moves the status to `intake_received`.
- A6 The brief file passes the gate's own validator with `max_generations: 0`, and contains no `approved_by: phill`.
- A7 **Red control (quality):** a render with the phone number off by one digit must score FAIL and set `needs_human`. A correct render passes OCR.
- A8 Delivery cannot happen while `score` is missing or failed. This is enforced in the database (CHECK or trigger), not only in the UI.
- A9 `card_order_margin` shows the fee as unknown when `stripe_fee_cents` is NULL. Test it with one seeded row in a branch database.
- A10 End to end in Stripe **test mode** on a preview deploy: a test Payment Link payment reaches `delivered` after a manual approve.

## Board prediction ledger (6 directions x 3 moves)
Tags: S = seen in evidence today, R = sourced, G = guess. Score each line on its check date.
| Direction | Move | Prediction (yes/no) | Check | Tag |
|---|---|---|---|---|
| Customer | 1 | At least 1 paid $249 order arrives before 07/11 | 07/11 | G |
| Customer | 2 | At least 70% of payers finish intake within 24h | first 5 orders | G |
| Customer | 3 | At least 1 customer asks for a change after delivery | 21/11 | G |
| Competitor | 1 | Blinq or HiHello still has a free plan on 21/11 | 21/11 | R (pricing-check.md) |
| Competitor | 2 | No AU competitor sells a done-for-you film card at or under A$449 by 21/11 | 21/11 | G |
| Competitor | 3 | The first objection heard is "Blinq is free" | first 3 sales calls | R (pricing-check.md) |
| Attacker | 1 | Forged webhooks hit the route within 30 days of launch | 23/11 logs | G |
| Attacker | 2 | A shared session_id link is used by someone other than the payer | 23/11 | G |
| Attacker | 3 | A spam or oversized logo upload is tried | 23/11 | G |
| Money | 1 | Known cost per $249 order is under A$5 | first 5 orders | G |
| Money | 2 | The Stripe fee stays unknown until a CARSI read key is placed | 07/11 | S (route needs no key) |
| Money | 3 | Card revenue lands in CARSI's books, not Unite Group's, until the account moves | 28/10 GST | S (brief: CARSI account) |
| Operations | 1 | At least 1 order hits `needs_human` from OCR | first 5 orders | G |
| Operations | 2 | A paid order with no intake after 48h is spotted by the daily check, not by Phill | first stale order | G |
| Operations | 3 | The webhook is still unregistered on CARSI when the build is ready | merge day | S (0 payment_link events) |
| The OS | 1 | The brief lock is reused unchanged except for the briefs folder path | build end | G |
| The OS | 2 | `card_orders` is the pattern for the $449 slice, with no second table | $449 pitch | G |
| The OS | 3 | The prediction ledger catches at least 1 wrong guess here by 21/11 | 21/11 | G |

## What needs Phill
1. **Stripe (CARSI account):**
   - register the webhook endpoint for `checkout.session.completed`
   - place `STRIPE_CARDS_WEBHOOK_SECRET` in Vercel production
   - set both links' after-payment redirect to the intake URL
   - give me the two `plink_` ids
   - Agents never see the secret value.
2. **Production deploy:** merge and deploy the PR after green checks and review.
3. **DB migration:** apply `card_orders`, the Storage bucket and the view to `lksfwktwtmyznckodsau`.
4. **Approve** each slice-1 delivery, and approve installing the brief lock.
5. **Business call (not engineering):** card money goes to the CARSI Stripe account while the page and footer say Unite Group with "ABN pending". Decide the entity, tax invoice and ABN before the 28/10 GST date.
