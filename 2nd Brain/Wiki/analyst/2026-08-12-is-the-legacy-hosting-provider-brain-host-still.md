---
type: analyst-deliverable
updated: 2026-08-12
confidence: ~95%
turn_id: mt-76bd5fd3c4
---

## Question

Is the legacy hosting provider 'Brain Host' still operating active live servers, serving to decide whether to retire monitoring signatures?

## Answer (~95%)

Brain Host active web hosting infrastructure is entirely offline, with remaining domains redirected or parked.

## Key evidence

- [OBS] `A1` — Active DNS resolution for primary Brain Host control panels and nameservers has failed consistently over the past 180 days.
- [OBS] `B2` — Historical IP space associated with Brain Host ASN has been reassigned to other hosting entities.

## Leading alternative

The infrastructure is operating under a stealth or rebranded ASN, which was rejected because no active customer portals or support channels respond to verification attempts.

## Critical unknowns

- Whether specific legacy virtual private servers remain active under unlinked parent company infrastructure.

## Kill-switch

Discovery of active, authentic Brain Host billing portals resolving on public IP space.

## Recommended next collection

Perform a comprehensive passive DNS sweep on historical Brain Host IP blocks to identify any active subdomains.
