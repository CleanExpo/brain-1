---
title: "CJ-X2 — Client portal and notifications"
type: framework
stage: "X2"
owner_system: "Nexus (Unite-Group)"
captured: "2026-10-22"
tags: [client-journey, framework]
---

# CJ-X2 — Client portal and notifications

The one place, on the client's phone, where they see the status of every job, approve or reject work, upload their own photos and assets, and answer questions, plus the nudges (SMS, WhatsApp, email, push) that bring them back at the right moment so nobody at Unite Group has to chase. Owner: Nexus. Synthex never talks to the client directly; it emits job events and "waiting on client" requests that Nexus turns into portal cards and messages. Done, for the client, means: at any moment they can open one link and see "where is my job, what is waiting on me, what happens next and when", every decision they make is recorded in writing, and they are reminded only when something truly needs them.

## What it looks like

1. **Magic link, no password.** After sign-up (Stage A) the client gets an SMS and email: "Your Unite Group job page is ready" with a one-tap sign-in link to the Nexus portal (passkey offered after first visit). On iPhone the page offers "Add to Home Screen" so push can work later.
2. **One screen per job, status-page style.** Top: a plain-English headline ("Website redesign — Build in progress. Next: your review on 29/10/2026"). Below: a stage tracker (Intake → Profile → Review → Vision → Build → Live → Reporting), each stage with a date and owner, and a "Waiting on you" box that is either empty or has exactly the items needing the client.
3. **Approve in one tap.** A "Waiting on you" card shows the before/after preview (desktop and mobile), what will happen if approved (which page, which account, which date and time AEST/AEDT, any cost), and three buttons: Approve, Request changes (text or hold-to-talk voice note, see CJ-X1), Ask a question. The approval is stamped with who, when, from which device, and the exact version hash.
4. **Upload from the camera roll.** "We need 6 photos of your team and vehicles" with a checklist; the client taps Upload, picks photos, and sees each tick off. Uploaded photos go to the owned-reference library for that organisation (real images only), with the client confirming they own or have rights to them.
5. **Nudges escalate politely.** Item waiting 24 h → push (if installed) or WhatsApp/SMS; 72 h → second message on a different channel; 5 days → operator task "call client" in Nexus. Every message deep-links straight to the card; nothing requires the client to find their way.
6. **Quiet by default.** A daily or weekly digest ("This week: 3 things done, 0 waiting on you") instead of a message per event. Clients set channel and frequency preferences in the portal.
7. **Reporting lives here too.** After launch the job page becomes the reporting page (monthly report card, enquiries, rankings), so the client keeps one bookmark.

## How to build it

**Components (Nexus side):**
- *Portal web app* (Next.js PWA): job list, job page, approvals, uploads, messages, reports, preferences. Installable PWA with a service worker for push; responsive first for a 390 px phone. Native apps are not needed at first; reconsider only if iOS web-push reliability proves too poor.
- *Job state service:* the single source of truth for stage, status, owner, due dates and "waiting on" items. Synthex writes to it through events, never directly to the portal.
- *Approval service:* immutable approval records (item, version hash, action, approver contact id, role, timestamp, IP/device, channel). An approval authorises exactly one version of one action.
- *Asset intake:* signed upload URLs to a private bucket per organisation, virus/type checks, EXIF-based rights prompt, then hand-off to the Synthex reference library ingest.
- *Notification orchestrator:* workflows with digest, delay, escalation steps, channel routing and per-user preferences (Novu self-hosted, or Knock/Courier hosted). Providers: email (Resend or similar), SMS (Twilio/Telnyx with a registered sender ID), WhatsApp Cloud API (utility templates), web push (VAPID via web-push library), in-app inbox.
- *Realtime updates:* Supabase Realtime (Postgres Changes or Broadcast) so the job page updates live while open, with row-level security so a client only receives their organisation's rows.

**Events in (from Synthex and Nexus):** `job.stage_changed`, `deliverable.ready_for_review`, `asset.requested`, `report.published`, `call.summary.ready` (CJ-X1), `invoice.issued` (Nexus billing). **Events out:** `approval.granted|rejected`, `change_request.created`, `asset.uploaded`, `preference.updated`, `nudge.escalated_to_operator`.

**Data written:** approvals log, uploads with rights confirmation, message threads, notification delivery receipts (sent, delivered, opened, failed per channel), preferences and unsubscribe state, consent records (express consent for any marketing).

**Spam Act 2003 split (design rule).** ACMA says marketing (commercial) electronic messages need consent, must identify the sender with contact details, and must carry a functional unsubscribe that is honoured within 5 working days and does not require the person to log in or create an account. Pure job-status messages ("your preview is ready to approve") are factual/transactional rather than commercial [INFERENCE from the Act's commercial-message test as summarised by ACMA; the Act's text page did not render for checking]. Design consequences: (a) keep status nudges free of upsell content, because one promotional line can make the whole message commercial; (b) still identify Unite Group and give an opt-out on every message; (c) send any marketing (new service offers, newsletters) only through a separate, consented stream; (d) unsubscribe must work without logging in to the portal.

**SMS sender ID.** From 01/07/2026 branded (alphanumeric) SMS sender IDs in Australia must be registered on ACMA's SMS Sender ID Register; registration needs a current ABR contact. Register "UniteGroup" (and any per-client sender) before relying on SMS, or send from a number. [UNCONFIRMED] (researcher read the ACMA register page; the coordinator re-fetch on 22/10/2026 returned no text)

**WhatsApp.** Template messages are charged per delivered message by category; Meta's page states utility messages sent in an open customer-service window changed from free to regular pricing on 01/10/2026. Budget for it and prefer the in-app inbox and email for low-urgency items.

**iOS web push.** Works only for a web app added to the Home Screen (iOS/iPadOS 16.4+) and only after a permission request triggered by a user tap. Safari revokes permission if a push arrives and the service worker shows no notification, and a declined prompt is not shown again. So push is a *secondary* channel; SMS/WhatsApp/email stay primary.

**Failure states (visible, never silent).** Notification provider fails → retry, then alternate channel, then operator task; never mark "client notified" without a delivery receipt. Approval link expired or used by a non-approver → show "this needs [name]'s approval" and notify the approver. Upload fails or file has no rights confirmation → item stays open. Realtime disconnects → page shows "last updated hh:mm" and polls. Synthex event missing → job page shows "status unavailable", not a stale "in progress".

## Who already does it

- **Assembly (formerly Copilot)** — white-label client portal for service firms; rebranded from Copilot and kept client portals and custom domains unchanged. Idea to copy: client experience stays stable while the internal tool changes underneath (our Nexus/Synthex split) — https://assembly.com/updates/copilot-is-now-assembly [VERIFIED]
- **SuiteDash** — all-in-one white-label portal with automated onboarding and flat pricing for unlimited clients. Idea to copy: "Users never see the SuiteDash brand" — the portal must look like Unite Group, not a vendor — https://suitedash.com/ [UNCONFIRMED]
- **Moxo** — client/vendor portals around agentic workflows where humans make the critical decisions. Idea to copy: "Humans decide. AI executes." is exactly our approval model; also "no logins" participation for one-off actions — https://www.moxo.com/ [VERIFIED]
- **ManyRequests** — agency request intake, design/video proofing with comments on the asset, branded portal on your own domain. Idea to copy: comment directly on the preview instead of describing changes in email — https://www.manyrequests.com/ [VERIFIED]
- **Wayfront (formerly SPP / Service Provider Pro)** — client portal for productized agency services: order forms, delivery statuses with owners and client-visible progress, built-in helpdesk. Idea to copy: every message attached to the order, never floating in email — https://wayfront.com/ [VERIFIED]
- **Clinked** — white-label portal with mobile apps where clients upload, review, approve and comment. Idea to copy: approvals live in the same space as files and conversation — https://www.clinked.com/ [VERIFIED]
- **Plutio** — freelancer/agency workspace; client portals are a page type rather than a dedicated product. Idea to copy: report pages and portal pages as one surface — https://www.plutio.com/ [VERIFIED]
- **Portal.io** — sales/proposal platform for AV, security and IT integrators with "notifications when viewed" and pay-on-accept. Idea to copy: notify the operator when the client opens a proposal; pay-on-accept belongs to Nexus billing — https://portal.io/ [VERIFIED]
- **Atlassian Statuspage** — public/private status pages with subscriber notifications by email, SMS and webhook. Idea to copy: component-level status and subscribe-to-updates pattern for the job page — https://www.atlassian.com/software/statuspage [VERIFIED]
- **Knock** — hosted notification orchestration (workflows, preferences, in-app feed); free tier then from $250/mo. Idea to copy: preference centre and batching as managed features — https://knock.app/pricing [VERIFIED]
- **Courier** — hosted notification orchestration; free sends then per-send pricing. Idea to copy: per-send pricing suits low agency volume — https://www.courier.com/pricing [VERIFIED]
- **Resend** — developer email API with React Email templates; free tier limited per day, Pro from $20/mo. Idea to copy: templates in code, versioned with the portal — https://resend.com/pricing [UNCONFIRMED]
- **OneSignal (iOS web push docs)** — documents the Home Screen requirement and the permission-revocation trap. Idea to copy: always display a notification for every push — https://documentation.onesignal.com/docs/en/web-push-for-ios [VERIFIED]

## Open-source candidates

- **novuhq/novu** — notification infrastructure: workflows, digest, in-app Inbox component, preferences, 60+ providers. Licence: MIT for the core, **proprietary licence for `enterprise/packages`** (internal use only, approval required); use only the MIT parts if self-hosting — NOASSERTION (mixed), 40,181 stars, last push 2026-10-21 — https://github.com/novuhq/novu [VERIFIED]
- **chatwoot/chatwoot** — omnichannel inbox (web chat, email, WhatsApp, SMS, voice via Twilio/WhatsApp Calling). Could be the operator side of client messages. Licence: MIT except `enterprise/` directory — NOASSERTION (mixed), 38,069 stars, last push 2026-10-21 — https://github.com/chatwoot/chatwoot [VERIFIED]
- **supabase/realtime** — Broadcast, Presence and Postgres Changes over WebSockets; already in the stack via Supabase — Apache-2.0, 7,665 stars, last push 2026-10-21 — https://github.com/supabase/realtime [VERIFIED]
- **web-push-libs/web-push** — Node library for VAPID web push — MPL-2.0 (GitHub shows NOASSERTION; LICENSE file is MPL 2.0), 3,565 stars, last push 2026-10-19 — https://github.com/web-push-libs/web-push [VERIFIED]
- **serwist/serwist** — service worker toolkit for Next.js PWAs (successor pattern to next-pwa) — MIT, 1,497 stars, last push 2026-10-04 — https://github.com/serwist/serwist [VERIFIED]
- **resend/react-email** — build transactional emails as React components — MIT, 19,855 stars, last push 2026-10-16 — https://github.com/resend/react-email [VERIFIED]
- **Vibra-Labs/Atrium** — self-hosted client portal for agencies (projects, files, branded progress tracking). Small and **Elastic License 2.0 (source-available**, cannot offer as a hosted service to third parties) — ELv2, 82 stars, last push 2026-10-21 — https://github.com/Vibra-Labs/Atrium [VERIFIED]
- **documenso/documenso** — open e-signature for approvals that need a signed record (scope changes, terms). **AGPL-3.0**: network use triggers source disclosure for modifications — AGPL-3.0, 15,501 stars, last push 2026-10-21 — https://github.com/documenso/documenso [VERIFIED]
- **makeplane/plane** — project management with tasks, statuses and cycles; reference for job-tracker UX. **AGPL-3.0** — 61,253 stars, last push 2026-10-21 — https://github.com/makeplane/plane [VERIFIED]
- **twentyhq/twenty** — open CRM; client-portal add-ons exist (lilremark/twentycrmclientportal, GPL-3.0, 16 stars). **AGPL-3.0 plus commercial-licensed files marked Enterprise** — 59,076 stars, last push 2026-10-21 — https://github.com/twentyhq/twenty [VERIFIED]

## Community signals

- HN "Novu – Service for managing multi-channel notifications with a single API" (24 comments, 2022): practitioners asked about production use at 1M+ notifications and noted the in-app component is a feed, not native mobile in-app; React Native support was via Expo push only at the time (dated) — https://news.ycombinator.com/item?id=34136381 [VERIFIED]
- Capterra review (single anecdote, search snippet only): a client's spam filter blocked SuiteDash emails; vendor suggested its own SMTP. Lesson: send portal email from our own authenticated domain — https://www.capterra.com/p/154949/SuiteDash/reviews/?page=14 [UNCONFIRMED]
- Vendor comparison pages (Plutio, Clinked) say SuiteDash setup takes weeks and module changes can break automations; vendor-authored, treat as competitor claims — https://www.plutio.com/compare/suitedash-vs-copilot [UNCONFIRMED]
- Apple Developer Forums threads report iOS PWA users never seeing the notification prompt until reinstalling via Share → Add to Home Screen — https://developer.apple.com/forums/thread/732594 [UNCONFIRMED]
- Reddit: two searches for agency portal and iOS PWA push experiences (22/10/2026) returned **no Reddit threads**; practitioner sentiment on Reddit is unknown [INFERENCE from empty results].
- Discord: Novu and Chatwoot run community Discords per their sites; not visited.

## What we have
- No client-authenticated portal in either repo: S `app/clients/[slug]` is a public Authority Hub page, U is founder-only. [UNCONFIRMED]
- S email (Resend/SendGrid) and web push are wired; U Slack/DB notifications and SendGrid drip. [UNCONFIRMED]

Read from Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` on 22/10/2026 by a read-only inventory agent; lines marked [VERIFIED] were re-checked by the coordinator with grep, the rest are [UNCONFIRMED]. Full list: [[cj-gap-register]].

## Gap
No client portal. Every stage that needs the client (sign-up, access, flashcards, review, approval) depends on it. [INFERENCE] (from the What we have list above and this note's research)

## Voice angle
The portal is the written half of the voice layer (CJ-X1). The client can say "what's waiting on me?" (reads the "Waiting on you" box), "remind me tomorrow" (snoozes a nudge), "send me the preview" (SMS/WhatsApp deep link), or "approve it" (which sends a one-tap written confirmation link rather than approving). WhatsApp voice notes and in-app hold-to-talk on "Request changes" are transcribed (faster-whisper or Deepgram) and appear in the thread as text the client can correct. Tools: WhatsApp Cloud API, Twilio/Telnyx SMS, Novu/Knock workflows, the CJ-X1 agent's `list_pending_approvals` and `request_approval` tools.

## Human checkpoint
- **Approvals to publish, post, spend or accept terms** — client, in writing, in the portal. Never auto-approved on silence or timeout ("no reply in 5 days = approved" is not allowed for publishing in the client's name or spend).
- **Asset rights** — client confirms they own or have rights to each uploaded photo; operator spot-checks before use in published work. Required by the real-images rule.
- **Escalated non-response (5+ days)** — operator in Nexus calls the client. Could be automated to a voice-agent call (CJ-X1) later, with operator review of outcomes.
- **Message templates and the transactional/marketing boundary** — founder approves templates once, with legal advice on the Spam Act; then sending is automated. Any new template containing promotional content needs re-approval and consent checks.
- **Adding users, changing approver roles, changing contact details** — client admin plus operator confirmation; identity risk, keep human.
- **SMS sender ID registration and WhatsApp business verification** — founder (ABN/ABR authority); one-off.

## Sources
1. https://assembly.com/updates/copilot-is-now-assembly
2. https://suitedash.com/
3. https://www.moxo.com/
4. https://www.manyrequests.com/
5. https://wayfront.com/
6. https://www.clinked.com/
7. https://www.plutio.com/
8. https://portal.io/
9. https://www.atlassian.com/software/statuspage
10. https://knock.app/pricing
11. https://www.courier.com/pricing
12. https://resend.com/pricing
13. https://documentation.onesignal.com/docs/en/web-push-for-ios
14. https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/
15. https://docs.novu.co/platform/what-is-novu
16. https://www.chatwoot.com/docs/product
17. https://supabase.com/docs/guides/realtime
18. https://www.acma.gov.au/avoid-sending-spam
19. https://www.acma.gov.au/sms-sender-id-register
20. https://developers.facebook.com/docs/whatsapp/pricing
21. https://www.legislation.gov.au/C2004A01214/latest/text (page did not render text)
22. https://github.com/novuhq/novu
23. https://github.com/chatwoot/chatwoot
24. https://github.com/supabase/realtime
25. https://github.com/web-push-libs/web-push
26. https://github.com/serwist/serwist
27. https://github.com/resend/react-email
28. https://github.com/Vibra-Labs/Atrium
29. https://github.com/documenso/documenso
30. https://github.com/makeplane/plane
31. https://github.com/twentyhq/twenty
32. https://github.com/lilremark/twentycrmclientportal
33. https://news.ycombinator.com/item?id=34136381
34. https://www.capterra.com/p/154949/SuiteDash/reviews/?page=14
35. https://www.plutio.com/compare/suitedash-vs-copilot
36. https://developer.apple.com/forums/thread/732594
