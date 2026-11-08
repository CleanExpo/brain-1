---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 09: Operations (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 51 pieces; known 19, partial 16, unknown 16; unknown on a customer path 13.

## Pieces

### L09-client-preview-share-link: Expiring preview link per build that a customer can open without a Vercel or Unite-Group login (HIGH, unknown, customer path)

- Lives at: Nowhere; Vercel preview URLs are protected by project setting
- Purpose: The customer cannot approve what they cannot open.
- State: Unknown on 24/10/2026. No sharable preview. where_looked: register L09-preview-deployments (known, staff only), J2 step 20 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 20 says 'A preview link a customer can open' and proposes L09-client-preview-share-link; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 20] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Customer hits a Vercel login; Link never expires
- Customer sees on failure: Asked to approve a page they cannot see.
- Fix or owner: Phill: choose the protection setting (account). Agent: the expiring link recorded on the job.
- Depends on: L09-preview-deployments, L08-update-request-ticket; depended by: L08-build-approval-binding-to-sha, L08-design-approval
- Note: added by the completeness critic

### L09-client-site-repo-ci-and-required-checks: Repository, CI and required checks (build, link, accessibility, claims, secret scan) for every client-site repository (HIGH, unknown, customer path)

- Lives at: Nowhere; the repo writer is hard-coded to our own repositories
- Purpose: A client site needs the same gates as ours or it ships unchecked.
- State: Unknown on 24/10/2026. No client repository exists. where_looked: register L09-client-site-hosting-pipeline (unknown), L09-monorepo-ci (known, ours), J2 steps 17 and 18 gaps.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 17 says 'Any path to change a customer's site: repository or CMS access, host, staging and backup' and proposes L09-client-site-repo-and-ci; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 17] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
  - Grounded 2026-10-24: J2 gap at step 18 says 'Required checks on customer-site repositories' and proposes L09-client-site-required-checks; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 18] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client change merged with no checks; Secret committed to a client repo
- Customer sees on failure: A broken or leaking site under their name.
- Fix or owner: Agent: the template repository and required statuses, each watched failing once; Phill: where client sites live (account, spend).
- Depends on: L09-client-site-hosting-pipeline, L10-client-repo-release-gate, L04-client-claims-ledger; depended by: L08-website-update-delivery, L09-client-site-rollback-drill
- Note: added by the completeness critic

### L09-client-site-rollback-drill: Timed rollback per host type on a non-production alias, and the rule for who rolls back (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: Our own rollback has never been drilled; client sites have no rollback at all.
- State: Unknown on 24/10/2026. No drill, no rule. where_looked: register L09-rollback-path (partial, no drill), L10-emergency-rollback-authority (unknown), J2 step 27 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 27 says 'A rollback rule and a tested rollback for customer sites' and proposes L09-client-site-rollback-drill; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 27] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Live check fails and nobody can roll back in time
- Customer sees on failure: A broken site stays broken.
- Fix or owner: Agent: write and time the drill; Phill: who may roll back (authority).
- Depends on: L09-rollback-path, L10-emergency-rollback-authority; depended by: L09-client-site-smoke-and-uptime
- Note: added by the completeness critic

### L09-client-site-smoke-and-uptime: Per-client post-launch smoke check (pages, form canary, robots, sitemap) and uptime monitor with alerts (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: Our own site has no uptime monitor; client sites have nothing either.
- State: Unknown on 24/10/2026. Nothing watches any site. where_looked: register L09-uptime-monitor (unknown), L09-post-promote-smoke-check (unknown), J1 step 27 gap.
- Evidence:
  - Grounded 2026-10-24: J1 gap at step 27 says 'A post-launch smoke check, uptime monitor and robots gate per client site, and a rollback rule' and proposes L09-client-site-smoke-and-uptime; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 27] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client site down for days unseen; Planted 'Disallow: /' ships
- Customer sees on failure: Their site is down and we did not know.
- Fix or owner: Agent: build with a planted robots red control; Phill: where alerts go (channel) and any monitor cost (spend).
- Depends on: L09-uptime-monitor, L09-robots-build-gate, L09-notify-alert-channel; depended by: L08-hosting-and-care, L08-monthly-client-report
- Note: added by the completeness critic

### L09-client-site-staging-and-backup: Full backup and a staging copy before any edit to a WordPress or page-builder client site, with a tested restore (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: Most existing small-business sites are not in git; an edit without a backup is irreversible.
- State: Unknown on 24/10/2026. Nothing covers non-git sites. where_looked: register L09-supabase-daily-backups (ours), L09-restore-drill-and-dr-runbook (unknown), J2 step 17 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 17 says 'Any path to change a customer's site' and proposes L09-client-site-staging-and-backup; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 17] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Edit breaks a site with no way back
- Customer sees on failure: Their site broken by us with no backup.
- Fix or owner: Agent: the procedure per host type with a tested restore; Phill: where client sites live.
- Depends on: L08-client-access-grants, L09-client-site-hosting-pipeline; depended by: L08-website-update-delivery, L09-client-site-rollback-drill
- Note: added by the completeness critic

### L09-health-reports-build-sha: /api/health (ours and every client site) reports the live build SHA (HIGH, unknown, customer path)

- Lives at: apps/web/src/app/api/health/route.ts (returns status, connections, integrations; no commit)
- Purpose: 'Live' can only be proven from outside if the page says which commit it is.
- State: Unknown on 24/10/2026. No SHA in the health body. where_looked: register L07-public-health-endpoint (known, body quoted without a SHA), L09-health-endpoint, J2 step 24 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 24 says 'A health URL that reports the live commit' and proposes L09-client-site-health-sha; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 24] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
  - Grounded 2026-10-24: register L07-public-health-endpoint quotes the live body '{"status":"ok","timestamp":...,"connections":{"supabase":"ok"},"integrations":{...}}' with no commit field — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L07-back-end-connections.json entry L07-public-health-endpoint (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Smoke check passes against the old build
- Customer sees on failure: Told the change is live when it is not.
- Fix or owner: Agent: add VERCEL_GIT_COMMIT_SHA to the health body; Phill merges.
- Depends on: L07-public-health-endpoint, L09-vercel-production-build-on-merge; depended by: L09-post-promote-smoke-check, L08-update-completion-report, L09-promote-ledger
- Note: added by the completeness critic

### L09-order-page-availability-watch: Scheduled watch of /cards/order that alerts if data-state turns orders-offline or a tier disappears (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: The only paid product renders its pay buttons from env links; a bad deploy or env change removes them silently.
- State: Unknown on 24/10/2026. Nothing watches the order page. where_looked: register L07-stripe-card-payment-links (check NONE), L06-cards-order-tier-block (known), L09-uptime-monitor (unknown), J3 step 8 gap.
- Evidence:
  - Grounded 2026-10-24: J3 step 8 gap says 'nothing watches the live order page' and proposes 'a scheduled order-page watch that alerts if data-state turns orders-offline or a tier disappears' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J3-visitor-lands-on-unite-group-in.json gaps[step 8] (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: NOT ONLINE YET banner returns after a deploy; One tier vanishes
- Customer sees on failure: Cannot buy.
- Fix or owner: Agent: the scheduled read-only probe counting both link ids with an alert; Phill: alert channel.
- Depends on: L06-cards-order-tier-block, L07-stripe-card-payment-links, L09-notify-alert-channel; depended by: L01-card-ready-made-249, L01-card-made-for-you-449
- Note: added by the completeness critic

### L09-promote-ledger: One line per production promote: who, when, SHA, customer approval id (HIGH, unknown, customer path)

- Lives at: Nowhere; Vercel shows the alias change but not the actor
- Purpose: The register could not say who promoted unite-group.in on 23/10/2026.
- State: Unknown on 24/10/2026. No ledger. where_looked: register L09-promote-to-production (partial), L09 unknowns 'Who promoted unite-group.in on 23/10/2026', J2 step 25 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 25 says 'A go-live rule for customer sites and a record of each promote' and proposes L09-promote-ledger; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 25] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A promote nobody can account for
- Customer sees on failure: A change goes live with no record of who allowed it.
- Fix or owner: Agent: the ledger and a check that each alias change has a line; Phill: the go-live rule.
- Depends on: L09-promote-to-production, L10-production-deploy-authority; depended by: L10-client-site-go-live-authority, L08-build-approval-binding-to-sha
- Note: added by the completeness critic

### L09-client-site-hosting-pipeline: Hosting and deploy pipeline for client websites (P0, unknown, customer path)

- Lives at: Not found
- Purpose: When a customer buys a new website or an update, where it is hosted, deployed, monitored, backed up and handed over.
- State: None found. This repo deploys only unite-group.in, the sandbox copy and a Railway service. No per-client project, template, runbook or monitor was seen. The Vercel team's full project list was not read.
- Evidence:
  - Grounded 2026-10-24: the 2bfd888ef commit carries deploy statuses only for Vercel unite-group, Vercel unite-group-sandbox and the Railway autopilot-runner — gh api commits/2bfd888ef/status (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A sale is made with no defined place to build, host or watch the site; Each client site is set up by hand, with no monitoring or backups
- Customer sees on failure: Delays after paying, or a site that goes down with nobody watching.
- Fix or owner: Phill: choose where client sites live and who pays for hosting (account and money). Agent fix: write the per-client deploy, monitor and backup runbook once chosen.
- Depends on: Layer 01 offer definition, Layer 08 onboarding; depended by: every client website sold

### L09-dns-and-tls: DNS records and TLS certificate (P0, known, customer path)

- Lives at: Vercel DNS for unite-group.in (A 76.76.21.21 and 216.150.1.1; www CNAME cname.vercel-dns.com); Let's Encrypt certificate
- Purpose: Points the name at Vercel and serves the site over HTTPS.
- State: Resolving. Certificate from Let's Encrypt YR2, valid 28/09/2026 to 27/12/2026. HSTS is set for two years with includeSubDomains and preload.
- Evidence:
  - Grounded 2026-10-24: A records 76.76.21.21 and 216.150.1.1 and www CNAME cname.vercel-dns.com — dig unite-group.in and www.unite-group.in (live 2026-10-24)
  - Grounded 2026-10-24: certificate issued by Let's Encrypt YR2, valid 28/09/2026 to 27/12/2026 — openssl s_client on unite-group.in:443 (live 2026-10-24)
  - Grounded 2026-10-24: strict-transport-security is max-age=63072000 with includeSubDomains and preload — curl -sI https://unite-group.in (live 2026-10-24)
- Check: dig +short unite-group.in returns Vercel addresses, and the certificate end date is more than 14 days away. (watched failing: no, so not yet a control)
- Failure modes: The certificate is not renewed before 27/12/2026 (renewal by Vercel is model knowledge, unverified); A DNS record is changed or deleted; With HSTS preload, any HTTPS fault is a hard failure
- Customer sees on failure: A browser security warning or a site that will not resolve.
- Fix or owner: Phill: DNS and domain settings are account actions. Agent fix: a weekly read-only certificate-expiry check.
- Depends on: L09-domain-registration, Vercel DNS; depended by: L09-production-environment

### L09-env-var-store: Production environment variables (P0, partial, customer path)

- Lives at: Vercel project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0, Production scope; expected names in apps/web/CLAUDE.md and validate-env.mjs
- Purpose: Holds the keys and settings the live site needs: Supabase, Anthropic, the vault key, the cron secret and integrations.
- State: Critical and required names were present at the 23/10/2026 build. SLACK_WEBHOOK_URL, XERO_TENANT_ID_CARSI, XERO_WEBHOOK_KEY and TIKTOK_CLIENT_KEY were missing. Values and scopes were not read, by rule.
- Evidence:
  - Grounded 2026-10-24: the build found every critical and required name present and XERO_TENANT_ID_CARSI, XERO_WEBHOOK_KEY, TIKTOK_CLIENT_KEY and SLACK_WEBHOOK_URL missing — Vercel list_deployment_events for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (2026-10-23)
  - Grounded 2026-10-24: expected names include NEXT_PUBLIC_SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, ANTHROPIC_API_KEY, VAULT_ENCRYPTION_KEY, CRON_SECRET and FOUNDER_USER_ID — Mini repo apps/web/CLAUDE.md (HEAD 2bfd888ef, 2026-10-23)
- Check: Read the env-validation block of the newest production build log; never read values. (watched failing: no, so not yet a control)
- Failure modes: A secret is rotated in one place only; A missing integration key silently disables a feature; A tool that dumps env leaks a value
- Customer sees on failure: A feature that fails, such as login or a form, or a site that will not start.
- Fix or owner: Phill: production secrets are his alone; agents record names and where they live, never values.
- Depends on: Vercel account access; depended by: L09-env-validation-gates, L09-production-environment, L09-notify-alert-channel

### L09-health-endpoint: Health endpoint /api/health (P0, known, not on customer path)

- Lives at: apps/web/src/app/api/health/route.ts, served at https://unite-group.in/api/health
- Purpose: One URL that says whether the site can reach its database, for monitors and the release canary.
- State: 200 ok on 24/10/2026 with supabase ok, google and xero true, and linkedin and youtube listed. It reads one row of businesses with the anon key; it does not test writes, email or forms.
- Evidence:
  - Grounded 2026-10-24: GET returns 200 ok or 503 degraded after an anon read of businesses limited to one row, with integration flags and no writes — Mini repo apps/web/src/app/api/health/route.ts (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: it answered 200 with status ok and connections.supabase ok — curl https://unite-group.in/api/health (live 2026-10-24)
  - Grounded 2026-10-24: /api/health was requested 17 times on the live deployment — Vercel get_runtime_logs grouped by requestPath (live 2026-10-24)
- Check: curl -s -o /dev/null -w '%{http_code}' https://unite-group.in/api/health must print 200. (watched failing: no, so not yet a control)
- Failure modes: Reports ok while writes, email or forms fail; An RLS change blocks the anon read and shows 503 while the site works
- Customer sees on failure: Nothing; it is a probe. A false ok hides a broken form.
- Fix or owner: Agent fix: propose a write-path probe on a test table. Phill: approve any production write.
- Depends on: L09-supabase-production-project, Supabase anon key in Vercel env; depended by: L09-release-canary, L09-uptime-monitor, L09-production-environment

### L09-new-lead-alert: New-lead alert (P0, unknown, customer path)

- Lives at: Not found; apps/web/src/app/api/leads/route.ts sends no alert
- Purpose: Tells a person within minutes that a buyer has sent an enquiry.
- State: None in the lead route at 2bfd888ef. Database triggers, Supabase webhooks and outside agents were not searched.
- Evidence:
  - Grounded 2026-10-24: the 254-line lead route has no notify, slack, telegram, resend, sendEmail or webhook call, while 16 lines match insert or from( as a control — /usr/bin/grep on apps/web/src/app/api/leads/route.ts fetched by gh api (GitHub at 2bfd888ef, 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A buyer's enquiry sits unseen for days
- Customer sees on failure: No reply after sending an enquiry.
- Fix or owner: Agent fix: call notify() from /api/leads after a successful insert, with a test. Phill: supply the alert channel (secret).
- Depends on: L09-notify-alert-channel, Supabase crm_leads; depended by: Layer 08 enquiry follow-up

### L09-post-promote-smoke-check: Smoke check after each promote (P0, unknown, customer path)

- Lives at: Not found
- Purpose: Proves the pages and forms a buyer uses still work on the live site after each release, beyond a health 200.
- State: None found. No workflow runs on deployment events, and the canary checks only /api/health. Vercel deployment checks were not listed.
- Evidence:
  - Grounded 2026-10-24: no workflow triggers on deployment or deployment_status events across the 9 files — gh api contents of the 9 workflow files at 2bfd888ef (2026-10-23)
  - Grounded 2026-10-24: the canary's only live check is /api/health returning 200 — Mini repo apps/web/docs/RELEASE-CANARY.md (commit 11a215496, 2026-09-28)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A page, form or checkout breaks in a release while /api/health still reads 200
- Customer sees on failure: A broken page or a form that does nothing, with nobody told.
- Fix or owner: Agent fix: a read-only browser smoke of the funnel pages, run after each promote, with a red control.
- Depends on: L09-promote-to-production, L09-notify-alert-channel; depended by: L09-rollback-path

### L09-production-environment: Live production deployment behind unite-group.in (P0, known, customer path)

- Lives at: Vercel deployment dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (unite-group-1tgmwxx7y-unite-group.vercel.app), commit 2bfd888ef
- Purpose: The build every visitor and buyer reaches.
- State: Serving on 24/10/2026. Four aliases point at it. The home page answers 307 to /auth/login and www answers 307 to the apex.
- Evidence:
  - Grounded 2026-10-24: unite-group.in, unite-group.vercel.app, unite-group-unite-group.vercel.app and unite-group-git-main-unite-group.vercel.app point at this deployment — Vercel list_deployment_aliases (live 2026-10-24)
  - Grounded 2026-10-24: https://unite-group.in/ answers 307 to /auth/login and https://www.unite-group.in answers 307 to the apex — curl -sI (live 2026-10-24)
  - Grounded 2026-10-24: /api/health answers 200 with status ok — curl https://unite-group.in/api/health (live 2026-10-24)
- Check: Vercel get_alias unite-group.in names the expected deployment, and /api/health answers 200. (watched failing: no, so not yet a control)
- Failure modes: The wrong build is promoted; Start-up throws on a missing variable; The domain is detached from the project
- Customer sees on failure: An error page or a site that will not load.
- Fix or owner: Phill: production changes. Agent fix: read-only monitoring with evidence.
- Depends on: L09-promote-to-production, L09-env-var-store, L09-supabase-production-project, L09-dns-and-tls, L09-function-region; depended by: every public page, form and login

### L09-promote-to-production: Promote step that moves unite-group.in to a new build (P0, partial, customer path)

- Lives at: Vercel project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0: dashboard promote, vercel promote, or the MCP request_promote
- Purpose: Separates building from going live, so a merge does not change the public site until someone promotes it.
- State: unite-group.in moved to dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU at 04:48:47 UTC on 23/10/2026, about 14 minutes after the build completed, so a separate promote happened. Who promoted, and the live autoAssignCustomDomains value, were not read.
- Evidence:
  - Grounded 2026-10-24: the unite-group.in alias points at dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU, updated 04:48:47 UTC on 23/10/2026 — Vercel get_alias unite-group.in (live 2026-10-24)
  - Grounded 2026-10-24: the last promote mapped unite-group.in and unite-group.vercel.app — Vercel list_promote_aliases (live 2026-10-24)
  - Grounded 2026-10-24: the canary doc states that merging to main does not move the production domain — Mini repo apps/web/docs/RELEASE-CANARY.md (commit 11a215496, 2026-09-28)
  - lead: autoAssignCustomDomains was set false with Phill's approval on 27/09/2026 — session-handoffs vercel-unite-group-capture-before.md (2026-09-27)
- Check: After a merge, Vercel get_alias unite-group.in must still show the previous deployment until a promote, then the new one. (watched failing: no, so not yet a control)
- Failure modes: Nobody promotes, so fixes sit unreleased; Auto-assign is turned back on, so every merge goes live untested; A build with red CI is promoted
- Customer sees on failure: An old site missing a fix, or a broken new build live without warning.
- Fix or owner: Phill: promoting to production is his call. Agent fix: record each promote (who, when, SHA) in a release ledger.
- Depends on: L09-vercel-production-build-on-merge, L09-release-canary; depended by: L09-production-environment, L09-rollback-path, L09-post-promote-smoke-check
- CONTESTED by the refuters on 2026-10-24: Grounded 2026-10-24: get_alias for unite-group.in returned deploymentId "dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU", projectId "prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0" and updatedAt 1792730927234, which converts to 04:48:47 UTC on 23/10/2026 — Vercel MCP get_alias idOrAlias=unite-group.in teamId=team_KMZACI5rIltoCRhAtGCXlxUf (23/10/2026)
Grounded 2026-10-24: dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU is the newest production deployment: state "READY", githubCommitRef "main", githubCommitSha "2bfd888ef3717546d0e0780c2463ef371e31b97c", created 04:32:56 UTC. PR #1218 shows mergedAt "2026-10-23T04:32:52Z" — Vercel MCP list_deployments target=production; gh pr view 1218 --repo CleanExpo/Unite-Group (23/10/2026)
Grounded 2026-10-24: the Vercel project events between 04:30 and 05:00 UTC on 23/10/2026 read, in order: "You deployed unite-group from CleanExpo/Unite-Group (2bfd888 in main) to production" at 04:32:56; "Clea

### L09-rollback-path: Rollback to the previous production build (P0, partial, customer path)

- Lives at: Vercel Instant Rollback, or vercel promote of an earlier deployment with --scope unite-group, or the MCP request_rollback
- Purpose: Puts the last good build back on unite-group.in within minutes when a release breaks.
- State: Two READY rollback candidates exist (builds of f6a691f5c and a07f49a1c). No timed rollback drill was found in the records opened. A rollback moves the domain only and does not undo database changes (model knowledge, unverified).
- Evidence:
  - Grounded 2026-10-24: dpl_4wmeaAd8NxixWXMtEwkvBP516VzW (f6a691f5c) and dpl_9AUcf7hiXdooM1vp8gNtd5iqJudH (a07f49a1c) are READY with isRollbackCandidate true — Vercel list_deployments for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - Grounded 2026-10-24: restore is by vercel promote of the recorded deployment — Mini repo apps/web/docs/RELEASE-CANARY.md (commit 11a215496, 2026-09-28)
  - lead: rollback options listed as re-enabling autoAssignCustomDomains, vercel promote or Instant Rollback — session-handoffs vercel-unite-group-capture-before.md (2026-09-27)
- Check: Vercel list_deployments with target production: at least one READY deployment other than the live one has isRollbackCandidate true. (watched failing: no, so not yet a control)
- Failure modes: Rollback restores code but not a migration that broke it; Nobody sees the break, so rollback is late; An old build runs against newer env values
- Customer sees on failure: The broken release stays up longer.
- Fix or owner: Phill: rolling back production is his call. Agent fix: write and time a rollback drill on a non-production alias.
- Depends on: L09-vercel-production-build-on-merge, L09-uptime-monitor, L09-post-promote-smoke-check; depended by: L09-restore-drill-and-dr-runbook
- CONTESTED by the refuters on 2026-10-24: Grounded 2026-10-24: I listed production deployments for project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (limit 20). This was only the first page; the response gave pagination next=1792209608872, so older pages exist and were not read. The page showed 13 READY deployments with "isRollbackCandidate": true and 7 CANCELED with false. One of the 13 is the live build, dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (2bfd888ef, 23/10/2026 14:32 AEST). The other 12 are: f6a691f5c (dpl_4wmeaAd8NxixWXMtEwkvBP516VzW), a07f49a1c (dpl_9AUcf7hiXdooM1vp8gNtd5iqJudH), d90bfbf1c (two builds, dpl_DhcsTawdqEA9rXdytgnX1nhiVWnV and dpl_FGz9knQm2K6Wp5RSuJMa5fSmb5XQ), f967ab68d, 471990154, 456e96f00, 1d0b918c6, e4d92d8ff, c07e5d953, cd296b12a, and ad5056478 (18/10/2026 10:12 AEST) — Vercel MCP list_deployments (date not shown)
Grounded 2026-10-24: unite-group.in is an alias of dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU, so 2bfd888ef is the 

### L09-supabase-daily-backups: Supabase daily backups (P0, partial, customer path)

- Lives at: Supabase project lksfwktwtmyznckodsau backups (dashboard Database, Backups)
- Purpose: Lets the database be restored after data loss or a bad change.
- State: The plan is Pro, which per Supabase docs keeps 7 days of daily backups. The backup list was not read and no restore appears in any record opened. Backups do not include Storage objects.
- Evidence:
  - Grounded 2026-10-24: organisation tdmjhpmainyxogistnbe is on the pro plan — Supabase get_organization (live 2026-10-24)
  - Grounded 2026-10-24: Pro Plan projects can access the last 7 days of daily backups, backups exclude Storage objects, and the project is unavailable during a restore — WebFetch https://supabase.com/docs/guides/platform/backups (date not shown)
- Check: Phill opens Supabase Database, Backups for lksfwktwtmyznckodsau and confirms a backup from the last 24 hours. (watched failing: no, so not yet a control)
- Failure modes: Backups are never restored, so a restore fails when needed; Data older than 7 days is unrecoverable; Storage files are lost; The site is down during a restore
- Customer sees on failure: Lost enquiries or client records, and an outage during the restore.
- Fix or owner: Phill: backups and restores are console and production actions; confirm the list and approve a restore drill on a branch.
- Depends on: Supabase Pro subscription; depended by: L09-restore-drill-and-dr-runbook

### L09-supabase-production-project: Supabase production database (P0, known, customer path)

- Lives at: Supabase project lksfwktwtmyznckodsau 'Unite-Group', organisation tdmjhpmainyxogistnbe (Pro plan), region ap-southeast-2
- Purpose: Stores leads, contacts, clients and app data the site reads and writes.
- State: ACTIVE_HEALTHY on Postgres 17.6.1.043, created 12/11/2025. The site's health probe reaches it.
- Evidence:
  - Grounded 2026-10-24: project lksfwktwtmyznckodsau is ACTIVE_HEALTHY in ap-southeast-2 on Postgres 17.6.1.043 — Supabase get_project (live 2026-10-24)
  - Grounded 2026-10-24: organisation tdmjhpmainyxogistnbe is on the pro plan — Supabase get_organization (live 2026-10-24)
  - Grounded 2026-10-24: /api/health reports connections.supabase ok — curl https://unite-group.in/api/health (live 2026-10-24)
  - Grounded 2026-10-24: root CLAUDE.md names lksfwktwtmyznckodsau as production and says the old mirror was deleted on 15/06/2026 — Mini repo CLAUDE.md (HEAD 2bfd888ef, 2026-10-23)
- Check: Supabase get_project shows ACTIVE_HEALTHY, and /api/health shows supabase ok. (watched failing: no, so not yet a control)
- Failure modes: The project is paused or over quota; Keys are rotated without updating Vercel; A bad migration breaks reads
- Customer sees on failure: Forms fail to save; logged-in pages error.
- Fix or owner: Phill: plan, billing and production data changes. Agent fix: read-only monitoring.
- Depends on: Supabase Pro subscription; depended by: L09-health-endpoint, L09-production-environment, L09-supabase-daily-backups

### L09-uptime-monitor: External uptime monitor for unite-group.in (P0, unknown, customer path)

- Lives at: Not found
- Purpose: Checks the live site from outside every few minutes and tells someone when it is down.
- State: None found in code or workflows. The only daily scheduled job is a GitHub heartbeat that does not request the site. Vendor consoles and Mini launchd jobs were not searched.
- Evidence:
  - Grounded 2026-10-24: no uptimerobot, betteruptime, checkly, pingdom, statuspage, cronitor, healthchecks.io, grafana, newrelic, pagerduty or opsgenie in code outside docs; playwright matched as a control — git grep on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: nexus-heartbeat.yml runs readiness and docs checks at 19:00 UTC and does not request the website — Mini repo .github/workflows/nexus-heartbeat.yml (HEAD 2bfd888ef, 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The site is down and nobody knows until a buyer complains
- Customer sees on failure: A site that will not load, with no one fixing it.
- Fix or owner: Agent fix: a scheduled read-only probe of /api/health and the funnel pages that alerts the working channel. Phill: any paid monitor is spend.
- Depends on: L09-health-endpoint, L09-notify-alert-channel; depended by: L09-rollback-path

### L09-vercel-production-build-on-merge: Vercel production build on every main push (P0, known, not on customer path)

- Lives at: Vercel team unite-group (team_KMZACI5rIltoCRhAtGCXlxUf), project unite-group prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0, root apps/web, Git-linked to CleanExpo/Unite-Group
- Purpose: Turns each merge to main into a production-target build that can then be promoted to unite-group.in.
- State: Active. The 2bfd888ef merge at 04:32:52 UTC on 23/10/2026 built dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU, reported complete at 04:34:33 UTC. Builds start whether or not CI passes.
- Evidence:
  - Grounded 2026-10-24: Vercel posted deployment complete for 2bfd888ef at 04:34:33 UTC on 23/10/2026 and vercel[bot] created a Production GitHub deployment — gh api commits/2bfd888ef/status and repos/CleanExpo/Unite-Group/deployments (2026-10-23)
  - Grounded 2026-10-24: the build ran in iad1 and Next.js 16.4.2 compiled in 41 s — Vercel list_deployment_events for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (2026-10-23)
  - Grounded 2026-10-24: buildCommand and installCommand use corepack pnpm@9.15.0 and ignoreCommand runs vercel-ignore-build.mjs — Mini repo apps/web/vercel.json (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the ignore script's comment says Vercel builds production on every push to main — Mini repo scripts/vercel-ignore-build.mjs (HEAD 2bfd888ef, 2026-10-23)
- Check: After a merge, Vercel list_deployments for the project must show a READY production deployment for the merge SHA. (watched failing: no, so not yet a control)
- Failure modes: Build fails and production stays on the old build; Build succeeds for a commit whose CI is red; A prebuild sync script fails and blocks the release
- Customer sees on failure: No change on the live site, or a broken build if it is later promoted.
- Fix or owner: Agent fix: read-only build-log diagnosis. Phill: Vercel project settings and every promote.
- Depends on: L09-ignored-build-step, L09-env-validation-gates, L09-env-var-store, GitHub to Vercel integration; depended by: L09-promote-to-production, L09-rollback-path

### L09-client-error-capture: Browser error capture (P1, partial, customer path)

- Lives at: apps/web/src/app/global-error.tsx (client component) calling captureClientError
- Purpose: Records crashes that happen in the buyer's browser.
- State: It calls console.error inside the browser and sends nothing to a server, so browser crashes are invisible to us (inference from the code).
- Evidence:
  - Grounded 2026-10-24: global-error.tsx is a client component that calls captureClientError; its comment says console to Vercel Logs, no Sentry — Mini repo apps/web/src/app/global-error.tsx (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: captureClientError only calls console.error — Mini repo apps/web/src/lib/error-reporting.ts (HEAD 2bfd888ef, 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A front-end crash on a funnel page goes unseen
- Customer sees on failure: The error screen, and no one follows up.
- Fix or owner: Agent fix: post client errors to a small API route that logs server-side, with a red control. Phill: any paid tracker is spend.
- Depends on: L09-server-error-logging; depended by: none found

### L09-db-migration-path: Database change path (Supabase branch before production) (P1, partial, customer path)

- Lives at: Rule in root CLAUDE.md; Supabase branches on project lksfwktwtmyznckodsau
- Purpose: Changes the production database schema safely, tested on a branch first.
- State: Policy: validate every schema change on a Supabase branch and never apply to production directly or autonomously. All three named branches show MIGRATIONS_FAILED, so that test path does not work today.
- Evidence:
  - Grounded 2026-10-24: root CLAUDE.md requires schema changes to be validated on a Supabase database branch and never applied to production directly or autonomously — Mini repo CLAUDE.md (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: branches e2e-gate, nexus-runtime-v31-activation-rehearsal-20260729 and nexus-tenancy-rehearsal-unite-20260731 show MIGRATIONS_FAILED; main shows FUNCTIONS_DEPLOYED — Supabase list_branches (live 2026-10-24)
- Check: Supabase list_branches: the test branch must show a healthy migration status before any production apply. (watched failing: yes)
- Failure modes: A migration is applied to production untested; Code is promoted before or after its migration, breaking queries; Branch drift hides a failing migration
- Customer sees on failure: Errors on forms or pages that read the changed tables.
- Fix or owner: Phill: production schema changes and branch spend are his call. Agent fix: diagnose one branch's migration failure read-only.
- Depends on: L09-supabase-production-project; depended by: L09-e2e-pre-merge-environment, L09-rollback-path

### L09-domain-registration: unite-group.in domain registration (P1, partial, customer path)

- Lives at: Registrar Tucows Domains Inc.; nameservers ns1.vercel-dns.com and ns2.vercel-dns.com
- Purpose: Owning the name buyers type; losing it takes the whole storefront offline.
- State: Registered 20/05/2025, expires 20/05/2027. Auto-renew and the account that holds the registration were not seen.
- Evidence:
  - Grounded 2026-10-24: registrar Tucows Domains Inc., created 2025-05-20, registry expiry 2027-05-20, nameservers ns1 and ns2.vercel-dns.com — whois unite-group.in (live 2026-10-24)
- Check: whois unite-group.in shows an expiry more than 60 days away. (watched failing: no, so not yet a control)
- Failure modes: The renewal payment fails and the domain lapses; Renewal notices go to an unread inbox
- Customer sees on failure: The site does not resolve.
- Fix or owner: Phill: confirm auto-renew and the registrant account (money and account).
- Depends on: registrar account and payment card; depended by: L09-dns-and-tls

### L09-drip-process-cron: Drip email processor cron (P1, partial, customer path)

- Lives at: /api/cron/drip-process, every 30 minutes in apps/web/vercel.json
- Purpose: Sends scheduled follow-up emails in drip sequences.
- State: Configured but not running, since all crons stopped on 04/09/2026. Whether website enquiries are enrolled in a drip was not checked.
- Evidence:
  - Grounded 2026-10-24: drip-process is scheduled every 30 minutes — Mini repo apps/web/vercel.json (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: no /api/cron path appears in the live deployment's request log — Vercel get_runtime_logs grouped by requestPath (live 2026-10-24)
- Check: Vercel logs grouped by requestPath show /api/cron/drip-process at least every 30 minutes. (watched failing: yes)
- Failure modes: Leads in a sequence get no follow-up; Re-enabling sends a burst of overdue emails
- Customer sees on failure: No follow-up email after an enquiry or purchase.
- Fix or owner: Phill: turning the cron back on is his decision. Agent fix: a dry-run list of what would send first.
- Depends on: L09-vercel-crons, email provider credentials; depended by: Layer 06 funnel follow-up, Layer 08 client follow-up

### L09-env-validation-gates: Environment checks at build and at start-up (P1, known, customer path)

- Lives at: apps/web/scripts/validate-env.mjs (prebuild with --ci) and apps/web/src/instrumentation.ts register()
- Purpose: Fails the build or the server start when a critical setting is missing, so a half-configured site never goes live.
- State: Passed on the 23/10/2026 build: critical 3 of 3, required 4 of 4, integrations 9 of 13. The validator calls 7 present variables stale and safe to remove, but names on its list are still read by live code.
- Evidence:
  - Grounded 2026-10-24: env validation reported critical 3/3, required 4/4, integration 9/13 and 7 stale variables, then passed — Vercel list_deployment_events for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (2026-10-23)
  - Grounded 2026-10-24: register() throws in production when the Supabase URL or anon key, ANTHROPIC_API_KEY, VAULT_ENCRYPTION_KEY, SUPABASE_SERVICE_ROLE_KEY or CRON_SECRET is missing — Mini repo apps/web/src/instrumentation.ts (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: stale-list names such as STRIPE_SECRET_KEY, ELEVENLABS_API_KEY and OPENAI_API_KEY are read by api/webhooks/stripe/route.ts, agent/voice/signed-url and rag/embed.ts — git grep under apps/web/src on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: SKIP_ENV_VALIDATION=1 bypasses the validator — Mini repo apps/web/scripts/validate-env.mjs (HEAD 2bfd888ef, 2026-10-23)
- Check: Read the env-validation block of the newest production build log: critical and required must be complete and the run must end in a pass. (watched failing: no, so not yet a control)
- Failure modes: Someone removes a 'stale' variable that live code reads, breaking that feature; SKIP_ENV_VALIDATION is set, so a missing secret ships; Missing integrations pass silently
- Customer sees on failure: A site that does not update, or a feature that errors, such as a payment webhook or voice call.
- Fix or owner: Agent fix: correct the STALE_VARS list in validate-env.mjs. Phill: adding or removing production variables is a secrets action.
- Depends on: L09-env-var-store; depended by: L09-vercel-production-build-on-merge, L09-production-environment

### L09-function-region: Function region against database region (P1, known, customer path)

- Lives at: Vercel functions in iad1 (no regions key in apps/web/vercel.json); Supabase lksfwktwtmyznckodsau in ap-southeast-2
- Purpose: Where server code runs decides how fast each page and form reaches the database.
- State: Mismatched. Requests enter at syd1 but run in iad1 (US East), so each database call crosses the Pacific. /api/health took 1.27 s end to end.
- Evidence:
  - Grounded 2026-10-24: x-vercel-id on /api/health reads syd1::iad1, so the function ran in iad1 — curl -sI https://unite-group.in/api/health (live 2026-10-24)
  - Grounded 2026-10-24: apps/web/vercel.json has no regions key — Mini repo apps/web/vercel.json (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the database region is ap-southeast-2 — Supabase get_project lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: /api/health answered 200 in 1.27 s — curl -w time_total (live 2026-10-24)
- Check: curl -sI https://unite-group.in/api/health and read the region after syd1 in x-vercel-id; it should be syd1. (watched failing: yes)
- Failure modes: Slow server pages and form submits for Australian buyers; Timeouts on routes that make many queries
- Customer sees on failure: Slow pages and slow form replies.
- Fix or owner: Agent fix: a PR adding regions syd1 to apps/web/vercel.json. Phill: approve the merge and promote.
- Depends on: apps/web/vercel.json, L09-supabase-production-project; depended by: L09-health-endpoint, every server-rendered page and API route

### L09-main-branch-protection: Main branch protection and required checks (P1, known, not on customer path)

- Lives at: GitHub CleanExpo/Unite-Group, branch main, classic branch protection (no rulesets)
- Purpose: Stops code reaching main, and so the production build, unless the required checks and the release receipt pass.
- State: Active on 24/10/2026. Required checks include the apps/web lint, type-check, test and build job, a gitleaks secret scan and nexus/release-receipt. Strict is off, so a PR need not be up to date with main to merge.
- Evidence:
  - Grounded 2026-10-24: main protection requires the apps/web lint, type-check, test and build job, the gitleaks scan and nexus/release-receipt, with strict false and no rulesets — gh api branches/main/protection and rulesets (live 2026-10-24)
  - Grounded 2026-10-24: PR #1218 merged as 2bfd888ef at 04:32:52 UTC on 23/10/2026 after its head passed the required checks — gh pr view 1218 and gh api commit statuses (2026-10-23)
- Check: gh api repos/CleanExpo/Unite-Group/branches/main/protection, then confirm the contexts still hold nexus/release-receipt and the apps/web CI job. (watched failing: no, so not yet a control)
- Failure modes: Protection loosened or a context dropped, so unreviewed code builds to production; An admin merge bypasses the checks; Non-strict merges combine two green PRs into a red main
- Customer sees on failure: Nothing at first; a broken change can reach the live site at the next promote.
- Fix or owner: Phill: branch protection is a repository setting; any change to it needs his approval.
- Depends on: L09-release-receipt, L09-monorepo-ci; depended by: L09-vercel-production-build-on-merge

### L09-manual-cli-deploy-script: Manual CLI deploy script (P1, partial, not on customer path)

- Lives at: apps/web/scripts/deploy.sh
- Purpose: Old manual path that type-checks, lints, builds and then deploys with vercel --prod.
- State: Still in the repo, last changed 12/06/2026. It deploys from a local machine, outside the PR, CI and receipt path. Its links point at github.com/Unite-Group/Unite-Group rather than CleanExpo.
- Evidence:
  - Grounded 2026-10-24: deploy.sh runs type-check, lint and build, then vercel --prod, and links to github.com/Unite-Group/Unite-Group — Mini repo apps/web/scripts/deploy.sh (commit 4aaa07157, 2026-06-12)
  - lead: the local Vercel CLI is logged in to the old zenithfresh25 account — skills/library/connections.md (date not shown)
- Check: git grep -n 'vercel --prod' outside docs; any hit is a path that skips the release gate. (watched failing: no, so not yet a control)
- Failure modes: Someone runs it and ships a local build outside review; The wrong repo links mislead whoever runs it
- Customer sees on failure: An unreviewed build live, possibly broken.
- Fix or owner: Agent fix: propose removing or fencing deploy.sh in a PR. Phill: approve the deletion and the merge.
- Depends on: Vercel CLI login; depended by: none found

### L09-monorepo-ci: Monorepo CI workflow (ci.yml) (P1, known, not on customer path)

- Lives at: .github/workflows/ci.yml in CleanExpo/Unite-Group; runs on push to main, every pull request and manual dispatch
- Purpose: Runs install, the idea-evidence check, lint, type-check, tests and a CI build for apps/web before merge.
- State: Green on 2bfd888ef with all 20 check runs passing. Red on main at f967ab68d on 22/10/2026, yet Vercel built that commit into a READY production deployment, because Vercel does not wait for CI.
- Evidence:
  - Grounded 2026-10-24: the web job runs a frozen-lockfile install, verify:idea-evidence, lint, type-check, test and verify-web-ci-build.mjs on Node 24 — Mini repo .github/workflows/ci.yml (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: all 20 check runs on 2bfd888ef concluded success — gh api commits/2bfd888ef/check-runs (2026-10-23)
  - Grounded 2026-10-24: Monorepo CI failed on main at f967ab68d at 22:13 UTC on 22/10/2026 — gh run list --branch main --workflow ci.yml (2026-10-22)
  - Grounded 2026-10-24: f967ab68d still produced READY production deployment dpl_7oDRQaTLgAPy6igpPfnMomp5fyGF — Vercel list_deployments for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
  - Grounded 2026-10-24: the trigger comment records GitHub silently not dispatching CI for PR #1009 on 16/08/2026 — gh api contents of ci.yml (GitHub at 2bfd888ef, 2026-10-23)
- Check: gh run list --repo CleanExpo/Unite-Group --branch main --workflow ci.yml --limit 5, then read the conclusion for the merge SHA. (watched failing: yes)
- Failure modes: CI red on main while Vercel still builds production; promoting that build ships untested code; GitHub silently skips dispatch, leaving no run at all, which reads as no failure
- Customer sees on failure: A broken page or form if a red build is promoted.
- Fix or owner: Agent fix: make the promote step require green CI on the exact SHA. Phill: approve any change to Vercel or protection settings.
- Depends on: GitHub Actions, pnpm lockfile; depended by: L09-main-branch-protection, L09-release-canary, L09-robots-build-gate

### L09-notify-alert-channel: Alert channel: notify() to Slack (P1, known, customer path)

- Lives at: apps/web/src/lib/notifications/index.ts; Slack target from user_settings, else env SLACK_WEBHOOK_URL, default channel #nexus-alerts
- Purpose: Sends operational alerts from crons and webhooks to a person.
- State: Reaches nobody. SLACK_WEBHOOK_URL is missing in production and user_settings has 0 rows, so there is no Slack target. The email digest is a stub and there is no Telegram path.
- Evidence:
  - Grounded 2026-10-24: notify() reads Slack settings from user_settings, falls back to SLACK_WEBHOOK_URL, and the email digest is a stub — Mini repo apps/web/src/lib/notifications/index.ts (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: SLACK_WEBHOOK_URL was listed missing in the production build — Vercel list_deployment_events for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (2026-10-23)
  - Grounded 2026-10-24: user_settings holds 0 rows, so none has Slack on or a webhook; dashboard_health returned 4 rows in the same session as a control — Supabase execute_sql on lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: notify is imported by 11 cron routes, the WhatsApp webhook, debate-engine.ts and linear-monitor.ts — git grep on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
- Check: The production build log must list SLACK_WEBHOOK_URL as present, then one test notify() must arrive in the channel. (watched failing: yes)
- Failure modes: Alerts are written to the audit log and sent nowhere; With crons off, most alerts never fire anyway
- Customer sees on failure: Nothing directly; problems and leads wait unseen.
- Fix or owner: Phill: create or choose the Slack webhook and add it to Vercel Production (a secret and account action).
- Depends on: L09-env-var-store, Slack workspace; depended by: L09-vercel-crons, L09-uptime-monitor, L09-new-lead-alert, L09-deploy-event-alerts

### L09-release-canary: Release canary procedure (P1, partial, not on customer path)

- Lives at: apps/web/docs/RELEASE-CANARY.md (manual procedure)
- Purpose: Four checks after each merge prove the domain did not move by itself and the live site still answers.
- State: Written 28/09/2026. None of the 9 workflows runs it, so it relies on someone running it by hand. Whether it ran for the 23/10/2026 merge was not checked.
- Evidence:
  - Grounded 2026-10-24: the doc lists four checks: a deployment exists for the merge SHA, unite-group.in is not on it, unite-group.in stays on the recorded deployment, and /api/health is 200 — Mini repo apps/web/docs/RELEASE-CANARY.md (commit 11a215496, 2026-09-28)
  - Grounded 2026-10-24: no workflow runs on deployment events; triggers are push, pull_request, issues, comments, schedule and dispatch — gh api contents of the 9 workflow files at 2bfd888ef (2026-10-23)
  - lead: the canary held the boundary for PRs #1148 and #1149 — session-handoffs canary-postmerge-result.md (2026-09-28)
- Check: Run the four checks in RELEASE-CANARY.md against the newest main merge. (watched failing: no, so not yet a control)
- Failure modes: The manual step is forgotten, so a boundary break goes unseen; The health check passes while a page or form is broken
- Customer sees on failure: Nothing until a break is live.
- Fix or owner: Agent fix: script the four checks as a read-only job with a red control.
- Depends on: L09-health-endpoint, Vercel alias API; depended by: L09-promote-to-production

### L09-release-receipt: Release-gate receipt status (nexus/release-receipt) (P1, partial, not on customer path)

- Lives at: Commit status on the PR head, posted by the release-gate attest step from the skills library; required by main protection
- Purpose: Shows an independent review passed on the exact head commit before merge.
- State: Worked on the last merge: the PR #1218 head carried a PASS by reviewer codex. The context has no app binding (app_id null), so GitHub would accept it from any poster with status rights (model knowledge, unverified).
- Evidence:
  - Grounded 2026-10-24: nexus/release-receipt was success on a3e576e6e at 04:31:12 UTC on 23/10/2026, naming a PASS by reviewer codex with review 3e03b1b0cccf — gh api commit statuses for the PR #1218 head (2026-10-23)
  - Grounded 2026-10-24: the nexus/release-receipt required context has app_id null — gh api branches/main/protection (live 2026-10-24)
  - lead: posted by pr_release_gate.py attest; skills/pr-release-gate/SKILL.md was not opened in this pass
- Check: Read the PR head statuses before merge: nexus/release-receipt must be success and name a reviewer other than the builder. (watched failing: no, so not yet a control)
- Failure modes: A receipt posted without a real review, since the context is not app-bound; A new push leaves the receipt stale and the merge waits
- Customer sees on failure: Nothing directly; a weak receipt lets an unreviewed change into the next production build.
- Fix or owner: Phill: binding the context to an app is a repository setting. Agent fix: document which tool may post the status.
- Depends on: skills-library release gate, independent reviewer lane; depended by: L09-main-branch-protection

### L09-restore-drill-and-dr-runbook: Disaster recovery runbook and restore drill for the site (P1, unknown, not on customer path)

- Lives at: Not found for apps/web; only apps/empire/docs/runbooks/disaster-recovery.md exists
- Purpose: Written steps, owners and timings to bring the site and data back after a major failure, proven by a drill.
- State: No apps/web runbook. The only DR runbook is a draft for apps/empire (Version 0.2, last updated 31/05/2026) that needs Board approval. No restore drill record was found in the files opened.
- Evidence:
  - Grounded 2026-10-24: the only DR runbook is apps/empire/docs/runbooks/disaster-recovery.md, Version 0.2 (Enhanced DRAFT), last updated 2026-05-31, Board approval required — Mini repo (last commit 2026-06-17)
  - Grounded 2026-10-24: apps/web/.claude/runbooks holds only secrets-rotation.md — find on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A real outage is handled from memory, slowly and with mistakes
- Customer sees on failure: A long outage or lost data.
- Fix or owner: Agent fix: write an apps/web DR runbook covering Vercel rollback, Supabase restore, DNS and secrets. Phill: approve it and run the restore drill.
- Depends on: L09-supabase-daily-backups, L09-rollback-path, L09-supabase-pitr; depended by: none found

### L09-sandbox-project: unite-group-sandbox Vercel project (P1, partial, customer path)

- Lives at: Vercel project prj_NigC5gA17UvX46n7YBUYSxM1vOh9, domain unite-group-sandbox.vercel.app
- Purpose: Purpose not recorded; it builds a production copy of every main commit.
- State: Built 2bfd888ef as READY production and serves it publicly: /grow answers 200 with robots index, follow and a canonical to https://unite-group.in/grow. Which env values and database it uses is unknown.
- Evidence:
  - Grounded 2026-10-24: the sandbox built 2bfd888ef as READY production deployment dpl_4XuTSfmqTJxoLzAUzQePe14pAGkm — Vercel list_deployments for prj_NigC5gA17UvX46n7YBUYSxM1vOh9 (live 2026-10-24)
  - Grounded 2026-10-24: its only domain is unite-group-sandbox.vercel.app — Vercel list_project_domains (live 2026-10-24)
  - Grounded 2026-10-24: https://unite-group-sandbox.vercel.app/grow answers 200 with robots index, follow and canonical https://unite-group.in/grow — curl (live 2026-10-24)
- Check: curl the sandbox /grow: it must not be public, or must carry noindex; then confirm which database it writes to. (watched failing: yes)
- Failure modes: A real buyer submits a form on the copy; The copy writes into the production database; Search engines index the copy despite the canonical
- Customer sees on failure: A copy of the site that may not deliver their enquiry.
- Fix or owner: Phill: decide whether the sandbox stays, then protect or retire it (account and deletion decision).
- Depends on: Vercel Git integration on main; depended by: unknown

### L09-server-error-logging: Server error logging (P1, known, not on customer path)

- Lives at: apps/web/src/lib/error-reporting.ts (captureApiError), output to Vercel runtime logs
- Purpose: Records server-side failures so someone can find and fix them.
- State: console.error only; no Sentry or other tracker. Errors land in Vercel runtime logs, which nothing watches. instrumentation.ts has no onRequestError hook.
- Evidence:
  - Grounded 2026-10-24: captureApiError and captureClientError only call console.error, with a comment saying no Sentry — Mini repo apps/web/src/lib/error-reporting.ts (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: Sentry appears only as empty NEXT_PUBLIC_SENTRY_DSN and SENTRY_DSN name slots — git grep output naming apps/web/.env.example on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: instrumentation.ts defines register() and no onRequestError — Mini repo apps/web/src/instrumentation.ts (HEAD 2bfd888ef, 2026-10-23)
- Check: Vercel get_runtime_errors for the project over the last 24 hours, read by a person or a job. (watched failing: no, so not yet a control)
- Failure modes: Errors are logged but never seen; Log retention expires before anyone looks
- Customer sees on failure: A failed request with no follow-up.
- Fix or owner: Agent fix: add onRequestError and a daily error digest to the alert channel. Phill: any paid tracker is spend.
- Depends on: L09-vercel-runtime-logs-errors; depended by: L09-client-error-capture

### L09-vercel-crons: Scheduled jobs (Vercel crons) (P1, known, customer path)

- Lives at: apps/web/vercel.json crons, 31 entries, on Vercel team unite-group
- Purpose: Runs background work: follow-up emails, social posting, health roll-ups, digests and bookkeeping.
- State: Off since about 21:00 UTC on 04/09/2026 (07:00 AEST on 05/09/2026). The live deployment's request log shows no /api/cron path. The cause and the team cron setting were not read.
- Evidence:
  - Grounded 2026-10-24: apps/web/vercel.json defines 31 crons, including drip-process every 30 minutes, social-publisher every 15 minutes and os-health-rollup hourly — Mini repo apps/web/vercel.json (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: dashboard_health, written hourly by os-health-rollup, was last written at 21:00:32 UTC on 04/09/2026 — Supabase execute_sql (live 2026-10-24)
  - Grounded 2026-10-24: request paths on the live deployment include /api/health 17 times and no /api/cron path — Vercel get_runtime_logs grouped by requestPath for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (live 2026-10-24)
- Check: SELECT max(reported_at) FROM dashboard_health is within 2 hours, and logs grouped by requestPath show /api/cron paths. (watched failing: yes)
- Failure modes: Follow-up emails, social posts and digests never run; The health tile goes stale; Turning all 31 on at once could send a backlog or add spend
- Customer sees on failure: Any follow-up that relies on a cron, such as a drip email, never arrives.
- Fix or owner: Phill: crons are off team-wide; turning any back on is a production and spend decision.
- Depends on: Vercel team cron setting, CRON_SECRET; depended by: L09-drip-process-cron, L09-founder-os-health-tile

### L09-vercel-runtime-logs-errors: Vercel runtime logs and error view (P1, known, not on customer path)

- Lives at: Vercel Observability for project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0, read via MCP get_runtime_logs and get_runtime_errors
- Purpose: Where server errors and request paths can be read after the fact.
- State: Readable. Vercel reported no runtime errors in 7 days, and the live deployment logged 273 info lines with no warnings or errors. Retention on this plan was not confirmed.
- Evidence:
  - Grounded 2026-10-24: Vercel reported no runtime errors for the project over the last 7 days — Vercel get_runtime_errors (live 2026-10-24)
  - Grounded 2026-10-24: the live deployment logged 273 info lines and no warning or error lines — Vercel get_runtime_logs grouped by level for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (live 2026-10-24)
  - Grounded 2026-10-24: a 7-day project-wide log query aborted and a 24-hour /api/health query timed out until scoped to one deployment — Vercel get_runtime_logs (live 2026-10-24)
- Check: Vercel get_runtime_errors for the project over the last 24 hours. (watched failing: no, so not yet a control)
- Failure modes: Wide queries time out, so an agent reports nothing; Text search does not match request paths, so an empty search proves nothing
- Customer sees on failure: Nothing directly; problems go unseen.
- Fix or owner: Agent fix: scope log queries to a deployment and group by path or level rather than text search.
- Depends on: Vercel plan log retention; depended by: L09-server-error-logging, L09-vercel-crons, L09-firewall-and-bot-traffic

### L09-code-and-static-asset-backup: Code and committed media copies (P2, known, not on customer path)

- Lives at: GitHub CleanExpo/Unite-Group (public) and the Mini clone; card media in apps/web/public/cards/media
- Purpose: Keeps the site's code and committed media recoverable.
- State: Code is in GitHub and on the Mini clone at 2bfd888ef. 23 card media files are tracked in git. The repository is public. Late in this pass the Mini SSD clone stopped answering reads.
- Evidence:
  - Grounded 2026-10-24: CleanExpo/Unite-Group is public, not archived, last pushed 04:32:54 UTC on 23/10/2026 — gh repo view CleanExpo/Unite-Group (live 2026-10-24)
  - Grounded 2026-10-24: the Mini clone was at HEAD 2bfd888ef with a clean tree — git status on the Mini clone (2026-10-23)
  - Grounded 2026-10-24: apps/web/public/cards/media holds 23 tracked files — git ls-files on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: reads of the Mini SSD clone failed with an interrupted system call error, so final checks used the GitHub API — ssh unite-mac-mini ls and git on the clone (live 2026-10-24)
- Check: gh repo view CleanExpo/Unite-Group shows the latest push, and git ls-files apps/web/public/cards/media counts the media. (watched failing: no, so not yet a control)
- Failure modes: A public repo exposes internal docs and variable names; Uploads stored outside git are not covered; The canonical local clone is unreadable when needed
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: repository visibility is an account decision. Agent fix: report the Mini SSD read errors to the fleet owner lane.
- Depends on: GitHub, Mini external SSD; depended by: L09-rollback-path

### L09-deploy-event-alerts: Deploy, promote and CI failure alerts (P2, unknown, not on customer path)

- Lives at: Not found in code; Vercel and GitHub notification settings not read
- Purpose: Tells someone when a build fails, a promote happens, or CI goes red on main.
- State: Unknown. No workflow reacts to deployment events and no code posts deploy events. Account notification settings were not checked.
- Evidence:
  - Grounded 2026-10-24: no workflow triggers on deployment or deployment_status events across the 9 files — gh api contents of the 9 workflow files at 2bfd888ef (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Red CI on main or a failed build goes unnoticed, as with f967ab68d on 22/10/2026
- Customer sees on failure: Nothing until a broken change is promoted.
- Fix or owner: Phill: Vercel and GitHub notification settings are account settings. Agent fix: a read-only daily digest of builds and CI results.
- Depends on: L09-notify-alert-channel; depended by: L09-promote-to-production

### L09-e2e-pre-merge-environment: End-to-end browser test job in CI (P2, partial, not on customer path)

- Lives at: .github/workflows/ci.yml e2e job (lines 636-719), gated on repo variable E2E_ENABLED, using a non-production Supabase branch via E2E_SUPABASE_* settings
- Purpose: Walks the app in a browser against a CI-local server and a test database before merge.
- State: Runs only when E2E_ENABLED is 'true' and the actor is not Dependabot. Its NEXT_PUBLIC_APP_URL, unite-hub-sandbox.vercel.app, answers 404. Whether the job ran on 2bfd888ef was not confirmed.
- Evidence:
  - Grounded 2026-10-24: the e2e job runs only if vars.E2E_ENABLED is 'true' and the actor is not dependabot, and reads E2E_SUPABASE_* settings — Mini repo .github/workflows/ci.yml lines 636-719 (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: https://unite-hub-sandbox.vercel.app answered HTTP 404 — curl -sI (live 2026-10-24)
  - Grounded 2026-10-24: Supabase branch e2e-gate, created 22/06/2026, shows MIGRATIONS_FAILED — Supabase list_branches on lksfwktwtmyznckodsau (live 2026-10-24)
- Check: gh run view on the newest main CI run: the e2e job must show as run and passed, not skipped. (watched failing: no, so not yet a control)
- Failure modes: Job skipped when E2E_ENABLED is unset, which reads as no failure; The test branch has failed migrations, so its schema differs from production; Tests point at an app URL that answers 404
- Customer sees on failure: A funnel break such as a form or login reaches the live site untested.
- Fix or owner: Agent fix: confirm the job runs on main and report the e2e-gate migration error. Phill: repo variables and Supabase branch changes are console actions that may cost money.
- Depends on: Supabase branch e2e-gate, GitHub repo variable E2E_ENABLED; depended by: L09-monorepo-ci

### L09-firewall-and-bot-traffic: Firewall and bot traffic (P2, partial, customer path)

- Lives at: Vercel firewall for project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0
- Purpose: Blocks scanners and abuse before they reach the functions and forms.
- State: No saved custom firewall configuration was found. Scanners probe /wp-admin/install.php, /.git/config and /xmlrpc.php on the live deployment. Platform default protections were not checked.
- Evidence:
  - Grounded 2026-10-24: get_firewall_config for the active version returned 404 with no saved configuration — Vercel get_firewall_config (live 2026-10-24)
  - Grounded 2026-10-24: the live deployment logged /wp-admin/install.php 6 times, /.git/config twice and /xmlrpc.php twice — Vercel get_runtime_logs grouped by requestPath (live 2026-10-24)
- Check: Vercel get_firewall_config shows the expected rules, and logs show scanner paths blocked. (watched failing: no, so not yet a control)
- Failure modes: Spam or bot floods reach /api/leads; Function cost from scanner traffic
- Customer sees on failure: Slow pages under attack; spam buries real enquiries.
- Fix or owner: Phill: firewall rules are a console setting. Agent fix: propose a rule set for scanner paths.
- Depends on: Vercel firewall features on the plan; depended by: L09-production-environment

### L09-founder-os-health-tile: Founder OS Health tile and its data (P2, known, not on customer path)

- Lives at: Supabase table dashboard_health, written only by /api/cron/os-health-rollup, read by apps/web/src/lib/command-centre/dashboard-health-supabase.ts
- Purpose: Shows Phill the health of the systems at a glance.
- State: Stale since 04/09/2026: all 4 rows were reported at 21:00:32 UTC that day. The reader turns rows older than 26 hours into stale error cards, so the tile shows errors rather than false greens.
- Evidence:
  - Grounded 2026-10-24: dashboard_health holds 4 rows, all reported at 21:00:32 UTC on 04/09/2026, while the database clock read 15:21 UTC on 23/10/2026 — Supabase execute_sql on lksfwktwtmyznckodsau (live 2026-10-24)
  - Grounded 2026-10-24: DEFAULT_STALE_HOURS is 26 and a stale row becomes an error card — apps/web/src/lib/command-centre/dashboard-health-supabase.ts via gh api (GitHub at 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: os-health-rollup is the table's only writer — Mini repo apps/web/src/app/api/cron/os-health-rollup/route.ts and git grep (HEAD 2bfd888ef, 2026-10-23)
- Check: SELECT max(reported_at) FROM dashboard_health; it should be within 2 hours. (watched failing: yes)
- Failure modes: Stale data read as current; The cron is off, so the tile never refreshes
- Customer sees on failure: Nothing directly.
- Fix or owner: Phill: crons are off team-wide; turning them back on is his decision.
- Depends on: L09-vercel-crons; depended by: Phill's daily view

### L09-ignored-build-step: Ignored build step (vercel-ignore-build.mjs) (P2, known, not on customer path)

- Lives at: scripts/vercel-ignore-build.mjs, set as ignoreCommand in apps/web/vercel.json, with inputs from scripts/lib/web-build-inputs.mjs
- Purpose: Skips Vercel builds when a push changes nothing that affects apps/web.
- State: Working. Marked fail-open: exit 0 skips, exit 1 builds. It built 2bfd888ef because all 19 changed files affect apps/web. Dependabot merges #1201, #1202, #1203 and #1211 show CANCELED, read as skips.
- Evidence:
  - Grounded 2026-10-24: the script is marked FAIL-OPEN, exits 0 to skip and 1 to build, and compares VERCEL_GIT_PREVIOUS_SHA against WEB_BUILD_INPUTS — Mini repo scripts/vercel-ignore-build.mjs (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: the ignore step chose to build because 19 of 19 changed files affect apps/web — Vercel list_deployment_events for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (2026-10-23)
  - Grounded 2026-10-24: production deployments for Dependabot merges #1201, #1202, #1203 and #1211 are CANCELED — Vercel list_deployments for prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 (live 2026-10-24)
- Check: Read the build events of the newest production deployment for the build or skip decision; a docs-only push should end CANCELED. (watched failing: no, so not yet a control)
- Failure modes: A file the site needs is missing from WEB_BUILD_INPUTS, so a real change is skipped; A skip is mistaken for a failed deploy
- Customer sees on failure: An old version of the site after a fix was merged.
- Fix or owner: Agent fix: add a test that every file apps/web imports from outside apps/web is listed in WEB_BUILD_INPUTS.
- Depends on: scripts/lib/web-build-inputs.mjs, VERCEL_GIT_PREVIOUS_SHA; depended by: L09-vercel-production-build-on-merge

### L09-log-drains: Log drains (P2, partial, not on customer path)

- Lives at: Vercel team team_KMZACI5rIltoCRhAtGCXlxUf drains
- Purpose: Keeps logs beyond Vercel's retention and can feed alerting.
- State: None listed. The empty list could not be checked against a known drain, so it is weak evidence.
- Evidence:
  - Grounded 2026-10-24: list_drains returned an empty list — Vercel list_drains (live 2026-10-24)
- Check: Vercel list_drains for the team, compared against a known drain once one exists. (watched failing: no, so not yet a control)
- Failure modes: Logs expire before an incident is investigated
- Customer sees on failure: Nothing directly; slower fixes.
- Fix or owner: Phill: a drain to a paid store is spend and an account setting.
- Depends on: Vercel plan; depended by: L09-server-error-logging

### L09-nexus-heartbeat: Nexus heartbeat GitHub workflow (P2, known, not on customer path)

- Lives at: .github/workflows/nexus-heartbeat.yml, cron 0 19 * * * (05:00 AEST)
- Purpose: Daily repo readiness and docs checks, posted to a pinned GitHub issue.
- State: Running: scheduled runs succeeded each day from 17/10 to 22/10/2026. It checks the repo and docs, not the live website.
- Evidence:
  - Grounded 2026-10-24: scheduled runs succeeded each day from 17/10 to 22/10/2026 — gh run list --workflow nexus-heartbeat.yml (live 2026-10-24)
  - Grounded 2026-10-24: it runs verify:readiness, verify:docs-watch, verify:docs-review and founder-queue.mjs, then posts a pinned issue — Mini repo .github/workflows/nexus-heartbeat.yml (HEAD 2bfd888ef, 2026-10-23)
- Check: gh run list --repo CleanExpo/Unite-Group --workflow nexus-heartbeat.yml --limit 3 shows success for the last day. (watched failing: no, so not yet a control)
- Failure modes: A green heartbeat is read as site health when it never touches the site
- Customer sees on failure: Nothing directly.
- Fix or owner: Agent fix: add a live /api/health step with a red control, or label it repo-only.
- Depends on: GitHub Actions; depended by: none found

### L09-preview-deployments: Preview and per-deployment URLs (P2, known, not on customer path)

- Lives at: Vercel project prj_IfUuJNLjXTE8VXqEGwLAleIGhiA0 deployment URLs and the git-main alias
- Purpose: Lets changes be checked on a real build before promote, hidden from the public.
- State: Deployment URLs and the git-main alias answer 302 to Vercel login, so they are private. unite-group.vercel.app is public and serves /grow with 200. No custom environments exist.
- Evidence:
  - Grounded 2026-10-24: unite-group-1tgmwxx7y-unite-group.vercel.app, unite-group-git-main-unite-group.vercel.app and unite-group-unite-group.vercel.app answer 302 to vercel.com/sso-api — curl -sI (live 2026-10-24)
  - Grounded 2026-10-24: https://unite-group.vercel.app/grow answers 200 without login — curl -sI (live 2026-10-24)
  - Grounded 2026-10-24: the project has no custom environments, with an account limit of 1 — Vercel list_project_custom_environments (live 2026-10-24)
- Check: curl -sI on a deployment URL must return 302 to vercel.com/sso-api. (watched failing: no, so not yet a control)
- Failure modes: Protection is removed, so unfinished work is public; unite-group.vercel.app serves a public duplicate of the site
- Customer sees on failure: Unfinished pages, or a duplicate site in search results.
- Fix or owner: Phill: deployment protection and domains are console settings.
- Depends on: Vercel deployment protection; depended by: L09-release-canary

### L09-production-node-runtime: Node.js version for builds and functions (P2, known, not on customer path)

- Lives at: engines >=24.14.1 <25 in package.json and apps/web/package.json; Vercel project setting 22.x
- Purpose: Pins the runtime the site is built and served on, matching CI.
- State: Builds use Node 24.x because engines overrides the project setting of 22.x; the build log warns about the mismatch. CI also runs Node 24.
- Evidence:
  - Grounded 2026-10-24: the build warned that engines >=24.14.1 <25 overrides the project's Node 22.x setting and used 24.x — Vercel list_deployment_events for dpl_E6hvhkwNGADKgQ4fMfLzKTdT91NU (2026-10-23)
  - Grounded 2026-10-24: engines >=24.14.1 <25 and packageManager pnpm@9.15.0 — Mini repo package.json and apps/web/package.json (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: CI sets NODE_VERSION 24 — Mini repo .github/workflows/ci.yml (HEAD 2bfd888ef, 2026-10-23)
- Check: Read the Node version line in the newest production build log; it must sit inside the engines range. (watched failing: no, so not yet a control)
- Failure modes: The engines pin is removed, so builds fall back to Node 22, unlike CI
- Customer sees on failure: Usually nothing; at worst a build that fails or behaves unlike CI.
- Fix or owner: Phill: set the Vercel project Node version to 24.x (console setting).
- Depends on: Vercel project settings; depended by: L09-vercel-production-build-on-merge

### L09-railway-commit-status: Railway deploy status on main commits (P2, partial, not on customer path)

- Lives at: Railway service autopilot-runner (unite-autopilot-runner), posting deployments and statuses to CleanExpo/Unite-Group
- Purpose: A separate service deploys from this repo and reports on its commits; it is not the website.
- State: Its deploy for 2bfd888ef failed at 15:05:47 UTC on 23/10/2026, so the combined commit status reads failure although all 20 CI check runs passed. The service itself was not inspected.
- Evidence:
  - Grounded 2026-10-24: combined status for 2bfd888ef is failure from the autopilot-runner deploy at 15:05:47 UTC on 23/10/2026, while Vercel posted success for unite-group and unite-group-sandbox — gh api commits/2bfd888ef/status (2026-10-23)
  - Grounded 2026-10-24: railway-app[bot] created an autopilot-runner production deployment for 2bfd888ef at 04:32:57 UTC — gh api repos/CleanExpo/Unite-Group/deployments (2026-10-23)
- Check: gh api repos/CleanExpo/Unite-Group/commits/<sha>/status, read per context rather than the combined state. (watched failing: yes)
- Failure modes: A check reading the combined status calls a good website release failed; A real Railway failure is ignored as noise
- Customer sees on failure: Nothing on the website.
- Fix or owner: Phill: the Railway service and its repo link are account settings. Agent fix: read-only diagnosis from Railway logs.
- Depends on: Railway account; depended by: any release check that reads combined status

### L09-robots-build-gate: Release gate for robots and noindex (P2, unknown, customer path)

- Lives at: Not found; robots.txt is a static file at apps/web/public/robots.txt
- Purpose: Fails a release if robots rules or a noindex would hide the site from search.
- State: No gate found in package.json scripts, workflows or next.config.mjs. No X-Robots-Tag or noindex is set in next.config.mjs, proxy.ts, layout.tsx or vercel.json.
- Evidence:
  - Grounded 2026-10-24: robots.txt is a static file at apps/web/public/robots.txt — git ls-files on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: no robots check in package.json, scripts, workflows or next.config.mjs; a pathspec control matched next.config.mjs — git grep on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
  - Grounded 2026-10-24: no X-Robots-Tag or noindex in next.config.mjs, proxy.ts, layout.tsx or vercel.json — git grep on the Mini clone (HEAD 2bfd888ef, 2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A blocking robots rule or noindex reaches production and the site drops out of search
- Customer sees on failure: Buyers cannot find the site in search.
- Fix or owner: Agent fix: a CI step that reads robots.txt and the home page headers from the build and fails on noindex or Disallow: /.
- Depends on: L09-monorepo-ci; depended by: Layer 02 search visibility

### L09-supabase-pitr: Point-in-time recovery add-on (P2, unknown, not on customer path)

- Lives at: Supabase add-ons for project lksfwktwtmyznckodsau
- Purpose: Restores the database to a chosen moment, not just the last daily backup.
- State: Unknown. Supabase docs list PITR as an add-on; whether it is on for this project was not read.
- Evidence:
  - Grounded 2026-10-24: Point-in-Time Recovery is offered as an add-on — WebFetch https://supabase.com/docs/guides/platform/backups (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Up to a day of enquiries is lost between daily backups
- Customer sees on failure: An enquiry they sent is gone after a restore.
- Fix or owner: Phill: enabling PITR is spend and an account setting.
- Depends on: Supabase Pro subscription; depended by: L09-restore-drill-and-dr-runbook

## Pieces that should exist but were not found

- External uptime monitor: Without it an outage is found by a buyer, not by us. (looked: git grep for 11 monitor vendors on the Mini clone (control: playwright matched); trigger blocks of all 9 workflows at 2bfd888ef. Not searched: vendor consoles, Mini launchd jobs, Hermes agents.)
- New-lead alert: A buyer's enquiry needs a reply within hours, so someone must be told it arrived. (looked: apps/web/src/app/api/leads/route.ts at 2bfd888ef (control: 16 insert or from( lines). Not searched: database triggers, Supabase webhooks, outside agents.)
- Post-promote smoke check: A health 200 does not prove pages and forms work after a release. (looked: Trigger blocks of the 9 workflows at 2bfd888ef; apps/web/docs/RELEASE-CANARY.md. Not listed: Vercel deployment checks.)
- Deploy, promote and CI-failure alerts: Red CI on main and failed builds must reach a person before a promote. (looked: Workflow triggers at 2bfd888ef. Not read: Vercel and GitHub notification settings.)
- Supabase backup list and PITR status: Backups count only if they exist and can be restored. (looked: Supabase get_organization (pro plan) and the Supabase backups docs page. Not read: the project's Backups page and add-ons (dashboard only).)
- Site DR runbook and restore drill: A major outage needs written steps, owners and a timed drill. (looked: Runbook folders on the Mini clone: only an apps/empire draft, a legacy copy under docs/legacy and apps/web secrets-rotation.md.)
- Robots and noindex release gate: A preview-only block reaching production removes the site from search. (looked: git grep over package.json, scripts, workflows, next.config.mjs, proxy.ts, layout.tsx and vercel.json on the Mini clone (control matched next.config.mjs).)
- Who promoted unite-group.in on 23/10/2026: Every production change needs a named actor for audit and rollback. (looked: Vercel get_alias and list_promote_aliases show the change but no actor. Not read: the Vercel audit log.)
- Current autoAssignCustomDomains value: If it is back on, every merge goes live untested. (looked: Inferred off from the 14-minute gap on 23/10/2026. Vercel get_project was not called because it returns env values.)
- Vercel log retention: It decides how far back an incident can be investigated. (looked: Not read; plan details were not opened.)
- Sandbox project env and database: A public copy that writes to production, or loses enquiries, puts buyers at risk. (looked: Vercel list_deployments and list_project_domains for prj_NigC5gA17UvX46n7YBUYSxM1vOh9; curl of /grow. Env not read, by rule.)
- Domain auto-renew and registrant account: A lapsed domain takes the storefront offline. (looked: whois only; the registrar account was not opened.)
- Why the crons stopped and the team cron setting: Turning them back on safely needs the cause and the switch. (looked: dashboard_health and runtime logs confirm the stop. lead: memory vercel-team-crons-stopped-2026-09-05.md says Phill chose on 03/10/2026 to keep them off; no primary source opened.)
- Client website hosting pipeline: A customer who buys a website needs a defined place to build, host, watch and back it up. (looked: Deploy statuses on commit 2bfd888ef; deployments for two Vercel projects. Not read: the Vercel team's full project list or any client repos.)
- Whether the CI e2e job runs: A skipped e2e job reads as no failure. (looked: .github/workflows/ci.yml lines 636-719. Not read: the E2E_ENABLED repo variable or the e2e job result on 2bfd888ef.)

## Not looked at by this pass

- Vercel get_project and env APIs (they return env values), so autoAssignCustomDomains and the cron toggle were not read directly
- Supabase dashboard Backups page and PITR add-on status
- Vercel and GitHub notification settings, and the Vercel audit log
- Vercel Speed Insights, Web Analytics and plan log retention
- Supabase advisors (security and performance)
- apps/web/.claude/runbooks/secrets-rotation.md body and api/webhooks/stripe/route.ts body
- Railway autopilot-runner service, config and logs
- Mini launchd jobs and Hermes agents that might probe the site
- Vercel preview env scopes and the sandbox project's env
- The E2E_ENABLED repo variable and which Supabase branch the e2e job uses
- Vercel deployment checks configuration
- Domain registrar account and auto-renew
- The Vercel team's full project list, so any client-site projects are unseen

## Sources opened

- Mini clone /Volumes/Mini Mini 2T Storage/code/Unite-Group at 2bfd888ef: apps/web/vercel.json, scripts/vercel-ignore-build.mjs, .github/workflows/ci.yml and nexus-heartbeat.yml, apps/web/src/app/api/health/route.ts
- Mini clone: apps/web/src/lib/error-reporting.ts, apps/web/src/app/global-error.tsx, apps/web/scripts/validate-env.mjs, apps/web/src/instrumentation.ts, apps/web/src/lib/notifications/index.ts
- Mini clone: apps/web/src/app/api/cron/os-health-rollup/route.ts, apps/web/docs/RELEASE-CANARY.md, apps/web/scripts/deploy.sh, root CLAUDE.md, apps/web/CLAUDE.md, package.json files, apps/empire DR runbook
- GitHub API at 2bfd888ef: trigger blocks of all 9 workflows, apps/web/src/app/api/leads/route.ts, apps/web/src/lib/command-centre/dashboard-health-supabase.ts, code search for dashboard_health
- GitHub: main branch protection and rulesets, PR #1218 statuses, check runs and combined status for 2bfd888ef, repo deployments, gh run list for ci.yml and nexus-heartbeat.yml, gh repo view
- Vercel MCP: list_deployments (two projects), get_alias, list_deployment_aliases, list_promote_aliases, list_deployment_events, get_runtime_errors, get_runtime_logs, list_drains, list_project_custom_environments
- Vercel MCP: list_project_domains, get_firewall_config
- Supabase MCP: get_project, get_organization, list_branches, read-only execute_sql on dashboard_health and user_settings
- Live checks: curl on unite-group.in, www, /api/health, deployment and git-main aliases, unite-group.vercel.app, unite-group-sandbox.vercel.app, unite-hub-sandbox.vercel.app; dig; whois; openssl s_client
- WebFetch https://supabase.com/docs/guides/platform/backups
- Leads only: session-handoffs/reviews/20260927-control-plane captures, memory notes on merge guards and the cron stop, skills/library/connections.md
