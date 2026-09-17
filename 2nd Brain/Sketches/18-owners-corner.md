---
type: sketch
component: owners-corner
status: grilled
business: carsi
research: "[[owners-corner-research-2026-09-17]]"
rabbit_holes: [gmail-calendar-phase-2, pricing, partner-seat, crisis-partner-referral, multi-tenant-context, first-game-formats]
no_gos: [therapy-or-diagnosis-claims, carsi-key-pays-for-playground, ai-generated-legal-tax-pay-rules, human-coach, generic-ai-101, group-pricing-discussion, referral-network, round-table-recording, emotion-inference-without-consent]
created: 2026-09-17
---

# Sketch 18 — Owners Corner (inside CARSI)

## What it is (plain words)

A members' area inside CARSI for people who **own** a trade business (under 100 staff or under
$10m). CARSI teaches technicians. Owners Corner looks after the person who signs the pay cheques.

It has ten parts. Four are Phill's ideas made stronger. Six are new, picked from what Australian
trade owners said hurts most in 2025 and 2026.

## The shape

```
  OWNER TIER (own role, own price) ──────────────────────────────┐
     │                                                            │
     ├── LEARN   2 Running the Business   5 Getting Paid           │
     │           4 AI for the Admin Hour  6 Own Your Numbers       │
     │           7 Keeping Your Apprentice 8 Exit-Ready            │
     │                                                            │
     ├── OWNERS PLAYGROUND  (AI: project manager + coach + assistant)
     │           1 The Clear Head, plans, generated games and tasks │
     │           runs on the OWNER'S own AI key, locked until set   │
     │                                                            │
     ├── MEET    3 The Owners Round Table (5-10 owners, monthly)   │
     │                                                            │
     └── PROVE   9 Benchmark Pulse   10 Tender and Evidence Pack   │
                                                                  │
  Margot reads LEARN progress + ROUND TABLE commitments + PULSE ──┘
  into THE CLEAR HEAD, so she never starts from scratch.
```

## The ten parts

1. **The Clear Head.** Write or talk it out. Margot turns it into a page, a one-screen picture and one
   next step. NASBO and crisis lines always showing.
2. **Running the Business.** A continuing course path: legal, tax and Payday Super, pay and awards,
   WHS and "prove you consulted", insurance, contracts, reputation. Every lesson ends in a tool.
3. **The Owners Round Table.** The NRPG Owners Forum design, renamed and reused.
4. **AI for the Admin Hour.** Worked trade examples only, plus "what never to paste".
5. **Getting Paid.** Quote to cash. Terms, deposits, progress claims, reminder scripts.
6. **Own Your Numbers.** Price for margin, alone. Never priced as a group.
7. **Keeping Your Apprentice.** The first 90 days are the owner's job.
8. **Exit-Ready.** Build a business that sells without you before the CGT change on 01/07/2027.
9. **Benchmark Pulse.** Quarterly numbers, shown against a de-identified band.
10. **Tender and Evidence Pack.** Licences, insurances, SWMS and training records in one export.

## Connection lines (what talks to what)

- Owner tier → gates every part (server-side, fails closed, reuses `getEntitlements`).
- Course parts → CARSI course engine and pathways (no new engine).
- Playground → Margot on the owner's own key (Sign in with OpenRouter, or paste a key), stored
  encrypted server-side, never logged. CARSI's key is never a fallback. Generated practice is built
  from reviewed CARSI lessons and marked "AI-made".
- Round Table → owned LiveKit room (DR-Sandbox prototype), commitments written back to CARSI.
- Pulse → one small metrics table; only bands leave it.
- Evidence Pack → team records and credentials already in CARSI.

## Grill result (17/09/2026)

Resolved in [[Grills/18-owners-corner]]. Slice 1 (2 weeks): owner tier, both key-connect paths,
encrypted key store, "test my key", Running the Business and Getting Paid as drafts.

## RABBIT HOLES:

- Gmail and Calendar in The Clear Head (phase 2). Consent flow and a reader that cannot write memory.
- Price DECIDED 17/09/2026: $99/month on top of the yearly membership, first month free. Open:
  GST treatment (accountant).
- Partner seat.
- A formal referral arrangement with Beyond Blue or Lifeline (none found; needs a direct approach).
- Moving the Pi-Dev-Ops personal-context pipeline from one tenant to many.
- Whether a partner uses the owner's AI key.
- Which games and learning formats come first.

## NO-GOS:

- Any therapy, counselling or diagnosis claim, or the words "mental health" in product copy.
- A generic "AI 101" course.
- Any group discussion of prices, costs, margins, wages, customers or tenders.
- A member referral or lead-swap network.
- Recording or keeping a transcript of a Round Table.
- Guessing an owner's emotional state without their consent.
- CARSI's own AI key paying for Playground use.
- AI-generated legal, tax, pay or WHS rules.
- A human coach (Phill, Q8).
