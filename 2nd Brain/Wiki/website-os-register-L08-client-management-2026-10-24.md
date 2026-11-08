---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 08: Client management (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 46 pieces; known 2, partial 24, unknown 20; unknown on a customer path 20.

## Pieces

### L08-build-approval-binding-to-sha: Customer approval tied to the exact build: approval link names the commit SHA and preview URL; promote refused on a different SHA (HIGH, unknown, customer path)

- Lives at: client_approvals (exists for design sign-off) with no SHA field; no promote guard
- Purpose: 'Done' is only the commit the customer approved.
- State: Unknown on 24/10/2026. No binding between approval and build. where_looked: register L08-design-approval (known, design only), L09-promote-to-production (partial), J2 step 22 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 22 says 'Customer approval tied to the exact build' and proposes L08-build-approval-binding-to-sha; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 22] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Customer approves preview A and build B goes live
- Customer sees on failure: Something they did not approve goes live under their name.
- Fix or owner: Agent: add the SHA to the approval record and a promote guard; Phill: the go-live rule (L10-client-site-go-live-authority).
- Depends on: L08-design-approval, L09-client-preview-share-link, L10-done-gate; depended by: L09-promote-ledger, L10-client-site-go-live-authority
- Note: added by the completeness critic

### L08-card-hosting-and-vcard: Hosted card per order, its link and QR, a vCard download and a real-phone save-to-contacts test (HIGH, unknown, customer path)

- Lives at: Card kit on the Mini (not opened); the intended card host answered 404
- Purpose: The thing the buyer actually receives.
- State: Unknown on 24/10/2026. No hosting record, no vCard, host answers 404. where_looked: register L01-claim-card-features (unknown), L04-cards-showroom-copy (lead: card not tested), L08-card-order-fulfilment, J3 step 19 gap.
- Evidence:
  - Grounded 2026-10-24: J3 step 19 gap says 'No hosted card, QR or save-to-contacts file; the intended card host answers 404' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 19] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Card link dead; Save to contacts fails on iPhone
- Customer sees on failure: A paid card that does not open.
- Fix or owner: Agent: hosting record and vCard with a phone test; Phill: approve the host and its DNS (account).
- Depends on: L08-card-proof-approval-link, L07-vercel-dns-and-domain; depended by: L01-claim-card-features, L06-living-card-referral-loop
- Note: added by the completeness critic

### L08-card-production-runbook: Card film production runbook: per-order brief, render cap, OCR check of the end card, quality bar (HIGH, unknown, customer path)

- Lives at: Nowhere; the Made-for-you working folder holds one animatic and an empty renders folder
- Purpose: The product on sale for $449 has no production procedure and no finished example.
- State: Unknown on 24/10/2026. No runbook, no finished film. where_looked: register L01-card-made-for-you-449, L04-made-for-you-sample-film (unknown), L01-claim-film-quality-bar (partial), J3 step 17 gap.
- Evidence:
  - Grounded 2026-10-24: J3 step 17 gap says 'No production runbook or per-order brief, and no Made-for-you film' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 17] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Film misspells the buyer's name on the end card; Render spend uncapped
- Customer sees on failure: A film with their details wrong.
- Fix or owner: Agent: write the runbook and OCR check; Phill: approve any paid generation (spend).
- Depends on: L01-claim-film-quality-bar, L04-card-film-assets-and-rights, L10-spend-authority; depended by: L08-card-proof-approval-link, L08-card-order-fulfilment
- Note: added by the completeness critic

### L08-card-proof-approval-link: Signed, expiring proof link for a Made-for-you card with an approval record and a reminder (HIGH, unknown, customer path)

- Lives at: Nowhere; the order page promises 'You approve a private proof before it goes live'
- Purpose: A promise on the order page with nothing behind it.
- State: Unknown on 24/10/2026. No proof link, no approval record. where_looked: register L01-card-made-for-you-449 (partial: no private-proof step seen), L08-card-order-fulfilment (partial), J3 step 18 gap.
- Evidence:
  - Grounded 2026-10-24: J3 step 18 gap says 'No proof link and no approval record' and proposes 'Signed, expiring card proof link with an approval record' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 18] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Film goes live without approval; Proof link never expires
- Customer sees on failure: Pays $449 and never sees a proof.
- Fix or owner: Agent: build the link and record; Phill: how buyers approve (process).
- Depends on: L08-card-order-fulfilment, L04-made-for-you-sample-film, L08-design-approval; depended by: L08-card-hosting-and-vcard, L01-card-made-for-you-449
- Note: added by the completeness critic

### L08-client-leads-view: Client-site enquiries reach the client: a leads view in the portal and one email per lead (HIGH, unknown, customer path)

- Lives at: Nowhere; client-site forms would post to our CRM tagged with the client id
- Purpose: The Website + Found package promises lead capture; the client must see their leads.
- State: Unknown on 24/10/2026. No tagging, no view, no email. where_looked: register L08-client-portal (known), L06-crm-leads-table, J1 step 25 gap.
- Evidence:
  - Grounded 2026-10-24: J1 gap at step 25 says 'A client lead view and one email to the client per lead' and proposes L08-client-leads-view; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 25] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client's leads land in our CRM unseen; Client never told of an enquiry
- Customer sees on failure: Their customers enquire and they never hear.
- Fix or owner: Agent: build the tagged capture, the portal view and the per-lead email with a canary; Phill merges.
- Depends on: L08-client-portal, L06-api-leads-route, L07-crm-lead-capture-api; depended by: L08-monthly-client-report, L01-grow-website-found
- Note: added by the completeness critic

### L08-handover-pack: Handover pack at go-live: ownership of domain, content, data and code; logins by role; care scope; how to leave (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: The buyer must know what they own and how to get help after we go live.
- State: Unknown on 24/10/2026. No pack, no ownership statement, no receipt. where_looked: register L08-website-delivery-handover (partial), L08-hosting-and-care (unknown), L08-offboarding-data-return (unknown), L10 unknowns 'Ownership of client site code, media and data after handover', J1 step 28 gap.
- Evidence:
  - Grounded 2026-10-24: J1 gap at step 28 says 'A handover pack: ownership of domain, content, data and code; logins by role; what care covers; how to leave' and proposes L08-handover-pack; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 28] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client cannot log in to their own site; Dispute over who owns the code
- Customer sees on failure: Locked out of a site they paid for.
- Fix or owner: Phill: the ownership and exit terms (legal). Agent: the pack template and signed receipt.
- Depends on: L10-client-site-ownership-terms, L08-client-access-grants, L08-hosting-and-care; depended by: L08-offboarding-data-return, L08-support-channel
- Note: added by the completeness critic

### L08-sow-templates-website-and-update: SOW templates for a new website and for a website update, saved where the provisioner pre-flight reads (HIGH, unknown, customer path)

- Lives at: sow-draft skill (output folder and template page do not exist); provisioner expects sow-{slug}-{date}.md
- Purpose: The contract the buyer signs and the price Phill approves live here.
- State: Unknown on 24/10/2026. No template, wrong file name, no rate lines. where_looked: register L08-scope-and-quote-sow (partial, check NONE), J1 step 8 and J2 step 9 gaps.
- Evidence:
  - Grounded 2026-10-24: J1 gap at step 8 says 'A working SOW path: the skill's output folder and template page do not exist' and proposes L08-sow-website-template; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 8] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
  - Grounded 2026-10-24: J2 gap at step 9 says 'An update SOW template, a rate card and a change rule' and proposes L08-update-sow-template; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 9] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: SOW drafted with '$<TBD>' left in; Provisioner cannot find the SOW and stalls
- Customer sees on failure: A contract with blanks, or onboarding that never starts.
- Fix or owner: Agent: write both templates and the file-name contract; Phill: approve the terms and fees (legal, money).
- Depends on: L01-update-rate-card, L01-grow-contract-terms, L08-scope-and-quote-sow; depended by: L08-contract-signature, L08-hour1-provisioner, L10-sow-approval-card
- Note: added by the completeness critic

### L08-update-acknowledgement-email: Acknowledgement to an update request with a named sender and a stated reply time (HIGH, unknown, customer path)

- Lives at: Nowhere; depends on an authenticated sending domain
- Purpose: The first thing a paying customer hears after asking for a change.
- State: Unknown on 24/10/2026. No template, sender or reply-time promise. where_looked: register L06-follow-up-email-to-lead (unknown), L06-sending-domain-auth (known: no SPF), J2 step 5 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 5 says 'An acknowledgement message, its sender, the stated reply time, and SPF and DKIM for the sending domain' and proposes L08-update-acknowledgement-email; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 5] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Request acknowledged late or never; Acknowledgement lands in junk
- Customer sees on failure: Silence after asking for a change.
- Fix or owner: Agent: template and sender; Phill: add SPF and DKIM at the DNS host (account).
- Depends on: L06-sending-domain-auth, L07-resend-email-sending, L06-update-request-form; depended by: L08-update-request-ticket
- Note: added by the completeness critic

### L08-update-before-snapshot: Durable before capture of every page in scope (screenshot, status, HTML hash, speed scores) (HIGH, unknown, customer path)

- Lives at: Nowhere; the measure script lives in the session scratchpad, which is cleared on restart
- Purpose: The completion report's 'before and after' needs a before.
- State: Unknown on 24/10/2026. No committed capture job. where_looked: register L11-before-after-scores (unknown), J2 step 7 gap; scratchpad l05-measure.sh exists but is not committed.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 7 says 'A durable before capture for customer pages' and proposes L08-update-before-snapshot; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 7] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Before capture lost with the scratchpad; Report cannot show what changed
- Customer sees on failure: A report that cannot prove the change.
- Fix or owner: Agent: commit the capture script and store captures on the job; Phill merges.
- Depends on: L05-cwv-targets-vs-heron, L08-update-request-ticket; depended by: L08-update-completion-report, L09-post-promote-smoke-check
- Note: added by the completeness critic

### L08-update-closeout: Close-out: revoke access, set status, raise any balance invoice, ask for feedback with consent, write the Outcome note, book the 14-day check (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: The job is not finished until access is removed and the learning is written back.
- State: Unknown on 24/10/2026. No procedure. where_looked: register L08-offboarding-data-return (unknown), L08-feedback-and-consent (unknown), L11-post-ship-outcome-14-day (unknown), J2 step 30 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 30 says 'A close-out procedure' and proposes L08-update-closeout; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 30] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Our access to the customer's host stays open; Balance never invoiced
- Customer sees on failure: A stranger still holds keys to their site.
- Fix or owner: Agent: the procedure and checks; Phill: the balance invoice (money).
- Depends on: L08-client-access-grants, L08-feedback-and-consent, L11-outcome-note-per-task; depended by: L11-post-ship-outcome-14-day
- Note: added by the completeness critic

### L08-update-completion-report: Completion report: changed URLs, before and after captures and scores, live check output, commit SHA, next steps (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: Proof to the customer that what they paid for is live.
- State: Unknown on 24/10/2026. No template or sender. where_looked: register L08-monthly-client-report (partial), J2 step 29 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 29 says 'A completion report' and proposes L08-update-completion-report; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 29] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Job closed without a report; Report shows zero where a source was unavailable
- Customer sees on failure: Pays and gets no proof.
- Fix or owner: Agent: build it so a job cannot close without it; Phill merges.
- Depends on: L08-update-before-snapshot, L09-health-reports-build-sha, L06-sending-domain-auth; depended by: L08-update-closeout
- Note: added by the completeness critic

### L08-update-request-ticket: An update job linked to the existing client record with states requested, quoted, signed, paid, building, approved, live, closed (HIGH, unknown, customer path)

- Lives at: Nowhere; nexus_clients has no update job type
- Purpose: One place the request, quote, payment and approval attach to.
- State: Unknown on 24/10/2026. No job type, no state machine. where_looked: register L08-client-record (partial), L08-client-lifecycle-status (partial), J2 step 4 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 4 says 'A link from an incoming request to the existing client record, and an update job type' and proposes L08-update-request-ticket; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 4] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Request not matched to the client; Two jobs for one request
- Customer sees on failure: Asked twice for the same details.
- Fix or owner: Agent: the job table and states with a fixture test; Phill merges.
- Depends on: L08-client-record, L06-update-request-form; depended by: L08-update-acknowledgement-email, L10-done-contract-website-update, L08-update-closeout
- Note: added by the completeness critic

### L08-client-access-grants: Client access grants (domain, DNS, hosting, CMS, Google profile) (P0, unknown, customer path)

- Lives at: Not found
- Purpose: Collects, stores safely and later revokes the access needed to build or update a client's site: registrar, DNS, hosting, CMS or repo, Google profile, Search Console.
- State: No procedure, form or store for client access found on 24/10/2026. The website-update kit lists 'domains' and 'hosting' as inputs; the live vault is the founder's own credential store.
- Evidence:
  - Grounded 2026-10-24: kit K8 'Website update (on-page fixes)' needs inputs domains, hosting, claimsFile, has founder gate 'Same deploy access as K7' and verifier 'to-build' — catalogue.ts lines 570-601 (HEAD 2c4e8815e, file 2026-10-23)
  - Grounded 2026-10-24: the K7 founder gate covers GitHub write access to our own CARSI and RestoreAssist repos only — catalogue.ts lines 553-555 (HEAD 2c4e8815e, file 2026-10-23)
  - Grounded 2026-10-24: the vault API group is 'Encrypted credential vault entries' behind the founder session — Wiki/customer-capability-inventory-2026-10-23.md section 1.3 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Work stalls waiting for logins; Client passwords sent in plain email or chat; Access never revoked at the end
- Customer sees on failure: Repeated requests for passwords, and delays.
- Fix or owner: Phill: decide how client access is granted and recorded (delegated access, never shared passwords; secrets and accounts). Agent fix: an access checklist per purchase type.
- Depends on: L08-project-brief-capture, L08-client-terms; depended by: L08-website-delivery-handover, L08-website-update-delivery, L08-offboarding-data-return

### L08-client-journey-runbook: Client journey runbooks (new website, website update) (P0, unknown, customer path)

- Lives at: Not found. The skills point to [[playbook-client-onboarding-7stage]], which exists nowhere searched.
- Purpose: The written step-by-step journey for each purchase, with an automated check at every handover, as the charter requires.
- State: Missing as at 24/10/2026. Flagged as a missing page on 30/06/2026 and still absent. The charter lists the journey runbooks as build step 2 for tonight.
- Evidence:
  - Grounded 2026-10-24: 'Missing page [[playbook-client-onboarding-7stage]] — referenced by 3 page(s)' — /Users/phillmcgurk/2nd Brain/2nd Brain/Outcomes/reviews/2026-06-30-improve-review.md line 138 (2026-06-30)
  - Grounded 2026-10-24: no file named like onboarding-7stage under ~/.claude, ~/Pi-Dev-Ops or the vault; the Unite-Group repo only links to it from two 12-question plans — find and git grep (live 2026-10-24)
  - Grounded 2026-10-24: 'Every client journey has a written runbook and an automated check at each handover' — Wiki/website-operating-system-charter-2026-10-24.md section 3 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Each sale handled from memory; Steps skipped with no check to catch it
- Customer sees on failure: A different, patchy experience every time.
- Fix or owner: Agent fix: write the new-website and website-update runbooks from this register, each handover tied to the check named in its entry.
- Depends on: All L08 entries; depended by: Layer 10 governance, Done contract for the website build

### L08-client-portal: Client portal (status, previews, approvals, files) (P0, known, customer path)

- Lives at: URL unite-group.in/clients/{slug}. Code only in the frozen fold-in apps/empire (for example apps/empire/src/app/clients/bulcs-holdings/). Deferred as D-10 in docs/convergence/migration-map.md.
- Purpose: One place a client sees progress, previews, approvals and delivered files, as promised by the welcome email and the CCW SOW.
- State: Not served by the live site on 24/10/2026: client portal URLs, including the real Bulcs Holdings one, redirect to the founder login. apps/web has no clients route; client_portals holds 0 rows.
- Evidence:
  - Grounded 2026-10-24: https://unite-group.in/clients/bulcs-holdings answered 'status=307 location=https://unite-group.in/auth/login?redirectTo=%2Fclients%2Fbulcs-holdings'; control /grow answered 200 — curl -sI (live 2026-10-24)
  - Grounded 2026-10-24: D-10 'Nexus client portal' waits on a 'portal product decision; port nexus_clients + portal_content schema; build portal API + UI' — Mini repo docs/convergence/migration-map.md line 346 (2026-06-17)
  - Grounded 2026-10-24: no clients, portal or onboard path under apps/web/src/app — git ls-files on Mini repo (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: client_portals 0 rows — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: Phill said the login is his personal login and 'nobody else can' log in — Wiki/customer-capability-inventory-2026-10-23.md open question 1 (2026-10-24)
  - Grounded 2026-10-24: proxy.ts lists no '/clients' path as public, sends a signed-out visitor to '/auth/login' (lines 165-167) and turns away a signed-in user without private access (lines 175-191) — Mini repo apps/web/src/proxy.ts (HEAD 2bfd888ef, 2026-10-23)
- Check: curl -sI https://unite-group.in/clients/<slug> returns 200 for a valid client link and never 307 to /auth/login. (watched failing: yes)
- Failure modes: Every portal link opens the founder login; Only Phill can log in, so clients have no way in; Files and approvals unreachable
- Customer sees on failure: A login page they have no account for.
- Fix or owner: Phill: make the D-10 portal decision (token links or client logins) and approve the public allow-list change (production). Agent fix: port the portal into apps/web behind token-scoped public routes.
- Depends on: L08-client-record, apps/web/src/proxy.ts public allow-list, L08-hour1-provisioner; depended by: L08-design-approval, L08-progress-updates, L08-monthly-client-report, L08-offboarding-data-return, L08-welcome-email, L08-project-brief-capture

### L08-client-record: The client record (one home for each client) (P0, partial, customer path)

- Lives at: Supabase prod lksfwktwtmyznckodsau: public.nexus_clients (3 rows). Competing tables: crm_contacts (1908), unified_customers (2), clients (0), crm_leads (0).
- Purpose: Holds identity, status, plan, Stripe ids, Linear project and portal content for each paying client. Every onboarding, billing and reporting step reads it.
- State: nexus_clients exists in production with 3 clients (ccw-crm, bulcs-holdings, dimitri-itr; newest 13/05/2026), but the live app's code never reads it and its migration is 'deferred, no web equivalent'.
- Evidence:
  - Grounded 2026-10-24: nexus_clients 3 rows, all active, plans pro, pro and null, newest created 2026-05-13; unified_customers 2; clients 0 — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: 0 non-test files in apps/web/src mention nexus_clients, unified_customers, client_portals, client_approvals or context_bots — git grep on Mini repo (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: '20260510000002_nexus_clients.sql | deferred | Nexus client portal; no web equivalent' — Mini repo docs/convergence/migration-map.md line 57 (2026-06-17)
- Check: Read-only SQL SELECT status, count(*) FROM nexus_clients GROUP BY status, plus git grep in apps/web/src showing at least one reader of the chosen client table. (watched failing: no, so not yet a control)
- Failure modes: One client split across five tables; The live app cannot show or update a client; Stripe and Linear ids orphaned; Status never moves (see L08-client-lifecycle-status)
- Customer sees on failure: Wrong or missing details in emails and invoices, and the same questions asked twice.
- Fix or owner: Phill: make the D-10 client-portal product decision and name the one client table (production schema). Agent fix: port it into apps/web with a schema-drift check.
- Depends on: Supabase prod lksfwktwtmyznckodsau; depended by: L08-hour1-provisioner, L08-deposit-payment-link, L08-client-portal, L08-renewals, L08-offboarding-data-return, L08-project-brief-capture, L08-lead-to-client-conversion, L08-client-lifecycle-status, L08-payment-to-onboarding-trigger, L08-feedback-and-consent

### L08-deposit-payment-link: Deposit payment link and milestone invoices (custom builds) (P0, partial, customer path)

- Lives at: Skill /Users/phillmcgurk/.claude/skills/stripe-milestone-invoice/SKILL.md; Stripe Unite-Group account (key stored in ~/.hermes/.env per the registry)
- Purpose: Takes the deposit that starts a website build, drafts the later milestone invoices, and is meant to fire onboarding.
- State: Skill text only; no run record found. Its database back-fill writes plan 'build-milestone', which the live check rejects. No checkout.session.completed has ever reached the production ledger (24/10/2026).
- Evidence:
  - Grounded 2026-10-24: step 5 patches nexus_clients with plan='build-milestone' — /Users/phillmcgurk/.claude/skills/stripe-milestone-invoice/SKILL.md line 65 (2026-07-13)
  - Grounded 2026-10-24: live nexus_clients_plan_check reads 'CHECK ((plan = ANY (ARRAY['starter'::text, 'growth'::text, 'pro'::text])))' — prod SQL pg_get_constraintdef (live 2026-10-24)
  - Grounded 2026-10-24: 23 live stripe_events from 2026-05 to 2026-10, none of type checkout.session.completed — prod SQL grouped by type on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: registry row 'Stripe — Unite-Group | API key in ~/.hermes/.env | HEALTHY' is undated, so a lead — /Users/phillmcgurk/.claude/skills/library/connections.md line 15 (file 2026-10-22)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Database back-fill rejected by the plan check; Run on test keys or the wrong Stripe account; Deposit email sent without Phill's go; Paid deposit never starts onboarding (see L08-payment-to-onboarding-trigger)
- Customer sees on failure: A payment link that works, then nothing happens after paying.
- Fix or owner: Agent fix: change the skill to a valid plan value, or propose a reviewed migration that adds one. Phill: money step; approves every deposit amount, account and email.
- Depends on: L08-contract-signature, L08-client-record, L08-provider-abn-gst, Stripe Unite-Group account (Phill), L08-lead-to-client-conversion, L08-scope-and-quote-sow, L08-client-email-identity; depended by: L08-payment-to-onboarding-trigger, L08-renewals

### L08-design-approval: Design and deliverable approval (client sign-off) (P0, known, customer path)

- Lives at: Supabase prod public.client_approvals (token, status, signature_hash); approval landing api/approvals/[token] deferred; CCW SOW names unite-group.in/clients/ccw/approvals/{token}
- Purpose: Records who signed off which design, page or asset, and when, before anything goes live.
- State: The only approval request ever issued (ccw-crm, 13/06/2026, client notified) expired unanswered on 27/06/2026. The approval URL now redirects to login. No website-specific sign-off step exists.
- Evidence:
  - Grounded 2026-10-24: client_approvals has 1 row: ccw-crm, pending, created 2026-06-13, expires 2026-06-27, notified — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: https://unite-group.in/clients/ccw/approvals/test-token answered 'status=307' to /auth/login — curl -sI (live 2026-10-24)
  - Grounded 2026-10-24: SOW section 6 uses a magic-link portal with a 5-business-day window and silent acceptance after it — Wiki/ccw-sow-v1.2-client.md lines 105-115 (2026-06-09)
  - Grounded 2026-10-24: 'api/approvals/[token] | deferred | Token-based approval landing page for external approvers; no web equivalent' — Mini repo docs/convergence/migration-map.md (2026-06-17)
- Check: curl -sI https://unite-group.in/clients/<slug>/approvals/<token> returns 200, and a test approval writes status, responded_at and signature_hash. (watched failing: yes)
- Failure modes: Deemed acceptance runs while the link is dead (dispute risk); No audit trail of sign-off; Approvals lost in email threads
- Customer sees on failure: An approval link that opens a login page.
- Fix or owner: Phill: decide the approval method inside the D-10 portal decision (production). Agent fix: port the token approval route into apps/web with expiry and signature tests.
- Depends on: L08-client-portal, L08-client-email-identity; depended by: L08-website-delivery-handover, L08-website-update-delivery, L08-change-requests, L08-card-order-fulfilment

### L08-enquiry-intake-form: Enquiry intake form (lead capture into the CRM) (P0, partial, customer path)

- Lives at: unite-group.in/grow form (apps/web/src/app/grow/lead-form.tsx) and the /cards/order enquiry form; both POST /api/leads into Supabase prod table crm_leads
- Purpose: First capture of a would-be website buyer (name, business, email, phone, website, package, message, consent). Every client record starts here.
- State: Form live and answering on 24/10/2026. Production crm_leads holds 0 rows, so no enquiry has ever been stored (or none was ever sent).
- Evidence:
  - Grounded 2026-10-24: the /grow form posts first_name, company, email, phone, website, package, message and marketing_consent — Mini repo apps/web/src/app/grow/lead-form.tsx lines 67-99 (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: crm_leads holds 0 rows while crm_contacts holds 1908, so the query reads live data — prod SQL count(*) on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: https://unite-group.in/grow answered HTTP 200 — curl -sI (live 2026-10-24)
- Check: Phill-approved test enquiry on /grow, then a read-only count of crm_leads for the test address returns 1 and the thank-you text shows. (watched failing: no, so not yet a control)
- Failure modes: Route or Supabase write fails after the form shows thanks; Spam filter or rate limit rejects a real buyer; Nobody notices zero or failed submissions
- Customer sees on failure: An error, or 'Thanks, we have your details.' with nothing stored and no reply ever.
- Fix or owner: Agent fix: scheduled read-only lead count plus a synthetic-submission check with a red control. Phill: approve one real test submission (production write).
- Depends on: Supabase prod crm_leads, apps/web/src/proxy.ts public allow-list; depended by: L08-new-enquiry-alert, L08-lead-to-client-conversion, L08-project-brief-capture

### L08-hour1-provisioner: Hour-1 onboarding provisioner (P0, partial, customer path)

- Lives at: /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py, wrapped by the skill /Users/phillmcgurk/.claude/skills/client-portal-provision/SKILL.md
- Purpose: After payment: creates the Linear project, Day-0 portal content and client intake bot, sends the welcome email and pings Phill once.
- State: Ran once in production (dimitri-itr, 15/05/2026). As at 24/10/2026 no LaunchAgent runs it on the MacBook or the Mini and no /tmp/provisioner.log exists, so the skill's 60-second agent claim is unproven.
- Evidence:
  - Grounded 2026-10-24: the worker drains stripe_provisioning_queue and does a Linear project, ContextBot enqueue, Day-0 portal_content, Resend welcome email and Telegram ping — /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py lines 1-33 (last commit 2026-05-15)
  - Grounded 2026-10-24: the only queue row is dimitri-itr, trigger 'first-payment', done 2026-05-15, and that client holds portal_content schema 'hour1-v1' — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: no provision, intake or router agent in launchctl list on the MacBook (548 entries) or the Mini (587 entries) — launchctl list | grep -i (live 2026-10-24)
  - Grounded 2026-10-24: /tmp/provisioner.log is absent on both machines — ls (live 2026-10-24)
  - lead: on 24/10/2026 the local cloud-secrets gate refused a grep of provisioner.py, calling it 'a JSON object holding a secret-shaped key with a live-looking value'; the value was not inspected and may be a false positive
- Check: From ~/Pi-Dev-Ops: .venv/bin/python -m swarm.inbox.provisioner --dry-run reports rows_seen with no errors; then one Phill-approved live run for a test client. (watched failing: no, so not yet a control)
- Failure modes: No scheduler, so a paid client waits indefinitely; Missing nexus_clients row fails the run; Missing Resend key only logs a warning and skips the email; Fixed 14-day engagement and fintech copy applied to every client; Ping text carries an emoji, which the doctrine bans; A live credential written into the source file (unconfirmed lead from the secrets gate)
- Customer sees on failure: No welcome at all, or a welcome whose portal button opens a login page.
- Fix or owner: Agent fix: schedule it (or an apps/web cron) with a red control; take copy and length from the SOW. Phill: where it runs, which keys it may hold, and whether the value the secrets gate flagged in provisioner.py is a live key (secrets).
- Depends on: L08-payment-to-onboarding-trigger, L08-client-record, L08-contract-signature, Linear, Resend and Supabase service keys (Phill), Telegram ops bot, L08-client-lifecycle-status; depended by: L08-welcome-email, L08-client-intake-bot, L08-delivery-tracker-linear, L08-client-portal

### L08-new-enquiry-alert: New-enquiry alert to the team (P0, unknown, customer path)

- Lives at: Not found. Would sit in POST /api/leads (apps/web/src/app/api/leads/route.ts) or a database trigger.
- Purpose: Tells Phill or the duty agent within minutes that a buyer enquired, so the form's promise to email them is kept.
- State: Not built as at 24/10/2026: the leads route makes no notify, Telegram, email or webhook call, while the form promises an emailed audit and next steps.
- Evidence:
  - Grounded 2026-10-24: 0 matches for notify|telegram|sendMail|resend|slack|webhook|sendgrid in the 254-line leads route; control 'email' matched 17 times — grep on Mini repo apps/web/src/app/api/leads/route.ts (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: after submit the form says 'Thanks, we have your details.' and 'We will email you your free AI-visibility audit and the next steps.' — Mini repo apps/web/src/app/grow/lead-form.tsx lines 57-58 (2026-10-23)
  - Grounded 2026-10-24: sibling page found no sending call in the other files that read leads; DB triggers, Vercel jobs and Hermes were not searched — Wiki/living-business-cards-offer-2026-10-23.md line 59 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Enquiry sits unseen until someone opens the CRM; Promised audit email never sent; Buyer goes elsewhere
- Customer sees on failure: A thank-you message, then silence.
- Fix or owner: Agent fix: single-shot alert (Telegram ops bot or email) on each new lead, with a test that fails when no alert fires.
- Depends on: L08-enquiry-intake-form, L08-client-email-identity; depended by: L08-project-brief-capture, L08-lead-to-client-conversion

### L08-payment-to-onboarding-trigger: Payment-to-onboarding trigger (Stripe webhook to provisioning queue) (P0, partial, customer path)

- Lives at: apps/web/src/app/api/webhooks/stripe/route.ts (writes stripe_events); Supabase prod public.stripe_provisioning_queue
- Purpose: When a deposit lands, queues the client for Hour-1 onboarding with no human step.
- State: The event ledger works (23 live events, latest 14/10/2026) but the route dispatches nothing and no apps/web code writes the queue. The queue's only row is from 15/05/2026.
- Evidence:
  - Grounded 2026-10-24: the route verifies the signature, inserts into stripe_events and says 'NO domain dispatch yet' — Mini repo apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: 0 files in apps/web/src mention stripe_provisioning_queue; control: stripe_events found in the route — git grep on Mini repo (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: stripe_events 23 rows, all livemode, latest 2026-10-14 23:01 UTC; stripe_provisioning_queue 1 row, done, created 2026-05-15 — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: the queue migration notes apps/web 'does NOT yet carry the nexus_clients table' — Mini repo apps/web/supabase/migrations/20260612000000_stripe_events.sql lines 16-20 (HEAD 2bfd888ef, 2026-10-23)
- Check: After a Phill-approved test deposit, read-only SQL shows a new stripe_provisioning_queue row that moves from pending to done. (watched failing: no, so not yet a control)
- Failure modes: Client pays and is never onboarded; Webhook secret unset makes the route answer 503; A future dispatch double-fires if it ignores the stripe_event_id unique key
- Customer sees on failure: They pay, then hear nothing.
- Fix or owner: Agent fix: handle checkout.session.completed by writing stripe_provisioning_queue, with a test that fails when no row is written. Phill: webhook secret (secret) and merge.
- Depends on: STRIPE_WEBHOOK_SECRET in production (Phill), L08-deposit-payment-link, L08-client-record; depended by: L08-hour1-provisioner, L08-renewals

### L08-project-brief-capture: Project brief and discovery capture (P0, unknown, customer path)

- Lives at: Not live. Planned as a 12-question ContextBot flow and the page unite-group.in/clients/{slug}/discovery; question data in Pi-Dev-Ops swarm/discovery/questions/dimitri-itr-12q.json
- Purpose: Captures what the site must do (goals, pages, brand, content, domains, hosting, claims) before any quote or build starts.
- State: No working capture on 24/10/2026: the discovery URL redirects to login, no discovery route exists, no code reads the question file, and the discovery-12q skill does not exist.
- Evidence:
  - Grounded 2026-10-24: https://unite-group.in/clients/test-slug/discovery answered 'status=307 location=https://unite-group.in/auth/login?redirectTo=...' — curl -sI (live 2026-10-24)
  - Grounded 2026-10-24: no discovery path under apps/empire/src/app or apps/web/src/app — git ls-files on Mini repo (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: no .py file in Pi-Dev-Ops swarm or app reads 'discovery/questions' or '12q'; control 'context_bots' found 3 files — grep -rl in /Users/phillmcgurk/Pi-Dev-Ops (live 2026-10-24, HEAD 1f0d7b71)
  - Grounded 2026-10-24: no skill folder named discovery* exists and 'discovery-12q' is named only in sow-draft — ls and grep over /Users/phillmcgurk/.claude/skills (live 2026-10-24)
  - Grounded 2026-10-24: kit K7 lists build inputs displayName, domains, nap, claimsFile, hosting — catalogue.ts lines 498-502 (HEAD 2c4e8815e, file 2026-10-23)
  - Grounded 2026-10-24: migration 20260710120000_aiw_engine.sql creates aiw_lead_intake but the table is absent in production — Mini repo apps/web/supabase/migrations and prod SQL to_regclass (live 2026-10-24)
- Check: curl -sI https://unite-group.in/clients/<slug>/discovery returns 200 for the client, and a test brief is stored against the client record. (watched failing: yes)
- Failure modes: Build starts on guesses; Client asked the same questions again by email; Profile-based intake stops when the client's Google profile is not connected (ai-website intake needs it; F2 open)
- Customer sees on failure: A discovery link that opens a login page they cannot use.
- Fix or owner: Agent fix: a public, token-scoped brief form (or a plain emailed questionnaire) that writes to the client record. Phill: F2 Connect Google (account consent) so profile-based intake can run.
- Depends on: L08-client-record, L08-client-portal, FOUNDER-QUEUE F2 Connect Google, L08-enquiry-intake-form, L08-new-enquiry-alert, L08-welcome-email; depended by: L08-scope-and-quote-sow, L08-website-delivery-handover, L08-website-update-delivery, L08-client-access-grants

### L08-website-delivery-handover: Website delivery and go-live handover (new site) (P0, partial, customer path)

- Lives at: Kit K7 'Website build' deploy path in catalogue.ts; ai-website stage 6 'Deploy'
- Purpose: Puts the approved site live on the client's domain and hands over logins, ownership and a handover note.
- State: No deploy path for an outside client on 24/10/2026: the repo writer is hard-coded to our own Disaster Recovery repo, its client generaliser is 'missing', the verifier is 'to-build', and no handover checklist exists.
- Evidence:
  - Grounded 2026-10-24: K7 lists 'Repo writer hardcoded to the Disaster Recovery repo' and a missing generaliser for client repos, hosting 'DigitalOcean App Platform (founder 22/10/2026)' — catalogue.ts lines 512-540 (HEAD 2c4e8815e, file 2026-10-23)
  - Grounded 2026-10-24: K7 verifier status 'to-build': client-repo PR passes its checks, then after human merge the primary domain returns 200 — catalogue.ts lines 542-546 (HEAD 2c4e8815e, file 2026-10-23)
  - Grounded 2026-10-24: ai-website stage 6 Deploy is 'pending Phase 2' and deploy is a human gate — /Users/phillmcgurk/.claude/skills/ai-website/SKILL.md lines 30 and 50 (2026-07-13)
- Check: K7's own verifier once built: the client-repo PR passes its checks, and after a human merge the primary domain returns 200 with the merged commit. (watched failing: no, so not yet a control)
- Failure modes: Approved site never goes live; Site sits on our account with no ownership terms; No handover of logins
- Customer sees on failure: An approved site that never goes live, or one they cannot edit or move.
- Fix or owner: Agent fix: build the K7 generaliser and a handover checklist. Phill: decide hosting and who owns the client's domain and accounts (accounts, running cost).
- Depends on: L08-design-approval, L08-client-access-grants, L08-client-terms, L08-project-brief-capture; depended by: L08-hosting-and-care, L08-monthly-client-report, L08-offboarding-data-return, L08-website-update-delivery

### L08-website-update-delivery: Website update delivery (existing site) (P0, partial, customer path)

- Lives at: Kit K8 'Website update (on-page fixes)' in catalogue.ts; internal engine lib/seo/enhancement-engine.ts in the syn-1070 worktree
- Purpose: Delivers a bought update (new page, offer, fix or redesign) onto the client's existing site.
- State: Not deliverable on 24/10/2026: the executor for changes on a live client site is 'to-build', the engine runs only sitemap and indexing automatically, and K8 depends on the unbuilt K7 deploy path.
- Evidence:
  - Grounded 2026-10-24: K8 artefacts are the enhancement engine ('only sitemap and indexing run automatically') and an 'Executor for meta, headings, internal links and alt text on a live client site' — catalogue.ts lines 570-601 (HEAD 2c4e8815e, file 2026-10-23)
  - Grounded 2026-10-24: K8 notes 'Depends on the K7 deploy path' and its verifier is 'to-build' — catalogue.ts lines 589-601 (HEAD 2c4e8815e, file 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Update sold with no way to apply it; Changes made by hand with no approval or record
- Customer sees on failure: A paid update that never appears on their site.
- Fix or owner: Agent fix: build the K8 executor after K7 with a before-and-after check. Phill: approve deploy access per client (accounts).
- Depends on: L08-client-access-grants, L08-website-delivery-handover, L08-design-approval, L08-change-requests, L08-project-brief-capture; depended by: L08-monthly-client-report

### L08-welcome-email: Welcome email (Hour-1) (P0, partial, customer path)

- Lives at: welcome_email_html() in /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py, sent through Resend from contact@unite-group.in
- Purpose: Tells a new client their work has started, what happens next and where to look.
- State: Hard-coded from an earlier fintech engagement as at 24/10/2026: a brand-name vote, a trademark-sweep claim, AU and US fintech collisions, a 14-day plan, an ABN, and a portal button that opens a login page.
- Evidence:
  - Grounded 2026-10-24: 'I've cleared two names through preliminary trademark sweep ... both clear AU + US fintech collisions' — /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py lines 186-189 (last commit 2026-05-15)
  - Grounded 2026-10-24: 'Your deposit cleared and your portal is live. Everything we ship for you over the next 14 days lands there first' — provisioner.py line 178 (last commit 2026-05-15)
  - Grounded 2026-10-24: a send failure is logged as a warning and the run carries on — provisioner.py lines 390-397 (last commit 2026-05-15)
  - Grounded 2026-10-24: the button target https://unite-group.in/clients/<slug> answered 307 to /auth/login — curl -sI https://unite-group.in/clients/test-slug (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A website buyer is told about a trademark sweep that never happened; Portal link leads to a login page; Lands in spam (see L08-client-email-identity); Send failure invisible
- Customer sees on failure: An email about brand-name votes and fintech trademarks they never asked for, with a button to a login page.
- Fix or owner: Agent fix: per-offer templates (new website, website update) passed through claim-verifier with no unproven claims. Phill: approve the first real send (client contact).
- Depends on: L08-hour1-provisioner, L08-client-email-identity, L08-client-portal, L08-provider-abn-gst; depended by: L08-project-brief-capture

### L08-card-order-fulfilment: Card order fulfilment after payment (storefront purchase) (P1, partial, customer path)

- Lives at: unite-group.in/cards/order Stripe Payment Links (merchant CARSI Pty Ltd, settled by Phill 24/10/2026); no post-payment step or order record found
- Purpose: After a card is paid for: collect the logo and details, tie the chosen opener to the order, send the proof, deliver the link and QR.
- State: Pay buttons live. As at 24/10/2026 the opener pick is not tied to payment, there is no upload or reply step, no turnaround, revision or hosting term, and no paid order has been seen.
- Evidence:
  - Grounded 2026-10-24: 'The opener pick is not tied to the Stripe buttons'; no way to send a logo; turnaround 'Stated nowhere' — Wiki/living-business-cards-offer-2026-10-23.md lines 108-112 (2026-10-24)
  - Grounded 2026-10-24: the $449 tier promises 'You approve a private proof before it goes live' — Wiki/living-business-cards-offer-2026-10-23.md line 31 (2026-10-24)
  - Grounded 2026-10-24: card checkouts charge as CARSI Pty Ltd, confirmed deliberate by Phill on 24/10/2026 (settled) — Wiki/customer-capability-inventory-2026-10-23.md open question 2 (2026-10-24)
  - Grounded 2026-10-24: the Unite-Group ledger holds no checkout.session.completed event — prod SQL on stripe_events (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Paid order unseen by the team; Wrong opener built; Proof promised with no proof mechanism; No date given, so the buyer chases
- Customer sees on failure: A Stripe receipt, then silence until someone emails them.
- Fix or owner: Agent fix: an after-payment page and a reply or upload step that carries the opener choice into an order record. Phill: turnaround, refund, revision and hosting terms, and how card payment notices reach the team (money, account).
- Depends on: L08-client-terms, L08-design-approval, L08-client-email-identity; depended by: none recorded

### L08-change-requests: Change requests and out-of-scope work (P1, partial, customer path)

- Lives at: SOW 'Change Requests' section (sow-draft template order); CCW SOW section 7
- Purpose: Handles new asks during or after a build with a quoted, approved addendum.
- State: Defined on paper for CCW only (a mini-SOW through the portal at $280 an hour, GST exclusive). The portal it relies on is not served. No rule for website buyers found (24/10/2026).
- Evidence:
  - Grounded 2026-10-24: 2-8 hour changes need a 'Mini-SOW addendum approved via magic-link portal' at $280 AUD/hour — Wiki/ccw-sow-v1.2-client.md lines 119-127 (2026-06-09)
  - Grounded 2026-10-24: the SOW template order includes 'Change Requests' after 'Acceptance' — /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md line 32 (2026-07-13)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Extra pages built unpaid; Disputes over what was included
- Customer sees on failure: Unclear cost and timing for extra pages.
- Fix or owner: Phill: set the website change rate and rule (price). Agent fix: add it to the website SOW template and the update-purchase runbook.
- Depends on: L08-scope-and-quote-sow, L08-design-approval; depended by: L08-website-update-delivery

### L08-client-email-identity: Client email sending identity (P1, partial, customer path)

- Lives at: Sender contact@unite-group.in; Resend (provisioner, invoice skill) and SendGrid (apps/web drip and email libs); DNS for unite-group.in
- Purpose: Gets welcome, deposit, approval and report emails into the client's inbox under our name.
- State: As at 24/10/2026 unite-group.in publishes no SPF record and DMARC is p=none. Two email providers are in use and neither has a row in connections.md. DKIM not checked.
- Evidence:
  - Grounded 2026-10-24: unite-group.in has 1 TXT record (prefix 'google-site-verif') and no v=spf1; _dmarc returned 'v=DMARC1; p=none;'; control carsi.com.au shows v=spf1 — dig +short TXT (live 2026-10-24)
  - Grounded 2026-10-24: SendGrid is used in 12 non-test apps/web source files, including lib/integrations/sendgrid.ts — git grep -l -i sendgrid on Mini repo apps/web/src (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the provisioner sends its welcome email by posting to https://api.resend.com — /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py line 52 (last commit 2026-05-15)
  - Grounded 2026-10-24: no row in connections.md matches resend or sendgrid — grep of /Users/phillmcgurk/.claude/skills/library/connections.md (file 2026-10-22)
- Check: dig +short TXT unite-group.in shows a v=spf1 record that covers the sending provider, and a test send to an outside inbox lands in the inbox. (watched failing: yes)
- Failure modes: Client emails land in spam or are rejected; Nobody knows where the provider keys live when sending breaks
- Customer sees on failure: No welcome, invoice or approval email (it sits in spam or never arrives).
- Fix or owner: Phill: add SPF and DKIM records for one chosen provider (DNS account access). Agent fix: record the provider and where its key lives in connections.md.
- Depends on: DNS for unite-group.in (Phill), Google Workspace for unite-group.in; depended by: L08-welcome-email, L08-deposit-payment-link, L08-design-approval, L08-monthly-client-report, L08-new-enquiry-alert, L08-progress-updates, L08-card-order-fulfilment

### L08-client-lifecycle-status: Client lifecycle status (onboarding, active, paused, churned) (P1, partial, customer path)

- Lives at: nexus_clients.status, enforced by the live check constraint nexus_clients_status_check
- Purpose: Says where each client is in the journey so the right step (onboarding, reporting, renewal, offboarding) fires and nothing runs twice.
- State: The four states are enforced in the database, but nothing in the live app moves them and the provisioner never writes status. All 3 clients read 'active' (24/10/2026); who set that is unknown.
- Evidence:
  - Grounded 2026-10-24: the live constraint allows status active, paused, churned, onboarding — prod SQL pg_get_constraintdef on nexus_clients (live 2026-10-24)
  - Grounded 2026-10-24: _provision_one patches only portal_content on nexus_clients, never status — /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py lines 369-379 (last commit 2026-05-15)
  - Grounded 2026-10-24: the provision skill says to abort when status is already 'active' — /Users/phillmcgurk/.claude/skills/client-portal-provision/SKILL.md line 58 (2026-08-10)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Onboarding re-runs or is skipped because status is wrong; A churned client is still billed or reported; Nothing triggers renewal or offboarding
- Customer sees on failure: Duplicate welcome emails, or reports and invoices after they have left.
- Fix or owner: Agent fix: one owner per transition (payment sets onboarding, provisioning sets active, cancellation sets churned) with tests. Phill: approve the production change.
- Depends on: L08-client-record; depended by: L08-hour1-provisioner, L08-renewals, L08-offboarding-data-return

### L08-client-terms: Client terms for package and card buyers (P1, partial, customer path)

- Lives at: unite-group.in/terms-of-service (apps/web/src/app/terms-of-service/page.tsx); no order-terms page
- Purpose: Tells a buyer what they get, delivery time, revisions, refunds, hosting length, ownership and cancellation.
- State: The only Terms page describes a private single-operator platform (24/10/2026). No order terms exist for website packages or cards.
- Evidence:
  - Grounded 2026-10-24: 'The Application is a private, single-operator business management platform' — Mini repo apps/web/src/app/terms-of-service/page.tsx line 71 (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: open questions ask how long a card is hosted, the turnaround per tier, and the refund, revision and licence rule — Wiki/living-business-cards-offer-2026-10-23.md lines 327-330 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Disputes with nothing to point to; Consumer-law exposure
- Customer sees on failure: Terms that do not apply to what they bought.
- Fix or owner: Phill: decide the terms and get a legal check (legal and money). Agent fix: one plain order-terms page linked from every buy button and from the SOW.
- Depends on: Layer 01 business truth, Layer 10 governance; depended by: L08-renewals, L08-refunds, L08-offboarding-data-return, L08-card-order-fulfilment, L08-client-access-grants, L08-website-delivery-handover

### L08-contract-signature: Contract signature (SOW countersign) (P1, unknown, customer path)

- Lives at: Not found as a tool or account. The CCW email draft (09/06/2026) promises a DocuSign envelope; connections.md has no e-signature row.
- Purpose: Binds scope and price before the deposit, and keeps a signed copy that the provisioner can check.
- State: No signing method recorded as at 24/10/2026. The provision skill refuses to run without a signed SOW path. No signed CCW contract receipt had been recovered at 12/08/2026.
- Evidence:
  - Grounded 2026-10-24: 'You countersign the SOW (DocuSign link will follow once you give the nod).' — Wiki/ccw-sow-v1.2-email-draft-2026-06-09.md line 29 (2026-06-09)
  - Grounded 2026-10-24: no line matches docusign, e-sign, esign or pandadoc — grep of /Users/phillmcgurk/.claude/skills/library/connections.md (file 2026-10-22)
  - Grounded 2026-10-24: the skill requires a 'signed-SOW path in the wiki' and refuses without one — /Users/phillmcgurk/.claude/skills/client-portal-provision/SKILL.md line 18 (2026-08-10)
  - Grounded 2026-10-24: no fresh signed-contract receipt was recovered for CCW at 12/08/2026 — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 8 item 2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Deposit taken without a signed contract; No signed copy when scope is disputed; Promised signing link never sent
- Customer sees on failure: A promised signing link that never arrives, or a deposit request before any contract.
- Fix or owner: Phill: choose the signing method and account (an e-signature service or a signed PDF reply) and where signed copies are kept; it is an account and legal decision.
- Depends on: L08-scope-and-quote-sow; depended by: L08-deposit-payment-link, L08-hour1-provisioner

### L08-delivery-tracker-linear: Per-client delivery tracker (Linear project) (P1, partial, customer path)

- Lives at: Linear team UNI, one project per client, created by provisioner.py; the registry names Linear the task source of truth for client work
- Purpose: Internal plan of milestones, tasks and dates for each client build, linked from the client record.
- State: Created automatically only by the provisioner, with a fixed 14-day target. Whether the dimitri-itr project still exists was not checked. F5 (LINEAR_API_KEY in production) is open for the live app.
- Evidence:
  - Grounded 2026-10-24: create_linear_project is called with team_key 'UNI' and a target 14 days out — /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py lines 354-363 (last commit 2026-05-15)
  - Grounded 2026-10-24: Linear row says 'Task/ticket SoT for client work', desktop MCP HEALTHY, cloud connector NEEDS AUTH; undated, so a lead — /Users/phillmcgurk/.claude/skills/library/connections.md line 12 (file 2026-10-22)
  - Grounded 2026-10-24: F5 'Provide LINEAR_API_KEY to prod' is open — Mini repo FOUNDER-QUEUE.md line 51 (2026-10-06)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A 14-day plan is wrong for a website build; Project not linked back to the client record; Linear key missing
- Customer sees on failure: Missed dates with no warning.
- Fix or owner: Agent fix: take engagement length and milestones from the SOW, not a constant. Phill: F5, the Linear key in production (secret).
- Depends on: L08-hour1-provisioner, L08-scope-and-quote-sow, Linear API key (Phill); depended by: L08-progress-updates

### L08-hosting-and-care: Ongoing hosting and care for client sites (P1, unknown, customer path)

- Lives at: Promised in the /grow 'Website + Found' package; no implementation found
- Purpose: Keeps each client site up, patched and checked each month for the monthly fee.
- State: Promised, not built, as at 24/10/2026. No client site exists yet to care for. Per-site monitoring sits with layer 09.
- Evidence:
  - Grounded 2026-10-24: Website + Found includes a '5-page website with chat, lead capture, hosting and care' — Wiki/living-business-cards-offer-2026-10-23.md line 70 (2026-10-24)
  - Grounded 2026-10-24: the 5-page website promise is marked 'UNPROVEN, none yet' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client site down and nobody told; Care work done but not recorded
- Customer sees on failure: Their site down, with no notice from us.
- Fix or owner: Agent fix: per-client uptime check and a monthly care log once the first client site exists (with layer 09). Phill: hosting account and its running cost.
- Depends on: L08-website-delivery-handover, Layer 09 operations monitoring; depended by: L08-monthly-client-report, L08-renewals

### L08-lead-to-client-conversion: Lead-to-client conversion (P1, partial, customer path)

- Lives at: apps/web/src/lib/crm/executors/lead-conversion.ts, run by apps/web/src/lib/crm/crm-auto-executor.ts behind the arming gates
- Purpose: Turns an enquiry into a client relationship record when a buyer says yes, so billing and onboarding know who they are.
- State: Code exists (09/07/2026) but is flagged for founder confirmation before arming. It writes a crm_contacts 'client_contact' row and leaves converted_client_id null. crm_leads and crm_opportunities hold 0 rows (24/10/2026).
- Evidence:
  - Grounded 2026-10-24: the executor creates a crm_contacts row (status 'client_contact'), leaves converted_client_id null 'until a client entity exists', and is 'FLAGGED for founder confirmation before arming' — Mini repo lib/crm/executors/lead-conversion.ts lines 1-13 (2026-07-09)
  - Grounded 2026-10-24: P9 'Sign off the arming checklist' is open — Mini repo FOUNDER-QUEUE.md line 54 (2026-10-06)
  - Grounded 2026-10-24: crm_leads 0 rows and crm_opportunities 0 rows — prod SQL count(*) on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Never armed, so conversion is manual and unrecorded; Converted contact never links to nexus_clients, so invoices and the portal miss the client; Duplicate contact rows
- Customer sees on failure: Nothing at first; later, onboarding emails that do not know who they are or what they bought.
- Fix or owner: Phill: sign off the P9 arming checklist and name the one client entity (production behaviour). Agent fix: link conversion to that entity with a read-back test.
- Depends on: L08-enquiry-intake-form, L08-client-record, L08-new-enquiry-alert; depended by: L08-scope-and-quote-sow, L08-deposit-payment-link

### L08-monthly-client-report: Monthly client report (P1, partial, customer path)

- Lives at: Promised in every /grow package; kit K14 'Monthly client report' in catalogue.ts; client_portals.last_report_at in Supabase prod
- Purpose: Shows the client each month what they got (calls, enquiries, reviews, scores) as proof of value.
- State: Not produced as at 24/10/2026: K14's report template is missing and its verifier is 'to-build'; client_portals holds 0 rows with no last_report_at; no generator in apps/web.
- Evidence:
  - Grounded 2026-10-24: K14 has a rank snapshot cron and ReportTemplate model wired, a missing 'Report-as-code template', and verifier 'to-build' — catalogue.ts lines 958-990 (HEAD 2c4e8815e, file 2026-10-23)
  - Grounded 2026-10-24: the only non-test apps/web files matching monthly report|scorecard|client report are grow/packages.ts and two founder advisory components — git grep Mini repo (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: client_portals 0 rows, max(last_report_at) null — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A paid month passes with no report; Numbers made up or unsourced
- Customer sees on failure: No report, or one with numbers they cannot check.
- Fix or owner: Agent fix: build K14 on our own site's data first, dated and sourced, then per client. Phill: F2 Connect Google for the source data (account consent).
- Depends on: L08-website-delivery-handover, Search Console and Analytics (layer 07, F2), L08-client-email-identity, L08-client-portal, L08-website-update-delivery, L08-hosting-and-care; depended by: L08-renewals

### L08-offboarding-data-return: Offboarding and data return (P1, unknown, customer path)

- Lives at: Not found as a runbook or code. Fragments: the privacy policy (delete on request by email) and CCW SOW sections 5 and 8 (termination, files via the portal).
- Purpose: Ends an engagement cleanly: final invoice, files, domain and accounts handed back, our access removed, data returned or deleted.
- State: Not built as at 24/10/2026: no offboarding code in apps/web or the skills, and the SOW's file hand-back route (the portal) is not served.
- Evidence:
  - Grounded 2026-10-24: 'You can ask to see, correct or delete your information at any time by emailing' contact@unite-group.in — Mini repo apps/web/src/app/privacy-policy/page.tsx lines 244-245 (2026-10-19)
  - Grounded 2026-10-24: the client 'receives the source files ... via the approval portal' — Wiki/ccw-sow-v1.2-client.md line 135 (2026-06-09)
  - Grounded 2026-10-24: 'offboard' matches 0 files in apps/web/src, 1 repo file (a constitution chapter on roles) and no SKILL.md; control 'onboarding' matches 228 repo files — git grep on Mini repo (HEAD 2bfd888ef, 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client cannot get their files or domain back; Our access left open after the end; Deletion request missed
- Customer sees on failure: No clear way to leave with their site, domain and data.
- Fix or owner: Agent fix: an offboarding runbook per purchase type with a checklist test. Phill: decide domain and account ownership at the point of sale (accounts, deletions).
- Depends on: L08-client-terms, L08-client-access-grants, L08-client-portal, L08-support-channel, L08-client-record, L08-client-lifecycle-status, L08-website-delivery-handover, L08-renewals, L08-refunds; depended by: none recorded

### L08-progress-updates: Progress updates during the build (P1, partial, customer path)

- Lives at: Portal build stream in nexus_clients.portal_content (portal not served); PR 'weekly-proof' video brief in apps/web/src/app/api/webhooks/github/route.ts
- Purpose: Keeps the client told, at least weekly, what shipped and where to preview it.
- State: Both designed channels are dead ends on 24/10/2026: the portal is not served and the proof-video enqueue returns 501 not_connected. video_production_queue holds 0 rows.
- Evidence:
  - Grounded 2026-10-24: 'the final enqueue degrades honestly to 501 not_connected' — Mini repo apps/web/src/app/api/webhooks/github/route.ts lines 14-20 (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: REPO_TO_CLIENT maps only our own repos (dimitri-itr, ccw-crm, restoreassist, dr-platform, nrpg, carsi) — same route lines 45-51 (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: video_production_queue 0 rows — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client hears nothing between deposit and launch; Proof videos briefed but never delivered
- Customer sees on failure: Silence for days or weeks.
- Fix or owner: Agent fix: a plain weekly email update from the delivery tracker until the portal exists, with a test that fails when a week passes with no update.
- Depends on: L08-delivery-tracker-linear, L08-client-email-identity, L08-client-portal; depended by: none recorded

### L08-provider-abn-gst: Our ABN and GST status on client documents (P1, partial, customer path)

- Lives at: sow-draft skill (provider block); welcome email footer in Pi-Dev-Ops swarm/inbox/provisioner.py; apps/web/src/lib/legal/company.ts (COMPANY_ABN)
- Purpose: Puts the right entity, ABN and GST status on every SOW, invoice and client email so tax invoices are valid.
- State: The skill and the welcome email state an ABN and 'GST registered' for Unite-Group Nexus Pty Ltd, while the live offer-page footers read 'ABN pending' (23/10/2026). Not verified against the ABR.
- Evidence:
  - Grounded 2026-10-24: the provider is listed as Unite-Group Nexus Pty Ltd with an ABN and 'GST registered' — /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md line 25 (2026-07-13)
  - Grounded 2026-10-24: the welcome email footer hard-codes an ABN — /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py line 199 (last commit 2026-05-15)
  - Grounded 2026-10-24: footers on /grow, /cards and /cards/order read 'ABN pending' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 1 (pages fetched 2026-10-23)
- Check: ABR public lookup of the entity matches the ABN and GST start date used in every template, and every template reads the one COMPANY_ABN value. (watched failing: no, so not yet a control)
- Failure modes: Invalid tax invoices; Client sees two different stories about our ABN
- Customer sees on failure: An invoice carrying an ABN that our own website calls pending.
- Fix or owner: Phill: confirm the ABN and GST registration with the bookkeeper and set COMPANY_ABN in production (business truth). Agent fix: make every template read that one value.
- Depends on: Layer 01 business truth (ABN, GST); depended by: L08-scope-and-quote-sow, L08-deposit-payment-link, L08-welcome-email

### L08-refunds: Refunds and service credits (P1, partial, customer path)

- Lives at: cs-tier1 refund gate (auto-approve up to $100, larger to draft review); Stripe Unite-Group account; card payments in the CARSI Pty Ltd Stripe account (settled by Phill 24/10/2026)
- Purpose: Returns money correctly under Australian Consumer Law, with a record of why and who approved.
- State: No refund rule is published on any offer page (24/10/2026). The cs-tier1 gate runs on synthetic data. Refunds are a Phill money action in each Stripe account.
- Evidence:
  - Grounded 2026-10-24: refunds up to $100 are approved autonomously, larger ones go to a draft_review gate — /Users/phillmcgurk/.claude/skills/cs-tier1/SKILL.md lines 22-27 (2026-10-11)
  - Grounded 2026-10-24: 'no page states refund, delivery, revision or licence terms' — Wiki/living-business-cards-offer-2026-10-23.md line 16 (2026-10-24)
  - Grounded 2026-10-24: a 'no refunds' policy cannot override consumer guarantees, citing business.gov.au — Wiki/living-business-cards-offer-2026-10-23.md lines 131 and 137 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Refund refused against consumer guarantees; An agent approves a refund nobody intended; Refund not matched to the original payment
- Customer sees on failure: No clear answer when they are unhappy.
- Fix or owner: Phill: set the refund rule and who issues refunds in each Stripe account (money). Agent fix: publish the rule beside the buy buttons after a legal check.
- Depends on: L08-client-terms, L08-support-triage, L08-support-channel; depended by: L08-offboarding-data-return

### L08-renewals: Renewals and recurring billing (monthly packages) (P1, partial, customer path)

- Lives at: Stripe Unite-Group account subscriptions and invoices; events stored in Supabase prod stripe_events; /grow monthly packages (no pay buttons, F7)
- Purpose: Collects each monthly fee, handles failed payments and runs the renewal or cancellation conversation.
- State: Subscription events have arrived since 05/2026, including 2 invoice.payment_failed in 07/2026, but the webhook dispatches nothing, so no code reacts. /grow shows no term, renewal or cancellation wording (23/10/2026).
- Evidence:
  - Grounded 2026-10-24: stripe_events include customer.subscription created, updated and deleted, plus 2 invoice.payment_failed and 2 payment_intent.payment_failed in 2026-07 — prod SQL grouped by type and month (live 2026-10-24)
  - Grounded 2026-10-24: F7 'Stripe connection ... Blocks paying customers directly' is open — Mini repo FOUNDER-QUEUE.md line 53 (2026-10-06)
  - Grounded 2026-10-24: /grow has 'No minimum-term, cancellation or refund wording' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 2.2 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Failed payment goes unnoticed; Service cut, or kept running unpaid, with no conversation; Client cancels with no notice rule
- Customer sees on failure: A payment problem with no human contact, or a sudden stop.
- Fix or owner: Agent fix: alert on invoice.payment_failed from the ledger, with a test. Phill: F7 and the renewal and cancellation terms (money).
- Depends on: L08-payment-to-onboarding-trigger, L08-client-terms, L08-client-lifecycle-status, L08-client-record, L08-deposit-payment-link, L08-hosting-and-care, L08-support-triage, L08-monthly-client-report; depended by: L08-offboarding-data-return

### L08-scope-and-quote-sow: Scope and quote (statement of work) (P1, partial, customer path)

- Lives at: Skill /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md; real SOW files Wiki/ccw-sow-* (draft 16/05/2026, v1.2 09/06/2026); template duncan-itr-platform-sow-2026-05-14.md in legacy and apps/empire docs only
- Purpose: Fixes scope, milestones, acceptance, change, IP and termination terms and the price before any money is taken.
- State: Used once, for CCW (v1.2, 09/06/2026). The skill's output folder does not exist, its template sits only in legacy folders, and the provision pre-flight looks for a file name the real SOWs do not use.
- Evidence:
  - Grounded 2026-10-24: the skill writes to ~/pi-seo-workspace/unite-group/docs/sows/ and ls of that folder returned 'No such file or directory' — /Users/phillmcgurk/.claude/skills/sow-draft/SKILL.md line 40 (2026-07-13)
  - Grounded 2026-10-24: the named template exists at /Users/phillmcgurk/Unite-Group/docs/legacy/authority-site/sows/ and apps/empire/docs/sows/, not at the skill's path — find (live 2026-10-24)
  - Grounded 2026-10-24: the CCW SOW files are named ccw-sow-draft-2026-05-16.md and ccw-sow-v1.2-* (md and pdf) — ls of /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki (files dated 2026-06-25)
  - Grounded 2026-10-24: the provision pre-flight globs Wiki/sow-${SLUG}-*.md, which the ccw-sow-* names do not match — /Users/phillmcgurk/.claude/skills/client-portal-provision/SKILL.md line 37 (2026-08-10)
  - Grounded 2026-10-24: the client copy carries pasted line-number prefixes such as '113|## 5. Contract Length & Termination' — Wiki/ccw-sow-v1.2-client.md line 95 (2026-06-25)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Skill writes to a missing folder; Provisioning refuses because the SOW file name does not match; Client copy carries editing artefacts; CCW v1.2 is titled a 'Synthex Marketing Retainer': wrong framing, Synthex is internal and must not name a client contract
- Customer sees on failure: A late or messy SOW, or terms that name an internal tool.
- Fix or owner: Agent fix: one SOW home and naming rule shared by sow-draft and the provision pre-flight, plus new-website and website-update templates. Phill: sets every fee (money; the skill never invents amounts).
- Depends on: L08-project-brief-capture, L08-provider-abn-gst, ABR public lookup, L08-lead-to-client-conversion; depended by: L08-contract-signature, L08-deposit-payment-link, L08-change-requests, L08-delivery-tracker-linear

### L08-support-channel: Support channel (how a client asks for help) (P1, partial, customer path)

- Lives at: contact@unite-group.in, published on /privacy-policy and /terms-of-service; mail for unite-group.in is handled by Google
- Purpose: One watched address where clients ask for help, request changes or ask for their data, with a stated reply time.
- State: Address published and the domain receives mail (MX smtp.google.com) on 24/10/2026. Whether contact@ is a real mailbox or alias, and who reads it, is unknown. No reply time is stated.
- Evidence:
  - Grounded 2026-10-24: CONTACT_EMAIL = 'contact@unite-group.in' — Mini repo apps/web/src/app/privacy-policy/page.tsx line 11 and terms-of-service/page.tsx line 11 (privacy page 2026-10-19)
  - Grounded 2026-10-24: MX for unite-group.in is '1 smtp.google.com.'; control carsi.com.au returned an Outlook host — dig +short MX (live 2026-10-24)
- Check: Send a test email from an outside address to contact@unite-group.in and confirm an acknowledgement within the stated reply time. (watched failing: no, so not yet a control)
- Failure modes: Mailbox or alias missing, so mail bounces; Nobody reads it; Data-deletion requests promised by the privacy policy are missed
- Customer sees on failure: No reply, or a bounce.
- Fix or owner: Phill: confirm the contact@ mailbox owner in Google Workspace and the reply time to promise (account). Agent fix: route it into a tracked queue.
- Depends on: Google Workspace for unite-group.in (Phill); depended by: L08-support-triage, L08-offboarding-data-return, L08-refunds

### L08-support-triage: Support request triage and reply times (cs-tier1) (P1, partial, customer path)

- Lives at: Skill /Users/phillmcgurk/.claude/skills/cs-tier1/SKILL.md; code /Users/phillmcgurk/Pi-Dev-Ops/swarm/bots/cs.py; Supabase prod public.support_tickets
- Purpose: Logs each client request, drafts replies for review, tracks first-response time and flags churn.
- State: On 24/10/2026 the code runs on a synthetic provider unless a helpdesk is wired, no cs_state.jsonl run record exists on the MacBook, support_tickets holds 0 rows, and a provider failure returns an empty list.
- Evidence:
  - Grounded 2026-10-24: 'Defaults to synthetic; flip with TAO_CS_PROVIDER=zendesk once a helpdesk connector is wired', and a failed call returns an empty list — /Users/phillmcgurk/Pi-Dev-Ops/swarm/bots/cs.py lines 29-46 (last commit 2026-07-24)
  - Grounded 2026-10-24: cs_state.jsonl is absent under Pi-Dev-Ops/.harness/swarm and Pi-CEO/.harness/swarm — ls on the MacBook (live 2026-10-24)
  - Grounded 2026-10-24: support_tickets 0 rows — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Synthetic metrics read as real; A failed read looks like a quiet day; Requests never logged
- Customer sees on failure: Slow or no replies that nobody notices.
- Fix or owner: Agent fix: make a provider failure raise instead of returning empty, and log real requests from the support mailbox. Phill: choose a helpdesk or confirm email-only (account, cost).
- Depends on: L08-support-channel; depended by: L08-refunds, L08-feedback-and-consent, L08-renewals

### L08-client-intake-bot: Client intake bot (Telegram ContextBot per client) (P2, partial, customer path)

- Lives at: Supabase prod public.context_bots (kind 'client'); runner /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/intake_router.py
- Purpose: Gives each client a Telegram bot whose messages file straight into their project.
- State: Two client bots as at 24/10/2026: dimitri-itr 'pending' since 15/05/2026 (never minted) and the CCW bot 'live'; both have intake switched off (updated 15/06/2026). No intake-router agent runs on the MacBook or Mini.
- Evidence:
  - Grounded 2026-10-24: context_bots kind=client: dimitri-itr pending, intake_enabled false; the CCW bot live, intake_enabled false; both updated 2026-06-15 — prod SQL on Supabase lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: intake_router.py reads context_bots and long_poll_offset — grep -rl over /Users/phillmcgurk/Pi-Dev-Ops/swarm (live 2026-10-24, HEAD 1f0d7b71)
  - Grounded 2026-10-24: for intake|router|swarm|pi-ceo|hermes, launchctl list shows only Hermes gateways and an empire cron tick on both machines — launchctl list | grep -i (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Messages to the bot go nowhere; Bot mint stuck at pending
- Customer sees on failure: A bot that never replies.
- Fix or owner: Phill: decide whether Telegram is a client channel at all (account). Agent fix: if yes, schedule the router with a red control; if no, drop it from onboarding.
- Depends on: L08-hour1-provisioner, Telegram BotFather account (Phill); depended by: none recorded

### L08-feedback-and-consent: Feedback, satisfaction and testimonial consent (P2, unknown, customer path)

- Lives at: cs-tier1 NPS metric (synthetic provider); no consent capture found
- Purpose: Measures satisfaction and collects written, source-bound consent before any client is named, quoted or shown.
- State: No real satisfaction data and no consent record as at 24/10/2026. The ground truth says no citable client, testimonial or result exists.
- Evidence:
  - Grounded 2026-10-24: 'There is no named client, testimonial or measured result we can cite' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md 'Read this first' item 3 (2026-10-24)
  - Grounded 2026-10-24: testimonials need 'documented consent' under draft Chapter 13 section 13.13.3 — Wiki/unite-group-nexus-ground-truth-2026-10-23.md section 5 (2026-10-24)
  - Grounded 2026-10-24: the cs provider 'Defaults to synthetic' — /Users/phillmcgurk/Pi-Dev-Ops/swarm/bots/cs.py line 32 (last commit 2026-07-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Unhappy client noticed only at cancellation; A case study published without consent
- Customer sees on failure: Being quoted without being asked, or never asked how it went.
- Fix or owner: Agent fix: a short end-of-milestone feedback question and a consent form that stores the signed wording. Phill: approves any public use of a client's name.
- Depends on: L08-support-triage, L08-client-record; depended by: Layer 04 content (case studies)

## Pieces that should exist but were not found

- New-enquiry alert: The forms promise an email reply, so someone must be told a lead arrived. (looked: Mini repo apps/web/src/app/api/leads/route.ts (grep with an 'email' control); sibling cards page line 59. Not searched: database triggers, Vercel jobs, Hermes agents.)
- Working project-brief or discovery capture: A website cannot be scoped or built without the client's goals, pages, content, domains and hosting. (looked: apps/web and apps/empire routes on the Mini repo; Pi-Dev-Ops swarm and app code; /Users/phillmcgurk/.claude/skills; live URL /clients/test-slug/discovery.)
- Contract signature method and account: The provision skill refuses to run without a signed SOW, and a deposit should follow a signed contract. (looked: connections.md; Wiki/ccw-sow-v1.2-email-draft-2026-06-09.md; the four layer skills.)
- Client access-grant procedure and store: Building or updating a client site needs registrar, DNS, hosting, CMS and Google access, recorded so it can be revoked. (looked: Skills folder, apps/web source, kit catalogue K7 and K8, capability inventory section 1.3.)
- Hosting and care records for client sites: Website + Found sells hosting and care for a monthly fee. (looked: apps/web source, capability inventory, ground-truth page, cards offer page. No client site exists yet.)
- Offboarding runbook and data export: Clients must be able to leave with their site, domain and data, and our access must end. (looked: git grep 'offboard' on the Mini repo (one unrelated hit); SKILL.md files under /Users/phillmcgurk/.claude/skills; privacy policy; CCW SOW.)
- Testimonial consent capture: The draft constitution requires documented consent before any testimonial or case study. (looked: Ground-truth page sections 4 and 5; cs-tier1 skill and code. No search for a consent table beyond the marketing-consent field on leads.)
- The 7-stage client onboarding playbook: Three skills and a 12-question plan name it as the canonical onboarding sequence. (looked: Vault (grep and find), /Users/phillmcgurk/.claude skills and memory, /Users/phillmcgurk/Pi-Dev-Ops, Mini repo git grep.)
- Who reads contact@unite-group.in: It is the only published support and data-request address. (looked: DNS MX record only. Google Workspace admin not opened (Phill's account).)
- How a paid card order reaches the team: A buyer can pay today and expects a reply; card payments settle in the CARSI Pty Ltd Stripe account (settled by Phill). (looked: Unite-Group stripe_events ledger (no checkout events); cards offer page. The CARSI Stripe account and its webhook settings were not opened.)
- Who set the three clients to 'active', and how status changes: Onboarding, renewal and offboarding steps key off client status. (looked: provisioner.py, apps/web source (no nexus_clients reader). apps/empire client routes read by name only.)
- Whether the old empire client portal is deployed anywhere: Its code serves /clients pages; if a deployment still runs, links might work somewhere other than unite-group.in. (looked: apps/empire/.vercel-context.json names https://unite-group.vercel.app (not fetched); unite-group.in probes all redirect to login.)
- What com.hermes.empire.cron-tick runs: It is loaded on both machines and its name suggests the old empire client jobs; on the Mini launchctl shows last exit status 126. (looked: launchctl list on both machines; no plist with that label found in ~/Library/LaunchAgents, /Library/LaunchAgents or /Library/LaunchDaemons on the MacBook.)
- What the 07/2026 failed invoice payments were for and how they were resolved: Renewal failures need an owner and an outcome. (looked: stripe_events aggregates only (no payloads read). Stripe dashboard not opened (Phill's account).)
- Where the Resend and SendGrid keys live: Client email depends on them, and the registry must record where each credential lives. (looked: connections.md (no rows). No env files or key stores opened, by rule.)

## Not looked at by this pass

- Stripe dashboards for the Unite-Group and CARSI accounts: payments, Payment Links, webhook endpoints, failed-payment settings
- Linear workspace (whether client projects exist)
- Google Workspace admin (the contact@ mailbox)
- Resend and SendGrid accounts, and DKIM selectors for unite-group.in
- The PC (third machine) for schedulers or LaunchAgent equivalents
- Vercel cron jobs and deployments, including any apps/empire deployment at unite-group.vercel.app
- Database triggers and functions on crm_leads, stripe_events and client_approvals
- Hermes agents and what com.hermes.empire.cron-tick runs
- Tests in Pi-Dev-Ops and apps/web (not run; test files not counted as evidence)
- AI-Websites design plan (docs/superpowers/specs/2026-07-10-ai-websites-design.md) and the archived Duncan Perkins playbook
- Wiki/ccw.md and Wiki/unite-crm.md
- ABR lookup of our ABN and GST status (layer 01)
- apps/empire portal and client route code (file names only)
- Live submission of any form (no test lead was sent)
- Pi-Dev-Ops provisioner.py re-read: blocked by the local cloud-secrets gate on 24/10/2026; the flagged value was not inspected (secrets stay with Phill)

## Sources opened

- Legend: 'Mini repo' = /Volumes/Mini Mini 2T Storage/code/Unite-Group read over ssh unite-mac-mini at HEAD 2bfd888ef (commit 23/10/2026 14:32 +1000).
- Legend: 'prod SQL' = read-only SELECTs through the Supabase MCP on project lksfwktwtmyznckodsau, named as production in the Mini repo's .claude/rules/fabel-evidence-standard.md. Aggregates and slugs only; no tokens, emails or payloads.
- Legend: 'Wiki/' = /Users/phillmcgurk/2nd Brain/2nd Brain/Wiki/; 'catalogue.ts' = /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts (branch feature/k2-ga4-authority, HEAD 2c4e8815e).
- Wiki/website-operating-system-charter-2026-10-24.md, Wiki/nexus-os.md, Wiki/nexus-doctrine.md (full)
- Wiki/customer-capability-inventory-2026-10-23.md and Wiki/unite-group-nexus-ground-truth-2026-10-23.md (full)
- Wiki/living-business-cards-offer-2026-10-23.md (targeted lines); Wiki/ccw-sow-v1.2-client.md lines 80-139; Wiki/ccw-sow-v1.2-email-draft-2026-06-09.md and Wiki/client-programme-oversight-ivi-duncan-toby.md (grep)
- /Users/phillmcgurk/2nd Brain/2nd Brain/Outcomes/reviews/2026-06-30-improve-review.md line 138
- /Users/phillmcgurk/.claude/skills/client-portal-provision, stripe-milestone-invoice, sow-draft, cs-tier1 and ai-website SKILL.md files; library/connections.md (grep)
- /Users/phillmcgurk/Pi-Dev-Ops/swarm/inbox/provisioner.py (full); swarm/bots/cs.py (lines 25-54 and grep); swarm/inbox/intake_router.py (grep only); git ls-files at HEAD 1f0d7b71
- Mini repo: apps/web/src/app/api/webhooks/stripe/route.ts (full), webhooks/github/route.ts (parts), api/leads/route.ts (grep), grow/lead-form.tsx and cards/order/enquiry-form.tsx (grep)
- Mini repo: privacy-policy and terms-of-service pages (parts), lib/crm/executors/lead-conversion.ts lines 1-30, FOUNDER-QUEUE.md rows, docs/convergence/migration-map.md (parts), apps/empire/FOLD-IN.md and .vercel-context.json
- Mini repo migrations: apps/web/supabase/migrations/20260612000000_stripe_events.sql and 20260711100000_stripe_events.sql; apps/empire/supabase/migrations/20260510000002_nexus_clients.sql
- Mini repo git grep: portal|onboard and linear in apps/web/src; client-type CREATE TABLE across *.sql; client table names in apps/web/src; offboard; onboarding-7stage
- catalogue.ts K7, K8 and K14 blocks
- prod SQL: table presence, column names, row counts, stripe_events by type and month, client_approvals, nexus_clients and queue states, context_bots client rows, nexus_clients check constraints
- curl -sI (24/10/2026 00:50 AEST; Bulcs, CCW approval and /grow re-checked later that day): unite-group.in/grow, /clients/test-slug, /clients/test-slug/discovery, /clients/ccw/approvals/test-token, /clients/bulcs-holdings
- dig +short MX and TXT for unite-group.in and _dmarc.unite-group.in, with carsi.com.au as control
- launchctl list (grep only) on the MacBook and the Mini; ls of /tmp/provisioner.log, ~/pi-seo-workspace/unite-group/docs/sows and the cs_state.jsonl paths
- Mini repo re-checks 24/10/2026: apps/web/src/proxy.ts (grep), git grep -l -i sendgrid count in apps/web/src, git ls-files for lib/integrations/sendgrid.ts
