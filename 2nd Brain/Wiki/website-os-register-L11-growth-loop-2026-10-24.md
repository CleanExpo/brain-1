---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 11: Growth loop (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 40 pieces; known 5, partial 23, unknown 12; unknown on a customer path 3.

## Pieces

### L11-journey-coverage-check: Standing check that every journey step names existing piece ids and a non-NONE check, and that every proposed piece id is an entry (HIGH, unknown, customer path)

- Lives at: Nowhere; this critic ran it once by hand
- Purpose: The charter wants a check at every handover; today 51 of 90 steps have check NONE and 38 proposed ids are not entries.
- State: Unknown on 24/10/2026. No standing check; the self-audit covers entries, not journeys. where_looked: register L11-register-self-audit (partial, blank fields and unknowns only), L10-register-self-audit; this run's python3 -I cross-check.
- Evidence:
  - Grounded 2026-10-24: J1 has 24, J2 12 and J3 15 steps whose check is 'NONE'; J1 gaps propose 9 and J2 gaps 29 ids that are not entries; J3 gaps propose 0 ids — python3 -I pass over /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json, /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json, /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json against the 474 ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A journey names a piece nobody registered; A handover ships with no check
- Customer sees on failure: A handover that silently fails.
- Fix or owner: Agent: add the journey pass to the self-audit and watch it fail on today's files.
- Depends on: L11-register-self-audit, L11-register-home-durability; depended by: L08-client-journey-runbook, L10-register-self-audit
- Note: added by the completeness critic

### L11-register-home-durability: Where the register lives (durable home) (P0, known, not on customer path)

- Lives at: Today only Scratch register/ under /private/tmp; the charter plans the vault wiki for knowledge and the repo for checks
- Purpose: Keeps the register readable by every session tomorrow; a register lost on restart means the system forgets every piece it found.
- State: At risk on 24/10/2026: layer files exist only under /private/tmp, which a restart wiped on 27/09/2026; no register file is in the vault or repo; tonight's vault pages are untracked.
- Evidence:
  - Grounded 2026-10-24: at 01:54 register/ held L01 to L10, and Vault _system and Wiki held no register file — ls of Scratch register and the Vault (live 2026-10-24)
  - Grounded 2026-10-24: git ls-files rejects Wiki/nexus-os.md and lists none of tonight's three Outcome notes, while CLAUDE.md is tracked — git ls-files in the Vault (live 2026-10-24)
  - Grounded 2026-10-24: the note records that a hard restart on 27/09/2026 wiped /private/tmp — memory note tmp-scratchpad-dies-on-restart-keep-review-evidence-durable.md (date not shown)
- Check: git ls-files --error-unmatch succeeds for each register page and each of tonight's Website OS pages in the vault, and the vault is not behind origin. (watched failing: yes)
- Failure modes: A restart deletes the only copy; Vault copy left untracked, so other machines never see it; Vault behind origin, so a pull conflicts with tonight's pages
- Customer sees on failure: Nothing at once; later builds repeat unknowns the register had already found.
- Fix or owner: Agent: copy the register into the vault working tree now and commit locally. Phill: approve the vault push (brain-1 runbook gate).
- Depends on: L11-vault-git-sync; depended by: L11-register-self-audit, L11-register-read-and-write-back-rule

### L11-register-self-audit: Register self-audit (blank fields and unknowns on customer paths) (P0, partial, not on customer path)

- Lives at: Scratch website-os-register-audit.py (3111 bytes, written 00:47 on 24/10/2026), inside a /private/tmp scratchpad
- Purpose: Runs before any release; lists every piece with a blank field and fails while an unknown sits on a customer path, so the site is never called ready early.
- State: Built tonight: exits 1 on a blank field or an unknown on a customer path and 2 when unreadable. It does not read check_watched_failing, evidence dates, stamp times or the repo SHA. I did not run it.
- Evidence:
  - Grounded 2026-10-24: it flags blank fields, no dependencies, a NONE check or a lead on a known piece, and unknowns on customer paths; 'AUDIT FAIL: the site cannot be called ready' returns 1 at lines 74-75 — Scratch website-os-register-audit.py lines 13-41 and 74-75 (file mtime 2026-10-24)
  - Grounded 2026-10-24: nothing in the file reads check_watched_failing, a date, a time or repo_sha_seen — Scratch website-os-register-audit.py (file mtime 2026-10-24)
  - Grounded 2026-10-24: L07 was written at 01:19:32 yet holds 14 Grounded stamps of 02:09 AEST and 6 of 02:14 AEST, later than its write and than 01:47 when I read it — stat and grep of Scratch register/L07-back-end-connections.json (live 2026-10-24)
  - lead: the L10 register reports the audit, run on L10 wrapped as layers, printed AUDIT FAIL with 4 unknowns on customer paths and exited 1
- Check: Run it on a copy with one planted blank field and one planted customer-path unknown; it must exit 1, and exit 0 only on a clean copy. (watched failing: no, so not yet a control)
- Failure modes: Passes stamp times later than the file was written; Passes a known piece whose check was never watched failing; Lives in /tmp and is lost on restart; Reads a combined file older than the layer files
- Customer sees on failure: A site called ready while a customer step is unproven.
- Fix or owner: Agent: add time, SHA and watched-failing tests with red controls and move the audit into the repo. Phill: merge.
- Depends on: L11-register-home-durability; depended by: L10-register-self-audit, L11-morning-page, L11-register-freshness-and-sha-drift

### L11-ai-answer-monthly-run: Monthly AI-answer run (about 30 buyer prompts on 3 engines) (P1, unknown, customer path)

- Lives at: Planned in section 5 of the SEO/AEO/GEO state-of-play page; the prompt set is L02-ai-answer-prompt-set; no scheduled job exists
- Purpose: Asks ChatGPT, Perplexity and Google what a buyer would ask and records whether we, or a client, are named; the outcome measure for AEO and GEO work.
- State: Not running on 24/10/2026: no prompt set for unite-group.in, none of the 31 crons runs it, and the only related code (the citation tracker) is unscheduled and unsafe as a measure.
- Evidence:
  - Grounded 2026-10-24: vercel.json holds 31 cron paths and none calls citation-check or an AI-answer run — repo@2bfd888ef apps/web/vercel.json (commit 2026-10-23)
  - Grounded 2026-10-24: packages.ts line 52 sells 'Monthly AI-answer checks (ChatGPT, Perplexity, Google) and fixes' — repo@2bfd888ef apps/web/src/app/grow/packages.ts (commit 2026-10-23)
  - Grounded 2026-10-24: section 5 names about 30 prompts run monthly on 3 engines as the AI-answer measure — Vault Wiki/seo-aeo-geo-state-of-play-2026-10-23.md (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Run never happens, so AI visibility is guessed; Mock or failed results recorded as real; Answers vary day to day and one run is read as a trend
- Customer sees on failure: A client on Website + Found or Lead Machine gets no monthly AI-answer checks, which /grow sells, or gets invented ones.
- Fix or owner: Agent: prompt set, scheduled run that labels every result live, mock or failed, and a red control. Phill: any paid engine key or spend.
- Depends on: L02-ai-answer-prompt-set, L11-ai-citation-tracker; depended by: L08-monthly-client-report, L11-before-after-scores

### L11-ai-citation-tracker: Citation tracker code (internal, Perplexity based) (P1, partial, not on customer path)

- Lives at: apps/web/src/lib/synthex/citation-tracker.ts (313 lines), called only by POST /api/synthex/citation-check behind CRON_SECRET
- Purpose: Internal code that asks Perplexity whether a keyword is cited and builds a monthly citation report; the nearest existing code to the AI-answer run.
- State: Unsafe as a measure on 24/10/2026: with no key it returns hash-based mock data; a failed call becomes 'not mentioned'; 'not found' counts as mentioned; the report has no mock flag; its trend comes from one month.
- Evidence:
  - Grounded 2026-10-24: line 8 'Development / no-key: returns a structured mock with realistic data'; CitationReport at lines 36-44 has no mock or live field — repo@2bfd888ef apps/web/src/lib/synthex/citation-tracker.ts (commit 2026-10-23)
  - Grounded 2026-10-24: line 197 sets mentioned when the answer text includes yes, found or cited; line 237 sets perplexityMentioned = perplexityResult?.mentioned ?? false — repo@2bfd888ef citation-tracker.ts (commit 2026-10-23)
  - Grounded 2026-10-24: line 242 copies the Perplexity value into googleAIOPresence and line 245 sets chatgptMentioned = false; lines 301-302 set the trend from the current average alone — repo@2bfd888ef citation-tracker.ts (commit 2026-10-23)
- Check: A test that forces the Perplexity call to fail must produce 'unknown', not 'not mentioned'; an answer 'not found' must not count; every report must carry live or mock. (watched failing: no, so not yet a control)
- Failure modes: Network or API failure recorded as 'not mentioned'; Negative answers such as 'not found' or 'not cited' counted as citations; Mock data shown as a real result; Trend reported from a single month
- Customer sees on failure: If it fed a client report: confident but false AI-visibility numbers and trends.
- Fix or owner: Agent: tri-state results, a mock flag on every report, a real answer parser, a stored-history trend and failing-call tests, behind review. Phill: any paid Perplexity key.
- Depends on: none recorded; depended by: L11-ai-answer-monthly-run

### L11-before-after-scores: Before and after speed and visibility scores (P1, unknown, customer path)

- Lives at: Promised in apps/web/src/app/grow/packages.ts line 40 and on /grow ('Monthly proof'); no producing code or stored baseline found
- Purpose: The proof a paying client gets that the work changed something, and for our own site the baseline every change is judged against.
- State: Not built on 24/10/2026: the promise is live on /grow, but no code, job or stored baseline produces before and after scores for any site, ours included.
- Evidence:
  - Grounded 2026-10-24: packages.ts line 40 reads 'Before and after speed and visibility scores' — repo@2bfd888ef apps/web/src/app/grow/packages.ts (commit 2026-10-23)
  - Grounded 2026-10-24: page.tsx line 21 reads 'Every month you see before and after screenshots and scores, not claims.' — repo@2bfd888ef apps/web/src/app/grow/page.tsx (commit 2026-10-23)
  - lead: the capability inventory marks before and after scores as Planned with no producing code found; I did not repeat its code search
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sold with nothing to deliver it; No before snapshot taken at onboarding, so no comparison is possible later; Scores taken with different tools or devices and compared
- Customer sees on failure: A paying client gets no before and after scores, which /grow promised.
- Fix or owner: Agent: baseline capture at onboarding and a monthly re-run stored per client, with a red control. Phill: whether the promise stays live until built (production copy).
- Depends on: L05-real-user-vitals, L11-gsc-search-and-gen-ai-readout, L11-ai-answer-monthly-run; depended by: L08-monthly-client-report

### L11-client-site-measurement-kit: Client-site measurement kit (K2: GA4, GTM, consent) (P1, partial, customer path)

- Lives at: /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts lines 111-170, branch feature/k2-ga4-authority
- Purpose: What every client website ships with so its monthly report has real numbers: GA4 property, tag container, consent defaults and a data pull.
- State: Being built on 24/10/2026: 4 in-repo artefacts marked wired (one notes 'GA4 is not wired yet'), 2 missing (property creation and pull; tracking plan, GTM and consent), verifier 'to-build'.
- Evidence:
  - Grounded 2026-10-24: K2 lists 4 in-repo artefacts with wired: true, one noting 'GA4 is not wired yet', 2 of kind missing, and verifier status 'to-build' — syn-1070 worktree lib/kits/catalogue.ts lines 111-170, clean at head a6e07b719 (commit 2026-10-24)
  - Grounded 2026-10-24: the OAuth artefact note says line 130 requests analytics.readonly and property creation needs analytics.edit — the same catalogue.ts K2 block (commit 2026-10-24)
- Check: The K2 verifier, once built: the GA4 Data API returns a report for the property and a test generate_lead event appears in DebugView; it must fail with the tag removed. (watched failing: no, so not yet a control)
- Failure modes: Client site launches with no measurement, so the first report is empty; Consent defaults wrong for Australian privacy expectations; Property created under the wrong Google account
- Customer sees on failure: A client's monthly report shows no traffic or enquiry numbers.
- Fix or owner: Agent: finish K2 on its branch with tests, a red control and review. Phill: merge, and Google account or property ownership calls (accounts).
- Depends on: L07-google-oauth-client, L11-connect-google-f2; depended by: L08-monthly-client-report, L11-ga4-ai-assistant-channel

### L11-connect-google-f2: F2 Connect Google (founder OAuth for GA and Search Console data) (P1, partial, not on customer path)

- Lives at: FOUNDER-QUEUE.md line 48 in the Unite-Group repo; the CRM Integrations panel; the token is meant for credentials_vault
- Purpose: One founder click that lets the app read our Google Analytics and Search Console data; every Google readout in this layer waits on it.
- State: Open on 24/10/2026; the queue row is dated 06/07/2026. Until Phill connects, the app can read no Google data.
- Evidence:
  - Grounded 2026-10-24: line 48 reads 'F2 | Click Connect Google in the CRM Integrations panel | 2026-07-06' with per-founder OAuth into credentials_vault — Mini repo FOUNDER-QUEUE.md at HEAD 2bfd888ef (row dated 2026-07-06)
  - lead: the L08 register reports 11 founder-queue items open on 23/10/2026 with F2 the oldest at 109 days
- Check: node scripts/founder-queue.mjs shows F2 resolved, and a Google token row exists in credentials_vault (presence only, never the value). (watched failing: no, so not yet a control)
- Failure modes: Stays open for months, so every Google readout stays dark; Token expires or is revoked and nobody notices; Connected with a Google account that does not own the property
- Customer sees on failure: Nothing directly; reports and scores that need Google data cannot be produced.
- Fix or owner: Phill: click Connect Google in the CRM Integrations panel; only he can grant his Google account. Agent: a weekly token-presence check that never reads the value.
- Depends on: L07-google-oauth-client; depended by: L11-ga4-ai-assistant-channel, L11-gsc-search-and-gen-ai-readout, L11-client-site-measurement-kit

### L11-conversion-scoreboard: One conversion scoreboard for unite-group.in (P1, unknown, not on customer path)

- Lives at: Not found: no page, report or job joins visits, enquiries and sales for unite-group.in
- Purpose: Joins visits, enquiries, card sales and package sign-ups so each change to the site can be judged by what it did.
- State: Does not exist on 24/10/2026: no visit counter runs, the lead digest is a cron that is off, card sales sit only in Stripe, and the business list has no unite-group key. The only traffic signal is runtime logs, bots and people mixed.
- Evidence:
  - Grounded 2026-10-24: the 24-hour production log grouped by path counts / 368, /cards/order 10, /cards 9 and /grow 3 entries, with bots and people mixed — Vercel MCP get_runtime_logs group_by requestPath for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - Grounded 2026-10-24: BUSINESSES keys at lines 6-13 are dr, nrpg, carsi, restore, synthex, ato, itr and ccw; no unite-group key — repo@2bfd888ef apps/web/src/lib/businesses.ts (commit 2026-10-23)
  - Grounded 2026-10-24: strategy-daily is scheduled for seven businesses at lines 89-113 and no job reports unite-group.in conversions — repo@2bfd888ef apps/web/vercel.json (commit 2026-10-23)
  - lead: the L01 register reports the revenue panel maps hosts only to CARSI, RestoreAssist and DR, so unite-group.in sales land in Unattributed
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Decisions made on one number in isolation; A stage that is not measured hides one that works; Numbers from different date ranges compared
- Customer sees on failure: Nothing directly; our own offer cannot be improved on evidence.
- Fix or owner: Agent: a read-only weekly scoreboard once visits and sales are measured, each cell marked live, missing or not measured.
- Depends on: L11-vercel-web-analytics-readout, L11-ga4-ai-assistant-channel, L11-enquiry-count-by-source, L11-stripe-card-sales-measurement, L01-revenue-panel-attribution, L06-conversion-measurement; depended by: L11-post-ship-outcome-14-day

### L11-enquiry-count-by-source: Enquiry count by source (crm_leads.referral_source) (P1, partial, customer path)

- Lives at: Supabase production table crm_leads, column referral_source; written by /api/leads from the /grow and /cards/order forms
- Purpose: Counts enquiries and where they came from (grow:<src>, cards:<ref>); the first conversion number the loop can trust.
- State: Partly built on 24/10/2026: both forms tag a source; the overnight digest that counts leads is a cron, and crons are off; nothing groups leads by source; my production read was refused, so today's count is unproven here.
- Evidence:
  - Grounded 2026-10-24: the enquiry form sets referral_source to cards:<ref>, or 'cards' when there is no referrer — repo@2bfd888ef apps/web/src/app/cards/order/enquiry-form.tsx line 25 (commit 2026-10-23)
  - Grounded 2026-10-24: the overnight summary reads crm_leads at line 218, and /api/cron/overnight-digest is a cron at vercel.json line 117 — repo@2bfd888ef overnight-summary.ts and apps/web/vercel.json (commit 2026-10-23)
  - Grounded 2026-10-24: the 24-hour production log grouped by path lists 25 paths, down to a count of 1, and none under /api/cron, although os-health-rollup is scheduled hourly — Vercel MCP get_runtime_logs group_by requestPath for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - lead: the L08 register reports production crm_leads holds 0 rows; my own read-only count was refused by the permission classifier
- Check: A read-only daily count of crm_leads grouped by referral_source, proven able to show a non-zero with one planted row in a non-production copy. (watched failing: no, so not yet a control)
- Failure modes: Zero enquiries read as a quiet day when the form is broken; Source tags dropped, so every lead looks direct; Test submissions counted as real
- Customer sees on failure: Slow or no follow-up if nobody notices a lead arrived.
- Fix or owner: Agent: a grouped count by source, run where Phill allows while crons are off. Phill: approve production reads or one test submission (production).
- Depends on: L06-crm-leads-table, L06-attribution-params, L06-overnight-digest-lead-count, L09-vercel-crons; depended by: L11-conversion-scoreboard

### L11-failure-becomes-rule: Every failure becomes a rule at its source (P1, partial, not on customer path)

- Lives at: Website OS charter section 4, line 70 (vault, 24/10/2026); Nexus doctrine section 5 rule 5
- Purpose: Turns each failure into a change to the tool, brief or check that caused it, so the same failure cannot repeat.
- State: A written rule with no enforcement on 24/10/2026: nothing links a failure to the rule or check it changed. Example tonight: the self-audit cannot catch L07 stamp times later than the file was written.
- Evidence:
  - Grounded 2026-10-24: line 70 reads 'Every failure becomes a rule at its source (the tool, the brief, the check), not a workaround' — Vault Wiki/website-operating-system-charter-2026-10-24.md (2026-10-24)
  - Grounded 2026-10-24: rule 5 reads 'Same failure twice: stop and fix the source. No workarounds.' — Vault Wiki/nexus-doctrine.md section 5 (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Failure fixed in the output only, so it repeats; Rule added to a page no agent reads; Rule added without a check, so it decays
- Customer sees on failure: The same defect returns on their site after it was called fixed.
- Fix or owner: Agent: a failure log in the register where each failure names the rule or check it changed, audited by the self-audit.
- Depends on: L11-one-percent-loop, L11-nexus-os-change-ledger; depended by: none recorded

### L11-ga4-ai-assistant-channel: GA4 for unite-group.in with an AI Assistant channel group (P1, known, not on customer path)

- Lives at: Planned: a GA4 property plus a custom channel group; connect code is being built in the K2 kit on branch feature/k2-ga4-authority
- Purpose: Counts sessions by source, including visits sent by ChatGPT, Perplexity and other assistants, so the loop sees which channel brings buyers.
- State: Absent on 24/10/2026: no GA4 or Tag Manager tag on /grow, /cards or /cards/order and no GA code at 2bfd888ef; whether a property exists is unknown; K2 GA4 work is in progress tonight.
- Evidence:
  - Grounded 2026-10-24: /grow (40582 bytes), /cards (39520) and /cards/order (27595) each hold 0 matches for googletagmanager and gtag( while /grow holds 2 application/ld+json, so the count can match — curl of the live pages, saved in Scratch l11-probe (live 2026-10-24)
  - Grounded 2026-10-24: git grep in apps/web/src and public found no GA, GTM, Clarity or verification code; unrelated verification: hits showed the search can match — Mini repo at HEAD 2bfd888ef (commit 2026-10-23)
  - Grounded 2026-10-24: branch feature/k2-ga4-authority head a6e07b719 reads 'fix(ga4): drop the caller-supplied recovery ID' — git log in /Users/phillmcgurk/.claude-worktrees/syn-1070 (commit 2026-10-24)
- Check: Fetch each public page and count the GA4 tag; then a GA4 Data API pull returns sessions with an AI Assistant channel row. (watched failing: yes)
- Failure modes: No tag, so no sessions are recorded; Tag present but consent defaults block it, so counts read low; AI referrals land in Referral or Direct because the channel group is missing
- Customer sees on failure: Nothing on the page; a monthly report has no channel numbers, or wrong ones.
- Fix or owner: Phill: create or confirm the GA4 property and click Connect Google (F2), an account step. Agent: finish K2 tag, consent defaults and channel group, behind review.
- Depends on: L07-ga4-measurement, L07-csp-connection-allowlist, L11-connect-google-f2, L11-client-site-measurement-kit; depended by: L11-conversion-scoreboard

### L11-gsc-search-and-gen-ai-readout: Search Console readout: queries, clicks and the Generative AI report (P1, unknown, not on customer path)

- Lives at: Google Search Console, domain property for unite-group.in if one exists (Phill's Google account); no importer in apps/web
- Purpose: Shows which searches show and click our pages and, through the Generative AI report, how often Google's AI features use them; the main search input to the loop.
- State: Unknown on 24/10/2026: DNS holds one google-site- TXT record, so some Google property was probably verified (inference), but no code reads Search Console, F2 is open, and the console was not opened.
- Evidence:
  - Grounded 2026-10-24: dig +short TXT unite-group.in returned one record beginning google-site- and no other TXT record; value not recorded — dig from the MacBook (live 2026-10-24)
  - Grounded 2026-10-24: line 48 reads 'F2 | Click Connect Google in the CRM Integrations panel | 2026-07-06' — Mini repo FOUNDER-QUEUE.md at HEAD 2bfd888ef (row dated 2026-07-06)
  - lead: the L02 and L07 registers report no Search Console importer and no webmasters scope in the consent list; not re-read by me
- Check: A read of the property returns rows for unite-group.in for the last 28 days, and the Generative AI report shows data or says impressions are too few. (watched failing: no, so not yet a control)
- Failure modes: No property, so no search data exists; Property exists but nobody reads it, so search losses go unseen; Verification record removed during a DNS change, so access is lost
- Customer sees on failure: Nothing directly; our pages can drop out of Google and its AI answers with nobody noticing.
- Fix or owner: Phill: confirm the Search Console domain property and click Connect Google (F2); both are his accounts. Agent: build a read-only importer and a weekly readout once access exists.
- Depends on: L07-google-search-console, L02-gsc-generative-ai-report, L11-connect-google-f2; depended by: L11-gsc-ai-inclusion-setting-watch, L11-before-after-scores

### L11-improve-system-loop: improve-system review loop (P1, partial, not on customer path)

- Lives at: ~/.claude/skills/improve-system/SKILL.md; ~/Pi-Dev-Ops/scripts/improve_system.py; plists com.pi-ceo.improve-system and com.pi-ceo.data-ingestion in ~/Pi-Dev-Ops/scripts/launchagents/
- Purpose: Scans the vault and session digests, then writes a graded review of what to change in skills and rules (auto-apply off); the system's own improvement step.
- State: Not running on 24/10/2026: neither job is loaded on the MacBook or the Mini, and the newest review in Outcomes/reviews is dated 30/06/2026.
- Evidence:
  - Grounded 2026-10-24: the newest files are 2026-06-30-improve-review.md and 2026-06-29-improve-review.md, both mtime 13/07/2026 — ls of Vault Outcomes/reviews (file mtime 2026-07-13)
  - Grounded 2026-10-24: both plists exist with mtime 15/07/2026, and launchctl list shows neither job on the MacBook or the Mini — ls of ~/Pi-Dev-Ops/scripts/launchagents and launchctl list on both machines (live 2026-10-24)
  - Grounded 2026-10-24: line 30 reads 'Routines: scripts/launchagents/ (install after the PR merges)' — Vault Wiki/self-improving-system.md (file mtime 2026-07-13)
- Check: launchctl list shows com.pi-ceo.improve-system loaded, and the newest improve-review is under 7 days old. (watched failing: yes)
- Failure modes: Jobs never installed after the merge; Review written but no box ticked, so nothing changes; Reads a stale digest feed
- Customer sees on failure: Nothing directly; known faults keep coming back.
- Fix or owner: Phill: approve installing both LaunchAgents (new scheduled jobs). Agent: run one review by hand first and check it reads current digests.
- Depends on: L11-session-digest-feed, L11-outcome-note-per-task; depended by: none recorded
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L11-morning-page: Morning page (the one report) (P1, partial, not on customer path)

- Lives at: ~/session-handoffs morning page for 24/10/2026 (38651 bytes; written about 00:15, last changed 01:31)
- Purpose: The single report Phill reads; where the night's findings, decisions needed and changed states reach him.
- State: Updated through the night, but no Website OS register line; the website session appears only as 'left running on purpose' (line 47). It still lists who takes the card money under 'Needs you', which Phill settled on 24/10/2026 (CARSI Pty Ltd).
- Evidence:
  - Grounded 2026-10-24: a grep for register, website os and website operating finds 4 lines, about webhooks, a test manifest and hooks, none a register line; line 47 lists the website session as left running on purpose — ~/session-handoffs/MORNING-2026-10-24.md (file mtime 2026-10-24)
  - Grounded 2026-10-24: line 11, under 'Needs you', reads 'which business takes the money (CARSI or Unite Group)'; the inventory records Phill confirmed the CARSI Pty Ltd merchant is deliberate — MORNING-2026-10-24.md and Wiki/customer-capability-inventory-2026-10-23.md line 528 (2026-10-24)
- Check: Before the page is final, a grep finds one line per running session with its register counts and time, and no settled item under 'Needs you'. (watched failing: yes)
- Failure modes: A running session's findings never reach Phill; Settled decisions stay listed, so Phill is asked twice; Page grows past what he will read
- Customer sees on failure: Nothing directly; Phill-only steps that block the site wait longer.
- Fix or owner: Agent (orchestrator): add a Website OS line with the register counts and replace the settled card-merchant item. No Phill step.
- Depends on: L11-register-self-audit; depended by: none recorded
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L11-nexus-os-change-ledger: Nexus OS ledger of changes, with the Board's prediction ledger (P1, unknown, not on customer path)

- Lives at: Named as layer 5 in Vault Wiki/nexus-os.md (line 30); prediction ledger proposed at line 77; no ledger file or table found
- Purpose: Records every change with its proof, and dated predictions scored weekly, so the OS learns from its own history.
- State: Not built on 24/10/2026: the charter names the ledger, the 1% loop writes no ledger yet, and the Board's prediction ledger waits for Phill's ratification.
- Evidence:
  - Grounded 2026-10-24: line 30 reads 'Ledger: what changed and why. Every change is recorded with its proof' — Vault Wiki/nexus-os.md (2026-10-24)
  - Grounded 2026-10-24: line 77: a prediction ledger of 6 directions x 3 moves, dated yes/no predictions scored weekly, waits for Phill's ratification — Vault Wiki/nexus-os.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Changes land with no proof recorded; Predictions never scored, so depth does not compound; Ledger split across tools with no single home
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: ratify or reject the Board's prediction ledger (a ratification only he can give). Agent: propose one append-only ledger home in the repo.
- Depends on: none recorded; depended by: L11-failure-becomes-rule

### L11-okf-index-drift-lint: brain.js check (index drift lint) (P1, partial, not on customer path)

- Lives at: Vault _system/brain.js, command 'node brain.js check'; standard in Wiki/second-brain-standard.md
- Purpose: Fails when a memory note or vault file has no index line, so brain.js find keeps finding new lessons.
- State: Failing on 24/10/2026: exit 1 with 296 UNINDEXED (197 memory notes without a MEMORY.md line, 99 vault files including Outcomes and Wiki/analyst). find still answered the register question in 48 ms.
- Evidence:
  - Grounded 2026-10-24: brain.js check exited 1 and its last summary line reads '296 UNINDEXED' — node brain.js check, output saved in Scratch l11-probe/brain-check.txt (live 2026-10-24)
  - Grounded 2026-10-24: brain.js find for 'website operating system piece register' returned the charter, 1 file, in 48 ms — node brain.js find (live 2026-10-24)
- Check: node brain.js check exits 0. (watched failing: yes)
- Failure modes: New lessons unindexed, so the next session never finds them; Lint red for weeks, so its red is ignored; Index lines cut when MEMORY.md runs past its size target
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent: index the 296 files in batches per the vault standard. Phill: approve MEMORY.md compaction, which skill-watch says needs his approval.
- Depends on: L11-memory-lesson-store; depended by: none recorded
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L11-one-percent-loop: 1% loop (small recurring faults, ranked and fixed) (P1, partial, not on customer path)

- Lives at: Branch feat/one-percent-loop in ~/.claude, worktree /Users/phillmcgurk/.claude-worktrees/one-percent-loop, head ed3e90cb; not on GitHub
- Purpose: Nexus OS part that finds small recurring faults, ranks them and has them fixed and reviewed; the Nexus OS charter lists it as being built 24/10/2026.
- State: Being built on 24/10/2026: local only at ed3e90cb (00:57); Cursor round 2 says FAIL (01:29). Its seven collectors cover loop-breaker, hooks, memory size, worktrees, review folders, queues and violations, not the website.
- Evidence:
  - Grounded 2026-10-24: head ed3e90cb 'one-percent-loop: fix Cursor round-1 findings' at 00:57; ls-remote lists main but no feat/one-percent-loop — git log and git ls-remote in the worktree (commit 2026-10-24)
  - Grounded 2026-10-24: the round-2 review file begins 'VERDICT: FAIL' with head_sha ed3e90cb — ~/session-handoffs/reviews/20261024-one-percent-loop/cursor-r2-coordinator-ed3e90cb.txt (file mtime 2026-10-24)
  - Grounded 2026-10-24: SKILL.md says 'No script writes a ledger file yet; a run that skips this step leaves no record' — worktree skills/one-percent-loop/SKILL.md (commit 2026-10-24)
  - Grounded 2026-10-24: diagnose.py names seven collectors: loop_breaker, stop_hook_hygiene, memory_size, worktrees, review_folders, orphan_queues and violation_kinds — worktree skills/one-percent-loop/scripts/diagnose.py (commit 2026-10-24)
- Check: Tests and red_control.py pass at the reviewed head, an independent review passes, and one run lists a website or register finding. (watched failing: no, so not yet a control)
- Failure modes: Built but never installed or scheduled; No website collector, so site faults never rank; No ledger, so a skipped run leaves no trace
- Customer sees on failure: Nothing directly; site faults stay out of the loop's queue.
- Fix or owner: Agent (the 1% loop session): repair the round-2 findings and add a register collector. Phill: merge and install.
- Depends on: none recorded; depended by: L11-failure-becomes-rule

### L11-outcome-note-per-task: Outcome note write-back after every agent task (P1, partial, not on customer path)

- Lives at: Vault Outcomes/ folder; the rule is in the vault CLAUDE.md ('Write-back after every agent task')
- Purpose: Each task leaves one note: what was done, evidence, what is missing, next action and approvals needed; how a session's learning reaches the next one.
- State: Working for some tasks on 24/10/2026: three notes dated 24/10/2026 exist, all untracked in the vault git. No check enforces one note per task.
- Evidence:
  - Grounded 2026-10-24: line 100 reads 'Write-back after every agent task: write or update exactly one Outcome note' — Vault CLAUDE.md (date not shown)
  - Grounded 2026-10-24: Outcomes holds nexus-os-charter, board-nexus-os-charter and nexus-landing-page-research notes dated 24/10/2026, and git ls-files lists none of them — ls and git ls-files in the Vault (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Task ends with no note, so its lesson is lost; Two notes for one task disagree; Note written but not committed or indexed, so other machines and retrieval miss it
- Customer sees on failure: Nothing directly; the same mistake repeats on their job.
- Fix or owner: Agent: a session-end check that names the task's Outcome note or fails, with a red control.
- Depends on: L11-vault-git-sync; depended by: L11-post-ship-outcome-14-day, L11-improve-system-loop

### L11-post-ship-outcome-14-day: 14-day post-ship Outcome note (P1, unknown, not on customer path)

- Lives at: Vault Outcomes/ folder; the vault CLAUDE.md folder table says 'After each shipped PR's first 14 days'
- Purpose: Records what a shipped change actually did in its first 14 days (use, revenue, breakage); the measured half of the loop.
- State: Not scheduled on 24/10/2026: nothing creates the note. The cards PRs #1215 and #1217, in main at 2bfd888ef, have none yet; theirs falls due about 06/11/2026.
- Evidence:
  - Grounded 2026-10-24: the folder table says Outcomes are written 'After each shipped PR's first 14 days' — Vault CLAUDE.md line 15 (date not shown)
  - Grounded 2026-10-24: #1215 added the card prices and Stripe Payment Links and #1217 the poster crop, both in origin/main 2bfd888ef — Vault Wiki/customer-capability-inventory-2026-10-23.md line 528 (2026-10-24)
  - Grounded 2026-10-24: none of the 7 Outcome files changed since 22/10/2026 names 1215 or 1217; the only matches are June notes about Dependabot PRs with those numbers — find and grep of the Vault Outcomes folder (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: No reminder, so the 14-day note never happens; Note written from memory instead of measured data; Nothing to write because measurement is dark
- Customer sees on failure: Nothing directly; a change that hurt sales stays live.
- Fix or owner: Agent: a scheduled reminder per merged site PR that opens the note with scoreboard numbers or marks them not measured.
- Depends on: L11-conversion-scoreboard, L11-outcome-note-per-task; depended by: none recorded

### L11-register-freshness-and-sha-drift: Register freshness and SHA drift check (P1, unknown, not on customer path)

- Lives at: Not found: nothing compares each entry's evidence date or repo_sha_seen with the current repo head
- Purpose: Flags entries whose evidence is older than a set age or was read at an older commit, so stale truth never shows as current.
- State: Missing on 24/10/2026: every layer file records repo_sha_seen and dated Grounded lines, but nothing re-checks them once the repo moves or days pass.
- Evidence:
  - Grounded 2026-10-24: L01 to L10 record repo_sha_seen 2bfd888ef, L07 in its full 40-character form — the layer files in Scratch register, read at 01:54 (file mtime 2026-10-24)
  - Grounded 2026-10-24: nothing in the audit reads a date, a time or repo_sha_seen — Scratch website-os-register-audit.py (file mtime 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Repo moves on and entries describe old code; A week-old observation read as tonight's; Short and full SHA forms defeat a plain string compare
- Customer sees on failure: A site called ready on facts that stopped being true.
- Fix or owner: Agent: add an age and SHA comparison to the self-audit with a red control, run nightly and before each release.
- Depends on: L11-register-self-audit; depended by: none recorded

### L11-register-read-and-write-back-rule: Read the register before work, write back the same day (P1, partial, not on customer path)

- Lives at: Website OS charter section 4, line 71 (vault, 24/10/2026); no session step found that loads or updates the register
- Purpose: Every session starts from the register and adds what it learned before it ends, so pieces and unknowns keep pace with the site.
- State: A rule only on 24/10/2026: the charter states it; the register sits in /tmp; no step I found loads or updates it.
- Evidence:
  - Grounded 2026-10-24: line 71 reads 'Every session reads the register before working and writes back what it learned the same day' — Vault Wiki/website-operating-system-charter-2026-10-24.md (2026-10-24)
  - lead: I did not search the installed hooks of any machine for a register step, so a hook could exist
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Session works from memory and repeats a known unknown; Lessons stay in the transcript; Two sessions write one layer and one overwrites the other
- Customer sees on failure: Nothing directly; slower and less reliable delivery.
- Fix or owner: Agent: a session-start pointer to the register and a session-end check that its date moved, with a red control. Phill: approve any new hook install.
- Depends on: L11-register-home-durability; depended by: none recorded

### L11-stripe-card-sales-measurement: Card sales count (Stripe, CARSI Pty Ltd merchant) (P1, partial, customer path)

- Lives at: CARSI Stripe account (card Payment Links at A$249 and A$449); Unite-Group webhook apps/web/src/app/api/webhooks/stripe/route.ts stores raw events only
- Purpose: The money signal for the card offer: how many cards sold and from which link, so the loop can judge the offer and the page.
- State: Readable only in the CARSI Stripe dashboard on 24/10/2026: the webhook keeps raw events with 'NO domain dispatch yet' and nothing in the repo counts card sales. The CARSI Pty Ltd merchant is settled by Phill.
- Evidence:
  - Grounded 2026-10-24: the header says the route persists the event to the stripe_events ledger and 'NO domain dispatch yet' — repo@2bfd888ef apps/web/src/app/api/webhooks/stripe/route.ts lines 1-7 (commit 2026-10-23)
  - Grounded 2026-10-24: both card links open live Checkouts at A$249.00 and A$449.00 whose merchant is CARSI Pty Ltd, and Phill confirmed that is deliberate — Vault Wiki/customer-capability-inventory-2026-10-23.md line 528 (2026-10-24)
  - lead: the morning page says a paid card order lands nowhere, only Stripe knows, and stripe_events holds 23 rows with the last on 14/10/2026
- Check: A daily read-only count of card payments by link from the CARSI Stripe account, matched one to one against an order record in the database. (watched failing: no, so not yet a control)
- Failure modes: A paid order goes unseen because only the dashboard knows; Sales counted without the source or referral, so the loop cannot learn which page sold; Refunds and disputes left out of the count
- Customer sees on failure: A buyer pays and hears nothing, because no record starts delivery.
- Fix or owner: Phill: register the CARSI webhook and place its secret (secrets and a money account). Agent: the card order backend in Pitches/01-card-order-backend.md once its grill is done.
- Depends on: L07-stripe-card-payment-links, L07-stripe-webhook-ledger, L06-card-order-record-and-webhook, L01-card-sales-record; depended by: L11-conversion-scoreboard

### L11-vault-git-sync: Vault git sync (brain-1) (P1, partial, not on customer path)

- Lives at: /Users/phillmcgurk/2nd-brain/2nd Brain, remote https://github.com/CleanExpo/brain-1.git
- Purpose: Carries every wiki page, Outcome note and register copy between machines and sessions; the learning loop's shared memory.
- State: Diverged on 24/10/2026: 13 commits ahead and 25 behind origin, with 9717 untracked and 178 modified entries, 268 of the untracked under Wiki.
- Evidence:
  - Grounded 2026-10-24: status reads 'main...origin/main [ahead 13, behind 25]' with 9717 untracked and 178 modified entries — git status --porcelain -b in the Vault (live 2026-10-24)
  - Grounded 2026-10-24: item 18: sessions may write to the local vault working tree, while pushing brain-1 stays behind runbook gates and Phill's typed approval — Vault Wiki/unite-group-nexus-ground-truth-2026-10-23.md (2026-10-23)
- Check: git status shows 0 ahead and 0 behind after the approved push, with today's pages tracked. (watched failing: yes)
- Failure modes: Pages written on one machine never reach the others; A pull conflicts with unpushed lessons; Thousands of untracked files hide the new ones
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: approve the vault push after a reviewed merge of the 25 incoming commits (brain-1 gate). Agent: prepare that merge read-only and list conflicts.
- Depends on: none recorded; depended by: L11-outcome-note-per-task, L11-wiki-event-log, L11-state-versus-event-audit, L11-register-home-durability
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L11-vercel-web-analytics-readout: Vercel Web Analytics readout (page views for unite-group.in) (P1, known, not on customer path)

- Lives at: Vercel project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (unite-group.in); @vercel/analytics in apps/web/package.json, rendered by the root layout
- Purpose: The only visit counter in the code: page views and referrers that show whether /grow and /cards get traffic and which channels send it.
- State: Not counting on 24/10/2026: Web Analytics is not enabled for the project, and the script path on the live site redirects to the login page, so no visit is recorded anywhere.
- Evidence:
  - Grounded 2026-10-24: count_pageviews answered 400 web_analytics_not_enabled, 'Web Analytics is not enabled for this project' — Vercel MCP count_pageviews for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - Grounded 2026-10-24: /_vercel/insights/script.js answered 307 to /auth/login?redirectTo=%2F_vercel%2Finsights%2Fscript.js; /_vercel/speed-insights/script.js answered 200 — curl against https://unite-group.in at 01:24 AEST (live 2026-10-24)
  - Grounded 2026-10-24: package.json line 137 pins @vercel/analytics ^2.0.1 and layout.tsx imports Analytics at line 7 and renders it at line 29; no Speed Insights package — repo@2bfd888ef apps/web/package.json and apps/web/src/app/layout.tsx (commit 2026-10-23)
- Check: count_pageviews for the project returns a number, not an error, and the script URL answers 200 with JavaScript instead of a login redirect. (watched failing: yes)
- Failure modes: Web Analytics switched off at project level, so every page view is lost silently; Proxy matcher sends the script to the login page, so the browser refuses it; A zero is read as 'no visitors' instead of 'not measured'
- Customer sees on failure: Nothing on the page apart from a refused-script console error; we cannot say how many people saw an offer, ours or a client's.
- Fix or owner: Phill: enable Web Analytics on the Vercel project (account console, may change the bill). Agent: exclude /_vercel from the proxy matcher, behind review and a red control.
- Depends on: L07-vercel-web-analytics, L05-proxy-matcher-analytics-script; depended by: L11-conversion-scoreboard

### L11-ai-bot-crawl-logs: AI crawler and fetcher logs (P2, partial, not on customer path)

- Lives at: Vercel request logs and firewall bot rules for the unite-group.in project; robots.txt served by apps/web
- Purpose: Shows whether GPTBot, OAI-SearchBot, PerplexityBot, ClaudeBot and Googlebot actually fetch our pages, the first step to being cited.
- State: Partly visible on 24/10/2026: production logs grouped by path show /robots.txt fetched 19 times in 24 hours plus scanner probes, but that view has no user agent, so AI crawlers cannot be told apart. Bot rules not read by me.
- Evidence:
  - Grounded 2026-10-24: the 24-hour production log grouped by path shows /robots.txt 19, /wp-admin/install.php 13, /xmlrpc.php 4 and /.git/config 2; the grouping offers no user-agent view — Vercel MCP get_runtime_logs group_by requestPath for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - Grounded 2026-10-24: section 2.10 says the Vercel AI Bots managed ruleset is inactive by default — Vault Wiki/seo-aeo-geo-state-of-play-2026-10-23.md (2026-10-23)
  - lead: the L09 register reports no saved custom firewall configuration, and L02 that bot user agents from an ordinary address got 200 on /grow
- Check: A weekly log query grouped by user agent shows counts for each named AI crawler, compared with the robots.txt policy. (watched failing: no, so not yet a control)
- Failure modes: Firewall or bot protection blocks AI crawlers silently; Crawlers only ever fetch the login redirect for gated paths; Nobody reads the logs, so a block lasts months
- Customer sees on failure: Nothing; AI answers cannot cite pages their crawlers never read.
- Fix or owner: Agent: a read-only weekly log query once log access is confirmed. Phill: any firewall change (production console).
- Depends on: L02-cdn-bot-rules, L02-robots-txt-file, L07-vercel-logs-and-error-alerting, L09-firewall-and-bot-traffic; depended by: none recorded

### L11-analytics-sync-social: analytics-sync cron (social platforms only) (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/cron/analytics-sync/route.ts, scheduled at vercel.json line 53 ('0 18 * * *' UTC); writes platform_analytics
- Purpose: Daily pull of social platform numbers into platform_analytics; it reads no website, search or AI-answer data.
- State: In vercel.json but not running on 24/10/2026: crons are off by Phill's choice. Social only; with no channel connected it returns 'No connected channels', synced 0, as a success, so a dark source looks like a clean run.
- Evidence:
  - Grounded 2026-10-24: line 2 'Daily analytics pull from all connected social platforms' to platform_analytics; line 21 reads social_channels; line 31 returns 'No connected channels', synced: 0 — repo@2bfd888ef apps/web/src/app/api/cron/analytics-sync/route.ts (commit 2026-10-23)
  - Grounded 2026-10-24: the cron path /api/cron/analytics-sync is at line 53 — repo@2bfd888ef apps/web/vercel.json (commit 2026-10-23)
  - Grounded 2026-10-24: the 24-hour production log grouped by path lists 25 paths, down to a count of 1, and none under /api/cron, although os-health-rollup is scheduled hourly — Vercel MCP get_runtime_logs group_by requestPath for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - Grounded 2026-10-24: the note records that every cron on team unite-group stopped about 21:00 UTC on 04/09/2026 and that Phill decided on 03/10/2026 to keep them off for now — memory note vercel-team-crons-stopped-2026-09-05.md (note modified 2026-10-02 UTC)
- Check: With zero channels connected the run must return a distinct 'not measured' status, proven by a test with no channels. (watched failing: no, so not yet a control)
- Failure modes: No connected channels reported as success; One platform's token expires and its numbers silently stop; Website numbers assumed to be included when they are not
- Customer sees on failure: Nothing directly; a client's social figures could show zeros as real.
- Fix or owner: Agent: return a distinct nothing-connected status, behind review. Phill: Vercel crons are off by his decision of 03/10/2026; turning them back on is his call.
- Depends on: L07-vercel-cron-scheduler, L09-vercel-crons; depended by: L11-experiments-engine

### L11-bing-ai-performance-readout: Bing Webmaster Tools AI Performance readout (P2, unknown, not on customer path)

- Lives at: Bing Webmaster Tools (Phill's Microsoft account), if the site is registered; no Bing code in apps/web
- Purpose: Shows how often Copilot and Bing answers cite our pages; the one first-party AI citation count outside Google.
- State: Unknown on 24/10/2026: no msvalidate tag on the live pages and no Bing code in the repo; an import from Search Console needs neither, so registration was not settled.
- Evidence:
  - Grounded 2026-10-24: /grow, /cards and /cards/order each hold 0 matches for msvalidate while /grow holds 2 application/ld+json — curl of the live pages, saved in Scratch l11-probe (live 2026-10-24)
  - Grounded 2026-10-24: section 5 lists Bing Webmaster Tools AI Performance in the measurement stack, marked as the page's own inference — Vault Wiki/seo-aeo-geo-state-of-play-2026-10-23.md (2026-10-23)
- Check: Bing Webmaster Tools shows unite-group.in verified with AI Performance rows, read monthly. (watched failing: no, so not yet a control)
- Failure modes: Site never added, so no Bing or Copilot data; Added but never read; IndexNow not sending, so Bing sees changes late
- Customer sees on failure: Nothing; Copilot may never cite us and we would not know.
- Fix or owner: Phill: add or import the site in Bing Webmaster Tools (his account console). Agent: a monthly readout once access exists.
- Depends on: L07-bing-webmaster-tools, L02-bing-webmaster-import, L07-indexnow; depended by: none recorded

### L11-clarity-citations: Microsoft Clarity with Citations (P2, partial, not on customer path)

- Lives at: Planned only: a Clarity project and tag for unite-group.in, named in section 5 of the SEO/AEO/GEO state-of-play page
- Purpose: Replays and heatmaps show where buyers stall on /grow and /cards/order; its Citations view shows visits referred by AI answers.
- State: Absent on 24/10/2026: no clarity.ms tag on any live public page and no Clarity code in the repo.
- Evidence:
  - Grounded 2026-10-24: /grow, /cards and /cards/order each hold 0 matches for clarity.ms while /grow holds 2 application/ld+json — curl of the live pages, saved in Scratch l11-probe (live 2026-10-24)
  - Grounded 2026-10-24: git grep in apps/web/src and public found no Clarity code — Mini repo at HEAD 2bfd888ef (commit 2026-10-23)
- Check: Fetch each public page and count the Clarity tag; then the Clarity project shows sessions for the last 7 days. (watched failing: yes)
- Failure modes: No tag, so no replays or AI-referral view; Tag added without consent handling; Masking off, so typed form details are recorded
- Customer sees on failure: Nothing, unless masking is off and what they type is recorded.
- Fix or owner: Phill: decide whether to add Clarity (a privacy choice and a new account). Agent: tag behind consent with masking on, plus a red control.
- Depends on: L07-csp-connection-allowlist, L01-legal-pages; depended by: none recorded
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L11-daily-strategy-loop: strategy-daily cron (model-written daily analysis per business) (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/cron/strategy-daily/route.ts and apps/web/src/lib/strategy/daily-analysis.ts; seven schedules in vercel.json
- Purpose: A daily written analysis per business, the nearest thing to a daily learning step; unite-group.in is not one of its businesses.
- State: Scheduled for dr, nrpg, carsi, restore, synthex, ato and ccw, but not running on 24/10/2026 as crons are off. daily-analysis.ts reads no measured data I could find, so it would reason without site numbers (inference).
- Evidence:
  - Grounded 2026-10-24: strategy-daily paths for dr, nrpg, carsi, restore, synthex, ato and ccw sit at lines 89-113 — repo@2bfd888ef apps/web/vercel.json (commit 2026-10-23)
  - Grounded 2026-10-24: the 24-hour production log grouped by path lists 25 paths, down to a count of 1, and none under /api/cron, although os-health-rollup is scheduled hourly — Vercel MCP get_runtime_logs group_by requestPath for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - Grounded 2026-10-24: a grep of the 165-line daily-analysis.ts for Search Console, GSC, GA4, analytics, citation, crm_leads and .from( matched nothing, while the same grep finds crm_leads in overnight-summary.ts — repo@2bfd888ef apps/web/src/lib/strategy/daily-analysis.ts (commit 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Our own site never analysed; Analysis written without data reads as insight; Output written but never read or acted on
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent: add a unite-group key only after the scoreboard exists, fed measured numbers with a not-measured flag. Phill: Vercel crons are off by his decision of 03/10/2026; turning them back on is his call.
- Depends on: L07-vercel-cron-scheduler, L09-vercel-crons; depended by: none recorded

### L11-experiments-engine: Experiment results ingest (social posts only) (P2, partial, not on customer path)

- Lives at: apps/web/src/app/api/cron/experiment-results-ingest/route.ts, vercel.json line 57 (18:30 UTC); rolls platform_analytics into experiment_results
- Purpose: Scores A/B variants so winners can be kept; today it covers social posts only, not website pages or offers.
- State: In vercel.json but not running on 24/10/2026, as crons are off. It covers social posts linked to running variants only; no website or offer experiment exists.
- Evidence:
  - Grounded 2026-10-24: lines 3-4 read 'Rolls platform_analytics into experiment_results for social posts linked to running experiment variants. Schedule: 18:30 UTC' — repo@2bfd888ef apps/web/src/app/api/cron/experiment-results-ingest/route.ts (commit 2026-10-23)
  - Grounded 2026-10-24: the 24-hour production log grouped by path lists 25 paths, down to a count of 1, and none under /api/cron, although os-health-rollup is scheduled hourly — Vercel MCP get_runtime_logs group_by requestPath for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: No website experiments, so page changes are judged by opinion; Inherits zeros when no social channel is connected; Small samples declared winners
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent: extend to page variants only after visits are measured; until then show website experiments as not possible. Phill: Vercel crons are off by his decision of 03/10/2026; turning them back on is his call.
- Depends on: L11-analytics-sync-social, L09-vercel-crons; depended by: none recorded

### L11-gsc-ai-inclusion-setting-watch: Watch on the Search Console 'Search generative AI' setting (P2, unknown, not on customer path)

- Lives at: Search Console settings for the property, if it exists; the check is proposed in section 2.8 of the SEO/AEO/GEO state-of-play page
- Purpose: Catches anyone switching our pages out of Google's generative AI features, which would drop us from AI Overviews and AI Mode.
- State: Not built on 24/10/2026: the research page asks for a check that the include setting has not changed; vercel.json holds no such job.
- Evidence:
  - Grounded 2026-10-24: section 2.8 recommends a check that the Search generative AI setting has not changed — Vault Wiki/seo-aeo-geo-state-of-play-2026-10-23.md (2026-10-23)
  - Grounded 2026-10-24: the 31 cron paths in vercel.json include no Search Console job — repo@2bfd888ef apps/web/vercel.json (commit 2026-10-23)
  - lead: the L02 register says the control has applied worldwide since 31/08/2026 and was not read for our property
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Setting flipped to exclude, silently removing AI Overview citations; No property, so the setting cannot be read at all
- Customer sees on failure: Nothing; we vanish from Google's AI answers and nobody is told.
- Fix or owner: Agent: once F2 access exists, a weekly read of the setting with a red control. Phill: the console itself (his account).
- Depends on: L02-gsc-search-generative-ai-control, L11-gsc-search-and-gen-ai-readout; depended by: none recorded

### L11-memory-lesson-store: Auto-memory lesson store (MEMORY.md and its notes) (P2, partial, not on customer path)

- Lives at: /Users/phillmcgurk/.claude/projects/-Users-phillmcgurk/memory/ (480 files; MEMORY.md 17641 bytes)
- Purpose: Where each session's hard lessons land as one note plus an index line, loaded into every session.
- State: Active on 24/10/2026: 480 files, MEMORY.md 17641 bytes against a 17100 target, last changed 00:41; 197 notes have no MEMORY.md line.
- Evidence:
  - Grounded 2026-10-24: MEMORY.md is 17641 bytes, changed 00:41, and the folder holds 480 files — ls and wc on the memory folder (live 2026-10-24)
  - Grounded 2026-10-24: skill-watch flags 'MEMORY.md is 17661 bytes, over the 17100 target (needs Phill-approved compaction)' — ~/.local/state/skill-watch/latest.json (2026-10-23)
  - Grounded 2026-10-24: 197 UNINDEXED lines name memory notes with no MEMORY.md line — node brain.js check, Scratch l11-probe/brain-check.txt (live 2026-10-24)
- Check: brain.js check reports 0 unindexed memory notes, and MEMORY.md stays under its target. (watched failing: yes)
- Failure modes: Over the size target, so later lines are cut from context; Notes with no index line never load; Old notes contradict new ones
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: approve compaction of MEMORY.md, his always-loaded file. Agent: add index lines for the 197 notes.
- Depends on: none recorded; depended by: L11-okf-index-drift-lint, L11-skill-watch-daily
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L11-search-landscape-refresh: Search and AI-answer landscape refresh (P2, partial, not on customer path)

- Lives at: Vault SEO/AEO/GEO state-of-play page (23/10/2026); ~/.claude/skills/geo-optimization/SKILL.md (last commit 11/10/2026)
- Purpose: Keeps what the system believes about Google, Bing and AI answer engines current, so builds follow this month's rules rather than training data.
- State: Fresh but unscheduled on 24/10/2026: the state-of-play page is a day old; the geo skill last changed 11/10/2026 and states a 92% figure; no refresh job was found and the standing scout does not cover search.
- Evidence:
  - Grounded 2026-10-24: geo-optimization SKILL.md was last committed in 71aa1c0c on 11/10/2026, and line 39 states top-10 ranking accounts for 92% of AI Overview citations — git log and line 39 of ~/.claude/skills/geo-optimization/SKILL.md (2026-10-11)
  - lead: memory note orchestrator-runs-a-standing-scout says the scout covers PRs, Linear, peers, the Mini and money
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A platform change is missed for weeks; A skill keeps a statistic after its source changes; Two sources disagree and the older one wins
- Customer sees on failure: A client site built to last quarter's search rules.
- Fix or owner: Agent: a monthly dated refresh of the state-of-play page with sources, and a staleness flag in skill-watch.
- Depends on: L11-skill-freshness-loop, L11-skill-watch-daily; depended by: none recorded

### L11-session-digest-feed: Session digest feed (sync-claude-sessions into process/sessions) (P2, partial, not on customer path)

- Lives at: Vault process/sessions/ (618 files); data-ingestion routine planned for Tuesday and Friday 09:00
- Purpose: Redacted digests of Claude Code sessions that improve-system mines for repeated faults.
- State: Stale on 24/10/2026: the newest digests are named for 29/06/2026, so close to four months of sessions are missing from the feed.
- Evidence:
  - Grounded 2026-10-24: process/sessions holds 618 files; the newest names begin 2026-06-29 and carry mtime 13/07/2026 — ls of Vault process/sessions (live 2026-10-24)
  - Grounded 2026-10-24: line 21 plans the data-ingestion routine for Tuesday and Friday 09:00 — Vault Wiki/self-improving-system.md (file mtime 2026-07-13)
- Check: The newest digest in process/sessions is under 7 days old. (watched failing: yes)
- Failure modes: Ingestion job never installed; Redaction misses a secret and it lands in the vault; Feed stale, so reviews look at old faults
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: approve installing the data-ingestion LaunchAgent (a new scheduled job). Agent: prove redaction first with an obviously fake marker string.
- Depends on: none recorded; depended by: L11-improve-system-loop
- Note: critic: Either name the dependency (for example L01-card-checkout-merchant-carsi depends on L07-stripe-card-payment-links; L02-robots-txt-file on L05-proxy-public-paths; L06-spam-and-abuse-protection on L05-proxy-rate-limiter) or write the explicit value 'none' with a reason; until then status partial.

### L11-skill-freshness-loop: Skill freshness check (retired models in skills) (P2, partial, not on customer path)

- Lives at: ~/.claude/scripts/check-skill-freshness.py, run by ~/.claude/.github/workflows/estate-checks.yml lines 168-175
- Purpose: Fails when a skill names a model its provider has shut down, so the skills agents follow stay current.
- State: Runs only on push and pull request on 24/10/2026, never on a schedule, so a model retired between pushes is caught late. The weekly Monday loop approved on 29/09/2026 is not scheduled.
- Evidence:
  - Grounded 2026-10-24: lines 171-175 run 'Skill freshness self-test (prove the check can fail)' and check-skill-freshness.py; the on: block at lines 34-36 holds push and pull_request, and no schedule — ~/.claude/.github/workflows/estate-checks.yml (date not shown)
  - lead: memory note skill-freshness-loop-is-step-6 says the weekly Monday loop was approved on 29/09/2026 and slice 1 merged as skills-library #65
- Check: check-skill-freshness.py --self-test fails against a planted retired model name, and a weekly scheduled run exists. (watched failing: no, so not yet a control)
- Failure modes: No schedule, so freshness is only checked when someone pushes; The retired-model list itself goes stale; Only model names are checked, not stale facts or prices in skills
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent: add a weekly schedule to the workflow, through the release gate and review. Phill: merge.
- Depends on: none recorded; depended by: L11-search-landscape-refresh

### L11-skill-watch-daily: skill-watch daily check (P2, known, not on customer path)

- Lives at: ~/.claude/skills/skill-watch (tracked in the MacBook ~/.claude checkout); LaunchAgent com.unite.skill-watch at 06:17; reports in ~/.local/state/skill-watch/
- Purpose: Daily check of outside skills and tools, the context budget and new Claude Code releases; flags bloat and stale skills.
- State: Running on the MacBook on 24/10/2026 (loaded, last exit 0). The 23/10/2026 run reported 22 flags and 0 unchecked, yet its review says it could not read ~/.claude/skills. No run on 18/10/2026.
- Evidence:
  - Grounded 2026-10-24: latest.json for 23/10/2026 has an empty unchecked list while its review says 'I couldn't read ~/.claude/skills. Both searches timed out' — ~/.local/state/skill-watch/latest.json (2026-10-23)
  - Grounded 2026-10-24: the run log lists runs for 15, 16, 17, 19, 20, 21, 22 and 23/10/2026 with 1 unchecked on 16/10/2026 and 19/10/2026 — ~/.local/state/skill-watch/launchd.stdout.log (file mtime 2026-10-23)
  - Grounded 2026-10-24: com.unite.skill-watch is loaded with last exit 0 — launchctl list on the MacBook (live 2026-10-24)
- Check: A run whose review says a search failed or timed out must count it as unchecked and exit 2; applied to the 23/10/2026 run. (watched failing: yes)
- Failure modes: Blind run reports 0 unchecked, which reads as clean; Machine asleep at 06:17, so a day is skipped; Only on the MacBook; the Mini runs a different job, com.unite.skills-watch
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent: count review-text failures as unchecked and fail the run on any timeout, behind review and a red control.
- Depends on: L11-memory-lesson-store; depended by: L11-search-landscape-refresh

### L11-state-versus-event-audit: State versus event audit (second-brain-audit) (P2, unknown, not on customer path)

- Lives at: Named in the vault CLAUDE.md line 152 ('Audit with second-brain-audit'); no skill or script of that name found
- Purpose: Catches two answers for one state fact and edited history, so the loop never learns from a stale line.
- State: Missing on 24/10/2026: second-brain-audit is not in ~/.claude/skills, ~/Pi-Dev-Ops/skills, ~/Pi-Dev-Ops/.claude/skills or the vault _system folder; the same search found wiki-ingest.
- Evidence:
  - Grounded 2026-10-24: line 152 reads 'Audit with second-brain-audit' — Vault CLAUDE.md (date not shown)
  - Grounded 2026-10-24: ls found no second-brain-audit in ~/.claude/skills, ~/Pi-Dev-Ops/skills, ~/Pi-Dev-Ops/.claude/skills or Vault _system, while ~/.claude/skills/wiki-ingest exists — ls on the MacBook (live 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A stale state line is read first and acted on; The rule names a tool that does not exist, so agents skip the audit
- Customer sees on failure: Nothing directly; a stale price or status could reach a page or a quote.
- Fix or owner: Agent: build the audit as a tested skill, or repoint the rule at the tool that does the job, behind review.
- Depends on: L11-wiki-event-log, L11-vault-git-sync; depended by: none recorded

### L11-wiki-corpus-sync: Wiki corpus sync to Supabase (wiki-ingest step 7) (P2, unknown, not on customer path)

- Lives at: ~/.claude/skills/wiki-ingest/SKILL.md step 7; its key is held in ~/.hermes/.env (store named only)
- Purpose: Copies new wiki pages into the Supabase corpus so other agents can search them.
- State: Unknown on 24/10/2026: I found no run record and did not read the corpus, so whether tonight's pages reached it is not known.
- Evidence:
  - Grounded 2026-10-24: step 7 syncs ingested pages to Supabase with a key read from ~/.hermes/.env — ~/.claude/skills/wiki-ingest/SKILL.md (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Sync skipped, so agents searching the corpus miss new pages; Key missing on a machine, so the step fails quietly; Corpus and vault drift apart
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent: a read-only count of corpus rows for pages changed today, with a positive control. Phill: the key itself (secrets).
- Depends on: none recorded; depended by: none recorded

### L11-wiki-event-log: Wiki event log (append-only) (P2, known, not on customer path)

- Lives at: Vault Wiki/log.md (723 lines, 237514 bytes, last written 01:21 on 24/10/2026)
- Purpose: Append-only record of each page created or updated and why, so the loop can see what changed and when.
- State: Working tonight: 14 lines dated 23/10/2026 or 24/10/2026, including the charter and research pages. nexus-os.md has an index line but no create or update line listing it; the register is not logged as it is not in the vault.
- Evidence:
  - Grounded 2026-10-24: log.md has 723 lines; 14 begin 2026-10-23 or 2026-10-24, including create lines for the charter and the SEO/AEO/GEO page — Vault Wiki/log.md (file mtime 2026-10-24)
  - Grounded 2026-10-24: no log line lists nexus-os.md in its file column, while Wiki/index.md line 34 indexes [[nexus-os]] — grep of Vault Wiki/log.md and Wiki/index.md (live 2026-10-24)
- Check: Each Wiki page with today's change time is listed in the file column of a log line dated today; run daily. (watched failing: yes)
- Failure modes: Page created with no log line, so its origin is lost; Log grows without limit and stops being read; State facts appended as events, leaving two answers
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent: add the missing nexus-os.md line and a daily change-time against log check, with a red control.
- Depends on: L11-vault-git-sync; depended by: L11-state-versus-event-audit

## Pieces that should exist but were not found

- Search Console readout for unite-group.in: The measurement stack and the /grow promises need search data; the charter lists Search Console as a layer 2 and 7 connection. (looked: Live pages, DNS TXT, repo@2bfd888ef grep for a Search Console client, FOUNDER-QUEUE F2. Not opened: the console (Phill's account).)
- Watch on the Search generative AI setting: Section 2.8 of the SEO/AEO/GEO page asks for a check that the setting has not changed. (looked: The 31 cron paths in vercel.json at 2bfd888ef. Not searched: Hermes jobs, cloud routines, the console.)
- Bing Webmaster Tools AI Performance readout: Section 5 of the SEO/AEO/GEO page lists it as the first-party AI citation count outside Google. (looked: msvalidate count on the live pages, repo grep. Not opened: Bing Webmaster Tools (Phill's account).)
- Monthly AI-answer run: /grow sells monthly AI-answer checks (packages.ts line 52). (looked: vercel.json crons and citation-tracker.ts at 2bfd888ef; the L02 register says no prompt set exists.)
- Conversion scoreboard for unite-group.in: The loop cannot judge a site change without visits, enquiries and sales side by side. (looked: vercel.json crons, businesses.ts, overnight-summary.ts and strategy-daily at 2bfd888ef; revenue panel per the L01 register (lead).)
- Before and after scores: /grow promises them (packages.ts line 40; page.tsx line 21). (looked: The promise lines and vercel.json at 2bfd888ef; the capability inventory's own code search (lead).)
- 14-day post-ship Outcome note: The vault CLAUDE.md folder table requires one after each shipped PR's first 14 days. (looked: grep of Vault Outcomes for PR 1215 and 1217; launchctl lists on both machines for a reminder job.)
- second-brain-audit: The vault CLAUDE.md line 152 tells agents to audit state and event writes with it. (looked: ~/.claude/skills, ~/Pi-Dev-Ops/skills, ~/Pi-Dev-Ops/.claude/skills, Vault _system; positive control found wiki-ingest.)
- Wiki corpus sync run record: wiki-ingest step 7 copies pages to Supabase so other agents can find them. (looked: wiki-ingest SKILL.md only. Not read: the Supabase corpus or any sync log.)
- Nexus OS change ledger: Layer 5 of the Nexus OS charter: every change recorded with its proof. (looked: Wiki/nexus-os.md and the 1% loop SKILL.md (which says no script writes a ledger yet). Not searched: other repos.)
- Register freshness and SHA drift check: The house rule says a seed or stale read must never look live; layer files carry dates and SHAs nobody re-checks. (looked: The audit and validator sources and the Scratch website-os folder.)

## Not looked at by this pass

- Production crm_leads count: my read-only SQL was refused by the permission classifier (production reads), so the L08 zero-row figure stays a lead.
- Google Search Console, Google Analytics, Bing Webmaster Tools and Microsoft Clarity consoles: Phill's accounts, not opened.
- The CARSI Stripe dashboard and the Unite-Group Stripe account: payments, Payment Links, webhook endpoints.
- Vercel logs by user agent, the firewall and bot-protection settings, and the team cron setting; the targeted /api/cron log query timed out, so crons-off rests on the path grouping and the note.
- The Supabase corpus that wiki-ingest step 7 writes to, and any record of that sync.
- Installed Claude Code hooks on any machine, for a register read or write-back step.
- The Mini repo after 01:38 AEST: ls and git both failed with 'Interrupted system call' while a pnpm install ran there.
- skills-library main on GitHub: whether skill-watch and the 1% loop exist there; only the MacBook ~/.claude checkout was read.
- Linear tickets UNI-2329 and UNI-2344 named on F2; the Board's prediction-ledger proposal itself.
- The content of the improve-system reviews beyond their file names and dates.
- A real run of the register self-audit or the validator on the combined register; neither was run against other layers by me.

## Sources opened

- Legend: 'repo@2bfd888ef' = file content at commit 2bfd888ef (full 2bfd888ef3717546d0e0780c2463ef371e31b97c, committed 23/10/2026 14:32 +1000), the Mini HEAD.
- Legend: repo@2bfd888ef was read over ssh unite-mac-mini from 01:00 to 01:28 AEST; after the Mini read failed at 01:38, by git show 2bfd888ef:<path> in the local clone .claude-worktrees/Unite-Group-nexus-brand.
- Legend: 'Vault' = /Users/phillmcgurk/2nd Brain/2nd Brain, the same folder as /Users/phillmcgurk/2nd-brain/2nd Brain. Dated pages are named by slug; their file names carry the date.
- Legend: 'Scratch' = /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os.
- repo@2bfd888ef: apps/web/vercel.json (31 cron paths), apps/web/package.json, apps/web/src/app/layout.tsx, FOUNDER-QUEUE.md line 48.
- repo@2bfd888ef: cron routes analytics-sync, experiment-results-ingest and strategy-daily; lib/strategy/daily-analysis.ts; lib/businesses.ts; lib/command-centre/overnight-summary.ts.
- repo@2bfd888ef: lib/synthex/citation-tracker.ts (all 313 lines), app/api/synthex/citation-check/route.ts, app/api/webhooks/stripe/route.ts lines 1-7.
- repo@2bfd888ef: app/grow/packages.ts lines 26, 40 and 52; app/grow/page.tsx line 21; app/cards/order/enquiry-form.tsx line 25; git grep for GA, GTM, Clarity and verification code.
- Live: curl of https://unite-group.in/grow, /cards, /cards/order and the two /_vercel script paths (01:24 AEST); dig TXT and www CNAME for unite-group.in.
- Live: Vercel MCP count_pageviews and list_project_domains for project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0.
- Live: Vercel MCP get_runtime_logs for that project, production, grouped by requestPath over the 24 hours to 01:55 AEST on 24/10/2026; a text query for /api/cron timed out.
- Memory note vercel-team-crons-stopped (note dated 02/10/2026 UTC, recording Phill's 03/10/2026 decision to keep Vercel crons off).
- Scratch register L07, L09 and L10 entries on crons, firewall, founder queue and the self-audit, read as leads only.
- Vault: CLAUDE.md lines 15, 72, 100, 144 and 152; Wiki/log.md; Wiki/index.md lines 31 and 34; Wiki/second-brain-standard.md; Wiki/self-improving-system.md lines 21, 22 and 30.
- Vault: Website OS charter (24/10/2026) sections 1 to 6; nexus-os.md (24/10/2026); nexus-doctrine.md (23/10/2026); unite-group-nexus-ground-truth (23/10/2026) item 18.
- Vault: customer-capability-inventory (23/10/2026, line 528 updated 24/10/2026); SEO/AEO/GEO state-of-play (23/10/2026) sections 2.8, 2.10, 2.11 and 5.
- Vault: Outcomes folder and Outcomes/reviews listings; the landing-page research Outcome note (24/10/2026); process/sessions listing; git status, ls-files; _system/brain.js check and find.
- Skills: ~/.claude/skills improve-system, skill-watch, wiki-ingest and geo-optimization (line 39 and git log); ~/.claude/scripts/check-skill-freshness.py listing; estate-checks.yml lines 36 and 168-175.
- State: ~/.local/state/skill-watch latest.json, history.jsonl and launchd.stdout.log; launchctl list on the MacBook and the Mini; ~/Pi-Dev-Ops/scripts/launchagents listing.
- 1% loop: worktree /Users/phillmcgurk/.claude-worktrees/one-percent-loop (git log, ls-remote, SKILL.md, diagnose.py collectors); the round-2 Cursor review file in ~/session-handoffs/reviews.
- K2: /Users/phillmcgurk/.claude-worktrees/syn-1070/lib/kits/catalogue.ts lines 111-170 and git log on branch feature/k2-ga4-authority (head a6e07b719).
- Memory: MEMORY.md size and folder count; notes nexus-os-overnight-mandate, skill-freshness-loop-is-step-6, skill-watch-is-untracked-on-the-macbook, tmp-scratchpad-dies-on-restart, orchestrator-runs-a-standing-scout.
- Morning page for 24/10/2026 in ~/session-handoffs: lines 1-16, 47 and 360-372, plus a grep for the register.
- Scratch: website-os-register-audit.py, tools/validate_register.py, register/L01 to L08 (ids, states, repo_sha_seen, L07 stamps and write time).
