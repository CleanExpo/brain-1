---
type: grill
component: ra-6948-pulse-commercial
sketch: ../Grills/08-ra-6948-pulse-v1.md, ../Grills/09-ra-6948-pulse-release.md
status: resolved
created: 2026-11-07
---

# Grill transcript — RA-6948 Pulse: pricing, sending costs and release

## Q1: Is client emails still a paid add-on ($11/month), now that emails go through the owner's own mailbox?
**My recommendation:** keep it as the $11/month "Client Updates" add-on: it pays for the drafting, approval, opt-out and progress-email feature itself, not the sending. Connecting their own email via Composio stays free (decided).
**Options given:** A keep $11/month as "Client Updates" (feature, not sending); B free for everyone; C include in $99 base.
**Phill's answer:** "A"
**Resolution:** DECIDED — CLIENT_COMMS stays a paid $11/month add-on (rename display to "Client Updates"), returns to sale when B3 ships; Composio connection free; existing holders keep it. Goes into the B3 brief (remove notForSale at release, with founder confirmation).

## Q2: Do we pay for a Mailtrap plan so owners can send from their own domain (option 2)?
**My recommendation:** not yet: keep option 2 as "Coming soon"; options 1 (own Gmail/Outlook) and 3 (quick start) cover every business. Revisit when three or more owners ask for it.
**Options given:** A not yet, keep Coming soon, revisit at 3+ owner requests; B Basic plan (5 domains); C Business plan (100).
**Phill's answer:** "A"
**Resolution:** DECIDED — option 2 ships as "Coming soon" (B2b already does this). Revisit trigger: three or more owners ask. No new Mailtrap cost.

## Q3: The RestoreAssist Composio key that leaked into the public repo in August — has it been rotated?
**My recommendation:** rotate it now in Composio's dashboard (two minutes), even if unsure; owners' own keys are separate, but a live leaked key on our account is a standing exposure.
**Options given:** A Phill rotates now; B already rotated; C delete, no longer used.
**Phill's answer:** "A"
**Phill (later):** "Composio has been regenerated and changed" -> DONE.
**Resolution:** FOUNDER ACTION COMPLETED 07/11/2026 — Phill rotated the RestoreAssist Composio key in Composio's dashboard (delete old, create new). If the app needs it, store via room-cli secret / the estate credential store, never in the repo. Close RA-4985 rotation item once Phill confirms.

## Q4: Who merges each PR, and when do its database updates reach production?
**My recommendation:** Phill presses Merge on each PR once the merge-ready check passes; for PRs with database updates, the lead prepares the exact production apply step with a pre-check, and Phill says "yes" right after merge (like 06/11). Merging deploys production in about 16 minutes, so the update must go in straight after.
**Options given:** A Phill merges, approves DB update right after; B automatic merge and update (UG-AUTONOMY-001 lane); C batch at end.
**Phill's answer:** "B"
**Resolution:** DECIDED with a code/estate fact: the estate already auto-merges PRs on green as CleanExpo (merge-gate skill; #2506, #2507 merged that way), so opening a PR is merging it and deploys in ~16 min. Therefore EXPAND-FIRST: a PR's production DB update is applied BEFORE its PR opens, and must be additive so the live code is unaffected (part A qualifies). Destructive steps (B2's drop of PulseOrgAddressOptOut and Client.pulseOptOut lock) move to a later separate contract PR after nothing reads them. Production DB changes remain founder-approved per change (see Q5). B2 builder told 07/11/2026.

## Q5: Who approves each production database update, now that it goes in before the PR opens?
**My recommendation:** the lead prepares each update with a read-only pre-check and the exact command, and Phill replies "yes" per update (as on 06/11); then the PR opens and auto-merges. Production database changes stay a human yes.
**Options given:** A Phill says yes per update; B additive updates apply automatically, deleting/rewriting ones need Phill's yes; C Phill runs them himself.
**Phill's answer:** "B"
**Resolution:** DECIDED — STANDING AUTHORITY: the lead may apply a purely additive RestoreAssist production migration (CREATE TABLE/TYPE, nullable or constant-default ADD COLUMN, ADD CONSTRAINT NOT VALID, CREATE INDEX CONCURRENTLY, policies on new tables) before its PR opens, only after the PR's final head has review PASS, with a read-only pre-check, statement-by-statement classification (fail closed), apply, and /api/health/migrations verification, then a one-line report. Anything else (DROP, RENAME, type changes, NOT NULL, VALIDATE, data UPDATE/DELETE/INSERT...SELECT copies, mixed migrations) needs Phill's explicit yes. Recorded in memory restoreassist-additive-migration-authority.

---

## Final state

**Decided:**
- Client Updates stays a paid $11/month add-on (the workflow, not the sending); returns to sale with B3; holders keep it.
- Business-domain sending (option 2) stays "Coming soon"; revisit at 3+ owner requests; no new Mailtrap cost.
- RestoreAssist Composio key rotated by Phill (done 07/11/2026).
- The estate auto-merges on green, so database updates go to production BEFORE the PR opens (expand-first); destructive steps ship as later contract PRs.
- Additive production migrations: lead applies under standing authority; anything else: Phill's yes.

**Consequences for the build:**
- Part A migration is additive (four nullable columns, NOT VALID constraints, FKs NOT VALID): eligible for pre-PR apply once its receipt passes.
- B2 split into expand (create store + idempotent copy; copy is a data write, so it needs Phill's yes) and a later contract PR (drop PulseOrgAddressOptOut, lock Client.pulseOptOut).
- B2b migration (new table) is additive.

**Rabbit holes:** RA-7942 permanent deploy+migrate path (would retire the manual pre-PR step).
**No-gos:** agents applying destructive or data-copy migrations to production without Phill's yes.
