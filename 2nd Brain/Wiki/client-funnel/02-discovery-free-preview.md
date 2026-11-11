# 02 Discovery and free preview

## What the client sees and does
Fills the 'Prefer to talk first?' form or asks for a free preview (sample card / site check).

## What the system does in the background
Lead saved to crm_leads with a timeline entry; alert to contact@; reply drafted for approval.

## How it maps to what Phill did
Phill's card and site were built first as the free sample everyone else sees.
Source: /Volumes/Mini Mini 2T Storage/session-handoffs/card-paying-client-system-2026-10-25.md (Job 1 steps 1-2); /Volumes/Mini Mini 2T Storage/ops/SHARED-KNOWLEDGE.md (PR #1273 Mailtrap lead alerts, draft)

## Exists today vs missing
EXISTS: form saves lead. MISSING: alert send (waits on Rana's Mailtrap key), reply templates, a defined free-preview offer.

## Proof check
Fake lead creates a crm_leads row and a contact@ alert within minutes.
