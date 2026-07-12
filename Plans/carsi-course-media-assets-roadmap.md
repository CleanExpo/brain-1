# CARSI Course Media & Learning Assets — Capability Assessment & Roadmap

**Date:** 2026-07-08 · **Scope:** rich media + learning assets for the two launch courses
(Bird Flu Awareness, Commercial Floor Care) and the wider catalogue — realistic images,
layout/structure methods, NotebookLM-style video + audio, infographics, slide decks,
flashcards, and quizzes. Also: how to utilise and enhance courses now and moving forward.

---

## 1. Honest current-state map (what I found in the repo)

CARSI is much further along than a blank slate — but two things you'd assume "work" don't yet.

| Asset | State | Reality |
|---|---|---|
| **Course thumbnails** | ✅ **Working** | `gpt-image-1` pipeline (`db:thumbnails:*`) → Cloudinary. Real. |
| **Realistic images (Gemini)** | ⚠️ **STUB** | `src/lib/image-generation/gemini-client.ts` exists but **returns a placeholder** (`data: ''`) on the old `gemini-2.0-flash-exp`. The comment literally says "return a placeholder since actual image generation depends on the API version." Needs a real implementation on **`gemini-2.5-flash-image` (Nano Banana)** + the Synthex key (now wired). |
| **Per-lesson audio (voice)** | ✅ **Working** | ElevenLabs pipeline (`voice:plan` / `voice:generate`) → Cloudinary MP3 into `lesson.resources`. Real. |
| **Video (avatar / lesson / demo)** | ✅ **Working** | HeyGen pipelines (`video:brand:*`, `video:lessons:*`, `video:demo:*`). Real. |
| **Quiz** | ✅ **Infra + partial content** | `LmsQuiz`/`LmsQuizQuestion`/`LmsQuizAttempt` models + `QuizPlayer` + seeders. **Bird Flu quiz DONE** (10 Qs, 80% pass, tightly aligned to the delivered lessons). **Commercial Floor Care (schools/childcare) has NO quiz yet** (the existing floor-care quiz is for a *different* course, `floor-care-onboarding`). |
| **Flashcards** | ❌ **New** | No `kind: 'flashcards'` yet. Cheap to add — `lesson.resources` is a free-form `Json?`, so **no DB migration needed**, just a resource shape + player rendering. |
| **Slide decks** | ❌ **New** | No slide resource yet. Generate structured slides (JSON/MD) → render (Remotion skill family already in the estate, or `pptx`). |
| **Infographics** | ⚠️ **Stub-adjacent** | `gemini-client.ts` has an SVG-generation function (also placeholder-shaped). Best path: generate infographic **content spec** → render branded SVG. |
| **NotebookLM video + audio** | ❌ **No API** | See §3 — NotebookLM has no public generation API; we reproduce its outputs natively (better for us). |

**The key insight:** most new asset types (flashcards, slides, infographics, images, audio,
video) attach to `LmsLesson.resources` — a `Json?` column — so **almost none of this needs a
database migration.** It needs generators + player rendering + the truth-gate.

---

## 2. The standard "Rich Lesson" structure (layout & construction method)

Every lesson becomes a consistent kit, so the catalogue feels like one system:

```
LmsLesson
  contentBody   → the reading (HTML) — already exists, already gate-checked
  resources[]   → the media kit (Json):
      { kind: 'image',       url, alt, caption }      ← Gemini (Nano Banana)
      { kind: 'infographic', url, alt, sourceSpec }   ← generated SVG/PNG
      { kind: 'audio',       url, script }            ← ElevenLabs (per-lesson narration)
      { kind: 'audio-overview', url, script }         ← ElevenLabs 2-voice "podcast"
      { kind: 'video',       url, captionsUrl }       ← HeyGen / Remotion (slides+VO)
      { kind: 'slides',      url | slides[] }         ← generated deck
      { kind: 'flashcards',  cards:[{front,back}] }   ← generated Q/A pairs
  quiz (contentType:'quiz') → LmsQuiz + questions     ← auto-marked knowledge check
```

**Construction method (the pipeline per lesson):**
1. **Source** = the *delivered* `contentBody` only (the same discipline that gates the copy —
   assets may never assert what the lesson doesn't teach).
2. **Generate** each asset from that source (image prompt, infographic spec, narration script,
   slide outline, flashcard pairs, quiz items).
3. **Gate** every asset through the nexus-copywriter truth-spine + IICRC CEC terminology check
   (an infographic or slide that overclaims is the same defect as ad copy that overclaims).
4. **Render + upload** to Cloudinary; write the URL/data into `lesson.resources`.
5. **Seed** via `db:seed-courses` (+ quiz seeder).

---

## 3. The NotebookLM reality (important, honest)

**NotebookLM has no public API to generate its Audio/Video Overviews programmatically.** It's a
consumer product. So there are two paths:

**(a) Manual NotebookLM — interim, fast for the two launch courses.** Create a notebook from a
course's content, generate the Audio/Video Overview, download, upload to Cloudinary, attach to
`lesson.resources`. *Pros:* immediate, zero build. *Cons:* off-brand AI voices, **not
truth-gated** (NotebookLM's AI can drift from the source), manual, doesn't scale, and it can
contradict CARSI's whole "every claim provable" differentiator.

**(b) Native reproduction — the strategic path (recommended).** Reproduce every asset
NotebookLM makes, inside CARSI's own gated pipeline:
- **Audio overview** (2-host "podcast") → ElevenLabs multi-voice from a gated dialogue script.
- **Video overview** (narrated slides) → generated slides + ElevenLabs VO, rendered to MP4 via
  the **Remotion** skill family (already in the estate) or HeyGen.
- **Flashcards / quiz / study guide / briefing** → generated from the lesson via Gemini, through
  the truth-gate.

*Recommendation:* use **(b)** as the real engine because it is branded, integrated, scalable
across the whole catalogue, and — critically — **gate-controlled**, which is CARSI's moat. Keep
**(a)** only as an optional quick-look for these two courses if you want something today.

---

## 4. Build order

**Phase 1 — the two launch courses (now):**
1. **Implement the Gemini image client for real** (Nano Banana `gemini-2.5-flash-image` →
   Cloudinary). Unblocks all images. *(Key wired; this is a bounded code task.)*
2. **Author the missing Commercial Floor Care quiz** (6 modules, gated to delivered lessons) —
   Bird Flu quiz already done, just needs SME sign-off.
3. **Generate the kit for each course:** 3–5 realistic images, 1 infographic, per-lesson
   narration audio, one audio-overview, flashcards, a slide deck. All dry-run-first (spend).

**Phase 2 — the published catalogue (next):** run the same kit across the other 21 published
courses via a batch pipeline (the pattern already proven by the landing-page workflow).

**Phase 3 — the engine (moving forward):** a `course-asset-kit` generator wired into the
course-production flow so **every new course ships with its full media kit by default**, each
asset truth-gated. This is the "enhance moving forwards" answer — assets stop being a manual
afterthought and become part of publishing a course.

---

## 5. Cost & guardrails

- **Real spend:** Gemini images, ElevenLabs audio, HeyGen video. Every path has a **dry-run**
  (review the prompt/request before generating) and a **hard cap + resumable manifest** — per
  the `course-media` skill. Nothing generates in CI/runtime; these are authoring tools.
- **Truth-gate applies to media too:** an infographic stat or a slide claim is a checkable
  claim — it goes through cite-or-cut + the IICRC CEC terminology check like any copy.
- **Bird Flu is sensitive:** its images/audio must hold the same calm, non-fear, no-product-hype
  discipline the copy and quiz already do (e.g. no alarming "outbreak" imagery).

---

## 6. Immediate next actions (recommended)

1. ✅ **Synthex Gemini key wired** into CARSI `.env.local` (`GEMINI_API_KEY` +
   `GOOGLE_GENERATIVE_AI_API_KEY`).
2. **Implement the real Nano Banana image generator** (replace the stub).
3. **Author the Commercial Floor Care quiz** + flashcards for both courses (free, content-only).
4. **Dry-run then generate** a first image + infographic + audio-overview for one lesson of each
   course as the proof-of-concept kit.
5. Then batch Phase 2 and build the Phase 3 engine.

Linear: tracked under the CARSI initiative as a **Course Media & Learning Assets** epic.
