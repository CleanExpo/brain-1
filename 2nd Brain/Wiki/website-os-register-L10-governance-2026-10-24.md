---
type: wiki
updated: 2026-10-24
---

# Website OS Piece Register, layer 10: Governance (2026-10-24)

Part of [[website-os-piece-register-2026-10-24]] under the [[website-operating-system-charter-2026-10-24]] (the website module of [[nexus-os]]). Written by the register workflow on 2026-10-24 from the research pages and a read-only probe of the Unite-Group home (repo HEAD seen: 2bfd888ef). Each piece carries the charter's seven fields. A blank field on a known or partial piece is a DEFECT line. An unknown piece on a customer path blocks any claim that the site is ready.

Counts: 45 pieces; known 4, partial 32, unknown 9; unknown on a customer path 9.

## Pieces

### L10-client-repo-release-gate: The release-gate receipt rule installed on each client-site repository, status bound to one poster (HIGH, unknown, customer path)

- Lives at: Nowhere
- Purpose: Without it a client site has no independent review before go-live.
- State: Unknown on 24/10/2026. Not installed anywhere but our own repositories. where_looked: register L10-release-gate-hook (partial, lead: gh api merges bypass it), L10-release-receipt-status-context, J2 step 21 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 21 says 'The release gate on customer-site repositories, and a receipt status that only one poster can set' and proposes L10-client-repo-release-gate; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 21] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client change merged without review; Receipt status set by a stranger
- Customer sees on failure: An unreviewed change on their site.
- Fix or owner: Agent: the installer per repository; Phill: approve the repository setting.
- Depends on: L10-release-gate-hook, L10-independent-review-lane, L09-client-site-repo-ci-and-required-checks; depended by: L08-website-update-delivery
- Note: added by the completeness critic

### L10-client-site-ownership-terms: Who owns client site code, media and data after handover, and the exit terms (HIGH, unknown, customer path)

- Lives at: Nowhere; the Terms page describes a single-operator platform
- Purpose: An ownership dispute is the most expensive failure a website seller can have.
- State: Unknown on 24/10/2026. Listed under L10 unknowns and carried by no entry. where_looked: register L10 unknowns 'Ownership of client site code, media and data after handover', L08-website-delivery-handover, L01-grow-contract-terms (unknown).
- Evidence:
  - Grounded 2026-10-24: L10 unknowns list holds 'Ownership of client site code, media and data after handover' with where_looked 'charter, register L08-website-delivery-handover and L08-offboarding-data-return' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L10-governance.json unknowns (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Client believes they own code we reuse; We hold the domain in our account
- Customer sees on failure: Loses their site when they leave.
- Fix or owner: Phill: decide and have it read legally (legal). Agent: write it into the terms and the handover pack.
- Depends on: L01-grow-contract-terms, L10-legal-tax-and-merchant-authority; depended by: L08-handover-pack, L08-offboarding-data-return
- Note: added by the completeness critic

### L10-done-contract-website-update: Done contract template for a website update job (URLs, approved change, before and after captures, live check, approval bound to SHA) (HIGH, unknown, customer path)

- Lives at: Nowhere; .claude/done on the Mini holds only the Wave 1 contract
- Purpose: The charter's 'Done' for purchase 2.
- State: Unknown on 24/10/2026. No template. where_looked: register L10-done-contract-website-build (unknown), L10-done-contract-mini-home (known), J2 step 16 gap.
- Evidence:
  - Grounded 2026-10-24: J2 gap at step 16 says 'A Done contract template for a website update' and proposes L10-done-contract-website-update; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J2-customer-buys-website-update.json gaps[step 16] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Update called done with no locked criteria
- Customer sees on failure: Told it is done when nothing proved it.
- Fix or owner: Agent: the template; the criteria lock before building.
- Depends on: L10-done-gate, L10-done-contract-website-build; depended by: L08-update-request-ticket, L08-update-completion-report
- Note: added by the completeness critic

### L10-sow-approval-card: One approval card per drafted SOW with fees, milestones, yes or no, and an age alert (HIGH, unknown, customer path)

- Lives at: Nowhere; FOUNDER-QUEUE.md holds decisions but no per-SOW card
- Purpose: Phill's yes on fees is the gate before a contract leaves; it needs one place and an age alarm.
- State: Unknown on 24/10/2026. No card. where_looked: register L10-founder-queue (known), L10-one-change-path (partial), J1 step 9 gap.
- Evidence:
  - Grounded 2026-10-24: J1 gap at step 9 says 'A single approval card for the SOW and fees, with an age alert' and proposes L10-sow-approval-card; no register entry carries that id — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/journeys/J1-customer-buys-new-website.json gaps[step 9] and python3 -I cross-check of the 474 entry ids in /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L01 to L11 (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: SOW waits weeks with no alert; SOW sent without Phill's yes
- Customer sees on failure: A quote that takes weeks, or one Phill did not approve.
- Fix or owner: Agent: build the card; Phill: answer each (money).
- Depends on: L10-founder-queue, L08-sow-templates-website-and-update; depended by: L08-contract-signature, L08-deposit-payment-link
- Note: added by the completeness critic

### L10-test-payment-and-refund-authority: Who may make a test purchase on a live link, and who may refund it (HIGH, unknown, customer path)

- Lives at: Nowhere; both card links are live mode only
- Purpose: Walking the paid path needs real money or test-mode links; nobody has authority to do either today.
- State: Unknown on 24/10/2026. No rule. where_looked: register L10-spend-authority (partial), L06-checkout-declined-card (unknown), L07-stripe-card-payment-links (check: proposed founder test purchase); J3 step 11 gap.
- Evidence:
  - Grounded 2026-10-24: register L07-stripe-card-payment-links check reads 'NONE. Proposed: one founder-made test purchase per tier' and L06 unknowns 'No test-mode links exist to walk them safely; live mode only' — /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L07-back-end-connections.json and /private/tmp/claude-501/-Users-phillmcgurk/39363907-4bb6-4d83-9db9-bef094bda20b/scratchpad/website-os/register/L06-funnel.json (written 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Agent spends real money without authority; Test charge never refunded
- Customer sees on failure: Not customer-facing directly; a wrong charge if a test goes astray.
- Fix or owner: Phill: rule it (money); prefer test-mode links so no real charge is needed.
- Depends on: L10-spend-authority, L01-card-checkout-merchant-carsi; depended by: L06-stripe-test-mode-walkthrough, L07-stripe-card-payment-links
- Note: added by the completeness critic

### L10-advertised-equals-shipped: Advertised equals shipped (P0, partial, customer path)

- Lives at: Wiki/nexus-doctrine.md 4.12; Wiki/nexus-os.md backend standard; charter sections 0 and 5; Wiki/customer-capability-inventory-2026-10-23.md.
- Purpose: Nothing is sold or shown as available until it runs end to end; unbuilt items show as coming.
- State: 24/10/2026: the rule is stated in four places; the inventory records /grow selling items that are not built, and no check stops a page offering an unbuilt product.
- Evidence:
  - Grounded 2026-10-24: 'Advertise only what has shipped and works.' — Wiki/nexus-doctrine.md 4.12 (updated 2026-10-23)
  - Grounded 2026-10-24: 'If a step is unknown, the purchase is not offered yet; it is shown as coming.' — Wiki/website-operating-system-charter-2026-10-24.md section 0 (updated 2026-10-24)
  - Grounded 2026-10-24: the inventory records that /grow sells items that are not built — Wiki/customer-capability-inventory-2026-10-23.md (updated 2026-10-24)
  - Grounded 2026-10-24: the payment-to-fulfilment handover is status unknown — register/L07-back-end-connections.json entry L07-stripe-payment-to-fulfilment-handover (2026-10-24)
  - lead: a paid card order lands nowhere because the webhook stores raw events only — /Users/phillmcgurk/session-handoffs/MORNING-2026-10-24.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A customer pays for something we cannot deliver; A paid order is not picked up; A page promises a feature still in build
- Customer sees on failure: They pay and then wait with nothing happening, or get less than the page promised.
- Fix or owner: agent: mark unbuilt /grow items as coming on a branch and add a check that each offer maps to a shipped register piece; Phill: merge, and pause any live payment link that sells an unbuilt item.
- Depends on: L10-claims-and-publish-gate, L07-stripe-payment-to-fulfilment-handover; depended by: L06-grow-ctas, L06-stripe-card-checkouts, L06-card-order-record-and-webhook

### L10-automode-classifier-policy: Auto mode classifier policy text (P0, partial, customer path)

- Lives at: autoMode block in MacBook ~/.claude/settings.json and in Mini ~/.claude/settings.json.
- Purpose: Tells the auto mode classifier which risky actions are pre-approved, so it does not stop an agent for them.
- State: 24/10/2026: the MacBook text pre-approves merge, production deploy and migrations from 03/10/2026; the Mini text pre-approves pi-ops green-checks-only merges; both predate the 24/10 charter that keeps merge and production with Phill.
- Evidence:
  - Grounded 2026-10-24: the MacBook text begins 'Merge and deploy approved by Phill 03/10/2026' and covers gh pr merge, production.yml, vercel promote and prisma migrate deploy — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: the Mini text says pi-ops invocations including green-checks-only PR merges 'are founder-pre-approved' — Mini ~/.claude/settings.json via perm_scan.py (2026-10-23)
  - Grounded 2026-10-24: 'Classifier refusal = stop and report to Phill' — /Users/phillmcgurk/session-handoffs/LANE-CLAIMS.md (2026-10-23)
  - Grounded 2026-10-24: the charter keeps merge and production with Phill — Wiki/website-operating-system-charter-2026-10-24.md line 85 (updated 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The classifier lets an agent merge or deploy where the newer charter reserves it for Phill; The text and the charter drift further apart with each ruling
- Customer sees on failure: A live-site change Phill did not see first.
- Fix or owner: Phill: confirm or withdraw the 03/10 merge and deploy approval, because only he can change his own pre-approval; agent: then edit both texts to match.
- Depends on: L10-phill-only-steps-register; depended by: L10-merge-authority, L10-production-deploy-authority

### L10-client-account-access-custody: Custody of client account access (P0, unknown, customer path)

- Lives at: Not found. Adjacent: register L08-client-access-grants (unknown), L07-credentials-vault (partial), ~/.claude/AGENTS.md rule 2.
- Purpose: Says how a client grants us access to their domain registrar, hosting, Google and payment accounts, where that access is held, and how it is handed back.
- State: 24/10/2026: no rule found; our own credentials are recorded by location only, and nothing covers client logins.
- Evidence:
  - Grounded 2026-10-24: L08-client-access-grants is status unknown — register/L08-client-management.json (2026-10-24)
  - Grounded 2026-10-24: L07-credentials-vault is status partial — register/L07-back-end-connections.json (2026-10-24)
  - Grounded 2026-10-24: secrets stay outside transcripts and source — ~/.claude/CLAUDE.md evidence and safety (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A client password shared in email or chat; Access never removed after the job; We cannot reach a client console when their site breaks
- Customer sees on failure: Delays waiting for logins, or a security worry when access is held loosely.
- Fix or owner: Phill: choose how client access is granted and held (delegated user access, never shared passwords), because accounts and secrets are his.
- Depends on: L10-secrets-accounts-consoles-authority; depended by: L10-client-site-go-live-authority, L08-client-access-grants

### L10-client-site-go-live-authority: Go-live authority for a client's site (P0, unknown, customer path)

- Lives at: Not found. Adjacent: constitution Class 3 (production deployment); Ladder rung 7 SHIP_AUTHORISED and rung 9 acceptance in repo .claude/rules/ground-truth-standard.md.
- Purpose: Says who says yes to putting a client's site live on their domain: the client, Phill, or both, and in what order.
- State: 24/10/2026: no rule found for client sites; for our own site, production is Class 3 and Phill's.
- Evidence:
  - Grounded 2026-10-24: rung 7 SHIP_AUTHORISED is a founder Class 3 action — repo@2bfd888ef:.claude/rules/ground-truth-standard.md (date not shown)
  - Grounded 2026-10-24: the system sells new websites and updates, and nothing is worked out after the sale — Wiki/website-operating-system-charter-2026-10-24.md section 0 (updated 2026-10-24)
  - Grounded 2026-10-24: the charter, Wiki/nexus-os.md, repo CLAUDE.md and the L08 register name no go-live owner for client sites — those files, read in this pass (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A client site launches before the client agrees; A launch waits on Phill for a step the client owns; A DNS change on the client's domain is made on nobody's decision
- Customer sees on failure: Their site launched early, late, or not at all on their domain.
- Fix or owner: Phill: decide the go-live rule for client sites (client sign-off first, then his production yes), because production is his.
- Depends on: L10-production-deploy-authority, L10-client-approval-rights, L10-client-account-access-custody; depended by: L08-website-delivery-handover, L08-client-journey-runbook

### L10-done-contract-website-build: Done contract for the website build (P0, unknown, customer path)

- Lives at: Not found. Expected under the build worktree's .claude/done/, per charter section 6.
- Purpose: Locks the website's finish line (pages, funnel steps, connections, targets) before building, so done means the register's checks pass on the exact commit.
- State: 24/10/2026: only two contracts exist at the Mini home (w_e98f58b16de8 about the home, w_e66cd74fc0ce a draft about consolidation); none covers the landing page or client sites; layer 5 also lists it as unknown.
- Evidence:
  - Grounded 2026-10-24: 'the Done contract for the build is the checks' — Wiki/website-operating-system-charter-2026-10-24.md section 6 (updated 2026-10-24)
  - Grounded 2026-10-24: .claude/done holds w_e98f58b16de8 (LOCKED, home runnable) and w_e66cd74fc0ce (DRAFT, consolidation, not mapped) — Mini Unite-Group home .claude/done (2026-10-23)
  - Grounded 2026-10-24: L05-landing-done-contract is status unknown — register/L05-front-end.json (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The site is called ready with no locked criteria; Criteria are written after the build to fit what was built
- Customer sees on failure: A site handed over as finished with funnel steps or connections never proven.
- Fix or owner: agent: write and lock a Done contract for the landing-page build under /spm in a worktree, criteria taken from this register; Phill: approve the criteria where they set what is sold.
- Depends on: L10-done-gate, L10-register-self-audit; depended by: L05-landing-done-contract, L08-client-journey-runbook

### L10-gate-parity-build-home: Gate parity where the build runs (P0, partial, customer path)

- Lives at: The Mini build home (/Volumes/Mini Mini 2T Storage/code/Unite-Group) versus the MacBook; ~/.claude/bootstrap.sh is the installer.
- Purpose: Makes sure the gates that govern the build are the reviewed versions and are installed on the machine where the build actually runs.
- State: 24/10/2026 (settings and git status compared by hand): the machines run different gate sets. Mini: no secrets gate, no claim verifier, an untracked Done hook, edited release gate and donectl. MacBook: no Done hook. Neither runs the phone gate.
- Evidence:
  - Grounded 2026-10-24: Mini ~/.claude main e1a079d8 is 6 ahead and 26 behind origin/main with 61 dirty entries, including modified pr_release_gate.py and donectl.py — git status in the Mini ~/.claude (2026-10-24)
  - Grounded 2026-10-24: hooks and settings.json are not synced; enforcement must ship as an installer wired by bootstrap.sh — ~/.claude/AGENTS.md (date not shown)
  - Grounded 2026-10-24: bootstrap.sh installs neither cloud_secrets_gate nor done_mutation_gate — ~/.claude/bootstrap.sh (2026-10-23)
  - Grounded 2026-10-24: 06_keep_working.py, a forcing Stop hook, is registered on both machines, cites founder authorisation of 15/10/2026 and is untracked on the Mini — settings files, its header and Mini git status (2026-10-15)
  - Grounded 2026-10-24: the Mini Unite-Group home is claimed by one session and others must use worktrees — /Users/phillmcgurk/session-handoffs/LANE-CLAIMS.md (2026-10-23)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A gate believed live is missing on the Mini; Unreviewed local edits change what a gate allows; A fix merged to the library never reaches the Mini
- Customer sees on failure: Nothing directly; changes to their site are checked by weaker gates than the rules promise.
- Fix or owner: Phill: approve which gate set is canonical and its install on the Mini, because installs are his step 7; agent: put the Mini's local edits on a branch for review first.
- Depends on: ~/.claude/bootstrap.sh, skills library origin/main; depended by: L10-release-gate-hook, L10-done-gate, L10-secrets-gate, L10-supabase-write-gate, L10-decision-rights-matrix, L10-evidence-rules

### L10-github-branch-protection: GitHub branch protection on Unite-Group main (P0, known, customer path)

- Lives at: GitHub CleanExpo/Unite-Group, branch main, classic protection (no rulesets).
- Purpose: The server-side gate: only changes that pass the required checks reach main, which feeds the unite-group.in production build.
- State: 24/10/2026: protected; 10 required contexts including nexus/release-receipt and gitleaks; admins included; no force push or deletion; linear history; no required human review; no rulesets.
- Evidence:
  - Grounded 2026-10-24: protected true, enforcement everyone, 10 required contexts, tip 2bfd888ef371 — gh api repos/CleanExpo/Unite-Group/branches/main (2026-10-24)
  - Grounded 2026-10-24: required_pull_request_reviews null, enforce_admins true, allow_force_pushes false, allow_deletions false, required_linear_history true, required_conversation_resolution false — gh api repos/CleanExpo/Unite-Group/branches/main/protection (2026-10-24)
  - Grounded 2026-10-24: the rulesets read returned an empty list — gh api repos/CleanExpo/Unite-Group/rules/branches/main (2026-10-24)
- Check: gh api repos/CleanExpo/Unite-Group/branches/main/protection, compared with the 10 expected contexts and the flags above. (watched failing: no, so not yet a control)
- Failure modes: No human approval is required, so Phill-only merge is not enforced by GitHub; Doctrine jobs (Australian English, Gate line) run but do not block; A required context posted by any source passes
- Customer sees on failure: A change on unite-group.in that skipped a review Phill expected.
- Fix or owner: Phill: decide whether main should require a human approval and the doctrine jobs, because branch protection is an admin setting and decides merge authority.
- Depends on: GitHub repository admin settings; depended by: L10-merge-authority, L10-release-receipt-status-context, L10-ug-autonomy-001-auto-merge, L07-vercel-production-deployment

### L10-merge-authority: Merge authority for Unite-Group main (P0, partial, customer path)

- Lives at: Conflicting records: charter line 85 and Wiki/nexus-os.md step 7 (Phill only) versus the autoMode text and allow rule Bash(gh pr merge *) in MacBook ~/.claude/settings.json, and the Mini autoMode text.
- Purpose: Decides who may merge a change to main, which is what ships to unite-group.in and to every customer-facing flow.
- State: 24/10/2026: in conflict. The 24/10 charter and Nexus OS keep merge with Phill; the 03/10 MacBook text and the Mini pi-ops text pre-approve agent merges after green checks; GitHub requires no human approval.
- Evidence:
  - Grounded 2026-10-24: 'Merge, production, spend, secrets and accounts stay with Phill.' — Wiki/website-operating-system-charter-2026-10-24.md line 85 (updated 2026-10-24)
  - Grounded 2026-10-24: autoMode text reads 'Merge and deploy approved by Phill 03/10/2026' and lets the agent run gh pr merge on RestoreAssist, CARSI and Unite-Group after green checks, a passed review and a receipt — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: the Mini text says pi-ops invocations including green-checks-only PR merges 'are founder-pre-approved' — Mini ~/.claude/settings.json via perm_scan.py (2026-10-23)
  - Grounded 2026-10-24: required_pull_request_reviews is null on main — gh api repos/CleanExpo/Unite-Group/branches/main/protection (2026-10-24)
  - Grounded 2026-10-24: 'Default: human merge only.' — ~/.claude/CLAUDE.md release section (2026-10-23)
  - lead: a 06/10 note records merge authority granted to agents — memory note founder-granted-merge-authority-2026-10-06.md (2026-10-06)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An agent merges under the 03/10 text while Phill expects to approve under the 24/10 charter; Phill is asked to merge what the older text let an agent merge, causing double handling; GitHub cannot stop either case because it requires no approval
- Customer sees on failure: A change on unite-group.in that Phill never approved, or a fix that sits unmerged while each side waits for the other.
- Fix or owner: Phill: rule which record governs merges on Unite-Group (24/10 charter: Phill only; 03/10 autoMode: agent after green checks and review), because merge authority is his; agent then retires the losing text.
- Depends on: L10-phill-only-steps-register, L10-github-branch-protection, L10-release-gate-hook; depended by: L10-production-deploy-authority, L07-vercel-production-deployment, L05-landing-done-contract
- CONTESTED by the refuters on 2026-10-24: Verdict: partly refuted. Confirmed: the charter keeps merge with Phill, the allow rule and the 03/10 autoMode text are live on this MacBook, and GitHub requires no human review on main. Wrong: the 03/10 text does not let an agent merge "after green checks" alone. It also requires a PASSED independent non-builder review bound to the head and a pr-release-gate receipt, and the hook enforces both. Understated: there are three governing texts, not two.
Grounded 2026-10-24: /Users/phillmcgurk/.claude/settings.json on "Phill’s MacBook Pro" has "Bash(gh pr merge *)" in permissions.allow (line 223) with defaultMode "auto". autoMode.allow[2] (line 966) reads "Merge and deploy approved by Phill 03/10/2026 (chosen in-session: 'Let me merge PRs', 'Let me deploy production', 'Keep the reviewer'): on CleanExpo/RestoreAssist, CARSI and Unite-Group the agent may merge a PR (gh pr merge) once every GitHu

### L10-permission-allow-rules: Permission allow, ask and deny lists (P0, known, customer path)

- Lives at: MacBook ~/.claude/settings.json (allow 226) and settings.local.json (allow 266); Mini ~/.claude/settings.json (allow 9).
- Purpose: Decides which commands run with no prompt; the last line between an agent and a production, money or secrets action where no hook exists.
- State: 24/10/2026: the MacBook pre-allows release, production, database and broad shell commands (git *, git config *, python3 *, node *, rm *, crontab *, gh api *); ask covers gh api write methods and supabase db push; the Mini allows git push.
- Evidence:
  - Grounded 2026-10-24: settings.json allow includes Bash(gh api *), Bash(gh pr merge *), Bash(vercel deploy:*), Bash(vercel promote *) and Bash(psql:*) — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: settings.local.json allow (266) includes Bash(git *), Bash(git config *), Bash(python3 *), Bash(node *), Bash(rm *) and Bash(crontab *) — MacBook ~/.claude/settings.local.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: ask includes gh api -X and --method DELETE, PATCH, POST and PUT, and supabase db push — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: the Mini allow list has 9 entries including Bash(git push:*) — Mini ~/.claude/settings.json via perm_scan.py (2026-10-23)
- Check: python3 -I perm_scan.py <claude dir> (scratchpad l10-tools), compared with an approved list. (watched failing: no, so not yet a control)
- Failure modes: git config * lets an agent repoint core.hooksPath and skip the pre-push hook; python3 * lets any script edit settings or hooks; Production commands run with no prompt
- Customer sees on failure: A change to their live site or data with no stop for approval.
- Fix or owner: Phill: approve a trimmed allow list (production, database, git config and statuses POST moved to ask), because permission changes are his.
- Depends on: L10-phill-only-steps-register; depended by: L10-production-deploy-authority, L10-release-gate-hook, L10-supabase-write-gate, L10-release-receipt-status-context

### L10-phill-only-steps-register: Phill-only steps, listed once (P0, partial, customer path)

- Lives at: Not one file. Versions sit in the charter line 85, Wiki/nexus-os.md crew table and step 7, ~/.claude/CLAUDE.md, decision_rights_matrix.py, ~/.claude/communication-contract.md section 5 and repo CLAUDE.md hard rules.
- Purpose: Names every step only Phill may take (money, secrets, accounts and consoles, merge, production, deletions) so an agent stops at the right place and no customer order waits on an unnamed decision.
- State: 24/10/2026: the charter asks for one list; at least six documents each hold a different version (the charter names accounts, the injected matrix names destructive actions instead, the communication contract is a draft). No ratified single list exists.
- Evidence:
  - Grounded 2026-10-24: layer 10 must list Phill's steps (money, secrets, accounts, merge, production) once, and 'Merge, production, spend, secrets and accounts stay with Phill.' — Wiki/website-operating-system-charter-2026-10-24.md lines 55 and 85 (updated 2026-10-24)
  - Grounded 2026-10-24: Phill 'Sets the goals, approves merges, money and secrets' and the change path ends 'Step 7 stays with Phill.' — Wiki/nexus-os.md lines 41 and 52 (updated 2026-10-24)
  - Grounded 2026-10-24: the injected text reads 'merge, production, spend, secrets and destructive actions stay Phill-only' — hooks/discipline/decision_rights_matrix.py on the MacBook and the Mini (date not shown)
  - Grounded 2026-10-24: the contract holding a 'Never without Phill' list is marked 'Status: DRAFT, assembled 02/09/2026. Not yet ratified by Phill' — ~/.claude/communication-contract.md (2026-09-02)
  - lead: the overnight mandate makes the MORNING page the one report for items that need Phill — memory note nexus-os-overnight-mandate-2026-10-24.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Two lists disagree and an agent follows the looser one; A Phill step missing from every list is done by an agent; Phill is asked for a step that is not his, delaying a customer order
- Customer sees on failure: A delay while a decision waits on Phill without anyone naming it, or a change to their site or payment made without the approval it needed.
- Fix or owner: Phill: ratify one list (agent drafts it in the wiki and links the others to it), because it defines his own authority and only he can set it.
- Depends on: L10-waterline-authority-classes, L10-decision-rights-matrix; depended by: L10-merge-authority, L10-production-deploy-authority, L10-spend-authority, L10-secrets-accounts-consoles-authority, L10-founder-queue, L10-phone-approval-gate

### L10-production-deploy-authority: Production deploy and production change authority (P0, partial, customer path)

- Lives at: Constitution Class 3 (repo EPIC-000); charter line 85; MacBook ~/.claude/settings.json allow rules for vercel deploy, promote, rollback, redeploy, env add and rm, prisma migrate deploy and psql.
- Purpose: Decides who may put a build live, change production settings or write the production database for unite-group.in and client sites.
- State: 24/10/2026: the rules say Phill only; the MacBook pre-allows the production commands with no deploy gate registered, and its 03/10 text lets an agent deploy after green checks. No record says which wins.
- Evidence:
  - Grounded 2026-10-24: allow rules include Bash(vercel deploy:*), Bash(vercel promote *), Bash(vercel rollback *), Bash(vercel env add:*), Bash(psql:*) and Bash(prisma migrate deploy *) — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: the MacBook Bash PreToolUse hooks are the release gate, the cloud secrets gate and pixel-agents; none is a deploy gate — MacBook ~/.claude/settings.json hooks block (date not shown)
  - Grounded 2026-10-24: the 03/10 text lets the agent deploy production (production.yml, vercel promote) and run prisma migrate deploy once the rollback path is written and the live site checked after — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: production deployment or mutation is Class 3 and needs Phill's explicit authority for the exact action — repo@2bfd888ef:docs/constitution/EPIC-000-nexus-engineering-constitution.md lines 263-283 (date not shown)
  - Grounded 2026-10-24: production database changes go only through a merged approved branch, never autonomously — repo@2bfd888ef:CLAUDE.md hard rules (date not shown)
  - lead: Vercel autoAssignCustomDomains is false, so a merge builds a staged production deployment and promote makes it live; not re-checked — memory note unite-group-merge-and-prod-guards-2026-09-27.md (2026-09-27)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An agent promotes or rolls back production under the 03/10 text without a same-day yes; Production env vars changed by vercel env add or rm with no prompt; A migration applied to the production database outside a merged branch
- Customer sees on failure: The live site changes, breaks or loses data without warning; a paid order may fail to record.
- Fix or owner: Phill: rule whether the 03/10 deploy approval still stands, and if not approve moving these commands from allow to ask, because production and permission changes are his.
- Depends on: L10-merge-authority, L10-waterline-authority-classes, L10-permission-allow-rules, L10-automode-classifier-policy; depended by: L07-vercel-production-deployment, L07-vercel-production-env-store, L10-emergency-rollback-authority, L10-client-site-go-live-authority

### L10-release-gate-hook: PR release gate hook (P0, partial, customer path)

- Lives at: pr_release_gate.py from ~/.claude/skills/pr-release-gate, a Bash PreToolUse hook on the MacBook and the Mini; global pre-push hook ~/.config/git/hooks/pre-push on both.
- Purpose: Blocks push, PR create, ready and merge unless a receipt for the exact head exists, and blocks unsafe git shapes.
- State: 24/10/2026: registered on both machines; the MacBook copy is tracked and clean; the Mini copy has uncommitted local edits; it blocked this session's own multiline command; its parser does not recognise a full-path git binary.
- Evidence:
  - Grounded 2026-10-24: the hook blocked this session's multiline python3 command with 'PR release gate BLOCKED: multiline Git/PR commands are forbidden' — this session's Bash call on the MacBook (2026-10-24)
  - Grounded 2026-10-24: RELEASE_ACTIONS holds create, ready and merge (line 126); git_subcommand looks up tokens.index of the bare word git (lines 290-298) — MacBook pr_release_gate.py, sha256 62082ee4 (date not shown)
  - Grounded 2026-10-24: the Mini copy is modified and uncommitted, sha256 0b699e02 — git status and shasum in the Mini ~/.claude (2026-10-24)
  - Grounded 2026-10-24: ~/.config/git/hooks/pre-push exists and core.hooksPath is set globally on both machines — ls and git config --global on each machine (2026-10-24)
  - lead: the red team found that gh api merges and a full-path git push get past the gate — /Users/phillmcgurk/session-handoffs/MORNING-2026-10-24.md (2026-10-24)
- Check: The hook itself refuses a release command without a receipt; seen refusing on the MacBook on 24/10/2026. (watched failing: yes)
- Failure modes: A merge through gh api is not seen as a merge; /usr/bin/git push is not parsed as git; The Mini runs unreviewed gate code; git config can repoint core.hooksPath and skip the pre-push hook
- Customer sees on failure: An unchecked change reaching the live site.
- Fix or owner: agent: fix the parser for full-path git and gh api merges on a branch with a red control and an independent review; Phill: merge and approve installing the fixed gate on both machines.
- Depends on: L10-gate-parity-build-home, L10-permission-allow-rules; depended by: L10-release-receipt-status-context, L10-merge-authority

### L10-release-receipt-status-context: nexus/release-receipt required status (P0, partial, customer path)

- Lives at: GitHub required context on CleanExpo/Unite-Group main; posted by the pr-release-gate publish and attest step in ~/.claude/skills/pr-release-gate.
- Purpose: Proves on GitHub that local checks and an independent review passed on the exact head before a merge.
- State: 24/10/2026: required, but with app_id null, so GitHub accepts it from any poster; the MacBook pre-allows POST to commit statuses, so a hand-posted status could satisfy it (inferred, not tested).
- Evidence:
  - Grounded 2026-10-24: 'nexus/release-receipt' is a required context with app_id null — gh api repos/CleanExpo/Unite-Group/branches/main (2026-10-24)
  - Grounded 2026-10-24: allow rules include Bash(gh api -X POST repos/CleanExpo/*/statuses/*) and the --method variant — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: the skill publishes and attests the receipt status after the gate passes — ~/.claude/skills/pr-release-gate/SKILL.md (2026-10-16)
- Check: gh api repos/CleanExpo/Unite-Group/branches/main shows the context and its app_id; nothing checks who posted a given status. (watched failing: no, so not yet a control)
- Failure modes: A hand-posted status passes without a real receipt; A receipt for an older head is reused; The receipt cannot be posted, so every merge stalls
- Customer sees on failure: An unreviewed change on the live site, or a fix delayed because no receipt can be posted.
- Fix or owner: Phill: pin nexus/release-receipt to the app that posts it in branch protection, because only an admin can change it; agent: move the statuses POST rule to ask on his yes.
- Depends on: L10-release-gate-hook, L10-independent-review-lane, L10-permission-allow-rules; depended by: L10-github-branch-protection, L10-merge-authority

### L10-claims-and-publish-gate: Claims gate before publishing (P1, partial, customer path)

- Lives at: ~/.claude/hooks/PreToolUse/standards_claim_egress_gate.py (both machines, MCP publish tools); claim-verifier skill; repo ci.yml Australian-English guard; register L04-claim-verifier-gate and L01-claims-ledger.
- Purpose: Stops copy going out with a claim that has no source, the wrong spelling or a banned tactic.
- State: 24/10/2026: the egress gate covers MCP publish tools only, so site copy merged through git is not checked by it; the claims ledger is unknown in layer 1; the Australian-English job is not a required check.
- Evidence:
  - Grounded 2026-10-24: standards_claim_egress_gate.py is registered with a publish-tool MCP matcher on both machines — MacBook and Mini ~/.claude/settings.json (Mini file 2026-10-23)
  - Grounded 2026-10-24: L01-claims-ledger is unknown and L04-claim-verifier-gate is partial — register/L01-business-truth.json and register/L04-content.json (2026-10-24)
  - Grounded 2026-10-24: the Australian-English guard runs in ci.yml and is not among the 10 required contexts — repo@2bfd888ef:.github/workflows/ci.yml and gh api repos/CleanExpo/Unite-Group/branches/main (2026-10-24)
  - Grounded 2026-10-24: the claim-verifier skill is listed as the cite-or-cut gate for finished copy — this session's skill list (2026-10-24)
- Check: standards_claim_egress_gate.py on MCP publish tools only; no check covers copy merged through git. (watched failing: no, so not yet a control)
- Failure modes: An unsourced claim ships in page copy through a normal merge; US spelling reaches the live site; A claim drifts from its source after publishing
- Customer sees on failure: A claim on the page that is not true or cannot be backed up.
- Fix or owner: agent: wire the claim verifier into the landing-page build as a CI job on a branch; Phill: merge and decide whether it becomes required.
- Depends on: L01-claims-ledger, L01-claims-standard; depended by: L10-advertised-equals-shipped, L10-rights-and-consent, L04-claim-verifier-gate

### L10-client-approval-rights: Client approval rights (P1, partial, customer path)

- Lives at: register L08-design-approval and L03-approved-design-baseline; repo .claude/rules/ground-truth-standard.md Ladder rung 9 (client or founder acceptance).
- Purpose: Says what the client approves (design, content, go-live), who on their side may approve, and how that approval is tied to an exact build.
- State: 24/10/2026: design approval is known in layer 8; the rule that an approval binds to an exact commit, and who approves content and go-live, is not written in one place.
- Evidence:
  - Grounded 2026-10-24: L08-design-approval is status known and L03-approved-design-baseline is partial — register/L08-client-management.json and register/L03-design.json (2026-10-24)
  - Grounded 2026-10-24: Ladder rung 9 is client or founder acceptance testing — repo@2bfd888ef:.claude/rules/ground-truth-standard.md (date not shown)
  - Grounded 2026-10-24: each page must meet measured targets 'that Phill approved' — Wiki/website-operating-system-charter-2026-10-24.md section 3 (updated 2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The wrong person on the client side approves; An approval for one build is applied to a later one; A site goes live before the client signs off
- Customer sees on failure: A site that is not what they approved, or a launch they did not agree to.
- Fix or owner: agent: write the approval rule (named approver, exact build, recorded in the client record) into the layer 8 runbook; Phill: none.
- Depends on: L08-design-approval, L10-client-site-go-live-authority; depended by: L08-website-delivery-handover, L08-client-journey-runbook

### L10-done-contract-mini-home: Done contract in force at the Mini build home (P1, known, customer path)

- Lives at: Mini /Volumes/Mini Mini 2T Storage/code/Unite-Group/.claude/done/ (ACTIVE.json maps main to w_e98f58b16de8).
- Purpose: Should bind work at the build home to locked criteria; today it governs whether the home clone is current and runnable, not the website.
- State: 24/10/2026: LOCKED on 23/10/2026 at baseline 03d534ea; criterion evidence UNPROVEN, verification NOT_RUN, delivery NOT_STARTED; HEAD has moved to 2bfd888ef; because it is LOCKED, preflight allows any write on main there.
- Evidence:
  - Grounded 2026-10-24: donectl status returned contract_status LOCKED, work_id w_e98f58b16de8, criterion_evidence UNPROVEN, verification_status NOT_RUN, reason 'HEAD moved since lock and no verification is recorded' — Mini donectl.py status in the Unite-Group home (observed 2026-10-23T15:18:23Z)
  - Grounded 2026-10-24: the goal begins 'Unite-Group home on the Mini SSD is current and runnable', criteria c1-main-is-origin-main to c5-web-unit-tests-node24, locked 2026-10-23T13:22:06Z — Mini .claude/done contract w_e98f58b16de8 (2026-10-23)
  - Grounded 2026-10-24: ACTIVE.json maps main@/Volumes/Mini Mini 2T Storage/code/Unite-Group/.git to w_e98f58b16de8; ACTIVE.json and work/ are gitignored — Mini .claude/done (date not shown)
- Check: python3 donectl.py status, run read-only in the Mini Unite-Group home. (watched failing: yes)
- Failure modes: A locked contract about the home lets unrelated product writes pass the preflight; The contract is never verified, so nothing at the home can be called done; Work done on main in the shared clone instead of a worktree
- Customer sees on failure: Nothing directly; landing-page work done under this contract has no website criteria behind it.
- Fix or owner: agent: verify or close w_e98f58b16de8 and start website work under its own contract in a worktree; Phill: none.
- Depends on: L10-done-gate, L10-one-owner-per-branch; depended by: L10-done-contract-website-build

### L10-done-gate: Done gate (rule, donectl and the write-blocking hook) (P1, partial, customer path)

- Lives at: ~/.claude/rules/done-gate.md and ~/.claude/skills/done-harness/scripts/donectl.py on both machines; done_mutation_gate.py registered on the Mini only.
- Purpose: Only lets work be called done on the exact commit a locked contract was verified on, and blocks project writes without a contract.
- State: 24/10/2026: the rule file is on both machines; the write-blocking hook runs only on the Mini, untracked, and its own header says it is a proposal not installed; the Mini donectl has local edits; selftest was not run in this pass.
- Evidence:
  - Grounded 2026-10-24: done_mutation_gate.py is registered on Write|Edit|NotebookEdit|Bash in the Mini settings and absent from the MacBook settings (count 0) — MacBook and Mini ~/.claude/settings.json (Mini file 2026-10-23)
  - Grounded 2026-10-24: its header reads 'PROPOSAL (20/10/2026...) - NOT INSTALLED' and it sits in an untracked folder ('?? skills/done-harness/install/') — Mini ~/.claude git status and file header (date not shown)
  - Grounded 2026-10-24: the Mini donectl.py is modified and uncommitted (sha256 59149d10); preflight returns ALLOW 'locked contract in force for this identity' once a contract is LOCKED — Mini donectl.py near line 724 (date not shown)
  - Grounded 2026-10-24: every session must run donectl selftest — ~/.claude/rules/done-gate.md on the MacBook (2026-10-23) and the Mini (2026-10-22)
  - Grounded 2026-10-24: the harness line calls the Done gate 'live' — Wiki/nexus-os.md line 28 (updated 2026-10-24)
- Check: donectl.py selftest; not run in this pass because the brief forbids provoking failures, so enforcement is unproven here. (watched failing: no, so not yet a control)
- Failure modes: MacBook sessions can write project files with no contract check; Any locked contract allows any write on its branch, whatever its goal; Unreviewed local edits change gate behaviour on the Mini
- Customer sees on failure: Work called done that was never verified on the commit that went live.
- Fix or owner: Phill: approve one reviewed done_mutation_gate install for both machines, because its own header asks for his go; agent: put the Mini edits on a branch for review.
- Depends on: L10-gate-parity-build-home, L10-evidence-rules; depended by: L10-done-contract-mini-home, L10-done-contract-website-build, L10-one-change-path

### L10-emergency-rollback-authority: Who may roll back production in an incident (P1, unknown, customer path)

- Lives at: Not found. Adjacent text only: MacBook allow rule Bash(vercel rollback *), the 03/10 autoMode condition on a written rollback path, and the UG-AUTONOMY-001 tested-rollback rule.
- Purpose: When unite-group.in or a client site breaks at night, says who may roll it back without waiting, and who is told.
- State: 24/10/2026: no record names who decides an emergency rollback; the command is pre-allowed on the MacBook, so an agent could run it with no rule saying whether it should.
- Evidence:
  - Grounded 2026-10-24: Bash(vercel rollback *) is in the allow list — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: irreversible work without tested rollback stays founder-gated — ~/.claude/CLAUDE.md UG-AUTONOMY-001 paragraph (2026-10-23)
  - Grounded 2026-10-24: the charter, Wiki/nexus-os.md, repo CLAUDE.md, FOUNDER-QUEUE.md and LANE-CLAIMS.md name no rollback decision owner — those files, read in this pass (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The site stays broken waiting for Phill; An agent rolls back and loses a fix or a data change; Nobody is told a rollback happened
- Customer sees on failure: A broken page or checkout for longer than needed, or an older version of their site with recent changes gone.
- Fix or owner: Phill: decide whether an agent may roll back production unprompted when a live check fails, because a rollback changes production (Class 3).
- Depends on: L10-production-deploy-authority, layer 09 rollback runbook; depended by: layer 09 monitoring and alerts, L08-client-journey-runbook

### L10-evidence-rules: Evidence rules (classes, unproven labels, green means GitHub) (P1, partial, customer path)

- Lives at: ~/.claude/rules/done-gate.md (classes O, A, D, I, L); ~/.claude/CLAUDE.md (a failed read never looks empty; green means GitHub on the exact SHA); repo .claude/rules/fabel-evidence-standard.md (VERIFIED, INFERENCE, UNCONFIRMED).
- Purpose: Decides what counts as proof, so nothing unproven is called done on a customer's site.
- State: 24/10/2026: two tag schemes are in force with no mapping between them; a Stop hook blocks a narrative-only done on both machines; the claim verifier runs on the MacBook only.
- Evidence:
  - Grounded 2026-10-24: evidence classes are O, A, D, I and L, and memory or model knowledge stays L until re-checked — ~/.claude/rules/done-gate.md (2026-10-23)
  - Grounded 2026-10-24: the repo standard tags claims VERIFIED, INFERENCE or UNCONFIRMED — repo@2bfd888ef:.claude/rules/fabel-evidence-standard.md (date not shown)
  - Grounded 2026-10-24: 'green' means GitHub's checks on the exact pushed SHA; a local run is 'local checks pass' — ~/.claude/CLAUDE.md evidence and safety (2026-10-23)
  - Grounded 2026-10-24: 04_evidence_gate.py is a registered Stop hook on both machines and 05_claim_verifier.py on the MacBook only — MacBook and Mini ~/.claude/settings.json (Mini file 2026-10-23)
- Check: hooks/Stop/04_evidence_gate.py blocks a done reply that used no tools; it does not check the claim itself. (watched failing: no, so not yet a control)
- Failure modes: A claim tagged VERIFIED under one scheme is only L under the other; A local test run is reported as green; Mini sessions' claims are not checked by the claim verifier
- Customer sees on failure: A feature described as working that does not work on their site.
- Fix or owner: agent: write a one-line mapping between the two schemes into the repo standard on a branch; Phill: merge.
- Depends on: L10-gate-parity-build-home; depended by: L10-grounded-line-and-ladder, L10-done-gate, L10-register-self-audit

### L10-founder-queue: Founder queue (Phill's open decisions) (P1, known, customer path)

- Lives at: repo FOUNDER-QUEUE.md; ages computed by repo scripts/founder-queue.mjs.
- Purpose: One place where every decision only Phill can make waits, with its age, so nothing customer-facing stalls silently.
- State: 24/10/2026: 11 open rows (F1 to F7, P9, F9, F10, F11) and 2 resolved (F8, D19); integrity OK; oldest F2 at 110 days; open rows include F7, the Stripe item; file last changed 05/10/2026.
- Evidence:
  - Grounded 2026-10-24: founder-queue.mjs returned openCount 11, resolvedCount 2, oldest F2 at ageDays 110, malformed [] — node scripts/founder-queue.mjs in a MacBook worktree whose FOUNDER-QUEUE.md matches origin/main (2026-10-24)
  - Grounded 2026-10-24: open rows are F1 to F7, P9, F9, F10 and F11; F8 and D19 are resolved — repo@2bfd888ef:FOUNDER-QUEUE.md (2026-10-05)
  - Grounded 2026-10-24: sessions append and surface rows and never decide or delete them; age comes from the script — repo@2bfd888ef:FOUNDER-QUEUE.md rules (2026-10-05)
- Check: node scripts/founder-queue.mjs (prints the open count, ages and integrity). (watched failing: no, so not yet a control)
- Failure modes: A decision ages unseen (F2 at 110 days); A Phill-only step is never queued; A session edits or deletes a row
- Customer sees on failure: A feature they need stays blocked behind a decision nobody raised.
- Fix or owner: Phill: clear or re-date F2 and the other open rows, because they are his decisions; agent: add tonight's console steps as rows.
- Depends on: L10-phill-only-steps-register; depended by: L07-stripe-card-payment-links, L10-secrets-accounts-consoles-authority

### L10-generation-brief-lock: Generation brief lock (P1, partial, customer path)

- Lives at: Branch feat/generation-brief-gate, commit 8d190c92 (per Wiki/nexus-os.md); installed on neither machine.
- Purpose: Stops any image, film or music generation running without an approved, wiki-grounded brief and a cost check.
- State: 24/10/2026: built and tested (39 tests, red control proven) but not enabled; paid generation tools are callable in this session with nothing in front of them.
- Evidence:
  - Grounded 2026-10-24: 'Generation brief lock: built 24/10, not enabled.' and the log records 39 tests, a red control, branch feat/generation-brief-gate, commit 8d190c92 — Wiki/nexus-os.md lines 26 and 87 (updated 2026-10-24)
  - Grounded 2026-10-24: 'no generation runs without an approved, wiki-grounded brief' — Wiki/nexus-os.md line 81 (updated 2026-10-24)
  - Grounded 2026-10-24: Artlist generate_image and generate_video are listed as callable — this session's deferred tool list (2026-10-24)
- Check: Its own 39 tests on the branch; not run in this pass. (watched failing: no, so not yet a control)
- Failure modes: A generation runs with no brief and comes out off-story; Generation spend is not tied to a job
- Customer sees on failure: Off-brand or generic media on their site, and a slower delivery while it is redone.
- Fix or owner: Phill: say yes to merging and installing the lock, because Nexus OS step 7 keeps installs with him; agent: complete its independent review and Done gate first.
- Depends on: L10-independent-review-lane, L10-done-gate; depended by: L10-spend-authority, layer 03 design media, layer 04 content media

### L10-grounded-line-and-ladder: Grounded line, the 12-rung Ladder and the Gate line (P1, partial, customer path)

- Lives at: repo .claude/rules/ground-truth-standard.md; Linear UNI-2517; repo ci.yml job 'Commit-message convention (Linear ref + Gate line)'.
- Purpose: Ties every claim to a dated source and every change to a rung, so a customer-facing change shows how far it has been proven.
- State: 24/10/2026: the standard is written; the Gate-line job runs in CI but is not a required check, so a commit without it can still merge; this register's ISO-dated Grounded line differs from the repo's DD/MM/YYYY form.
- Evidence:
  - Grounded 2026-10-24: the repo form is 'Grounded <DD/MM/YYYY>: <fact> — <source>' with an exit code; of 12 rungs, rung 7 SHIP_AUTHORISED is a founder Class 3 action — repo@2bfd888ef:.claude/rules/ground-truth-standard.md (date not shown)
  - Grounded 2026-10-24: ci.yml defines 'Commit-message convention (Linear ref + Gate line)', which is not among the 10 required contexts — repo@2bfd888ef:.github/workflows/ci.yml and gh api repos/CleanExpo/Unite-Group/branches/main (2026-10-24)
  - Grounded 2026-10-24: UNI-2517 'P0 — Definition of Complete and pre-PR verification contract' is Done — Linear get_issue UNI-2517 (updated 2026-09-05)
- Check: CI job 'Commit-message convention (Linear ref + Gate line)'; it runs but does not block a merge. (watched failing: no, so not yet a control)
- Failure modes: A change merges without a Gate line; Two Grounded formats confuse a parser or reviewer; A rung is claimed without its evidence
- Customer sees on failure: Nothing directly; a change can reach their site with weaker proof than the standard asks.
- Fix or owner: Phill: decide whether the Gate-line job becomes a required check, because changing branch protection is an admin step.
- Depends on: L10-evidence-rules, L10-github-branch-protection; depended by: L10-register-self-audit

### L10-independent-review-lane: Independent review lane (P1, partial, customer path)

- Lives at: lane_registry.py in ~/.claude/skills; repo CLAUDE.md reviewer ruling; Wiki/nexus-os.md crew table.
- Purpose: A different model reviews each change at its exact commit before release, so the builder never marks its own work.
- State: 24/10/2026: the registry marks cursor, codex and minimax live, but that is static data, not a probe; the repo says Cursor audits until the Codex token is valid; live sign-in of either was not checked.
- Evidence:
  - Grounded 2026-10-24: lane_registry.py --list shows cursor, codex and minimax as owned_subscription 'live', deepseek registered but not routed, gemini free, openrouter metered — MacBook ~/.claude lane registry (date not shown)
  - Grounded 2026-10-24: 'Cursor is the auditor' until the Codex token is valid (ruling 24/09) — repo@2bfd888ef:CLAUDE.md (date not shown)
  - Grounded 2026-10-24: reviewers are Cursor and Codex, 'never the builder's own model' — Wiki/nexus-os.md line 38 (updated 2026-10-24)
  - lead: the Board note lists the Cursor lane as an unverified risk — 2nd Brain Outcomes/2026-10-24-board-nexus-os-charter.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A review lane is out of quota or signed out, so releases stall; The builder's own model reviews its work; A review is bound to an older commit
- Customer sees on failure: A delay before a fix reaches their site, or a defect a fresh reviewer would have caught.
- Fix or owner: agent: add a live sign-in probe per lane to the registry; Phill: renew any lane whose subscription or token lapsed, because accounts and money are his.
- Depends on: review lane subscriptions (Cursor, Codex); depended by: L10-release-receipt-status-context, L10-ug-autonomy-001-auto-merge, L10-generation-brief-lock

### L10-knowledge-home-authority: Where the register's knowledge lives (P1, partial, not on customer path)

- Lives at: 2nd Brain vault at /Users/phillmcgurk/2nd Brain/2nd Brain (a CleanExpo/brain-1 checkout); repo CLAUDE.md lists brain-1 as frozen pending deletion.
- Purpose: Gives the register a home every session can read, and settles whether that home is kept.
- State: 24/10/2026: the charter puts knowledge in this wiki; the repo calls the vault's repo frozen pending deletion, with a written exception for local vault writes; the conflict is flagged for Phill (question 13); doctrine pages are untracked.
- Evidence:
  - Grounded 2026-10-24: 'The register lives where every session can read it: this wiki for knowledge, the repo for checks.' — Wiki/website-operating-system-charter-2026-10-24.md line 73 (updated 2026-10-24)
  - Grounded 2026-10-24: brain-1 is frozen pending deletion per repo CLAUDE.md, a local vault write exception sits at its lines 160-178, and the tension is 'FLAGGED for founder confirmation' — Wiki/unite-group-nexus-ground-truth-2026-10-23.md item 18 (2026-10-24)
  - Grounded 2026-10-24: the ground truth page records nexus-doctrine.md and Wiki/unite-cards/ as untracked in the vault — Wiki/unite-group-nexus-ground-truth-2026-10-23.md line 349 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: The vault repo is deleted under the freeze runbook and the register goes with it; Untracked pages never reach other machines
- Customer sees on failure: Nothing directly; lost knowledge makes the next site slower and less consistent.
- Fix or owner: Phill: confirm brain-1 stays the wiki home (ground truth question 13), because keeping or deleting a repo is his decision.
- Depends on: CleanExpo/brain-1 repository; depended by: L10-register-self-audit, every layer of the register

### L10-legal-tax-and-merchant-authority: Legal, tax and merchant decisions (P1, partial, customer path)

- Lives at: Constitution Class 3 (legal or financial commitment); register entries L01-card-checkout-merchant-carsi, L01-gst-status-card-merchant, L01-card-order-terms, L01-grow-contract-terms, L08-contract-signature.
- Purpose: Keeps order terms, contract wording, GST position and which company takes the money as Phill's decisions, each recorded once.
- State: 24/10/2026: the card Stripe links charging under CARSI Pty Ltd is settled by Phill; the card merchant's GST status, the card order terms, the Grow contract terms and contract signature are unknown in the register.
- Evidence:
  - Grounded 2026-10-24: the card checkout merchant entry is status known and records the CARSI Pty Ltd arrangement as settled — register/L01-business-truth.json entry L01-card-checkout-merchant-carsi (2026-10-24)
  - Grounded 2026-10-24: L01-gst-status-card-merchant, L01-card-order-terms and L01-grow-contract-terms are status unknown — register/L01-business-truth.json (2026-10-24)
  - Grounded 2026-10-24: L08-contract-signature is status unknown — register/L08-client-management.json (2026-10-24)
  - Grounded 2026-10-24: a legal or financial commitment is Class 3 and needs Phill's explicit authority — repo@2bfd888ef:docs/constitution/EPIC-000-nexus-engineering-constitution.md lines 263-283 (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A customer buys under terms nobody approved; GST shown or charged wrongly; A contract accepted by an agent
- Customer sees on failure: Unclear terms, a wrong tax line on the receipt, or no contract when they expect one.
- Fix or owner: Phill: approve the card order terms, the website contract wording and the card merchant GST position, because they are legal and financial commitments.
- Depends on: L10-waterline-authority-classes, L01-legal-entity-site-seller; depended by: L06-order-terms-at-purchase, L08-contract-signature, L08-client-terms

### L10-one-change-path: One change path (/spm to Phill's yes) (P1, partial, customer path)

- Lives at: Wiki/nexus-os.md 'How a change gets into the OS'; Wiki/nexus-doctrine.md 5.14; 2nd Brain CLAUDE.md hard rule 1 (never skip the grill); repo keeper-gate skill.
- Purpose: Every change to a customer-facing site follows one path: finding, moves-ahead map, branch, tests with a red control, independent review, Done gate, Phill's yes.
- State: 24/10/2026: the path is written; no tool enforces the order; the card-order backend pitch is a draft with no grill yet.
- Evidence:
  - Grounded 2026-10-24: seven steps end with 'Phill's yes to merge or install' and 'Step 7 stays with Phill.' — Wiki/nexus-os.md lines 43-52 (updated 2026-10-24)
  - Grounded 2026-10-24: '/spm is the one pathway.' — Wiki/nexus-doctrine.md 5.14 (updated 2026-10-23)
  - Grounded 2026-10-24: Pitches/01-card-order-backend.md is a draft and Grills/ has no matching grill (last file 19-owner-led-groups.md) — 2nd Brain Pitches and Grills folders (2026-10-24)
  - Grounded 2026-10-24: keeper-gate runs six gates before any PR through npm run verify:pr-candidate — repo@2bfd888ef:.claude/skills/keeper-gate/SKILL.md (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Code written before the grill or spec; A step skipped under time pressure; Step 7 bypassed through pre-approval text
- Customer sees on failure: Rework and delays when a change built without a spec misses what they bought.
- Fix or owner: agent: grill the card-order pitch before any code, and record each step's evidence in the PR body; Phill: step 7 only.
- Depends on: L10-done-gate, L10-independent-review-lane, L10-merge-authority; depended by: L08-client-journey-runbook, L10-register-self-audit

### L10-register-self-audit: Register self-audit check (P1, partial, customer path)

- Lives at: scratchpad website-os/website-os-register-audit.py (not yet in the repo).
- Purpose: Lists every piece with a blank field and every unknown on a customer path; must run before any release.
- State: 24/10/2026: written in the scratchpad, not in the repo or CI; it reads a combined register with a 'layers' key; run on this layer alone (wrapped) it fails on the unknowns that sit on customer paths.
- Evidence:
  - Grounded 2026-10-24: 'a check that lists every piece with a blank field runs before any release' and checks live in 'the repo' — Wiki/website-operating-system-charter-2026-10-24.md lines 72-73 (updated 2026-10-24)
  - Grounded 2026-10-24: the script exits 1 on a defect or an unknown on a path, and 2 when the register holds no layers — scratchpad website-os/website-os-register-audit.py (2026-10-24)
  - Grounded 2026-10-24: run on this layer wrapped as layers, it printed 'pieces=40 layers=1 blank_field_defects=0 unknown_on_customer_path=4' and 'AUDIT FAIL: the site cannot be called ready', exit 1 — website-os-register-audit.py on l10-tools/l10-wrapped.json (2026-10-24)
- Check: python3 -I website-os-register-audit.py <combined register json> (watched failing: yes)
- Failure modes: The scratchpad is lost on restart, taking the check with it; It is not wired into CI, so a release does not run it; A single-layer file reads as 'no layers'
- Customer sees on failure: A site called ready while a piece on their path is still unknown.
- Fix or owner: agent: move the script and the register into the repo with a CI job on a branch; Phill: merge.
- Depends on: the eleven layer register files; depended by: L10-done-contract-website-build, every release of unite-group.in

### L10-repo-deny-rules: Unite-Group repo deny rules (P1, partial, customer path)

- Lives at: repo .claude/settings.json (UNI-2921, PR #1165, 05/10/2026); apps/web/.claude/settings.json (template).
- Purpose: Blocks paid, destructive and sending tools (Vercel, Supabase, Railway, GitHub, Gmail send, Slack, Artlist generate) for any session run inside the repo.
- State: 24/10/2026: 209 deny rules, no Bash denies, no hooks, no allow rules; patterns use capitalised server names that may not match lower-case plugin tool names; apps/web carries a starter template with its own hooks.
- Evidence:
  - Grounded 2026-10-24: 209 deny rules, no Bash entries, no hooks, no allow rules, with patterns such as mcp__*Vercel__buy_* — repo@2bfd888ef:.claude/settings.json (2026-10-05)
  - Grounded 2026-10-24: this session's Vercel tools are named like mcp__plugin_vercel_vercel__buy_domain, in lower case — this session's deferred tool list (2026-10-24)
  - Grounded 2026-10-24: apps/web/.claude/settings.json is a 'Node.js Foundation Starter' template with its own hooks — repo@2bfd888ef:apps/web/.claude/settings.json (date not shown)
  - model knowledge, unverified: Claude Code permission patterns match case-sensitively, so mcp__*Vercel__buy_* would not block the lower-case tool name.
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A capitalised pattern misses a lower-case tool name, so a purchase or send is not blocked; Bash routes (vercel, psql, stripe) are not denied at all; The apps/web template hooks behave differently from the root rules
- Customer sees on failure: Nothing directly; an unblocked paid or sending action can hit their domain, inbox or bill.
- Fix or owner: agent: test each deny pattern against the live tool names in a scratch session and add lower-case forms on a branch; Phill: merge, because it changes permissions.
- Depends on: L10-permission-allow-rules; depended by: L10-spend-authority, L10-production-deploy-authority
- Note: critic: Move the line out of evidence[] into state as an open question; status stays partial on the remaining Grounded lines.

### L10-rights-and-consent: Rights, consent and AI labels (P1, partial, customer path)

- Lives at: Chapter 13 draft v0.1 (via the ground truth page); charter section 3 (labels); register L01-claim-ai-generated-label, L04-card-film-assets-and-rights, L06-field-marketing-consent-and-unsubscribe, L08-feedback-and-consent.
- Purpose: Makes sure every testimonial has consent, every generated image or film is labelled, and every asset is ours to use.
- State: 24/10/2026: the AI label rule is known in layer 1; the consent chapter is a draft; asset rights and feedback consent are partial or unknown in other layers.
- Evidence:
  - Grounded 2026-10-24: Chapter 13 draft v0.1 requires consent for testimonials and bans fabricated scarcity — Wiki/unite-group-nexus-ground-truth-2026-10-23.md (2026-10-24)
  - Grounded 2026-10-24: 'every generated image or film carries its label' — Wiki/website-operating-system-charter-2026-10-24.md section 3 (updated 2026-10-24)
  - Grounded 2026-10-24: L01-claim-ai-generated-label is known; L04-card-film-assets-and-rights and L06-field-marketing-consent-and-unsubscribe are partial; L08-feedback-and-consent is unknown — register files L01, L04, L06 and L08 (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A testimonial used without consent; A generated image shown unlabelled; An asset used outside its licence
- Customer sees on failure: Misleading proof on the page, or their own quote used without asking.
- Fix or owner: Phill: ratify Chapter 13 (draft v0.1), because it binds what we publish; agent: add consent and licence columns to the proof inventory.
- Depends on: L01-proof-inventory, L10-claims-and-publish-gate; depended by: L08-feedback-and-consent, L04-card-film-assets-and-rights

### L10-secrets-accounts-consoles-authority: Secrets, accounts and consoles authority (P1, partial, customer path)

- Lives at: ~/.claude/CLAUDE.md (secrets and credential changes); ~/.claude/AGENTS.md rule 2 (connections.md records where credentials live); repo FOUNDER-QUEUE.md console rows; MacBook allow rules for vercel env.
- Purpose: Keeps credential values, account creation and console settings (Stripe, Vercel, Google, domains) with Phill, while agents know where each credential lives.
- State: 24/10/2026: the rule is stated in several places; the MacBook allow lists let an agent add or remove Vercel production env vars with no prompt, which contradicts it.
- Evidence:
  - Grounded 2026-10-24: never auto-execute 'secrets or credential/permission changes' — ~/.claude/CLAUDE.md purpose and working method (2026-10-23)
  - Grounded 2026-10-24: 'Credentials are NEVER stored here' and connections.md records where they live — ~/.claude/AGENTS.md rule 2 (date not shown)
  - Grounded 2026-10-24: settings.json allows Bash(vercel env add:*) and Bash(vercel env rm:*); settings.local.json allows Bash(vercel env *) — MacBook ~/.claude settings files via perm_scan.py (date not shown)
  - Grounded 2026-10-24: the owner field names Phill when only he can fix it (money, secrets, accounts) — Wiki/website-operating-system-charter-2026-10-24.md line 37 (updated 2026-10-24)
  - lead: console steps such as the CARSI Stripe webhook and redirect are not rows in FOUNDER-QUEUE.md — /Users/phillmcgurk/session-handoffs/MORNING-2026-10-24.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An agent changes a production env var with no prompt; A console step Phill must do is never queued, so a flow stays broken; A credential value lands in a transcript or file
- Customer sees on failure: A checkout, form or email that fails because a key or console setting is wrong or missing.
- Fix or owner: Phill: approve moving vercel env add and rm to ask, and do the queued console steps, because secrets, accounts and permission changes are his.
- Depends on: L10-phill-only-steps-register, L10-secrets-gate, L07-credentials-vault; depended by: L07-vercel-production-env-store, L07-stripe-card-payment-links, L10-client-account-access-custody

### L10-secrets-gate: Cloud secrets gate (P1, partial, not on customer path)

- Lives at: ~/.claude/hooks/PreToolUse/cloud_secrets_gate.py; registered on the MacBook only.
- Purpose: Blocks commands and tools that would print credential values, so secrets never land in a transcript.
- State: 24/10/2026: live on the MacBook for Bash and the mcp__railway__ and mcp__digitalocean-apps__ tools; the file is on the Mini but not registered; bootstrap.sh does not install it; the claude.ai Railway connector uses a prefix its matcher misses.
- Evidence:
  - Grounded 2026-10-24: cloud_secrets_gate appears twice in the MacBook settings (Bash, and mcp__railway__.*|mcp__digitalocean-apps__.*) and zero times in the Mini settings — MacBook and Mini ~/.claude/settings.json (Mini file 2026-10-23)
  - Grounded 2026-10-24: bootstrap.sh installs no cloud_secrets_gate — ~/.claude/bootstrap.sh (2026-10-23)
  - Grounded 2026-10-24: this session lists mcp__claude_ai_Railway__list-variables, which the matcher mcp__railway__.* does not match — this session's deferred tool list (2026-10-24)
  - Grounded 2026-10-24: NOT_A_CREDENTIAL_KEY at line 335 holds only reviewer_session_id and github_server_url — MacBook cloud_secrets_gate.py (2026-10-22)
  - lead: the gate blocks new Done contracts on the MacBook because identity_key is not allow-listed — /Users/phillmcgurk/session-handoffs/MORNING-2026-10-24.md (2026-10-24)
- Check: The hook itself on the MacBook; not watched failing in this pass. (watched failing: no, so not yet a control)
- Failure modes: A Mini session prints a secret with nothing to stop it; The claude.ai Railway connector lists variables with their values; False blocks stop legitimate Done contract writes
- Customer sees on failure: Nothing directly; a leaked key can later take down their payments or site.
- Fix or owner: agent: add the gate to bootstrap.sh with the connector prefixes on a branch, reviewed; Phill: approve the install on the Mini, because hook installs are his step 7.
- Depends on: L10-gate-parity-build-home; depended by: L10-secrets-accounts-consoles-authority

### L10-spend-authority: Spend authority and caps (P1, partial, customer path)

- Lives at: Wiki/nexus-doctrine.md 5.10 and 5.11; Wiki/nexus-os.md crew table (Board above $1k) and backend standard; repo .claude/settings.json deny rules for paid MCP tools.
- Purpose: Keeps money decisions with Phill and the Board, so building a customer's site never quietly runs up generation, domain or tool costs.
- State: 24/10/2026: the rule text is clear ($20 per week cap unless mapped to a project goal, Board above $1k, ask before spending); enforcement is partial: the brief lock is not enabled and paid generation tools are callable in a session.
- Evidence:
  - Grounded 2026-10-24: 'Spend: free or owned subscriptions first; $20/week cap unless spend maps to a named project goal.' and 'Act without asking, except spending money or breaking code.' — Wiki/nexus-doctrine.md 5.10 and 5.11 (updated 2026-10-23)
  - Grounded 2026-10-24: the Board decides 'anything strategic or above $1k' and 'Spend is capped per job' — Wiki/nexus-os.md lines 40 and 81 (updated 2026-10-24)
  - Grounded 2026-10-24: Artlist generate tools and the Vercel buy_domain tool are listed as callable — this session's deferred tool list (2026-10-24)
  - Grounded 2026-10-24: the Higgsfield ban was lifted by founder decision — gh pr view 946 --repo CleanExpo/Pi-Dev-Ops, merged 2026-10-23T06:04:06Z (2026-10-23)
  - lead: the cap was corrected from per month to $20 per week on 18/09 — memory note founder-cost-law-20-dollars-a-month.md (2026-09-18)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A generation or purchase runs with no approved brief or cap check; Spend is booked to no project goal; A Board-level spend happens with no Board record
- Customer sees on failure: Nothing directly; unplanned cost shows up in the price or margin later.
- Fix or owner: Phill: approve installing the generation brief lock and a per-job spend check, because spend and installs are his; agent: keep generation behind a written brief until then.
- Depends on: L10-generation-brief-lock, L10-repo-deny-rules, L10-decision-rights-matrix; depended by: layer 03 design media, layer 04 content media, L10-phill-only-steps-register

### L10-supabase-write-gate: Supabase write gate (P1, partial, customer path)

- Lives at: supabase_write_gate hook in ~/.claude: Supabase MCP only on the MacBook; Bash and MCP on the Mini.
- Purpose: Stops unapproved writes to the production database, which holds orders and leads.
- State: 24/10/2026: registered on both machines with different coverage; the MacBook pre-allows psql and prisma migrate deploy through Bash, outside its gate; the claude.ai Supabase connector uses another prefix (coverage not checked).
- Evidence:
  - Grounded 2026-10-24: supabase_write_gate is registered for Supabase MCP tools on the MacBook and for Bash and MCP on the Mini — MacBook and Mini ~/.claude/settings.json (Mini file 2026-10-23)
  - Grounded 2026-10-24: Bash(psql:*) and Bash(prisma migrate deploy *) are allowed, and supabase db push is in ask — MacBook ~/.claude/settings.json via perm_scan.py (date not shown)
  - Grounded 2026-10-24: production database changes go only through a merged approved branch, never autonomously — repo@2bfd888ef:CLAUDE.md hard rules (date not shown)
  - Grounded 2026-10-24: this session lists mcp__claude_ai_Supabase__execute_sql and apply_migration — this session's deferred tool list (2026-10-24)
- Check: The hook itself; not watched failing in this pass. (watched failing: no, so not yet a control)
- Failure modes: A psql write from the MacBook reaches production with no prompt; A claude.ai connector write is not seen by the gate; Coverage differs per machine
- Customer sees on failure: Lost or wrong order and enquiry records.
- Fix or owner: agent: align the matcher on both machines (Bash and both MCP prefixes) on a branch, reviewed; Phill: approve the install and moving psql to ask, because production writes are his.
- Depends on: L10-gate-parity-build-home, L10-permission-allow-rules; depended by: L06-card-order-record-and-webhook, L10-production-deploy-authority

### L10-ug-autonomy-001-auto-merge: UG-AUTONOMY-001 automatic merge exception (P1, partial, customer path)

- Lives at: repo@2bfd888ef ADDENDUM-001 and the ug-autonomy-001-activation, board-release-roster and board-release-required-checks v1 manifests; tools/board-release-verifier/ (verifier.py, controller.py, tests).
- Purpose: The only route by which a merge on Unite-Group may happen without Phill: every check green on the exact head, hash-bound Board approval, a Codex review, a verifier pass and tested rollback.
- State: 24/10/2026: binding text and manifests exist; the roster needs two Hermes members and a Codex reviewer whose live state was not checked; the repo says not to invoke Codex until its token is valid.
- Evidence:
  - Grounded 2026-10-24: ADDENDUM-001 is marked Binding from 24/07/2026 — repo@2bfd888ef ADDENDUM-001 (2026-07-24)
  - Grounded 2026-10-24: eligible repos are Unite-Group, CARSI and RestoreAssist; the roster holds margot-chair and empire-orchestrator (Hermes) and codex-reviewer and excludes claude-builder — repo@2bfd888ef activation and roster v1 manifests (date not shown)
  - Grounded 2026-10-24: Cursor is the auditor until the Codex token is valid; do not invoke codex (ruling 24/09) — repo@2bfd888ef:CLAUDE.md (date not shown)
  - Grounded 2026-10-24: ci.yml runs board-release-verifier tests, which are not among the 10 required contexts — repo@2bfd888ef:.github/workflows/ci.yml and gh api repos/CleanExpo/Unite-Group/branches/main (2026-10-24)
  - Grounded 2026-10-24: automatic merge also needs a standalone Codex reviewer, unanimous hash-bound Board approval, a constitutional verifier and tested rollback — ~/.claude/CLAUDE.md UG-AUTONOMY-001 paragraph (2026-10-23)
- Check: tools/board-release-verifier/verifier.py checks the conditions for a head; not run in this read-only pass. (watched failing: no, so not yet a control)
- Failure modes: A roster member is down, so the exception cannot be used and merges fall back to Phill; The Codex ruling blocks the required reviewer; Verifier tests run in CI but do not block a merge
- Customer sees on failure: Slower releases while merges wait for Phill; no wrong merge if the verifier fails closed.
- Fix or owner: Phill: decide whether the exception is active, because activation and ratification are founder-gated; agent: run the verifier read-only on a candidate head when asked.
- Depends on: L10-independent-review-lane, L10-github-branch-protection, L10-release-receipt-status-context; depended by: L10-merge-authority

### L10-waterline-authority-classes: Waterline authority classes 0 to 3 (P1, partial, customer path)

- Lives at: repo docs/constitution/EPIC-000-nexus-engineering-constitution.md lines 263-283; repo CONSTITUTION.md; repo .claude/skills/waterline/SKILL.md
- Purpose: Sorts every action by risk; Class 3 (production, deletion, merge, legal or financial commitment, irreversible action) needs Phill's explicit authority for the exact action.
- State: 24/10/2026: defined and marked binding; no automated step tags an action with its class before it runs; the waterline skill is a review lens, not a gate.
- Evidence:
  - Grounded 2026-10-24: Class 3 (production, deletion, merge, legal or financial commitment, irreversible) needs Phill's explicit authority; 'Agent or Board consensus cannot substitute for it.' — repo@2bfd888ef:docs/constitution/EPIC-000-nexus-engineering-constitution.md lines 263-283 (date not shown)
  - Grounded 2026-10-24: the constitution is marked Binding from 17/07/2026 — repo@2bfd888ef:CONSTITUTION.md (2026-07-17)
  - Grounded 2026-10-24: the safety envelope stays at Class 0/1 unless expressly ratified — ~/.claude/CLAUDE.md purpose and working method (2026-10-23)
  - Grounded 2026-10-24: NORTH-STAR lists any production write outside Waterline Class 3 as a non-goal — repo@2bfd888ef:NORTH-STAR.md (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: An action runs without being classed, so a Class 3 step proceeds as routine; A Board or agent vote is treated as Phill's authority
- Customer sees on failure: A production change, deletion or commitment affecting their site that nobody with authority approved.
- Fix or owner: agent: tag each step in the one Phill-only list with its class; Phill: none until that list is ratified.
- Depends on: repo CONSTITUTION.md and EPIC-000; depended by: L10-phill-only-steps-register, L10-merge-authority, L10-production-deploy-authority, L10-deletion-authority, L10-legal-tax-and-merchant-authority

### L10-decision-rights-matrix: Decision-Rights Matrix injection and Board escalation (P2, partial, not on customer path)

- Lives at: ~/.claude/hooks/discipline/decision_rights_matrix.py, registered as UserPromptSubmit on the MacBook and the Mini; Board role in Wiki/nexus-os.md crew table.
- Purpose: Reminds every session each turn who decides what: Phill-only steps, the Board for strategic calls and spend above $1k, agents for the rest.
- State: 24/10/2026: registered on both machines but the two copies differ; it injects text and blocks nothing; the Board note for Nexus OS is still a draft.
- Evidence:
  - Grounded 2026-10-24: decision_rights_matrix.py is registered under UserPromptSubmit on both machines — MacBook and Mini ~/.claude/settings.json (Mini file 2026-10-23)
  - Grounded 2026-10-24: both copies contain 'Spend decisions above $1k' for the Board; sha256 prefixes c3602f95 (MacBook) and d23b3b7f (Mini) differ — shasum of hooks/discipline/decision_rights_matrix.py on each machine (date not shown)
  - Grounded 2026-10-24: the Board 'Decides direction and anything strategic or above $1k' — Wiki/nexus-os.md line 40 (updated 2026-10-24)
  - Grounded 2026-10-24: the Board outcome note for the Nexus OS charter is marked draft — 2nd Brain Outcomes/2026-10-24-board-nexus-os-charter.md (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Copies drift between machines and say different things; The text is ignored because nothing blocks; A Board decision is never recorded, so the $1k line is untested
- Customer sees on failure: Nothing directly; a wrong escalation shows up later as a delay or an unapproved spend.
- Fix or owner: agent: make both machines run the committed copy through the skills library installer; Phill: ratify the Board note when ready.
- Depends on: L10-gate-parity-build-home; depended by: L10-phill-only-steps-register, L10-spend-authority

### L10-deletion-authority: Deletion authority (P2, partial, customer path)

- Lives at: repo CLAUDE.md hard rules; repo SOURCE-OF-TRUTH.md; ~/.claude/CLAUDE.md (no branch deletes); GitHub main protection allow_deletions false.
- Purpose: Stops anyone but Phill deleting repos, branches, data, accounts or client material, so nothing a customer paid for disappears.
- State: 24/10/2026: the rules need runbook gates plus Phill's typed approval; GitHub blocks deleting main; nothing covers deleting a client's site or data at offboarding.
- Evidence:
  - Grounded 2026-10-24: deletion needs the runbook gates plus Phill's typed approval — repo@2bfd888ef:CLAUDE.md hard rules (date not shown)
  - Grounded 2026-10-24: allow_deletions false and allow_force_pushes false on main — gh api repos/CleanExpo/Unite-Group/branches/main/protection (2026-10-24)
  - Grounded 2026-10-24: never auto-execute branch deletes — ~/.claude/CLAUDE.md purpose and working method (2026-10-23)
  - Grounded 2026-10-24: client data return at offboarding is status unknown — register/L08-client-management.json entry L08-offboarding-data-return (2026-10-24)
- Check: gh api repos/CleanExpo/Unite-Group/branches/main/protection shows allow_deletions false; it covers main only. (watched failing: no, so not yet a control)
- Failure modes: A client site, file or record is deleted without approval; Client data is kept after they leave with no rule
- Customer sees on failure: Their site, files or records gone, or kept after they asked for them back.
- Fix or owner: Phill: approve a deletion and data-return rule for client sites, because deletions are his.
- Depends on: L10-waterline-authority-classes, L10-github-branch-protection; depended by: L08-offboarding-data-return

### L10-gitleaks-secret-scan: gitleaks secret scan on commits (P2, partial, not on customer path)

- Lives at: GitHub required context 'gitleaks — secret scan (git commits)' on Unite-Group main; job in repo .github/workflows (not re-read in this pass).
- Purpose: Fails a change that commits a secret, before it can merge.
- State: 24/10/2026: a required context on main; its config and allowlist were not read because the Mini volume returned 'Interrupted system call' on every read at about 01:36.
- Evidence:
  - Grounded 2026-10-24: 'gitleaks — secret scan (git commits)' is one of the 10 required contexts — gh api repos/CleanExpo/Unite-Group/branches/main (2026-10-24)
  - Grounded 2026-10-24: reading ci.yml and .git/HEAD on the 2T volume failed with 'Interrupted system call' — ssh unite-mac-mini grep and cat (2026-10-24)
- Check: The required CI job itself; its result for a given head is on GitHub. (watched failing: no, so not yet a control)
- Failure modes: An allowlist entry hides a real secret; Secrets outside git commits (logs, transcripts) are not covered
- Customer sees on failure: Nothing directly; a committed key could be abused against their site or payments.
- Fix or owner: agent: read the gitleaks config and allowlist when the Mini volume reads again; Phill: rotate any key it ever finds, because secrets are his.
- Depends on: L10-github-branch-protection; depended by: L10-secrets-accounts-consoles-authority

### L10-one-owner-per-branch: One owner per branch and serial release resources (P2, partial, not on customer path)

- Lives at: /Users/phillmcgurk/session-handoffs/LANE-CLAIMS.md
- Purpose: Stops two sessions working the same branch or clone, and runs shared gates (review lane, receipts) one at a time.
- State: 24/10/2026: in use; the Unite-Group Mini home is claimed by one session; one owner's rows were declared orphaned while the header still names that owner; the receipt lock file did not exist when checked.
- Evidence:
  - Grounded 2026-10-24: one owner per branch; the Unite-Group Mini home is claimed by phillmcgurk-e4 and other sessions must not check out, pull or build there — /Users/phillmcgurk/session-handoffs/LANE-CLAIMS.md (2026-10-23)
  - Grounded 2026-10-24: rows owned by -b4 were declared orphaned at 16:50 while the header names -b4 as owner — /Users/phillmcgurk/session-handoffs/LANE-CLAIMS.md (2026-10-23)
  - Grounded 2026-10-24: the receipts lock file named in the claims file did not exist at check time — ls of .receipt-queue.lock in the c44d3154 session scratchpad (2026-10-24)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: Two sessions push to the same branch; A stale claim blocks work; Shared gates run in parallel and corrupt each other
- Customer sees on failure: Nothing directly; clashes slow or break builds of their site.
- Fix or owner: agent: re-date the claims file and clear orphaned rows by the file's own rule; Phill: none.
- Depends on: session-handoffs folder on the MacBook; depended by: L10-done-contract-mini-home, L10-gate-parity-build-home

### L10-phone-approval-gate: Phone approval gate (P2, partial, not on customer path)

- Lives at: ~/.claude/hooks/phone/pretooluse_gate.py on the MacBook and the Mini; registered on neither.
- Purpose: Would let Phill approve a Phill-only step from his phone instead of in a chat window.
- State: 24/10/2026: the file is on both machines (Mini copy dated 03/10/2026) and bootstrap.sh has a phone gate step, but no settings file registers it; approvals are typed into the session.
- Evidence:
  - Grounded 2026-10-24: hooks/phone/pretooluse_gate.py exists on the MacBook and on the Mini (10785 bytes) — ls on each machine (2026-10-03)
  - Grounded 2026-10-24: no settings file on either machine registers the phone gate (count 0) — MacBook and Mini ~/.claude/settings.json (Mini file 2026-10-23)
  - Grounded 2026-10-24: bootstrap.sh includes a phone gate install step — ~/.claude/bootstrap.sh (2026-10-23)
  - lead: the approve button was never wired — MEMORY.md index line for phone-gate-approve-button-was-never-wired.md (date not shown)
- Check: NONE (watched failing: no, so not yet a control)
- Failure modes: A Phill-only step waits until he is at a screen; An approval typed in chat is not bound to the exact action
- Customer sees on failure: Delays on steps that need Phill, such as a merge or a console change.
- Fix or owner: Phill: decide whether he wants phone approvals; agent: if yes, fix and test the approve path before any install.
- Depends on: L10-phill-only-steps-register; depended by: L10-founder-queue

## Pieces that should exist but were not found

- Emergency rollback authority: A broken live site needs a named person or rule that may roll it back at once; the command is pre-allowed but nobody owns the decision. (looked: charter, Wiki/nexus-os.md, repo CLAUDE.md, FOUNDER-QUEUE.md, LANE-CLAIMS.md, MacBook autoMode text, pr-release-gate merge-lanes reference)
- Go-live authority for client sites: A client's site goes live on the client's domain; the order of client sign-off and Phill's production yes must be fixed before the first sale. (looked: charter, constitution Waterline classes, repo ground-truth-standard Ladder, register L08 entries)
- Custody of client account access: Building a client site needs access to their registrar, hosting, Google and payment accounts; how it is granted, held and returned must be set. (looked: ~/.claude/AGENTS.md, ~/.claude/CLAUDE.md, register L07 and L08 entries, FOUNDER-QUEUE.md)
- Done contract for the website build: The charter makes the Done contract the build's checks; without it nothing on the site can be called done. (looked: Mini Unite-Group home .claude/done (ACTIVE.json and both contracts), register L05)
- Ownership of client site code, media and data after handover: The client must know what they own when the job ends or they leave; layer 8 marks data return unknown. (looked: charter, register L08-website-delivery-handover and L08-offboarding-data-return)
- A single ratified Phill-only list: The charter asks for Phill's steps listed once; six documents each hold a different version. (looked: charter, Wiki/nexus-os.md, Wiki/nexus-doctrine.md, ~/.claude/CLAUDE.md, communication-contract.md, repo CLAUDE.md, decision_rights_matrix.py)
- One goals file the orchestrator holds: Nexus OS says the orchestrator holds Phill's goals and checks results against them; MEMORY.md links several dated goal notes instead of one file. (looked: Wiki/nexus-os.md crew table, MEMORY.md index 'THE GOAL' section, charter)

## Not looked at by this pass

- The PC, the third fleet machine named in .portfolio/CONTROL-PLANE.v1.json
- donectl selftest on either machine (not run: the brief forbids provoking failures), so Done enforcement is unproven in this pass
- Vercel project settings for unite-group.in (autoAssignCustomDomains not re-checked)
- Runtime state of the UG-AUTONOMY-001 roster (margot-chair, empire-orchestrator, codex-reviewer)
- Live sign-in and quota of the Cursor and Codex review lanes
- Whether permission patterns match case-sensitively (repo deny rules versus lower-case tool names)
- The supabase_write_gate matcher against the claude.ai Supabase connector prefix
- gitleaks config and allowlist: the Mini 2T volume returned 'Interrupted system call' on every read at about 01:36
- Chapter 13 full text (seen only through the ground truth page); the nexus-conventions skill body
- Mini session-handoff files; the unite-loop-breaker plugin hooks
- Branch protection on CARSI and RestoreAssist (the other UG-AUTONOMY-001 repos)
- Stripe, Google and domain registrar consoles (Phill-only consoles)

## Sources opened

- Wiki/website-operating-system-charter-2026-10-24.md
- Wiki/nexus-os.md
- Wiki/nexus-doctrine.md
- Wiki/customer-capability-inventory-2026-10-23.md
- Wiki/unite-group-nexus-ground-truth-2026-10-23.md
- 2nd Brain Pitches/01-card-order-backend.md, Grills/ listing, Outcomes/2026-10-24-board-nexus-os-charter.md, 2nd Brain CLAUDE.md
- ~/.claude/CLAUDE.md, ~/.claude/rules/done-gate.md, ~/.claude/AGENTS.md, ~/.claude/communication-contract.md, ~/.claude/bootstrap.sh
- ~/.claude/skills/pr-release-gate/SKILL.md and references/merge-lanes.md; MacBook pr_release_gate.py
- ~/.claude/skills/done-harness/SKILL.md; donectl.py on the MacBook and the Mini; Mini done_mutation_gate.py header
- hooks: decision_rights_matrix.py (both), cloud_secrets_gate.py, standards_claim_egress_gate.py, Stop 04, 05 and 06 headers, phone/pretooluse_gate.py (ls only)
- lane_registry.py --list on the MacBook
- MacBook ~/.claude/settings.json and settings.local.json, Mini ~/.claude/settings.json (hooks blocks; permissions and autoMode via perm_scan.py)
- git status and git log in ~/.claude on both machines; ~/.config/git/hooks/pre-push and global core.hooksPath on both
- repo@2bfd888ef (Mini home): CLAUDE.md, AGENTS.md, SOURCE-OF-TRUTH.md, NORTH-STAR.md, FOUNDER-QUEUE.md, CONSTITUTION.md, EPIC-000 constitution, ADDENDUM-001 and the three UG-AUTONOMY-001 manifests, tools/board-release-verifier listing
- repo@2bfd888ef: .claude/rules/fabel-evidence-standard.md, .claude/rules/ground-truth-standard.md, .claude/skills/keeper-gate and waterline SKILL.md, .portfolio/CONTROL-PLANE.v1.json
- repo@2bfd888ef: .claude/settings.json, apps/web/.claude/settings.json, .claude/done (ACTIVE.json, contracts, state), .github/workflows/ci.yml job names
- Mini donectl.py status in the Unite-Group home (read-only)
- gh api repos/CleanExpo/Unite-Group/rules/branches/main, branches/main, branches/main/protection
- Linear UNI-2517; gh pr view 946 --repo CleanExpo/Pi-Dev-Ops
- node scripts/founder-queue.mjs in a MacBook Unite-Group worktree
- /Users/phillmcgurk/session-handoffs/LANE-CLAIMS.md and MORNING-2026-10-24.md
- memory notes (leads only): founder-cost-law, cost-outlay, card-stripe-links-charge-under-carsi, unite-group-merge-and-prod-guards, founder-granted-merge-authority, founder-full-control, nexus-os-overnight-mandate
- register files L01 to L08 in this folder (entry ids and statuses); scratchpad website-os/website-os-register-audit.py
- this session's deferred tool list and skill list
