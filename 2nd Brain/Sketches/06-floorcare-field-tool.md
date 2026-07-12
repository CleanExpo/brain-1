---
type: sketch
component: floorcare-field-tool
status: draft
created: 2026-07-06
---

# Sketch — Floor-Care field tool (Carpet Cleaning vertical)

Fat marker. Feeds the Carpet vertical activation per [[05-master-plan-v4-delta]]. Feasibility base: [[2026-07-06-floorcare-field-tool-feasibility]].

## Shape

- FORK the RestoreAssist neutral shell (~45 models: auth, orgs/workspaces, clients+portal, invoicing+Xero, estimates, cost library, Stripe tiers, media, notifications, support, audit)
- REPLACE the domain spine: insurance-claim/Inspection OUT, maintenance-program/job-visit IN
  - case = cleaning job or recurring program (schools/childcare/commercial contracts)
  - evidence = before/after media + surface condition, not psychrometrics
  - output = program report + compliance record, not insurer claim pack
- CONTENT from CARSI floor-care courses (published program = the knowledge base seed)
- REGISTER as Concierge OS carpet-cleaning pack ("case = cleaning job; panel = operators"), CARSI as credentialing source
- BRAND: own name (working: FloorCare Assist), never RestoreAssist-branded — RA's restoration credibility stays pure
- FIRST CUSTOMER: CCW operators (Toby's network) — the vertical's operator panel

## NO-GOS
- No industry flag threaded through RestoreAssist — RA stays restoration-only
- ClaimType.CARPET water-damage work STAYS in RA (it is restoration, not floor care)
- No build before the Carpet activation gate passes (CCW cash flow + Toby signed + no open security incidents)
- No IICRC/CEC claims on the non-IICRC floor-care content (line already drawn in CARSI commit 0ec22e7e)

## RABBIT HOLES
- RABBIT HOLE: R5 in Concierge OS spec — shared vs isolated CRM data plane for the pack
- RABBIT HOLE: de-hardcoding lib/brand.ts + lib/pricing.ts in RA first (M-sized, benefits both products) — sequence before or inside the fork?
- RABBIT HOLE: pricing — $99/mo RA-style per-operator SaaS vs bundled with CARSI $1,295/mo onboarding program
- RABBIT HOLE: fork mechanics — template repo vs extracted shared packages (see [[nextjs-lib-to-shared-package-extraction]] lesson)
- RABBIT HOLE: content IP ownership — the floor-care program lives in CARSI; before the field tool embeds it, settle which entity owns/licenses it (CARSI vs Unite-Group vs the vertical sub-body) and on what terms
- RABBIT HOLE: CARSI floor-care billing — $1,295/mo is priced but "provisioned manually; recurring billing not yet wired" (courses-catalog.json:3098); the Stripe subscription build is a prerequisite for bundled pricing

## Appetite (proposed, pitch to confirm)
6w for first sellable slice: job intake → visit evidence → program report → invoice, one real CCW operator live.

## Next step
/grill-me this sketch when the Carpet activation gate is close to passing. No code before the grill.
