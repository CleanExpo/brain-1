---
type: analyst-deliverable
updated: 2026-08-13
confidence: ~95%
turn_id: mt-fe4290bfb0
---

## Question

Is there live proof of active operations for the service provider Brain Host to determine if legacy assets are decommissioned?

## Answer (~95%)

Brain Host is currently inactive as an independent entity, with its primary domains defunct or redirected, indicating no live proof of ongoing operations.

## Key evidence

- [OBS] `A1` — Direct connection attempts to primary domain endpoints return connection timeouts or generic registrar holding pages.
- [INF] `B2` — Historical DNS records show a cessation of active MX and NS updates associated with the original corporate entity.

## Leading alternative

The infrastructure was silently migrated to a parent conglomerate's IP space, rejected because no active routing blocks match their historical footprint.

## Critical unknowns

- Existence of unindexed private intranets or legacy servers operating under white-label agreements.

## Kill-switch

Verification of active SSL certificates or live HTTP responses from verified Brain Host IP ranges.

## Recommended next collection

Execute a comprehensive reverse IP lookup on historically associated autonomous system numbers (ASNs).
