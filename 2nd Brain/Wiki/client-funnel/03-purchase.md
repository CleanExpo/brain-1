# 03 Purchase (card or plan)

## What the client sees and does
Chooses Card Ready-made $249 or Made for you $449 (GST incl., +$199 each extra business) or a Grow plan, pays by Stripe link.

## What the system does in the background
Stripe event saved. Should create a client record and start setup.

## How it maps to what Phill did
Phill approved prices; CARSI Pty Ltd Stripe links kept 26/10 and checked live on /cards/order.
Source: /Volumes/Mini Mini 2T Storage/ops/jobs.json (J1 done 26/10 12:20); ~/unite-group/apps/web/src/app/grow/packages.ts (Local Growth $495+$397/mo etc., code says EXCLUDES GST); /Volumes/Mini Mini 2T Storage/session-handoffs/card-paying-client-system-2026-10-25.md step 3

## Exists today vs missing
EXISTS: live card links. MISSING: webhook does nothing after payment ('NO domain dispatch'), no client_reference_id, no test order ever run, Grow links env-only; Starter $99/mo not found in local code; Grow GST wording conflicts with brief.

## Proof check
Stripe TEST payment creates a client record and a thank-you, signed-out.
