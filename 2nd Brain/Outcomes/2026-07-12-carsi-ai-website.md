---
type: outcome
component: carsi-ai-website
status: shipped
created: 2026-07-12
---

# CARSI AI Website — v1 prototype shipped (live Artifact)

Built the **CARSI AI Website** on Phill's instruction, grounded in the vault's AI-website concept
([[ai-websites-gold-rush-ponte-2026-07-08-ingest]]): the Nick Ponte "positioning flip" — sell a clean
website with the agent + automation built in under the hood, so it "stops being a website and becomes an
employee."

## What shipped
A working, self-contained, shareable front-end that **demonstrates the concept on itself** (not just
describes it):
- **Live AI Course Advisor** in the hero — client-side, knowledge-grounded on the real 43-course CARSI
  catalogue; maps a role → pathway → CARSI designation + price; answers CEC / pricing / subscription.
- **Old brochure site vs CARSI AI website** contrast (the sell-sheet, adapted to a training co).
- **Under the hood** — the six-system suite (advisor, student CRM, unified inbox, enrolment automation
  flows, reputation engine, social planner) grounded to CARSI.
- **The offer** — 43 Australian-produced courses, the $29/$49/$99/$149 duration ladder + $149 senior
  (Mould Level 3), subscription = full library, CARSI designation + IICRC CEC dual value.
- **Lead capture → CRM + automation demo** — the visitor's own details drop into an admin CRM panel and
  a 6-step enrolment automation illuminates in sequence (verify → welcome within the hour → SMS 24h →
  day-2 follow-up → callback booked). Data stays client-side.

Design: deep restoration-teal ground + Australian ochre-gold accent (water + fire), grotesque display over
old-style serif, a mono "under-the-hood" layer; light + dark themed; reduced-motion respected.

**Compliance (licence-critical, verified):** "IICRC CEC Accredited" only (0 banned "IICRC Accredited" /
"IICRC certified with CARSI"); CARSI Southern Hemisphere Restoration Designations wording; AU English.

## Evidence
- Live Artifact (private, shareable from its page): https://claude.ai/code/artifact/b8d4b2d4-2bfd-4120-ae3e-1b5a4ddb9251
- Source: `~/.claude/jobs/135142f4/tmp/carsi-ai-website.html` (JS `node --check` clean).

## Prototype vs production (what's still missing)
The advisor, CRM and automation run **client-side to demonstrate the model**. Production needs the live
LLM advisor, a real student CRM + unified inbox, the enrolment-automation backend (the n8n-style
triggers), real click-to-call / phone number, and hosting on carsi.com.au. This mirrors the estate
`ai-website` skill's Phase-2 (Unite-Group `apps/web` agent/CRM/drip).

## Next action
Founder review of the live Artifact → decide: (a) evolve this front-end into the production build on the
estate `ai-website` pipeline, or (b) keep as the concept/demo. No approval blockers — build was explicitly
requested; Artifact is private until Phill shares it.
