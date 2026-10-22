---
title: "Client journey gap register — what we have vs what to build"
type: register
captured: "2026-10-22"
tags: [client-journey, gap-register]
---

# Client journey gap register

What Unite Group already has at each stage of the [[client-journey-map]], and what is missing.

**Sources and evidence:**
- Read from Synthex commit `3f399d12c` and Unite-Group `origin/main` commit `e4d92d8ff` on 22/10/2026.
- A read-only inventory agent did the reading. The coordinator re-checked the absence and stub claims marked [VERIFIED] with grep; everything else is [UNCONFIRMED].
- "S" = Synthex. "U" = Unite-Group.

**Maturity labels:**
- **built:** wired and used.
- **partial:** the pieces exist but are not joined.
- **stub:** dark or returns "not provisioned".
- **none:** nothing found in the scope searched.

| Stage | Owner | Maturity | Biggest gap | Suggested first slice |
|---|---|---|---|---|
| [[cj-01-discovery]] | Nexus | partial | No free instant-check lead magnet feeding the conversation | Free check (speed, SEO, GBP, AI mentions) with its result passed to CJ-02 |
| [[cj-02-conversation-qualification]] | Nexus | stub | No chat/voice intake, no approved-facts base, no qualification record (stub) [VERIFIED] | Text chat on the U front-desk route, sharing one "brain" with voice later |
| [[cj-03-signup-identity]] | Nexus | partial | No ABN pre-fill at intake [VERIFIED]; identity confirmation fix pending | ABN Lookup pre-fill + identity confirm (SFC v1 Slice 1a) |
| [[cj-04-access-connections]] | Nexus → Synthex | partial | No one-link access request; no GA4 Data API or CMS connections | One-link access checklist; client adds us in GSC/GBP themselves |
| [[cj-05-analysis-initial-review]] | Synthex | partial | Scan parts exist but no single initial-review report | Join scan + brand + speed into one report before sign-up ends |
| [[cj-06-proposal-scope-agreement]] | Nexus | none | No client proposal, no e-signature, no frozen marketing scope | Proposal from a fixed service catalogue + "I accept" capture feeding the SFC admission record |
| [[cj-07-payment-commitment]] | Nexus | stub | U Stripe webhook does not act on payments [VERIFIED] | Payment-to-job gate in Unite-Group (Synthex never handles payment, FD-8) |
| [[cj-08-creative-direction]] | Synthex | partial | No flashcards [VERIFIED] | Tick-or-reject cards from the client's own imagery, stored as binding preferences |
| [[cj-09-production]] | Synthex | built (not scope-driven) | Engines are not driven by a frozen scope or measurable finish target | Website redesign driven from the SFC scope with numeric finish targets |
| [[cj-10-quality-assurance]] | Synthex | partial | No independent different-model critic tied to acceptance criteria | Critic + accessibility + visual checks; report lists checks that did not run |
| [[cj-11-client-review-revisions]] | Both | partial (staff only) | No client-facing review link or feedback-to-task step | Client review link with comments → revision tasks within the allowance |
| [[cj-12-delivery-publishing]] | Synthex → Nexus | partial | No website deploy, DNS cut-over or file hand-back [VERIFIED] | Deploy-to-client-hosting + handover pack |
| [[cj-13-reporting-retention]] | Both | partial | Reports not tied to the client metric agreed at scope | Report the scope's metric; "ask how it's going" assistant |
| [[cj-x1-voice-conversational-layer]] | Both | stub | No client voice channel or phone number | Voice as a channel on the CJ-02 brain; caller identity before any action |
| [[cj-x2-client-portal-notifications]] | Nexus | none | No client portal | Thin portal: status, approve, upload, review links |
| [[cj-x3-orchestration-exceptions]] | Both | partial | SFC state machine, outbox and exception queue not built | SFC v1 Slices 1a → 2 → 3 (already specified) |
| [[cj-x4-privacy-consent-cost]] | Both | partial | No consent register or disclosures; cost metering exists in S | Consent register + AI/recording disclosures + automated-decision notice |

## Duplicates to resolve before building more
- Two brand scanners (S `lib/brand-dna/extractor.ts`, U `lib/campaigns/brand-extractor.ts`). [UNCONFIRMED]
- Two social/YouTube publishers (S publish queue + YouTube uploader; U social publisher), plus an unused U YouTube uploader. [UNCONFIRMED]
- OAuth tokens for the same platforms stored in both repos. [UNCONFIRMED]
- Working Stripe billing code sits in Synthex; under FD-8 client payment belongs to Unite-Group. [UNCONFIRMED]

## Correction to the SFC v1 spec
§6 cites `apps/web/src/lib/showroom/capture.ts` as verified. It is not on Unite-Group `origin/main` (0 `showroom` hits). It exists only on the unpushed `codex/agency-showroom` branch. [VERIFIED]

## Code defects found
Found while writing the stage dossiers and the [[service-library]]. Each was re-checked by grep or by reading the file on Synthex `3f399d12c` (22/10/2026). These are recorded here, not fixed.
- No AI-content labels on uploads: 0 hits for `is_aigc` (TikTok) or `containsSyntheticMedia` (YouTube) in `lib/` and `app/`. Platforms that require disclosure of synthetic media get none. See [[sl-09-social-media]], [[sl-10-video-youtube-seo]]. [VERIFIED]
- `app/robots.ts` names GPTBot, PerplexityBot and ClaudeBot but not OAI-SearchBot or Claude-SearchBot, the crawlers that feed ChatGPT search and Claude search answers. See [[sl-06-geo-aeo-ai-search]]. [VERIFIED]
- YouTube uploads default to public: `lib/social/youtube-service.ts` sets `privacyStatus = 'public'` unless the content says private or connections. A client video could go live before client review ([[cj-11-client-review-revisions]]). [VERIFIED]
- Share links point to a page that does not exist: `app/api/content/share/route.ts` returns `${NEXT_PUBLIC_APP_URL}/shared/<accessLink>`, and there is no `shared` directory anywhere under `app/`. [VERIFIED]
- The Lighthouse job cannot fail: in `.github/workflows/deploy.yml` the job is `continue-on-error: true` and runs `lhci assert ... || true`. A separate health check after deploy does block. See [[sl-01-technical-seo]]. [VERIFIED]
- `lib/seo/pagespeed-service.ts` still reads and reports `FIRST_INPUT_DELAY_MS` (lines 179 and 190). INP replaced FID as a Core Web Vital on 12/03/2024 (https://web.dev/blog/inp-cwv-march-12). [VERIFIED]
- `public/llms.txt` describes Synthex as serving "solo creators through to multi-brand agencies". That is a public product pitch, which conflicts with FD-8 (Synthex is the internal agency). See [[sl-06-geo-aeo-ai-search]]. [VERIFIED]
- No ad-platform API client, no GA4 Data API, and no call tracking. Reports cannot yet show a client's conversions or paid results. See [[sl-11-paid-media]], [[sl-14-analytics-attribution]]. [VERIFIED]

## Decisions
For Phill. Nothing here is decided unless it says so.
- **Who holds client OAuth tokens.** The SFC v1 spec puts the token vault in Synthex; the framework puts it in Nexus (Unite-Group). Tokens are stored in both repos today. One owner is needed before [[cj-04-access-connections]] is built. [UNCONFIRMED]
- **When the initial scan runs.** Recommendation: scan after the client's email is confirmed, not before, so a scan is not spent on a fake sign-up. See [[cj-05-analysis-initial-review]]. [INFERENCE] (from the CJ-03 and CJ-05 dossiers)
- **Flashcard picks versus scope.** Whether a client's flashcard choices ([[cj-08-creative-direction]]) can change scope after hand-off, or only inside the agreed revision allowance ([[cj-11-client-review-revisions]]). [UNCONFIRMED]
- **Remotion version.** Settled 22/10/2026: Unite Group is two people, so Remotion's free licence applies. Recommendation: stay on 4.x until the 5.0 licence terms are read, in case 5.0 counts contractors toward the employee limit. See [[cj-09-production]]. [INFERENCE] (from the cj-09 licence note)
