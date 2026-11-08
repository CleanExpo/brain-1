# SPM Spec — Service Fulfilment Contract (SFC v1): customer → Nexus → Synthex → return

Status: DRAFT for founder acceptance · Written 22/10/2026 · Ticket UNI-2988 · Author: Claude (SPM), read-only planning.
Evidence tags per `.claude/rules/fabel-evidence-standard.md`: `[VERIFIED]` = reopened by the author in this session; `[SUB]` = file:line reported by a read-only subagent, not reopened (class L until reopened); `[INFERENCE]` names its basis; `[UNCONFIRMED]` = assumption.

## 1. Task being planned

| Field | Detail |
|---|---|
| Original request | "Write the spec for the customer-to-Synthex link." Founder addition: "this is the prototype to the entire system … the structures and methods [must be] catalogued and recorded so we can build upon and design a repeatable system for this service." |
| Interpreted task | Define ONE reusable contract (entities, revisions, states, checkpoints, envelopes) by which any Unite-Group service request becomes an identified customer job in Nexus, is handed to an executor (Synthex first), and returns. **Website redesign is the first catalogued service** (founder decision, 22/10/2026). Its required facts, intake steps and initial review are in §9.2, drawn from the catalogue's Stages A–F (`2nd Brain/Wiki/ai-service-ideas-catalogue.md`). The existing showroom enquiry becomes one entry channel into that service. Then slice the build so each slice is reviewable on its own. |
| Target outcome | A catalogued pattern (`SFC v1`) plus a buildable Slice 1, with Slices 2–4 specified to design level and each requiring its own engineering review before build. |
| Non-build clarification | This document builds nothing. Founder decision recorded 22/10/2026: **login stays the homepage; the showroom stays at `/showroom` until founder visual acceptance** (Slice 0). |

## 2. Current project context

| Field | Detail |
|---|---|
| Repos | Nexus = CleanExpo/Unite-Group (PUBLIC), `apps/web`. Executor = CleanExpo/Synthex. |
| Branch | Unite-Group `codex/agency-showroom` @ `6d207871` (8 Codex commits on `e4d92d8f`, unpushed) `[VERIFIED]` reflog. Synthex `main` @ `cfa2525d` `[VERIFIED]` donectl identity. |
| Working tree | Both clean at inspection `[VERIFIED]` (Synthex via donectl; Unite-Group via Codex record + no newer edits found). |
| North Star | Unite-Group `NORTH-STAR.md` @ main `977f27c3`: metric of record "Paying customers, then MRR" `[VERIFIED]`. Nexus North Star ("Built for the Hard Day", Pi-Dev-Ops) not present locally → **North Star fit UNVERIFIED**; no alignment score claimed. Founder's Board V4.3 entry point exists `[VERIFIED]` but its 896-line master was not loaded this session → **Founder's Board activation withheld**. |
| Relevant systems | Nexus `crm_leads`, `crm_contacts`, `cc_tasks`/`cc_task_events`, delivery approval signing, Synthex webhook receiver. Synthex `CommandPacket`, Studio drafts, `smk_` machine keys, `unite-group-connector`. |
| Known current behaviour | Showroom enquiry saves to `crm_leads` with `additional_data.showroom.identity_status='review_needed'`, `fulfilment_status='not_activated'`, `status:'new'` (`apps/web/src/lib/showroom/capture.ts:126-146`) `[VERIFIED]`. Nothing moves it further. |
| Unknowns | Real customer membership system (none exists `[SUB]`); a supported unattended subscribed executor (none wired `[SUB]`); whether Hermes auto-merge cron is active `[UNCONFIRMED]`. |

## 3. Problem statement

| Field | Detail |
|---|---|
| User | Phill (sole Nexus operator) and, downstream, the SME customer who enquired. |
| Pain | An enquiry is saved but is a dead end. No step confirms who the customer is, freezes what was agreed, or hands work to Synthex. Synthex cannot accept a job from Nexus at all: intake needs a user session (`app/api/command-centre/intake/route.ts:32-41`) `[SUB]`. |
| Current workaround | Manual: Phill reads the lead and does everything by hand, with no record linking enquiry → scope → draft. |
| Business impact | No path from showroom interest to delivered work, so no path to the metric of record. Each new service would otherwise be wired ad hoc. |
| Technical impact | **Latent defect found during this review:** the existing lead-conversion executor converts any `new`/`qualified` lead (`lead-conversion.ts:81`) and never reads `additional_data` (`:82`) `[VERIFIED]`. So a showroom lead still marked `identity_status:'review_needed'` could become a client contact without an identity decision. It is not live today, for two reasons: the showroom capture exists only on the unpushed branch (the main checkout has no `apps/web/src/lib/showroom/`) `[VERIFIED]`, and the executor's dispatcher is gated by `CRM_DISPATCH_ARMED` (`crm-auto-executor.ts:37`) `[SUB]`. **Ordering rule:** the conversion fix must ship in, or before, the first push that contains `capture.ts`. |
| Why now | Founder directive: this is the prototype for the whole service, so the structure must be fixed before more services copy an ad-hoc shape. |

## 4. Desired outcome

One named, versioned contract — **SFC v1** — that every service reuses. For the website-redesign instance: Phill confirms the enquirer's identity, accepts a frozen scope and a dated customer-context snapshot, and binds the customer to a Synthex organisation. Nexus then admits a job that cannot drift from what was agreed. Every later step (handoff, resume, return, verification, delivery) re-checks the same facts at the same named checkpoints, and records failure with a reason and a next action. Promise served: **truthful delivery**. What the customer asked for is what gets made, or the system says plainly why not.

Hard-day case: the customer changes the brief after work has started, or Phill revokes a binding mid-job. The contract must turn the late result into `stale`, keep it out of delivery, and say what to do next. It must never quietly ship the old version.

## 5. Scope

### In scope (the catalogue + slices)
- **SFC v1 pattern catalogue** (§9.1): entities, revision rules, the state machine, the five checkpoints, message envelopes, failure records, and an "adding a new service" method. It is recorded as a doc in the repo next to the code that implements it.
- **Slice 0** — restore login as the anonymous homepage. Keep `/showroom` public. Keep Codex's showroom tests, minus the homepage expectation.
- **Slice 1a (build-ready, this review)**, Nexus only, no migration, no new route, no Synthex calls:
  - the conversion gate fix;
  - the service catalogue file;
  - deterministic scope and context builders;
  - admission signing and verification;
  - `checkFulfilment`, written against a storage port so it is testable without a database;
  - refusal of fulfilment jobs on the existing runner routes.
- **Service 1, website-redesign v1** (§9.2): required facts, intake steps, scan, initial review, flashcards and build/AEO acceptance. In Slice 1a only its catalogue entry and privacy classes are built.
- **Website-redesign slices (design level, each with its own review):**
  - **W1:** staged client sign-up with email one-time link and ABR check;
  - **W2:** Synthex prospect profile, deterministic scan and initial review layer 1;
  - **W3:** flashcards stored as scope revisions.
- **Slice 1b (design level, own review)**: the `nexus_service_bindings` migration, the Supabase adapter for the port, and the admit route.
- **Slice 1c (design level, own review)**: Phill's admission panel.
- **Slice 2 (design level)**: signed outbound handoff from Nexus and an idempotent inbound intake in Synthex.
- **Slice 3 (design level)**: signed return; stale or late invalidation; verification and delivery checkpoints.
- **Slice 4 (blocked)**: the executor. It needs a supported subscribed route.

### Out of scope
- Customer logins or a client portal. There is no customer auth system, and SFC v1 identity is founder-confirmed.
- Creating Synthex organisations in production. That is founder-gated.
- Pricing, checkout or billing.
- Recording and case-study work (it has its own track).
- Visual acceptance of the showroom.

### Explicit non-goals
- No second CRM. The SQLite reference guard is never deployed. Its 18 tests are reference only.
- No new task-management app. Jobs are `cc_tasks` rows.
- No metered model fallback (OpenRouter or API-key) for the executor.
- No change to the Synthex witness receiver's rule that witness events never change job state.

### Assumptions
- A1: Nexus stays single-tenant (founder_id = the tenant) for SFC v1. `[INFERENCE]` from forced founder RLS on every CRM table (`20260612020000_crm_leads.sql:62-124`) `[SUB]`.
- A2: The customer record is a `crm_contacts` row with status `client_contact`, the output of the existing lead-conversion executor (`lead-conversion.ts:11-12`) `[VERIFIED]`. No `crm_clients` table exists.
- A3: An agency customer in Synthex is an `Organization` addressed by slug, as Studio does (`studio/[client]/route.ts:38-43`) `[SUB]`.

### Constraints
- Both repos are PUBLIC. No customer data, secrets or private governance go into commits.
- Nexus is the system of record. Synthex receives only the minimised brief: company name, objective, selection, deliverables, brand facts and asset references. It never receives email, phone or customer notes.
- Production migrations, new secrets, Synthex org creation, push, PR and merge stay Phill-only.
- AU English, AUD, DD/MM/YYYY.

## 6. Existing capability review

| Capability | Location/source | Reusable? | Notes |
|---|---|---:|---|
| Showroom capture, dedup, readback | `apps/web/src/lib/showroom/capture.ts`, `admission.ts` `[VERIFIED]`/`[SUB]` | Yes | Source of the selection and submission_id; becomes the job's `external_ref`. |
| Lead → client contact | `apps/web/src/lib/crm/executors/lead-conversion.ts` `[VERIFIED]` | Yes, fix needed | Must refuse showroom leads until identity is confirmed. |
| Job record + events | `cc_tasks` (`external_ref` unique per founder), `createTaskOnce`, `appendTaskEventOnce` deterministic IDs (`lib/command-centre/tasks.ts:311,398-449`) `[SUB]` | Yes | Jobs, revisions and the outbox live here. No new job table. |
| CAS + confirm-read writes | `saveDelivery` (`delivery-store.ts:215-283`) `[SUB]` | Pattern | Same compare-and-swap discipline for fulfilment metadata. |
| Signed approval | `signDeliveryApproval` HMAC over task, founder, scope, revision (`delivery-store.ts:86-120`) `[SUB]` | Pattern | Reuse the signing helper and key; new payload type `fulfilment_admission`. Software delivery stays separate (`:129` requires lane `software`) `[VERIFIED]`. |
| Runner claim/release | `runner-claim.ts` `claimNextQueuedTask` `[SUB]` | Must exclude | Fulfilment jobs must never be claimable by the software runner. |
| Synthex → Nexus witness | `apps/web/src/app/api/webhooks/synthex/route.ts` (never changes status, :15) `[SUB]` | Keep as is | The return channel (Slice 3) is a separate signed route. |
| Synthex HMAC inbound pattern | `app/api/webhooks/internal/route.ts:46-61` (signature + timestamp) `[SUB]` | Pattern | Model for the Slice 2 intake. |
| Synthex packet store | `CommandPacket` + transitions (`packages/control-module/src/intake/command-packet.service.ts:25-30,116-124`) `[SUB]` | Yes (Slice 2) | Needs `externalRef` + unique index for idempotency; drops request evidenceRefs today (:160-181) `[SUB]`. |
| Synthex access checks | `hasDirectOrganizationAccess` (`business-scope.ts:398-405`) `[SUB]` | Yes | `getEffectiveOrganizationId` home-org fallback (:156-158) must NOT resolve a customer `[SUB]`. |
| Outbox | none in either repo `[SUB]` | No | Built from `cc_task_events` deterministic rows + a dispatch state in task metadata (Slice 2). |
| Subscription executor | `lib/queue/workers/autonomous-task-worker.ts` (Claude Max OAuth, not wired to boot, Linear-only) `[SUB]` | Candidate (Slice 4) | Not proven unattended; must not be claimed. |

## 7. Specialist board review

| Role | Finding | Risk | Recommendation |
|---|---|---|---|
| Senior Product Manager | The real value is the catalogue: one shape every service reuses. Slice 1 alone delivers no customer output. | Builds plumbing with no visible win. | Accept: Slice 1 is the identity and scope foundation every later slice reads. Report "none: internal plumbing" against the metric until Slice 3. |
| Senior Software Architect | Twelve engineering specialties earn a seat across the whole link. Over the bench's ten-seat limit, so it must be decomposed. | One giant change no one can review. | Four slices, each with its own review. Reuse `cc_tasks`; add only one table (bindings). |
| Senior UX/UI Reviewer | The only UI is Phill's admission panel on the lead. It must show missing or conflicting facts explicitly. | A form that invents defaults. | Every field shows its source; blanks stay blank and block admission. |
| Senior Security Reviewer | The conversion gap is a live bypass of identity. Fulfilment jobs could be grabbed by the software runner if their status is `queued`. | Customer is wrongly converted; job runs outside contract. | Fix conversion first. Admitted jobs sit in `blocked` with a named restart condition until a handoff route exists. |
| Senior QA/Test Lead | The reference guard's 18 tests prove nothing here. | Green tests that cannot fail. | Every checkpoint gets a red-first negative test: stale revision, revoked binding, wrong founder, wrong customer, tampered signature. |
| Devil's Advocate / Judge | "Founder-confirmed identity" is not customer authentication. | Overclaiming tenant safety. | Name it honestly: SFC v1 identity = operator-confirmed. Customer self-auth is a future revision of the contract. |

## 8. Judge challenge

| Category | Score | Notes |
|---|---:|---|
| First-source evidence | 21/25 | Key Nexus facts reopened by the author; most Synthex facts are subagent-reported `[SUB]`. Deduction: reopen Synthex refs before Slice 2. Owner: Slice 2 builder. Category: testability. |
| Clear user/business problem | 18/20 | Dead-end enquiry and a live conversion defect. Deduction: no client metric moves until Slice 3. |
| Reuse of existing capability | 14/15 | Only one new table. |
| Security/privacy safety | 13/15 | Deduction: identity is operator-confirmed, not authenticated. Stated, not hidden. |
| UX clarity | 8/10 | One panel; the design is unreviewed. |
| Testability | 9/10 | Deterministic checkpoint function; red-first negatives. |
| Cost/control simplicity | 5/5 | Slice 1 makes no external calls and adds no spend. |

**Total 88 → APPROVE EXPERIMENT** for Slice 0 + Slice 1a as a bounded, reversible local build under separate explicit authority. The whole link earns 12 engineering seats, and Slice 1 as first drawn earned 11. The bench limit is 10, so Slice 1 was split into 1a/1b/1c. Slice 1a seats 8. It is not approval for promotion (95 required). Slices 2–4 need their own spec pass and review. Deductions (owner · closure · evidence): Synthex refs reopened (Slice 2 builder · reopen each `[SUB]` ref · file:line readback); identity model named (SPM · catalogue §9.1 states it · doc present); admission panel design (founder · review the screenshot · founder reply).

## 9. Proposed solution

### 9.1 SFC v1 pattern catalogue (the repeatable part)

**Entities (one row type each, all founder-scoped):**

| Entity | Stored as | Identity | Revision rule |
|---|---|---|---|
| Tenant | `founder_id` | auth user | n/a in v1 (single tenant) |
| Request | `crm_leads` row + `additional_data.<captureKey>` (for website-redesign: `website_redesign` from the staged sign-up, and `showroom` from the existing showroom enquiry) | `submission_id` → derived lead id | immutable after capture, **except** the `identity` sub-object `{status, confirmedAt, confirmedBy, method ∈ new_contact\|matched_existing, contactId}`. Only the founder-session admission path writes it, as a CAS on the previous status |
| Customer | `crm_contacts` (`client_contact`) | contact id | identity confirmed once; changes = new confirmation event |
| Binding | `nexus_service_bindings` (new) | (founder, contact, executor) one active | `revision` int; revoke = new state, never delete |
| Scope | `cc_tasks.metadata.fulfilment.scope` (the only copy of the payload, so it can be redacted) | `scope.revision` + sha256 | append-only by revision. Each accepted revision is also logged as a `cc_task_events` row carrying `{revision, sha256}` only, never the payload |
| Context | `cc_tasks.metadata.fulfilment.context` | `context.revision` + sha256 + `capturedAt` | fresh for 30 days, then `stale_context` |
| Job | `cc_tasks` row, `external_ref = "sfc:<service>:<submission_id>"` | task id | status via CAS only |
| Attempt | `cc_task_events` rows `attempt.started/ended` | deterministic event id | bounded at 3 |
| Artifact | (Slice 3) `fulfilment.artifacts[]` {ref, sha256, requirementId, revision} | ref + hash | new revision on any change |

**The admission record** (signed with the existing delivery HMAC key, payload type `fulfilment_admission:v1`):
`{taskId, founderId, externalRef, service, serviceVersion, contactId, bindingId, bindingRevision, executor, executorOrgSlug, scopeRevision, scopeHash, contextRevision, contextHash, allowedActions[], admittedAt, admittedBy}`.

**State machine.** `fulfilment.state` is authoritative. `cc_tasks.status` is derived from it (shown in brackets) and is never read back as the truth. A fulfilment job **never** uses `running`: the runner's capacity check counts every running row (`claim/route.ts:108`, default capacity 1).
`requested` → `identity_confirmed` → `admitted` [blocked] → `handed_off` [blocked] → `draft_ready` [awaiting_approval] → `verified` [awaiting_approval] → `delivered` [done].
Side states: `paused` [blocked], `failed` [failed], `uncertain` [blocked], `stale` [blocked], `revoked` [blocked].
Every side state carries `{reason, owner, attempts, evidenceRefs, nextAction, restartCondition}`.

**The five checkpoints.** All of them call one function, `checkFulfilment(taskId, checkpoint)`. It takes `checkpoint ∈ {admission, resume, handoff, verification, delivery}` and re-reads everything from the database every time. It never trusts the caller's copy. In order, it checks:
1. the founder session or the service principal is current;
2. the binding is active, at the signed revision, and belongs to this contact and founder;
3. the scope and context revisions equal the latest accepted ones;
4. the context is fresh;
5. the required facts are present;
6. the requested action is in `allowedActions`;
7. the signature verifies over the re-read values.

It returns `{ok:true, observed}` or `{ok:false, code, reason, nextAction}`, and records the failure as a `cc_task_events` row. Matching IDs or a `passed:true` field are never sufficient; the function recomputes the hashes from the stored payload. Contract details are in §11.1.

**Envelopes** (Slices 2–3):
- Outbound `sfc.handoff.v1` = the admission record minus founder/contact ids, plus the minimised brief, an idempotency key `externalRef#scopeRevision`, and an HMAC with timestamp.
- Return `sfc.return.v1` = `{externalRef, scopeRevision, contextRevision, outcome ∈ queued|processing|draft_ready|failed|paused|uncertain, artifacts[], executorRunId}`, signed the same way.

**Separation of duties:** the actor who builds never verifies. A worker can never write `scope`, `allowedActions` or `verified`. Those fields change only through the founder-session admission and verification routes.

**Method for adding a new service:**
1. Register `service` + `serviceVersion` + required facts + allowed actions in one catalogue file.
2. Map the capture's `additional_data.<service>` to the scope.
3. Pick the executor and add its binding type.
4. Write the five red-first checkpoint tests.
5. Nothing else.

### 9.2 Service 1 — website-redesign v1

The first catalogue entry. Source of ideas: `2nd Brain/Wiki/ai-service-ideas-catalogue.md`, Stages A–F (Tier 3 leads). Each item below names the stage it came from, and the episode notes hold the detail. These are our design choices, informed by those leads. They are not claims about outcomes.

**Catalogue entry.** `{service:'website-redesign', serviceVersion:1, captureKeys:['website_redesign','showroom'], requiredFacts, allowedActions}`. The `showroom` key admits existing showroom enquiries as an entry channel; their versioned selections become first flashcard seeds (Stage D).

**Required facts.** Each fact has its own key, exactly one class, an ordered `neededBy` stage, a source, and flags.

Classes:
- **N:** stays in Nexus only.
- **S:** may be sent to Synthex in the minimised brief.
- **C:** credential. The stored value is the grant record `{granted, method ∈ oauth|user_added|delegated, provider, vaultRef?, grantedAt, scopes[]}`. It is never a token, password or key, and that is enforced at type level, so a string value cannot compile into a C fact.

Stage order: `sign_up < admission < initial_review < flashcards < build`. Flags:
- `optional`: never blocks.
- `clientOnly`: must come from the client and can never be founder-entered.

| Key | neededBy | Source | Class | Flags |
|---|---|---|---|---|
| `contact_name` | sign_up | client | N | |
| `email` | sign_up | client | N | |
| `phone` | admission | client | N | |
| `abn` | admission | client, then checked against the ABR (Australian Business Register) | N | |
| `abr_entity_type` | admission | ABR | N | |
| `legal_business_name` | admission | ABR | **N when entity type is Individual/Sole Trader or unknown; S otherwise** (a sole trader's registered name is their personal name) | |
| `trading_name` | initial_review | inferred, then client-confirmed | S only when it is a registered business name; otherwise N | |
| `website_url` | sign_up | client | S | |
| `street_address` | initial_review | inferred, then client-confirmed | N | |
| `service_area` | initial_review | inferred, then client-confirmed (suburb/region) | S | |
| `industry` | initial_review | inferred, then client-confirmed | S | |
| `first_itch` | admission | client answer | **N in v1** (customer free text) | `clientOnly` |
| `interview_answers` | flashcards | client answers to 3–5 fixed questions | **N in v1** (customer free text) | `clientOnly` |
| `cms_platform` | build | inferred by the scan, then confirmed | S | |
| `brand_asset_refs` | flashcards | client upload or own-site capture | S (references only) | |
| `analytics_grant` | build | Google consent screen, or the client adds our account | C | `optional`, `clientOnly` |
| `hosting_grant` | build | client-delegated access | C | `clientOnly` |
| `competitors` | flashcards | client | S | `optional` |
| `consent_service_terms` | admission | explicit tick | N, recorded as `{purpose, value, capturedAt, noticeVersion, source}` | `clientOnly` |
| `consent_marketing` | sign_up | separate explicit tick, same record shape | N | `clientOnly`, `optional` |
| `referral_channel` | sign_up | client answer, with "an AI tool" as an option (Stage A) | N | `optional` |

Rules that bind these facts:
- **Free text stays in Nexus.** The two free-text facts move to S only when a later slice adds a tested redaction step. Its red-first test plants an email, an AU phone number and a valid ABN *inside* the text and asserts none survives.
- **Showroom consent never counts as service-terms consent.** A showroom lead's existing marketing boolean is kept as `{purpose:'marketing', noticeVersion:null, source:'showroom:legacy'}`. Showroom leads are therefore admitted only after the client re-consents through the W1 one-time link. Until W1 exists they return `missing_fact`.
- **Credential vault.** The vault holding `vaultRef` is Synthex's existing vault, which already has the `searchconsole`, `googleanalytics` and `hosting_cms_api` providers, because `draft_build` runs in Synthex.
- **Revocation depends on how access was granted:**
  - `oauth`: call Google's token revoke endpoint, then delete the vault row.
  - `user_added` and `delegated`: only the client can remove our access. Offboarding and erasure tell the client what to remove and never claim the access is revoked.
- **Cost bound.** Every paid or quota-bound `allowedAction` declares a `costBound` of:
  - `maxPerJob`: a count and AUD, cumulative per job;
  - `dedupKey`: normalised URL + ABN within the 30-day freshness window;
  - `maxPagesPerScan`;
  - `globalDailyMax`.

  In v1 these are PRESCRIBED defaults the founder may change: 1 scan per dedup key per 30 days, 50 pages per scan, 20 scans per day across all jobs, 3 flashcard rounds per job. **No priced gate for DataForSEO exists yet** (round-2 review), so W2 must add one before any paid call. Prospect audit calls use a separate PageSpeed key or sub-quota, so they can never consume the quota internal audits run on.

**Intake steps (Stage A).**
1. URL and ABN only. Infer everything else from the ABR record and a public scan of the homepage, then show it pre-filled for the client to confirm or correct ("infer first, then confirm").
2. Verify the email with a one-time link. This is what lets the client leave and return. A passwordless client login is a new capability and gets its own slice and review (W1).
3. Ask the first-itch question and the 3–5 interviewer questions.
4. Offer the optional access grants (analytics, hosting). Skipping them never blocks the initial review.
5. Before scope is frozen, a brief-challenger pass lists missing or contradictory facts. Missing facts stay blank and block admission; nothing is guessed.

**Client profile and scan (Stage B).**
- Each client gets its own Synthex profile: a prospect profile first, promoted to a full organisation when the client commits.
- No memory, skills or examples are shared across client profiles. Polsia's shared-memory abuse is the cautionary case.
- The scan is a chain of small, separately tested, deterministic steps, so no AI is needed for this layer:
  - public pages, respecting robots.txt, with no logins;
  - design tokens extracted into a per-client `DESIGN.md` (colours, fonts, spacing, logo; tools such as dembrandt or the google-labs-code/design.md format, licences to be confirmed before use);
  - a performance, accessibility and SEO baseline from standard audit tools;
  - an answer-engine readiness checklist (llms.txt, structured data, visible update dates, FAQ and key-points blocks).
- Keyword volumes from DataForSEO are a paid call, so they sit behind the existing spend gate and run only after the client commits.

**Initial review (Stage C)** has two layers:
- **Layer 1, automatic.** Triggered only after email verification and ABN validation, so anonymous visitors cannot run up scan costs. Contents:
  - brand profile (the `DESIGN.md` summary);
  - a broken-details checklist (dead links, missing metadata, accessibility failures, slow pages);
  - scores with the tool and date that produced each;
  - answer-engine readiness;
  - the top five fixes.
  Every line is labelled "measured" or "suggested".
- **Layer 2, written assessment.** Done by a person in Synthex Studio until a supported subscribed executor exists (Slice 4).

The review is presented as a free diagnostic that leads into the build quote. It is never presented as finished work.

**Flashcards (Stage D).**
- A few yes/no style picks, generated only from the client's own imagery and the showroom catalogue, under the real-images-only rule.
- Every pick and rejection is stored as a scope revision. These records are the learning asset.

**Build and AEO acceptance (Stages E–F)**, written into scope as requirements:
- The look is signed off before forms and data are wired in.
- Measurable targets: Lighthouse performance ≥ 90 on mobile, zero console errors, WCAG 2.2 AA automated checks passing. These are PRESCRIBED defaults the founder may change.
- The AEO pack ships by default: llms.txt, structured data, visible update dates, an FAQ / key-points block per page.
- Tested modules are used rather than free-coding every site.
- Only a human moves the job to delivered.

**`allowedActions` for v1, each with its stage:** `scan_public_site` → admission, `draft_review` → initial_review, `draft_flashcards` → flashcards, `draft_build` → build. Publishing, DNS changes and sending anything to the client are not worker actions; they stay founder-approved. Outbound email follows the Spam Act 2003: no unsolicited commercial email.

**Carried into the W-slice reviews (raised in round 2; not built in 1a):**
- **W1:** a credentials register covering the ABR web-services GUID, the Google OAuth client, the one-time-link signer and mail-provider key, and the DataForSEO key. Each entry gives issuer, environment scope, server-only status and revocation owner. Also an abuse check on the scan trigger: free email addresses and public ABNs are weak gates. Also confirm `vercel env ls` shows the signing and service-role keys scoped per environment before any preview can sign admissions.
- **W2:**
  - A processor-register entry, with region and transfer basis, for every new sub-processor (DataForSEO, Google APIs).
  - Licence confirmation for the brand and design tooling.
  - A retention period and purge job for prospect profiles that never commit.
  - A planted fixture site with known defects (dead link, no llms.txt, missing meta description, accessibility failure), plus a distinct "could not read the site / robots disallowed" result.
  - Lighthouse taken as the median of 3 runs.
  - A planted `console.error` page to prove the collector catches it.
- **W3:**
  - Per-prospect spend ownership: its own media quota, never the shared system organisation's cap.
  - Whether "picks are the learning asset" means per-client only (the default under client isolation) or de-identified aggregates.
  - Whether `redactSubject` tombstones every flashcard revision.
  - Bounded growth of the scope revision history in one `jsonb` column.

### User flow (Slice 1)
Phill opens a showroom lead in the founder CRM.
1. The panel lists the captured facts with their source, flags missing or conflicting ones, and offers **Confirm identity** (possibly matching an existing contact found by founder-scoped lookup, never by public lookup).
2. Phill reviews the scope draft built from the selection (requirements, exclusions, outputs) and the context snapshot (company, brand facts), then **Accepts**.
3. Phill picks the Synthex organisation slug to bind (typed or pasted; not verified against Synthex in Slice 1, and labelled "unverified until Slice 2").
4. **Admit job.** The job shows `Admitted — waiting for handoff route (Slice 2)`.

### System flow
`POST /api/crm/fulfilment/admit` (founder session, `defineRoute`-style validation) does three things in order:
1. Runs identity confirmation: the gated conversion, or a link to an existing contact.
2. Upserts the binding.
3. Calls `createTaskOnce(external_ref)`.

Then it writes scope/context revision events and the signed admission with CAS. It then calls `checkFulfilment(task, 'admission')` and reads the record back before responding.

Existing runner routes (`claim`, `release`, `continuation`) call `checkFulfilment` for any task whose `metadata.fulfilment` exists. In Slice 1 they always refuse, with `code: 'no_executor_route'`.

### Data flow
Lead (`crm_leads`) → contact (`crm_contacts`) → binding (`nexus_service_bindings`) → job (`cc_tasks` + events). No data leaves Nexus in Slice 1.

### Permission flow
Founder session only (`private-access.ts` allow-list). The service-role client is used only inside the server function, after the session check. In Slice 1b, RLS is forced on the new table with `founder_id = auth.uid()`. This protects only non-service-role reads. Service-role paths rely on the §11.1 code guards and the required `founderId` filter.

### Failure flow
- Any check failure → `{ok:false}` → event row + HTTP 409 `{code, reason, nextAction}`.
- An uncertain write (timeout after insert) → re-read by `external_ref` before any retry, so there are no duplicate jobs.
- Conflicting facts → the identity stays `review_needed` and admission is refused.

### Rollback path
- Slice 0: a one-file revert.
- Slice 1: a feature flag `SFC_ADMISSION_ENABLED` (default off in production). The route returns 503 `FEATURE_NOT_PROVISIONED` when off.
- The binding table migration is additive. A paired down-migration drops it only while it holds zero rows.
- Admitted jobs can be set to `revoked` without deleting anything.

## 10. UX requirements
- The admission panel shows each fact with its source (captured, existing contact, founder-entered). It never pre-fills a guess.
- The missing and conflicting lists are explicit. The Admit button stays disabled with the reason shown.
- The state label always reads truthfully: "Admitted — waiting for handoff route", never "Sent to Synthex".
- Keyboard reachable. Errors are inline with the `nextAction` text.

## 11. Technical requirements
- **Slice 0:** `apps/web/src/app/page.tsx` — anonymous → `/login`, signed-in → `/founder/command-centre`. Restore the pre-Codex homepage test expectation. `/showroom` stays in the proxy's public paths.
- **Slice 1a builds only:** the conversion fix; `catalogue.ts`, `scope.ts`, `admission.ts` (sign/verify only) and `check.ts` against a `FulfilmentStore` port interface with an in-memory test double; and the runner guard. The migration, Supabase adapter and route below are Slice 1b. The panel is Slice 1c.
- **Slice 1 (all parts):**
  - **Conversion fix:** `lead-conversion.ts` reads `additional_data`. It refuses when `additional_data.<service>.identity_status !== 'confirmed'`, with error `lead_conversion: identity not confirmed`.
  - **New migration:** `nexus_service_bindings`, with columns `id uuid pk`, `founder_id uuid fk auth.users`, `contact_id uuid fk crm_contacts`, `executor text check in ('synthex')`, `executor_org_slug text`, `status text check in ('active','revoked')`, `revision int`, `created_at`, `revoked_at`, `revoked_reason`. It has a partial unique index on `(founder_id, contact_id, executor) where status='active'` and forced RLS on founder_id.
  - **`lib/fulfilment/`:**
    - `catalogue.ts`: service registry (`website-redesign` v1 per §9.2: capture keys, required facts with stage and privacy class, allowed actions);
    - `scope.ts`: deterministic scope/context builders + sha256;
    - `admission.ts`: admit, sign and verify, reusing the delivery HMAC key with a distinct payload type;
    - `check.ts`: `checkFulfilment`.
  - **Route:** `app/api/crm/fulfilment/admit/route.ts`.
  - **Runner guard:** a guard added to the three runner routes and to `claimNextQueuedTask`.
- **Catalogue doc:** `apps/web/docs/patterns/service-fulfilment-contract.md`, containing §9.1 verbatim with no customer data.

### 11.1 Slice 1a binding requirements (from the engineering review, round 1)

**Catalogue.** Each entry is `{service, serviceVersion, captureKey, requiredFacts, allowedActions}`. For website-redesign v1: `captureKeys: string[] = ['website_redesign','showroom']` and the §9.2 `allowedActions` with their stages. Each required fact carries `{key, neededBy, source, privacyClass ∈ N|S|C, optional?, clientOnly?}`. `legal_business_name` and `trading_name` have their class computed from the ABR entity type and registration, failing closed to N. The scope and context builders emit only class-S facts. The admission and builder code refuse a founder-entered value for any `clientOnly` fact.

**Round-2 binding requirements:**
- **Stage-aware check 5.** Check 5 requires every non-optional fact whose `neededBy` ≤ the stage of the checkpoint (admission = admission; resume and handoff = the stage of the pending action; verification and delivery = build) or of the service action.
- **Class-N facts are checked through a hash commitment.** Class-N facts never enter scope or context, so the signed admission carries `nFactsHash` over the N values held in Nexus. Check 5 recomputes it from a founder-scoped read of the lead. A presence flag never counts.
- **Check 6 applies only to `actor.kind === 'service'`.** Founder checkpoints are checked against a fixed founder table in `check.ts` (admission, verification, delivery).
- **One identity field wins.** `identity.status` is canonical. The admission writer sets `identity_status` to the same value in the same CAS, so the round-1 union rule never refuses a confirmed lead. `fulfilment_status` and `next_action` in the capture shape are capture-time only and nothing reads them after admission.
- **Founder-entered facts.** These are allowed only for facts without `clientOnly`, with `source:'founder-entered'`.
- **Key id for rotation.** The admission record carries `keyId` (a non-secret label from `MISSION_PROVENANCE_KEY_ID`, default `k1`) inside the signed bytes. A record whose `keyId` differs from the current one returns `resign_required`, never `signature_invalid`. The 1b admit route accepts a re-sign when the scope and context hashes are unchanged. The catalogue doc records the rotation sequence: rotate in Vercel, redeploy, check `provenanceKeyConfigured`, re-admit.
- **Attempts are counted per job, across revisions.** A scope revision accepted while the job is `handed_off` or `draft_ready` moves it to `stale` with restart condition "founder re-admits". Nothing re-dispatches automatically.
- **Server-only modules.** `admission.ts` and `check.ts` import `server-only`, and `lib/fulfilment/` has no barrel `index.ts`, so the future panel cannot pull signing code into the browser. `external_ref` uses `service`. The gate and the builders only use catalogue `captureKey`s and never take a key name from a row.

**`checkFulfilment` contract.**
- Signature: `checkFulfilment(store, {taskId, checkpoint, actor:{kind:'founder'|'service', id}, action, now})`. The clock is injected.
- It reads one `store.readSnapshot(taskId)`: the task with `updated_at`, plus the binding `{id, founder_id, contact_id, executor, executor_org_slug, status, revision, revoked_at, revoked_reason}`. There are no separate per-fact reads.
- Each port read returns found, missing or error. A read error returns `store_unavailable` with nextAction "retry; do not act". It never maps to a domain code, and it never throws.
- It checks only that snapshot.
- On success it returns `observed:{taskUpdatedAt, bindingId, bindingRevision, scopeRevision, contextRevision}`.
- The port's only state-write takes `observed` and is a conditional update: `updated_at` plus the scope revision predicate. Zero rows means "lost race, re-check", never success. A binding revoke must bump the task row. The in-memory double implements the same zero-row semantics.
- Codes: `stale_scope`, `stale_context`, `binding_revoked`, `binding_mismatch`, `founder_mismatch`, `signature_invalid`, `action_not_allowed`, `missing_fact`, `store_unavailable`, `signing_unavailable` (key unset; never null==null), `subject_erased`.
- `recordFailure` is best effort. If it throws, the original `ok:false` code is still returned and an error-level log line carries taskId, checkpoint and code.
- The event id is deterministic: `fulfilment:<checkpoint>:<code>:<scopeRevision>:<contextRevision>:<bindingRevision>`, written with `appendTaskEventOnce` in 1b. One cause gives one row.
- `reason` strings are fixed text plus field names. They never contain customer values.

**Admission signing.** A new function reads `MISSION_PROVENANCE_SECRET_ENV` and HMACs with the domain prefix `unite-group:fulfilment-admission:v1:`. It never calls `signDeliveryApproval`. A test asserts that the prefixes differ.

**Privacy in the builders.**
- The scope and context builders use a key allow-list, tested in 1a.
- The customer's free-text `objective` (≤2,000 chars) is allowed in scope only when marked `customerFreeText`.
- The port declares `redactSubject(contactId)`. It tombstones the payload, keeps the hashes, and makes `checkFulfilment` return `subject_erased`.
- The catalogue doc names the stores erasure does not reach: Vercel logs and Supabase backups.

**Conversion gate** (`lead-conversion.ts`):
- Add `additional_data` to `LEAD_COLS`.
- Refuse when a catalogue `captureKey` is present and its `identity.status !== 'confirmed'`, or when its confirmation record (confirmedBy, confirmedAt, method) is missing.
- Also refuse when any object in `additional_data` carries an `identity_status`/`identity.status` other than `'confirmed'` (fail-closed for unregistered services).
- Refuse when `additional_data` is present but not an object.
- Leads with none of these (absent, `{}`, `{business_key}`) convert exactly as today.
- Make the lead UPDATE the claim, run first, with predicates `status in (new, qualified)`, `converted_at is null`, and for service leads the confirmed identity. Zero rows → throw.
- Before inserting a contact, reuse an existing contact found by `linked_lead_id = lead.id`.
- The contact's consent records its provenance `{value, capturedAt: lead.created_at, source:'lead:<id>'}`.
- Throw a typed error, which `runCrmAutoExecution` journals as the reason `identity_not_confirmed` (not `execution_error`).

**Runner guard.**
- A pure predicate with no I/O: a fulfilment task is one with `metadata.fulfilment !== undefined` OR `external_ref` starting with `sfc:`.
- Exclude these in the `claimNextQueuedTask` candidate query, so they never fill the 5-candidate window.
- Add the same predicate to the claim UPDATE and release UPDATE as defence against a stale read.
- An explicit `taskId` naming one returns `{task:null, refused:'no_executor_route'}`, the existing `refused:` shape.
- Release never refuses a fulfilment row. It forces `blocked`.
- Cover `resumeOwnMission`, the continuation route and the research route.

**Authorisation.** These paths run as the Supabase service role (`createServiceClient`), which bypasses RLS. So in 1a the code guard is the only control.
- One helper, `isFulfilmentJob(task)`, used by every caller. It is true when `external_ref` starts with `sfc:` OR `metadata.fulfilment` is present. An `sfc:` task whose metadata is missing or damaged is refused (fail closed).
- `isLegalTransition` (`task-transitions.ts`), and every status writer that uses it, refuses any edge on a fulfilment job for every actor except a new `fulfilment` actor. The refusal code is `fulfilment_contract_route`. Test it for the `founder` and `approval` actors. The other `cc_tasks` writers (`hermes/kanban`, `control-panel/kanban-sync`, `cron/linear-claim`, `cron/linear-handoff`, `control-panel`) are each checked to go through it, or are guarded directly.
- The principal is an input resolved from the session or env, never from the body or headers. Every `FulfilmentStore` method requires `founderId`, and the double filters on it.
- Cross-verification negatives: a delivery signature fails as an admission, and an admission signature fails `verifyDeliveryApproval`.

**Live evidence.** Slice 0 adds `buildId: process.env.VERCEL_GIT_COMMIT_SHA ?? null` to Nexus `/api/health`, with a test that fails when it is absent. Until it is live, every report on these slices says "merged, not observed live".

**Commits.** Three independently revertible commits:
- (a) Slice 0;
- (b) the conversion gate;
- (c) `lib/fulfilment`, the runner guard and the doc.

Never put the gate or the guard behind a flag. Reverting (c) is safe only while no `sfc:` task exists.

**Pre-merge read-only checks** (Phill or a contract-holding session):
- the migration drift `self-test` and `check` (exit 2 = UNPROVEN);
- counts of `new`/`qualified` leads with `additional_data='{}'`;
- counts of converted leads that carry a `showroom` key without confirmed identity (expected 0, with a positive control).

## 12. Security and privacy requirements
- Identity is never resolved by public email lookup. Contact matching is founder-scoped only.
- No email, phone or notes enter scope, context or any future envelope. A test asserts the envelope builder's key allow-list.
- Customer notes and retrieved text are stored as data. They are never interpolated into instructions.
- Signing reuses the existing server-side key. No new secret in Slice 1. Slice 2 needs a new shared HMAC secret, which is a founder step.
- The binding revoke path is tested: a job admitted under binding revision N fails `resume` once revision N is revoked.

## 13. Verification plan

### Static checks
`npm run type-check && npm run lint` in `apps/web`. Both repos' full gates run before any push.

### Unit tests (red first, each watched failing)
**`checkFulfilment`.**
- Start from one fully valid baseline fixture. Assert `ok:true` with zero recorded failures.
- Red first: stub `return {ok:true}` and watch every negative fail, then implement.
- Each negative changes exactly one field of the baseline and asserts its specific code:
  - stale scope;
  - stale context (31 days, injected clock);
  - revoked binding;
  - binding for another contact;
  - another founder;
  - tampered signature;
  - action not allowed;
  - missing required fact;
  - **scope body changed with hash and signature left as they were** (proves the hash is recomputed).
- Infrastructure codes:
  - read throws → `store_unavailable`;
  - `recordFailure` throws → original code plus one error log;
  - key unset → `signing_unavailable`;
  - redacted subject → `subject_erased`.
- Re-read proof: call twice and revoke between the calls; the second call fails.
- CAS: a revoke interleaved between snapshot and write gives zero rows, so the write is refused.
- Identical repeat failures give one event.
- Assert the recorded event's contents, not just that it was called.

**Conversion.**
- The fake projects only the selected columns, or the test asserts `LEAD_COLS` contains `additional_data`. Positive control: remove it and the refusal test goes red.
- Fixtures are copied from the `capture.ts:118-131` shape.
- Cases:
  - `review_needed` → refused, with the exact message and no contact insert;
  - `confirmed` without a confirmation record → refused;
  - confirmed with a record → converts;
  - `{}` → converts;
  - `{business_key:'dr'}` → converts;
  - the conditional update returns zero rows → no insert;
  - a lead update failure followed by a retry → exactly one contact;
  - the journal reason is `identity_not_confirmed`.

**Runner.**
- The fixture is `status:'queued'`, `external_ref:'sfc:website-redesign:<id>'`, with `metadata.fulfilment` and no mission or delivery metadata. Assert it is not claimed and the refusal is `no_executor_route`.
- Positive control: the same row without `fulfilment` IS claimed.
- Six fulfilment rows ahead of one software task → the software task is claimed.
- Release and continuation fixtures are `running` with `claimed_by`.
- Deleting the guard line turns every runner test red.

**AC7 scan.** Plant one email and one fake key in a scratch copy and confirm the scan reports both, before trusting a clean result.

### Integration tests
Against a local Supabase with migrations applied, using synthetic records: capture → confirm → admit → read back. A duplicate admit returns the same task. A timeout-then-retry creates no second job.

### UI/browser verification
Local admission panel at desktop and mobile widths. The missing-fact and disabled states are screenshotted.

### Smoke tests
Not applicable until deployed. "Live" requires the deployed SHA on the health endpoint.

### Manual review
An independent non-builder review of the diff, plus Phill's review of the panel.

### Evidence required before declaring done
A locked Done contract in the Unite-Group worktree, with criteria bound to the exact HEAD. Test output pasted with its `Tests:` line. Red logs kept.

## 14. Loop testing and stress testing
- 50 concurrent admits of one lead → exactly one job and one binding.
- Admit during binding revoke → the job is either refused or admitted then `revoked` on the next check. Never `admitted` against a revoked binding.
- Scope revision accepted between admit and resume → resume refused with `stale_scope`.

## 15. Acceptance criteria

Slice 0 + 1a (this build):
- [ ] AC0: Anonymous `/` redirects to `/login`. `/showroom` loads without auth. The founder route still works.
- [ ] AC1: An unconfirmed showroom lead cannot be converted. The test was red before the fix.
- [ ] AC3: Each of the eight `checkFulfilment` negatives returns `ok:false` with a code, reason and nextAction, and asks the store port to record a failure event. Tested with the in-memory double.
- [ ] AC4: No runner route claims, releases or continues a task carrying `metadata.fulfilment`. The refusal code is `no_executor_route`.
- [ ] AC7: The catalogue doc exists and matches §9.1. It contains no customer data, emails or secrets (scan).
- [ ] AC8: Full `apps/web` gate passes at the exact final commit. An independent review is recorded.
- [ ] AC9: The catalogue registers `website-redesign` v1 as in §9.2, proven by four tests.
  - **Independent table.** The test file holds its own literal key → `{neededBy, privacyClass, flags}` table, written from §9.2. It asserts the catalogue matches in both directions (missing key fails, extra key fails). Positive control: flipping `abn` to S in a scratch edit turns this test and the leak test red.
  - **Leak test.**
    - The planted set is generated from the catalogue: every N and C fact, plus every key in the real `capture.ts` showroom shape that the catalogue does not list as S, including `economics`, `offering` and `request_fingerprint`.
    - Each gets a unique sentinel value. None may appear anywhere in `JSON.stringify(output)`, so a renamed key also fails.
    - Same-test positive control: every S sentinel does appear, and the output equals an expected scope object.
    - The credential sentinel is `FIXTURE-CREDENTIAL-NOT-A-SECRET`, with no issuer-style prefix.
    - The red run uses a pass-through builder and shows one failure per planted fact.
  - **Sole-trader fixture.** `legal_business_name` is absent from the output when the entity type is Individual/Sole Trader or unknown.
  - **Stage test.** For every fact required at checkpoint C, removing that one fact gives `missing_fact` with its key in `reason`. Removing a fact *not* required at C gives `ok:true`. A baseline holding only admission facts passes admission and `scan_public_site` and fails `draft_build`.
- [ ] AC10: The exact `capture.ts:118-131` showroom shape, run through the admission writer with client re-consent and then through conversion, converts. A showroom lead without `consent_service_terms` returns `missing_fact`. A founder-entered value for any `clientOnly` fact is refused.
- [ ] AC7 addendum: the secret scan runs over the committed tree with no exclusion file. The only accepted hit is the known `apps/web/.env.example:9` placeholder, listed by path and line.

Slice 1b/1c (later, own review):
- [ ] AC2: Admitting the same submission twice yields one `cc_tasks` row and one active binding.
- [ ] AC5: The admitted state reads "waiting for handoff route". Nothing claims a Synthex handoff.
- [ ] AC6: With the flag off, the admit route returns 503 `FEATURE_NOT_PROVISIONED`.

## 16. Goal command

```text
/goal Implement Slice 0 and Slice 1a of the accepted SFC v1 spec in /Volumes/Mini Mini 2T Storage/worktrees/Unite-Group/agency-showroom (branch codex/agency-showroom). Completion condition: AC0, AC1, AC3, AC4, AC7, AC8, AC9 and AC10 in spec §15 hold; no migration or new route is added; every checkFulfilment negative and the conversion refusal were observed red before green; `npm run type-check && npm run lint && npm test` in apps/web pass at the final commit with the Tests: line recorded; a Done contract is locked and verified at that HEAD; no Synthex code changed; no production migration, secret, push, PR or merge. Every requirement in spec §11.1 holds, with its §13 test. Stop and write /session-handoff if any step needs a production write or new secret. Slice 1a needs no database; its tests use the in-memory store double.
```

## 17. Implementation sequence
1. Lock a Done contract (AC0, AC1, AC3, AC4, AC7, AC8, AC9, AC10) in the Unite-Group worktree.
2. Slice 0: homepage revert and test.
3. Conversion gate: red test, then the fix.
4. `lib/fulfilment` catalogue, scope, admission, check against the store port: red tests first.
5. The runner guards.
6. The catalogue doc.
7. Full gate, independent review, handoff.

**Slice 1b (own review):** the migration plus RLS (local Supabase only), the Supabase adapter for the port, and the admit route behind `SFC_ADMISSION_ENABLED`. **Slice 1c (own review):** the admission panel.

**Recommended order after Slice 1a:**
1. Slice 1b: binding and admit.
2. W1: client sign-up. This introduces client logins, so it needs the authorisation and privacy seats.
3. Slice 2: handoff to Synthex.
4. W2: scan and initial review layer 1. This is the first thing a client sees.
5. Slice 3: return.
6. W3: flashcards.
7. Slice 1c: the panel, for founder-side handling.
8. Slice 4: executor, still blocked.

Each step gets its own spec pass and engineering review before build.

**Slice 2, its own spec and review before build:**
- Synthex: `CommandPacket.externalRef` with a unique index on `[organizationId, externalRef]`.
- An HMAC inbound route `POST /api/nexus/fulfilment` that resolves the org by explicit slug plus `hasDirectOrganizationAccess` of the service principal, never `getEffectiveOrganizationId`. It stores a `pending` packet with `executionBlocked:true` and returns 202.
- Nexus: a dispatcher cron that reads `admitted` jobs, calls `checkFulfilment(handoff)`, sends the envelope, and records `handed_off` or `uncertain`. It reconciles `uncertain` by a GET on the Synthex packet before any retry. A new shared secret is needed (founder).

**Slice 3:** a signed return route in Nexus, separate from the witness receiver. It verifies revisions against the current ones: older revision → `stale`, current → `draft_ready`. Verification and delivery checkpoints, with an independent verifier who is not the builder.

**Slice 4:** the executor. It is blocked until a supported subscribed route (e.g. the Claude-Max worker on a persistent host) passes activation, two continuations and a bounded soak. Until then, Phill runs the draft step by hand in Synthex Studio, and the return is recorded through Slice 3.

## 18. Session handoff seed
- Accepted founder decisions: login homepage retained; showroom at `/showroom` pending visual acceptance; SFC v1 is the catalogued prototype pattern; website redesign is service 1 (22/10/2026), designed from the catalogue's Stages A–F.
- Where things are: the spec draft is in this session's scratchpad (`customer-synthex-link/`). The final copy goes to `agency-showroom/docs/projects/agency-showroom/specs/` once a Done contract allows writes there.
- Next action: Phill accepts the spec, then lock the Done contract in the Unite-Group worktree and start Slice 0.
- Unresolved: the Nexus North Star doc is not local; Founder's Board activation was withheld; the Hermes auto-merge status is unknown. Treat any PR as a merge.

## 19. Final recommendation
Build Slice 0 and Slice 1 now. They make no external calls and need no spend or secrets, they close a live identity bypass, and they fix the shape every later service reuses. Do not start Slice 2 until this pattern has been used once end-to-end locally and its own engineering review passes.

**Decision card**
- **Impact:** foundation for every Unite-Group service. Client metric moved by Slice 1: none: internal plumbing.
- **Evidence:** Nexus facts verified first-hand; Synthex facts subagent-reported.
- **Unknowns:** executor route; customer self-auth.
- **Options:** build Slice 0+1 (recommended), or keep doing it by hand.
- **Dissent:** the PM seat says Slice 1 has no visible customer win.
- **Owner:** Phill.
- **Authority boundary:** local build only.
- **Next check:** the Slice 1 Done contract verifies at HEAD.

**Five answers**
- **Where we are:** a dead-end enquiry form.
- **What matters now:** a frozen scope and identity.
- **What is hard:** no executor and no customer auth.
- **What needs a decision:** accept this spec.
- **What is truly shipped:** nothing. The branch is unpushed.
