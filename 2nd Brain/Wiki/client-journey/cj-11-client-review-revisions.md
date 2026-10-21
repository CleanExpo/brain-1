---
title: "CJ-11 — Client review and revisions"
type: framework
stage: "11"
owner_system: "Both"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-11 — Client review and revisions

This stage turns a finished draft into an approved deliverable. The client opens one link on their phone, sees the draft (a website preview, a video, a document, a set of social posts), points at what they want changed by tapping, typing or speaking, and gets back a plain-English list of what will change and how many revision rounds remain. Synthex turns the feedback into revision tasks, ships the next version, and the client approves it with one tap. Done means: a recorded approval, bound to an exact version (preview URL plus deployment ID, video file hash, document version), with every comment either actioned, declined with a reason, or quoted as out of scope. Nexus owns the client-facing review page, the allowance counter and the approval record; Synthex owns the revision work. For a website redesign this follows Stage E (build) of the existing Stages A–F plan and is the gate before hand-over.

## What it looks like

1. Synthex finishes a version and posts a "ready for review" event. Nexus sends the client one SMS or email: "Your new homepage is ready to look at. Round 1 of 2." The link opens a Nexus review page, no password, using a signed single-use magic link bound to the client's verified contact.
2. On the phone the client sees the draft full-screen with a floating "Comment" button. Service variants:
   - Website: the live preview deployment in an embedded viewer frame with tap-to-pin comments on any element, plus a phone/desktop toggle.
   - Video: a player where a tap pauses and pins a comment to the exact timecode and, optionally, a spot on the frame.
   - Documents or posts: a page view with highlight-to-comment; social posts shown as they would appear in each feed.
3. The client gives feedback three ways: tap and type; tap and hold the microphone to speak ("make this bit bigger, and the phone number should be the 1300 one"); or a free voice note covering several points.
4. After each comment, the AI replies inline within seconds: "Got it: change the phone number in the header to 1300 xxx xxx. This is included in your revision." If it is vague, it asks one clarifying question. If it is out of scope ("can we add a booking system?"), it says so plainly and offers a quote, which Nexus sends separately.
5. When the client taps "I'm done with this round", they see a summary card: 7 changes, 1 needs your answer, 1 is a new request (quoted separately), revision round 1 of 2 used. They confirm.
6. Synthex makes the changes, posts a new version, and the client gets "Version 2 is ready". The page shows a before/after toggle and a checklist of each request with its status.
7. The client taps "Approve". A confirmation screen states exactly what was approved (version, date, DD/MM/YYYY) and what happens next (CJ-12 delivery). Approval is recorded with the client's identity and timestamp.

## How to build it

Components:
- Review surface (Nexus): one page type per media kind. Website: overlay script injected into the preview deployment (pin to a CSS selector plus viewport coordinates plus a screenshot), or embed the preview behind a Nexus proxy. Video: an HTML5 player (Video.js) with a timecode comment layer. Image and PDF: an annotation layer (Annotorious for images; Hypothesis-style text anchoring for documents).
- Voice capture: browser MediaRecorder, then speech-to-text (Whisper self-hosted or a hosted STT), keeping the audio file as the evidence record.
- Feedback-to-task agent (Synthex): an LLM with a strict output schema. Each comment becomes one of: `change` (in scope), `question` (needs clarification), `conflict` (two stakeholders disagree), `new_request` (out of scope), `praise` (no action), `duplicate`. Each `change` carries target (selector or timecode), instruction, acceptance check and estimated effort.
- Allowance ledger (Nexus): agreed rounds and/or hours from the signed scope; each round consumed only when the client confirms "done with this round". Never silently charged.
- Revision executor (Synthex): routes each task to the right worker (site code edit then new preview deploy; video re-edit; copy change) and links the task to the comment it answers.
- Approval record (Nexus): immutable row with client ID, version identifier (deployment ID / file SHA-256 / doc revision), approved-at timestamp, IP/device, and the comment-to-task-to-resolution trail.

Data written: `review_session`, `review_comment` (anchor, text, audio URL, transcript, author), `revision_task` (class, status, linked comment), `revision_allowance` (granted, used), `approval` (version hash, approver, timestamp).

Events: in `deliverable.version_ready` (Synthex to Nexus). Out `review.round_submitted`, `review.clarification_needed`, `review.new_request_quoted`, `deliverable.approved` (Nexus to Synthex, which triggers CJ-12).

Which AI does what: STT turns voice into text; a fast model classifies and restates each comment back to the client in plain English for confirmation; a stronger model plans the revision tasks across all comments in a round (dedupes, spots conflicts); a vision model checks the new version against each task's acceptance check before the client sees it.

Real-images rule: any comment like "use a nicer photo" becomes a task to pick from the client's owned reference library, never to generate an invented image. If no owned photo fits, the task is BLOCKED and the client is asked to supply one.

Failure states, each visible to the client and operator, never silent:
- STT fails or confidence is low: keep the audio, show "I didn't catch that, can you type it?"
- Comment anchor lost because the page changed: show the comment with its original screenshot.
- Allowance exhausted: further changes are classified and quoted, not actioned.
- Conflicting comments from two approvers: escalate to the named primary approver, never pick a winner.
- Preview build fails: the client sees "version 2 is delayed", not a broken link.
- Approval on a stale version (a newer deploy exists): blocked, client is asked to look at the latest.

## Who already does it

- **Vercel Comments** — comments pinned to any part of a preview deployment, threaded, linked to Slack, with an "outdated deployment" refresh prompt; copy the version-bound refresh prompt so approval always targets the latest build. Requires a Vercel account for every commenter, which rules it out for clients — https://vercel.com/docs/comments [VERIFIED]
- **BugHerd** — clients point, click and comment on a live site without an account; each comment captures a screenshot plus browser/OS/resolution and becomes a task on a board; copy the comment-to-task-with-metadata model — https://www.bugherd.com/ [VERIFIED]
- **Marker.io** — feedback widget with annotated screenshots, session replay and two-way sync to Jira/Linear; copy session replay so the agent sees what the client did before commenting — https://marker.io/ [VERIFIED]
- **Pastel** — no-login guest review of live sites via shared link, with a pause-comments toggle between revision cycles; copy "pause comments" as the mechanical boundary of a revision round — https://usepastel.com/ [VERIFIED]
- **MarkUp.io** — pin comments on websites, images, PDFs and video, including at exact video timestamps, guests without sign-up; copy one review surface for all media types — https://www.markup.io/ [VERIFIED]
- **Frame.io** — frame-accurate video review with comments anchored where you click, and comments appearing as markers in Final Cut Pro; copy pushing timecoded comments straight into the editor timeline — https://frame.io/features/review-and-approval [VERIFIED]
- **Filestage** — version tracking, one-click approve/request-changes decisions, deadlines and reminders, and AI "Review Agents" that pre-check assets before human review; copy the AI pre-check before the client sees a version — https://filestage.io/ [VERIFIED]
- **Ziflow** — automated multi-stage proofing workflows and ReviewAI that checks brand standards while people keep control; copy staged routing (internal QA, then client, then final sign-off) — https://www.ziflow.com/ [VERIFIED]
- **Loom** — async video messages with comments and tasks, and turning a recording into a written doc or Jira tickets; copy "voice/video note in, ticket out" — https://www.loom.com/ [VERIFIED]
- **Vimeo review tools** — time-coded video review and approvals; the features URL tried returned 404, so not confirmed — https://vimeo.com/features/video-review [UNCONFIRMED]
- **Huddlekit** — share a link to any live or staging site so clients can comment and compare breakpoints with no install; copy zero-install review via a proxied link — https://news.ycombinator.com/item?id=45739566 [VERIFIED]

## Open-source candidates

- **annotorious/annotorious** — image annotation layer (pin, box, polygon) for comments on photos, mock-ups and video frames — BSD-3-Clause, 870 stars, last push 2026-10-20 — https://github.com/annotorious/annotorious [VERIFIED]
- **hypothesis/client** — web text-anchoring annotation client; useful pattern for durable anchors on documents and pages — licence reported as NOASSERTION by GitHub, LICENSE text is a BSD-style 2-clause (check before use), 738 stars, last push 2026-10-19 — https://github.com/hypothesis/client [VERIFIED]
- **videojs/video.js** — HTML5 video player to host a timecode comment layer — GitHub reports NOASSERTION, LICENSE file reads Apache 2.0, 39,999 stars, last push 2026-10-21 — https://github.com/videojs/video.js [VERIFIED]
- **openai/whisper** — speech-to-text for voice-note feedback, self-hostable so recordings stay in our custody — MIT, 111,015 stars, last push 2026-08-31 — https://github.com/openai/whisper [VERIFIED]
- **umputun/remark42** — self-hosted comment engine (threads, notifications) that could back review threads — MIT, 5,630 stars, last push 2026-10-20 — https://github.com/umputun/remark42 [VERIFIED]
- **liveblocks/liveblocks** — realtime comments/threads infrastructure for multiplayer apps — dual licence (most code Apache-2.0, some parts AGPL per LICENSE; GitHub reports NOASSERTION, check per package), 4,758 stars, last push 2026-10-21 — https://github.com/liveblocks/liveblocks [VERIFIED]
- **excalidraw/excalidraw** — whiteboard for clients to scribble over a screenshot ("move this here") — MIT, 134,330 stars, last push 2026-10-21 — https://github.com/excalidraw/excalidraw [VERIFIED]
- **giscus/giscus** — comment widget backed by GitHub Discussions; not suitable for clients (needs GitHub accounts) but a reference for embeddable threads — MIT, 12,173 stars, last push 2026-05-26 — https://github.com/giscus/giscus [VERIFIED]

## Community signals

- An open-source UI feedback tool that captures element state and screenshots and sends them to a chosen channel appeared on Show HN; suggests the "click element, capture context" pattern is easy to build in-house — https://news.ycombinator.com/item?id=43222866 [UNCONFIRMED]
- Vendor-written guides on agency revisions converge on: classify each comment (change, duplicate, conflict, out of scope, vague), never let AI silently pick which stakeholder wins, keep humans on scope and approval; claimed 40–60% reduction in back-and-forth is a vendor figure — https://enterprisedna.co/resources/guides/agencies-automate-creative-revision-requests [UNCONFIRMED]
- Review-site comparisons say BugHerd bulk management of hundreds of feedback items is tedious and that pricing claims conflict across sources; none address capping revision rounds — https://feedbucket.app/bugherd-alternatives [UNCONFIRMED]
- Reddit could not be searched in this run (blocked to the research agent), so practitioner views on revision-round limits and scope creep are missing.

## What we have

- S approvals, comments, shares and an approval-SLA reminder cron, but only for logged-in organisation members, not clients. [UNCONFIRMED]
- U campaign approval plus Telegram/Margot approvals, founder only. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap

No client-facing review: today's approvals are for logged-in staff. Needs a client review link, time-coded comments and feedback-to-task conversion within the revision allowance. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle

- Phone, in the moment: on the Nexus review page, a hold-to-talk button records a note pinned to wherever the client tapped (or to the current video timecode). Transcribe with Whisper (self-hosted) or a hosted STT; the agent reads back "So you want X, right?" by text-to-speech (ElevenLabs or OpenAI TTS) or on screen.
- Phone call: the client rings the Nexus voice agent (Vapi, Retell AI or ElevenLabs Agents connected to Twilio) and says "on the homepage, the phone number's wrong and I hate the green". The agent has the current review session as context, creates comments anchored by page name, and texts back the summary card for one-tap confirmation. Spoken comments without a screen anchor are marked "needs anchor" and the agent asks "is that the green button at the top?".
- Messaging: WhatsApp or SMS voice notes forwarded into the same pipeline.
- Approval by voice alone is not accepted: the agent sends the approval link and the client taps Approve, so the record binds to an exact version and a verified identity.

## Human checkpoint

- **Final approval: client.** Must stay human. It binds the deliverable to the agreed scope and triggers publishing in their name (CJ-12). Automation can prepare everything, never approve on the client's behalf.
- **Out-of-scope classification and quoting: operator (or founder for new pricing).** The AI can draft "this is a new request, estimated X", but a quote is a financial and contractual commitment under the Australian Consumer Law. Later automation guard: a fixed price list in Nexus plus operator sign-off for anything not on it.
- **Conflicting stakeholder feedback: client's named primary approver.** The AI must not choose. Could be automated only as routing, never resolution.
- **Taste calls on visual quality: operator or creative lead** before a version is shown to the client, especially video and hero imagery. Could be reduced with the AI pre-check plus a sampled human review, not removed while quality is judged by the founder's rank/reject loop.
- **Image changes: operator** when no owned photo fits; the system blocks rather than generating, and a person asks the client for real photos.
- Safe to automate now: transcription, comment classification, task creation, revision of clearly in-scope copy and layout fixes, version notifications, allowance counting.

## Sources

1. https://vercel.com/docs/comments
2. https://www.bugherd.com/
3. https://marker.io/
4. https://usepastel.com/
5. https://www.markup.io/
6. https://frame.io/features/review-and-approval
7. https://filestage.io/
8. https://www.ziflow.com/
9. https://www.loom.com/
10. https://vimeo.com/features/video-review (404 at fetch)
11. https://news.ycombinator.com/item?id=45739566
12. https://news.ycombinator.com/item?id=43222866
13. https://enterprisedna.co/resources/guides/agencies-automate-creative-revision-requests
14. https://feedbucket.app/bugherd-alternatives
15. https://github.com/annotorious/annotorious
16. https://github.com/hypothesis/client
17. https://github.com/videojs/video.js
18. https://github.com/openai/whisper
19. https://github.com/umputun/remark42
20. https://github.com/liveblocks/liveblocks
21. https://github.com/excalidraw/excalidraw
22. https://github.com/giscus/giscus
