---
type: sketch
component: carsi-course-rebuild
status: draft
created: 2026-08-24
---

# CARSI Course Rebuild — Own Credentials + Full Learning Feature Set

## Why

The catalogue currently leans on IICRC acronyms (WRT, FSRT, ASD, CCT, AMRT, CEC, "-aligned"). That positions CARSI as a derivative of a US body and creates confusion about what a student actually earns. We replace them with **CARSI-owned practitioner credentials** and rebuild each course to a single consistent layout carrying the full learning/teaching feature set.

## NO-GOS (hard)

- **Never reproduce IICRC standard text** (S100/S500/S520/S540 etc.). Standards are referenced *nominatively* ("aligns to the principles of ANSI/IICRC S500") — this is already enforced in the content and must stay.
- **No fabricated durations or CEC-hour claims.** `LmsLesson.durationMinutes` is fail-closed (null = unknown, shows nothing). The GP-498 recurrence guard exists precisely because unapproved CEC claims were a defect class. We do not regress it.
- **No IICRC acronyms in CARSI course titles, slugs, or credential names.** CEC tracking for students who hold IICRC membership is a *separate opt-in feature* (`LmsIicrcCecSubmission`, `IICRCIdentityCard`) and stays, but it is never the headline.
- **SME review gate on all assessments.** Every quiz/assessment carries a `sourceRef` and is `DRAFT` until the founder (SME) ticks it off per `docs/runbooks/sme-review-checklist.md`. The existing `data/seed/assessment-drafts/*` pattern (GP-445) is the model — nothing auto-publishes.

## 1. CARSI-owned credential naming

SSOT is `data/seed/designations.json` (validated by `npm run check:designations`). Already defined — 9 practitioner credentials:

| CARSI credential | Credential course slug |
|---|---|
| CARSI Water Restoration Practitioner | `water-damage-restoration-fundamentals` |
| CARSI Structural Drying Practitioner | `structural-drying-fundamentals` |
| CARSI Mould Remediation Practitioner | `mould-remediation-fundamentals` |
| CARSI Contaminated-Water Practitioner | `category-3-sewage-black-water-remediation` |
| CARSI Fire & Smoke Restoration Practitioner | `fire-smoke-damage-restoration-fundamentals` |
| CARSI Trauma & Biohazard Decontamination Practitioner | `trauma-crime-scene-decontamination-fundamentals` |
| CARSI Carpet Cleaning Practitioner | `carpet-cleaning-technician-fundamentals` |
| CARSI Timber Floor Restoration Practitioner | `timber-floor-assessment-restoration` |
| CARSI Indoor Environment Assessment Practitioner | `assessing-indoor-environment-conditions` |

Each pathway = ordered `foundation` steps + one `credential` step, `completionRule: all-required`, `alsoEarnsCec` where applicable.

**Acronym mapping (old → new):**
- WRT → CARSI Water Restoration Practitioner
- ASD → CARSI Structural Drying Practitioner
- FSRT → CARSI Fire & Smoke Restoration Practitioner
- CCT → CARSI Carpet Cleaning Practitioner
- AMRT → CARSI Mould Remediation Practitioner
- "X-aligned" suffix on course titles → drop; brand with the CARSI designation instead (`credentialForCourse()` in `src/lib/designations/registry.ts` already does this join).

> RABBIT HOLE: should designations get a short post-nominal (e.g. "CWRP") for certificates/LinkedIn, or stay long-form only? Decide before cert artwork.

## 2. Course layout — same shell as the originals

Rebuild on the existing two surfaces, no new page architecture:

- **Public detail page** `app/(public)/courses/[slug]/page.tsx` — hero + intro video (YouTube embed, live), syllabus (modules→lessons), instructor card, sticky price card, FAQ schema, EnrolButton.
- **Enrolled player** `app/(dashboard)/dashboard/learn/[slug]/page.tsx` → `src/components/lms/LearnCourseShell.tsx` (1,111 lines, already the player).

## 3. Feature set — exists vs build

| Feature | Status | Where / what to do |
|---|---|---|
| Video learning | ✅ **Live** | YouTube embed merged (PR #691), 22 courses rendering. |
| Quizzes per module | ⚠️ **Partial** | Schema + `QuizPlayer` + `extractQuizIdFromLesson` exist. Per-module coverage inconsistent. **Build:** author one quiz per module, wire through SME-gated drafts. |
| Knowledge checks | ⚠️ **Partial** | Some modules embed self-check Q&A in `contentBody`. **Build:** standardise as lightweight per-lesson checks (schema-free inline or dedicated `LmsQuiz` with low stakes). |
| Final assessment | ⚠️ **Partial** | `LmsPracticalAssessment` + rubric + submission/review (GP-457) + end-of-course quiz drafts (GP-445). **Build:** make it a required, gated final step on every credential course. |
| Downloadable resources | ⚠️ **Partial** | `LmsLesson.resources` (links/slides/flashcards) + `DriveFileViewer`. **Build:** attach real PDFs/templates per lesson. |
| Progress tracking | ✅ **Exists** | `LmsLessonProgress`, `ProgressBar`, `CECProgressRing`, momentum loop. Surface consistently. |
| Certificate on completion | ✅ **Exists** | `/api/lms/enrollments/[id]/certificate` + `/api/lms/credentials/proof-pack/pdf`. **Rebrand** to CARSI credential, drop IICRC. |
| Learning cards (flashcards) | ✅ **Exists** | `FlashcardDeck` component + `flashcards` resource kind (GP-485). **Build:** author decks per lesson. |
| Scenario exercises | ❌ **Build new** | Branching case scenarios. Can extend `LmsPracticalAssessment` with structured scenario JSON, or new content type. **Decide approach.** |
| AI tutor | ⚠️ **Foundation exists** | FloatingChat → `/api/margot/chat` + speech (`/api/margot/chat/speech`), course-grounded `assistant-prompt.ts`. **Build:** scope to enrolled course as a per-lesson tutor (RAG over that course's content). |
| Audio transcripts | ❌ **Build new** | Speech infra exists (Margot chat). **Build:** per-lesson TTS audio + readable transcript (accessibility + multi-modal). Reuse ElevenLabs/OpenAI already wired for media gen. |
| Multi-language | ❌ **Build new** | No i18n in LMS. **Build:** decide scope — full i18n framework vs per-lesson translation overlay. Largest new surface. |

## 4. Delivery order (thin slices first)

1. **Credential rename sweep** — strip IICRC acronyms from titles/slugs/copy, brand with CARSI designations. Zero new UI. Highest signal-to-effort.
2. **Certificates rebranded** to CARSI credentials (drop IICRC headline; keep opt-in CEC tracking).
3. **Assessments**: one quiz per module + gated final assessment on every credential course (SME review gate).
4. **Learning cards + downloadable resources** authored per lesson (schema already supports).
5. **Audio transcripts** per lesson (reuse TTS infra).
6. **AI tutor** scoped per enrolled course.
7. **Scenario exercises** (extend assessment framework).
8. **Multi-language** (needs its own shape-up — flag as separate pitch).

> RABBIT HOLE: multi-language is big enough to be its own pitch — full i18n vs translation overlay changes the data model. Confirm before building.
