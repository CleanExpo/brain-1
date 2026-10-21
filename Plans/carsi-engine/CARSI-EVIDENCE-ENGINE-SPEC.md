# CARSI Evidence Engine — the forever-growing course system
**2026-08-16 · spec for BACKLOG intake · positioning rule binds every output**

## 0. The positioning rule (binds everything below)
CARSI never claims to supersede, challenge or outrank IICRC certification — publicly or in
course copy. The product is **depth**: "what the standard requires, why it works, and what the
evidence shows." CARSI designations sit ON TOP of a technician's IICRC standing (the existing
designation rule). "Greater than Master" is an internal ambition, never a marketing phrase —
the phrase that ships is **"beyond the standard: the science of restoration."**

## 1. The loop (five stages, each automatable today)

**INGEST — weekly literature sweep (automated, cloud).** Source classes, all real and open:
PubMed Central, DOAJ open-access journals, arXiv (drying physics/CFD/ML), CSIRO publications,
WHO dampness & mould guidance, US EPA mould/IAQ documents, Safe Work Australia, AIRAH, ABCB/NCC
updates, university IAQ/building-science groups. The vault's existing pipeline (sources_watcher
→ wiki ingest, evidence grades A1–C3) is the intake — this extends what already runs, it does
not replace it. Note honestly: "DeepMind" is not a pluggable source; open research literature
is, and the vault already ingests arXiv.

**GRADE — the existing evidence-grade system.** Every finding lands as a wiki note with grade
(A1 primary/peer-reviewed → C3 informal), source URL, retrieved date. Cite-or-cut applies: no
graded source, no claim. (Already the vault standard — reuse, don't rebuild.)

**MAP — findings → course claims (agent pass, weekly).** Each finding is matched to affected
courses/modules: "this 2025 Indoor Air paper affects Module 3's drying-rate claim." Output is a
proposed course update with citations, queued for founder-visible review. The standards section
indexes (s500/s520-sections.ts) anchor what the standard says; the evidence layer anchors why.

**TEACH — the evidence layer in every lesson.** Standard template per substantive claim:
> **What the standard requires** (nominative cite, e.g. "ANSI/IICRC S500:2021 §12.x") ·
> **Why it works** (the mechanism, plain English) · **What the evidence shows** (graded
> citations) · **References** (public, linkable list per lesson).
The References block is what turns a course into a citable artifact — the E-E-A-T engine.
Multi-modal delivery uses pipelines that already exist: voiceover (ElevenLabs en-AU), demo
screencasts, thumbnails; add per-lesson reference PDFs to the proof-pack.

**PUBLISH — the authority surface.** Each course page exposes its reference list; a public
"Research Notes" stream (one distilled note/week from the sweep) earns links and AI-answer
presence; llms.txt and AEO surfaces already in repo carry them; the AU Benchmark supplies the
original dataset nobody else has. E-E-A-T mechanics, verifiably: Experience (Phill's field
standing + case content) · Expertise (graded citations per claim) · Authoritativeness (original
data + being cited) · Trust (cite-or-cut + the licence guards).

## 2. Levels (founder names them; structure is ready)
Tiered CARSI designations on the existing Southern Hemisphere Designation line, e.g.
Foundation → Practitioner → Advanced Practitioner → [top tier, name TBD]. Each level = deeper
evidence layer + assessment rigour, not just more hours. IICRC CECs remain a benefit at every
level (registry-gated, fail-closed, as today).

## 3. What already exists (verified in the estate — reuse, don't rebuild)
| Need | Already built |
|---|---|
| Research intake + grading | 2nd Brain sources pipeline, A1–C3 grades, arXiv ingest |
| Truth discipline | cite-or-cut doctrine, truth-finder skill, S520 incident rules |
| Standards anchors | lib/standards s500/s520 section indexes (licensed-source rule) |
| Multi-modal production | voiceover, thumbnail, demo-video pipelines + course-production skill |
| Authority dataset | AU Benchmark Survey (instrument drafted, awaiting approval) |
| Visibility surfaces | llms.txt, AEO skills, industry pages, Semrush baseline (119 kw / ~8 visits) |
| Estate reuse | Same evidence notes feed RestoreAssist's documentation language |

## 4. BACKLOG additions (append via next ENGINE session; do not fork the queue)
| Item | Owner | Gate |
|---|---|---|
| Evidence-layer template into course-production skill + one pilot course retrofit | A | 1 |
| Public References block on course pages (+ llms.txt wiring) | A | 1 |
| Weekly Research Notes page (1 distilled, cited note/week) | A→F | 1 |
| Findings→course mapping pass added to weekly triage | A | 1 |
| Level architecture: map 80 courses into tiers; founder names levels | A→F | 2 |
| Reference PDFs into employer proof-pack | A | 2 |
| E-E-A-T metrics into Monday pulse: referring domains, AI-answer presence, kw growth | A | 1 |
| Retrofit remaining courses with evidence layers (batched, guards on) | A | 2–3 |

## 5. Automation now live
- **Weekly Evidence Sweep** (cloud, scheduled Mondays 6:00am Brisbane): sweeps the source
  classes above, grades findings, flags course impacts, delivers digest by push/email. Local
  ENGINE sessions ingest accepted findings into vault + courses through the guards.
- Daily Engine Brief (already live) carries overdue evidence-review items like any decision.

## 6. Founder decisions (add to DECISIONS.md)
| Decision | Default if silent |
|---|---|
| Level names for the tier ladder | Agents propose 3 naming sets; you pick (no default) |
| Public Research Notes page: go? | Default YES at Gate 1 — it is the E-E-A-T engine |
| Paywalled-journal budget (most sources are open-access; ~AU$0 to start) | Default: open-access only |

## 7. The metric
Authority compounds or it doesn't: **referring domains to course/research pages, AI-answer
presence for target questions, organic keywords (baseline 119), and external citations of the
Benchmark.** Reported in the Monday pulse. "No others can reach" = original data + graded
evidence + weekly freshness, compounding — the three things competitors can't copy quickly.
