---
title: "Client journey map — from first contact to delivered work"
type: hub
captured: "2026-10-22"
tags: [client-journey, framework, hub, unite-group, synthex]
---

# Client journey map: from first contact to delivered work

This map covers the whole journey a client takes with Unite Group's AI agency. It starts when they find us. It ends when the finished work is live where they want it (their website, YouTube, social, or files handed back) and is reporting results.

The journey is broken into **13 stages and 4 cross-cutting layers**. Each one has its own framework note with the same sections:
- what it looks like
- how to build it
- who already does it
- open-source candidates
- what we have
- the gap
- the voice angle
- where a human is still needed

Phill asked for this on 22/10/2026: "map out that whole transaction", research each part, find who already does it and what open-source exists, keep humans out of the loop where possible, and let the client "just talk to it" on their phone.

## How this fits what already exists
- **This map generalises** the website-redesign Stages A–F in [[ai-service-ideas-catalogue]] to every service: website, video, YouTube, SEO, social. Stages A–F remain the worked example; the stage notes link back to them rather than repeat them.
- **The engine underneath** is the SFC v1 spec (`Specs/sfc-v1-website-redesign/spec.md`): customer → Nexus → Synthex → return, with a state machine, five checkpoints and a signed admission record. CJ-X3 is that spec seen from the client's side.
- **Who owns what:**
  - Nexus (Unite-Group) owns everything the client touches: conversation, sign-up, proposal, payment and portal.
  - Synthex owns production and return.
  - Synthex is internal (FD-8): it never takes payment and is never framed as a product for sale.

## The stages

| # | Stage | Owner | What the client experiences | Note |
|---|---|---|---|---|
| 01 | Discovery | Nexus | Finds us through search, AI answers, Google Business Profile, a referral, or a free instant check of their site | [[cj-01-discovery]] |
| 02 | Conversation and qualification | Nexus | Talks to an AI (call, chat, WhatsApp) that understands what they need and answers from approved facts | [[cj-02-conversation-qualification]] |
| 03 | Sign-up and identity | Nexus | Confirms pre-filled details (ABN, site, addresses) instead of typing them | [[cj-03-signup-identity]] |
| 04 | Access and connections | Nexus → Synthex | Grants access to Search Console, Analytics, Business Profile, CMS, YouTube, socials from one link | [[cj-04-access-connections]] |
| 05 | Analysis and initial review | Synthex | Gets a first review of their current presence within minutes, before sign-up ends | [[cj-05-analysis-initial-review]] |
| 06 | Proposal, scope and agreement | Nexus | Reads a fixed-scope proposal, asks questions, accepts it; the scope is frozen | [[cj-06-proposal-scope-agreement]] |
| 07 | Payment and commitment | Nexus | Pays the deposit or first instalment; work starts only once it clears | [[cj-07-payment-commitment]] |
| 08 | Creative direction | Synthex | Ticks or rejects a few direction cards built from their own photos | [[cj-08-creative-direction]] |
| 09 | Production | Synthex | Nothing to do; agents build from the frozen scope and choices | [[cj-09-production]] |
| 10 | Quality assurance | Synthex | Nothing to do; automated checks and an independent critic run first | [[cj-10-quality-assurance]] |
| 11 | Client review and revisions | Both | Reviews a link, comments by clicking, typing or speaking, then approves | [[cj-11-client-review-revisions]] |
| 12 | Delivery and publishing | Synthex → Nexus | The work goes live on their site, YouTube or socials, or is handed back as files | [[cj-12-delivery-publishing]] |
| 13 | Reporting, support and retention | Both | Gets results against the agreed metric; can ask "how is it going?" | [[cj-13-reporting-retention]] |

## Deep dossiers for building and testing (added 22/10/2026)
Each stage also has a dossier. A dossier gives an engineer what they need to build the stage and a tester what they need to prove it works. It contains:
- numbered requirements
- Given/When/Then acceptance tests
- the data contract
- dated vendor and API limits
- competitor teardowns
- an open-source reference implementation
- failure modes and KPIs
- Australian legal points
- a test pack (fixtures and test accounts)

The dossiers:
- **Stages 01–07:**
  - [[cj-01-discovery-dossier]]
  - [[cj-02-conversation-qualification-dossier]]
  - [[cj-03-signup-identity-dossier]]
  - [[cj-04-access-connections-dossier]]
  - [[cj-05-analysis-initial-review-dossier]]
  - [[cj-06-proposal-scope-agreement-dossier]]
  - [[cj-07-payment-commitment-dossier]]
- **Stages 08–13:**
  - [[cj-08-creative-direction-dossier]]
  - [[cj-09-production-dossier]]
  - [[cj-10-quality-assurance-dossier]]
  - [[cj-11-client-review-revisions-dossier]]
  - [[cj-12-delivery-publishing-dossier]]
  - [[cj-13-reporting-retention-dossier]]
- **Cross-cutting layers:**
  - [[cj-x1-voice-conversational-layer-dossier]]
  - [[cj-x2-client-portal-notifications-dossier]]
  - [[cj-x3-orchestration-exceptions-dossier]]
  - [[cj-x4-privacy-consent-cost-dossier]]

## What the journey delivers: the service library
The journey moves a job; the [[service-library]] covers the marketing work the job delivers. It holds 16 services: technical SEO, on-page SEO, local SEO and Business Profile, schema, links, GEO/AEO (AI search), E-E-A-T, content, social, video and YouTube, paid media, email and SMS, CRO, analytics, reviews, and website build. The [[service-stage-matrix]] shows where each service plugs into each stage.

## Cross-cutting layers (they run through every stage)

| Layer | What it is | Note |
|---|---|---|
| X1 Voice and conversational layer | One assistant the client can phone or talk to at any stage, with caller identity checked before any action | [[cj-x1-voice-conversational-layer]] |
| X2 Client portal and notifications | Where the client sees status, approves and uploads, and how they are nudged so nobody chases | [[cj-x2-client-portal-notifications]] |
| X3 Orchestration, state and exceptions | The engine that moves a job through every stage unattended and pulls a human in only on exceptions | [[cj-x3-orchestration-exceptions]] |
| X4 Privacy, consent and cost | Australian Privacy Principles, Spam Act, recording consent, per-client separation and spend caps | [[cj-x4-privacy-consent-cost]] |

**What we have versus what to build** is in [[cj-gap-register]].

## Where humans are still in the loop (decisions for Phill)
"Human out of the loop" is the goal. The research and the SFC v1 spec agree that some steps keep a person, at least at first. These are open decisions, not settled ones. Each stage note's "Human checkpoint" section gives the detail.

1. **Accepting terms and paying.** The client does this themselves, and AI never accepts on their behalf. (CJ-06, CJ-07)
2. **Admitting a job into production** (the SFC v1 signed admission). The spec has the founder session do this. It could be automated for catalogue services under a spend cap. (CJ-06, X3)
3. **Publishing in the client's name** (their site, YouTube, socials). The client approves each release, at least until a track record exists. (CJ-11, CJ-12)
4. **Taste.** The client picks the creative direction, and skipping that step made Polsia's sites look alike. (CJ-08)
5. **Anything outside the approved facts**, such as custom prices, legal questions or complaints. These go to a person. (CJ-02, X1)
6. **Spend above a cap**, such as paid tools, media or ads. The founder decides. (X4)
7. **Marking work Done.** The SFC v1 spec's separation of duties says only a human moves work to Done. (X3)

## Suggested build order [INFERENCE]
This order comes from the gap register and the SFC v1 slices. It is not decided.
1. **SFC v1 Slice 1a**, the engine (X3): identity confirmation, the admission record and the state machine. Every stage depends on it.
2. **A thin client portal** (X2) and the joined **initial review** (CJ-05). These produce the first thing the client sees.
3. **Flashcards** (CJ-08) and **client review links** (CJ-11).
4. **Deploy and hand-back** (CJ-12) for the website-redesign pilot.
5. **The conversation brain** (CJ-02): text first, then voice (X1) as a second channel on the same brain, so behaviour matches across channels.

The pilot is CARSI or RestoreAssist; that choice is still open.

## What this research did not cover
- **Discord:** no servers joined. That needs Phill's account and acceptance of each server's terms.
- **Reddit:** the search tool returned few or no Reddit threads, so community signals lean on Hacker News, vendor blogs and research papers.
- **Blocked sites:** some vendor pages blocked automated reads (403, title-only or 404). The affected bullets are tagged [UNCONFIRMED].
- **Not legal advice:** obligations named under the Privacy Act, Spam Act, ACL and recording laws need counsel before we rely on them.

## Evidence tags
- [VERIFIED] means the coordinator re-fetched the page and found the quoted words. This applies to researcher bullets and to code facts re-checked by grep.
- [UNCONFIRMED] means only a subagent read it, or the re-check failed.
- [INFERENCE] means a conclusion drawn from tagged material.

**How the research was checked (22/10/2026):**
- Eight researchers wrote the stage notes, and a ninth listed what already exists in code.
- For each bullet a researcher tagged [VERIFIED], they also recorded a few words copied from the source page.
- The coordinator re-fetched every one of those pages: 371 claims in all. 334 had the quoted words on the page. 37 did not, because the page blocked the fetch, rendered with scripts, or had changed.
- 10 bullets had no other supporting source and were downgraded to [UNCONFIRMED]. The other failed claims had a second source in the same bullet that passed.
- Licences for 151 GitHub repo citations were re-read from GitHub. 3 showed no standard licence, and the notes already describe those as custom, source-available or unlicensed.
- Load-bearing dates were re-read by hand. The OAIC page states: "On 10 December 2026, APP entities must include information…"
