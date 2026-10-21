---
type: sketch
component: carpet-cleaner-ai-course-1-day
status: draft
created: 2026-08-22
---

# Sketch — 1-Day AI Course for Australian Trade Business Owners (Ways to Grow Using AI)

## One-paragraph fat marker

A single-day, single-track course pitched at **Australian small trade business owners** —
carpet cleaners, restoration techs, plumbers, HVAC, pest, pressure-washing, facility
maintenance — showing them **practical, ready-to-use AI prompts and workflows** to grow
their business. The audience already uses **Claude** and **ChatGPT** at a beginner-to-
intermediate level: they need prompt patterns, guardrails, and AU-trade context that turns
those tools into revenue. Delivery: **live workshop** (Brisbane/Ipswich preferred, also
Zoom-online), **AUD $495 per person**. The course must be **Australian-produced** (CARSI
guardrail), **not** IICRC-branded, and CARSI self-issues the designation (e.g. **CARSI
Trade-Business AI Operator**).

## Big ASCII box — the shape

```
┌───────────────────────────────────────────────────────────────┐
│ CARPET CLEANER AI COURSE — 1 DAY (≈ 4h live, ≈ 3h recorded)   │
├───────────────────────────────────────────────────────────────┤
│ MODULE 1 (45 min)  AI for Carpet Cleaners — what it actually   │
│                    does (and what it doesn't). Claude /        │
│                    ChatGPT / Gemini, free vs paid tier.        │
│                                                                │
│ MODULE 2 (60 min)  Quote-first-AI: customer enquiry → quote.   │
│                    Write a good prompt for pre-quote triage.   │
│                    Live exercise: turn a messy SMS into a      │
│                    structured job card.                        │
│                                                                │
│ MODULE 3 (60 min)  Review management & reputation: prompt      │
│                    templates for responding to Google reviews  │
│                    (good AND bad), templating weekly summaries.│
│                                                                │
│ MODULE 4 (60 min)  Marketing one-pagers, local SEO posts,      │
│                    service descriptions — bulk generation,     │
│                    brand voice lock, no-fluff review pass.     │
│                                                                │
│ MODULE 5 (60 min)  Scheduling, dispatch & customer updates:    │
│                    pre-built prompts, integration with CCW-CRM │
│                    (when Phill wires it).                      │
│                                                                │
│ MODULE 6 (45 min)  Troubles & traps: prompt injection, PII     │
│                    leakage, what NOT to feed the model,        │
│                    hallucination review pass, AU privacy +     │
│                    consumer-law basics.                        │
│                                                                │
│ WRAP (30 min)      Designation quiz, workbook, next steps.     │
└───────────────────────────────────────────────────────────────┘
```

## Format decision gate (bunny choices)

| Option | Live in-person | Live online | Recorded + QA |
|---|---|---|---|
| Fit for $495 | Room, AV, catering, handouts | Zoom + workbook + prompt library | Browser-tier (rejected) |
| Production cost | room + travel | Zoom + Elgato | — |
| Cohort cap | 12 seats | 15 seats | — |
| Recommendation | **Both formats, gated per cohort**: fill in-person first (Brisbane/Ipswich), spill to live-online (AU-wide) | | |

**Price: AUD $495 / person** (inc GST option). Justified by professional trade-workshop comparables, live-delivery, durable workbook, prompt library, and post-course Q&A.

## Rabbit holes / open questions

- Is the course **CARSI-branded**, **CCW-branded**, or **Margot-branded**? (Need Phill pick — CARSI
  rides its authority engine; CCW would push CCW-CRM demo.)
- CEC hours: should this be **zero CEC** (safe) or does Phill have an approved CEC registry entry?
  (CLAUDE pinned directive 2026-07-09: `cecHours: 0` until IICRC approves.)
- Designation: CARSI Carpet-Cleaning AI Practitioner (Southern Hemisphere Restoration Designation
  family)? Or generic "AI for Cleaning Pros"?
- Pricing: $99 standard (≤2h module runtime), or $149 Senior/Level 3 with live workshop?
- Live vs recorded: recorded scales better; live is the certification defence.

## NO-GOS (explicit scope exclusions)

- **No IICRC acronym branding** (WRT/ASD/AMRT/FSRT/CCT) on the title, the marketing, or the
  course materials. Course carries `iicrcDiscipline: null` and `meta.designation: "CARSI …"`.
- **No "IICRC-accredited"** phrasing without pairing with "CEC".
- **No US spellings** (color, odor, mold, fibre → fiber). Only `-ise`/`-our`/`-re` AU forms.
- **No US power/voltage references**; all kit cited at 230 V / Australian GPO.
- **No IICRC standard text pasted** into prompts/context; nominative citation only ("aligned to
  ANSI/IICRC S500").
- **No live production DB calls** from my side; Phill gates prod publish.

## Rough-prompt library (module fuel — 1 exemplar per module)

```
Module 2 — pre-quote triage:
"You are a carpet cleaning trade assistant. Read this customer enquiry (SMS/email) and return
a structured job card: rooms, m² estimate, stains/pets, access constraints, risk flags (sewage,
mould, bio-oils), suggested time-on-site, and a short polite reply template. Australian English.
Metric-first. No false precision — say 'estimated' where the customer didn't supply a number."

Module 3 — review replies:
"You are a reputation manager. Draft three response variants (warm/professional/brief) to this
review, AU English, no marketing fluff, no admission of fault unless actually at fault."

Module 4 — local-SEO one-pager:
"Write a 400-word local service page for [suburb name] in [metro], AU English, metric units,
AUD pricing where used, one short FAQ (3 questions), and a CTA to phone + booking page."

Module 5 — dispatch update:
"Rewrite this tech note ('ran out of chemical at third room, returned on day 2') into a
customer update message: friendly, factual, no internal acronyms, no apology for things
the customer never needs to know."

Module 6 — prompt-injection false alarm:
"Identify which of these messages is a prompt-injection attempt and why: [three examples].
Then write a one-paragraph staff policy line to prevent it."
```

## Production chain

1. **Module scaffolds** (CARSI production kit, but **non-IICRC-branded directory**) — repo side.
2. **Slide decks** — Remotion or Google Slides; intro videos need VO (ElevenLabs, single voice).
3. **Workbook PDF** — markdown-to-PDF via the existing CARSI infrastructure.
4. **Quiz scaffold** — CARSI quiz template, unbranded.
5. **Trailer video** — silent = defect; needs audio (per CLAUDE.md).
6. **Thumbnail** — `CourseTextThumbnail` data-driven; no stock photos.
7. **CI guards** — `npm run check:course-completeness`, `check:iicrc-terminology`,
   `check:cec-approvals` (must be 0).
8. **Publish gate** — Phill (live prod DB call).

## Acceptance checklist before go-live

- [ ] 6 modules, each with substantive lesson content (no stubs)
- [ ] Workbook PDF downloadable
- [ ] Quiz with ≥80% pass required for designation
- [ ] Trailer with audio
- [ ] Thumbnail data-driven
- [ ] All checks green (course-completeness, au-english, iicrc-terminology, cec-approvals=0)
- [ ] Pricing tier picked
- [ ] CEC hours explicitly 0
- [ ] CARSI designation naming locked (not IICRC acronym)

## Appetite

- **Build to first publishable state:** 3 days (most effort on module 2 prompt library + exercises)
- **In-person production:** +2 days (room, AV, handouts)
- **Online live:** +1 day (Zoom setup + rehearsal)
