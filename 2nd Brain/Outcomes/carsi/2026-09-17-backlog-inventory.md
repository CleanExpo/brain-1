# CARSI backlog inventory — 17/09/2026 (read-only)

- **Repo state read:** `origin/main` @ `cded8a81` (15 Sep 2026). Fetched this session.
- **Sources:** `BACKLOG.md`, `DECISIONS.md`, `GOAL.md`, `SPEC.md`, `CLAUDE.md`, `ENGINE.md` on main.
  Also: GitHub PRs and issues, 177 remote + 103 local unmerged branches, 14 worktrees, and Linear
  projects "CARSI" (both pages read, 336 issues) and "CARSI Cash & Channel" (17 issues), team G-Pilot (GP-).
- **Nothing was changed.** No edits, comments, merges, CI re-runs or database reads.
- **Class key:**
  - **A:** merge now.
  - **B:** an agent can finish it.
  - **C:** needs founder input (a decision, a credential, or a prod action).
  - **D:** stale or superseded; close it.
  - **E:** licence-critical (IICRC/CEC).
- **ID pairs:** GitHub issues mirror Linear issues. A pairing like `#734/GP-548` was matched by
  title in this pass, not by a link field.

---

## 0. Merge policy: the rules that decide how work lands

| Rule | Source |
|---|---|
| **A merge to `main` is a production deploy.** `app.yaml` has `deploy_on_push: true` for the DigitalOcean `monkfish-app`, and there is no staging step. | DECISIONS #10 (open) |
| **Branch protection on `main`:** required checks are `Build Check` and `Frontend Tests`. Admins are enforced and conversations must be resolved. **No PR review is required, and force-push is allowed.** | DECISIONS #10 notes |
| **Global release law.** Before any push or PR action, a `pr-release-gate` receipt must be bound to the exact HEAD. The review must come from an agent other than the builder. Missing or stale review means stop and queue. Never use `--no-verify`, force-push or the override. | `~/.claude/CLAUDE.md` |
| **Human merge by default.** CARSI is one of the three repos under UG-AUTONOMY-001, so a controller may auto-merge, but only when every condition passes: exact-HEAD checks, independent review, unanimous Board, constitutional verifier and tested rollback. | `~/.claude/CLAUDE.md` |
| **Review-lane order.** The CARSI order ("Cursor fills the Codex slot, never invoke codex") **expired 12/09/2026**. Its rule 6 says: ask the founder before reverting, and do not auto-revert. That question is still open as issue #780. Meanwhile the global chain is codex → gemini (free) → openrouter (metered, last). | CARSI `CLAUDE.md` §Vendor routing, #780 |
| **Every code pass** must clear `docs/agent-framework/CARSI_VERIFICATION_GATE.md`, and `npm run type-check` must pass before anything is marked Done. | CARSI `CLAUDE.md` |
| **Licence guards block releases; they are never advisory.** The guards: `check:iicrc-terminology`, `check:iicrc-compliance`, `check:cec`, `check:designations`, `check:au-english`, `check:standards-claims`. Fix a false positive by tightening the rule's allow-list, never by disabling the rule. | CARSI `CLAUDE.md`, GOAL rule 3 |
| **Course rules.** New courses ship with `cecHours: 0` and `iicrcDiscipline: null`, and carry the credential in `meta.designation`. Only the founder flips CEC hours. Content must be Australian-produced. | CARSI `CLAUDE.md` |
| **Standards claims** in brand copy need `npm run verify:standards-claim` **plus human sign-off**. | CARSI `CLAUDE.md` |
| **Work comes from BACKLOG top-down**, and one session owns the repo at a time. Founder-only actions are the subscription flip, secrets, external sends, pricing and spend. | GOAL.md, ENGINE.md |
| **Machine note.** On this Mac, the release-gate hook refuses any multiline git/gh command, or one wrapped in `$(...)`. Put the logic in a script file instead. Issue #676 tracks this hook's false-positive fix. | observed this session |
| **Local checkout.** `/Users/phillmcgurk/CARSI` is on `fix/carsi-cec-gate-clean`, 8 ahead and 368 behind main. Its PR #651 already merged, so it is not a working base. | `git status` |

**Open PRs: zero.** `gh pr list --state open` returned `[]`. As a control, the same query with
`--state merged` returned PRs #812, #811, #810, #805 and #798.

---

## E. Licence-critical (IICRC/CEC) — first

| ID / source | Title | Class | Evidence | Next action |
|---|---|---|---|---|
| #677 · #669/GP-525 · Live CEC guard | **33 live courses on carsi.com.au show CEC hours with no approval** | E, C | Workflow "Live CEC Compliance Guard", run `35047526978` (16/09): HTTP 409 `unapproved_cec_claims`, `scanned:112`, 33 unapproved. Example slugs: `introduction-to-asbestos-asbestos-awareness`, `moisture-meter-course`, `glass-cleaning-course`. Red on every run 12–16 Sep. **#669's premise ("registry holds zero") is out of date:** `cec-approvals.json` on main now holds **38 approved** entries. The live defect is still there. | Founder: grant a prod-DB write path (DECISIONS #16), then set live `cecHours` to 0 for the 33. Agent: prepare the exact update list from the guard output. Retitle #669. |
| #678 · #734/GP-548 · BACKLOG #31 · DECISIONS #16 | **Live course titles and slugs carry banned IICRC designation branding** | E, C | Workflow "Live Catalogue Licence Guard", run `35051402717` (16/09): "Live courses carry banned IICRC discipline branding". Red on every run 12–16 Sep. The live slugs also contain `-iicrc-asd-` (e.g. `introduction-to-applied-structural-drying-aud-29-iicrc-asd-5-modules`). 43 live courses are not in repo seed. | Same prod-DB path as the row above. Retitle, then 301-redirect the slugs. |
| #802 | **Banned claim in repo copy: "CARSI's courses are IICRC board-approved"** | E, B | Still on main at `docs/marketing/campaigns/cleaning-plus-campaign.md:195`. `check:iicrc-compliance` scans `docs/marketing/` and CI on main is green, so the guard does not catch this form. | Reword the line, and add a guard rule plus a test for the "board-approved" form. |
| DECISIONS #1 · BACKLOG #2/#3 | Send the CEC submission packs (9 courses) | E, C | The agent half is done (merged via #717). The `wrt-water-damage-essentials` pack is held back until its slug is renamed. | Founder sends to CECCourse@iicrcnet.org. |
| #756/GP-557 | WS2: promote "the 27 IICRC CEC approved $29 classes" | E, C | Needs GO. The registry holds 38 approvals, but the live guard says 33 courses show unapproved hours. The "27" claim must be reconciled against the registry before any copy ships. | Founder GO, then run `verify:standards-claim` on the copy. |
| #754/GP-555 | WS4: IICRC Approved School decision packet | E, C | Spec-back that needs GO. `iicrc-phrases.ts:61` currently bans any claim to Approved School status. | Founder decision. |
| #475/GP-492 | Certification: lock the claims boundary and rename "Accredited Training Company" | E, C | `needs-phill-signoff` | Founder signs off the wording. |
| #722/GP-536 | The IICRC AI Use Policy (Mar 2026) bans AI derivatives of its standards, and CARSI makes courses with AI | E, C | Urgent, Todo. The CLAUDE.md ban is already written; the pipeline audit and a legal read are not done. | Founder/legal ruling. Agent: audit AI content paths for standard text. |
| #616 · DECISIONS #15 | Rename the `wrt-`/`asd-`/`amrt-`/`fsrt-`/`cct-` slugs, with 301 redirects | E, C | The decision defaults to KEEP. The slugs are exempted by literal value in the guard. | Founder decides, then the agent builds redirects and updates the sitemap and `course-marketing.ts`. |
| BACKLOG CLC-P2-002 | Check the designation expansions in `check-live-catalogue` against the licensed source | E, C | One of the eight was made up (TCST); the other seven have not been checked. | Founder check. |
| #449/GP-466 · #461–#463/GP-478–480 | Epic plus three CARSI AU/NZ standards (CPS-01/02/03) | E, C | `needs-phill-signoff`. Standards IP and the AI rules apply. | Founder GO. |
| #464/GP-481 | Refresh content for S520:2025 and WHS changes | E, C | Can only be checked against the licensed store; the AI ban applies. | Founder supplies the licensed source access and path. |
| #801 | IICRC guard: an allow-phrase anywhere on a line excuses a ban anywhere else on it | E, B | The issue body says "partially closed by 466abe4f" for the IICRC-approved rule. Nine rules are still open. | Fix the other nine rules, with a mutation test for each. |
| #803 | A certification claim escapes the guard unless the copy says "with CARSI" | E, B | Found in review round 6 of the line-wrap branch. | Widen the rule and pin it with a test. |
| #799/GP-582 | The compliance guard depends on formatting: a Prettier line wrap silently cancels its exemptions | E, B | Linear: In Progress. Its branch `fix/carsi-iicrc-guard-line-wrap` (PR #804) was CLOSED on 10/09, replaced by #805 (a copy fix, not a guard fix). The guard's formatting sensitivity is not verified fixed. | Normalise whitespace before matching, and add a wrap test. |
| #675 | Six courses carry no credential (`meta.designation` missing) | E, B | Filed 20/08 after GP-523. Not re-measured this session. | Re-measure, then add designations and a guard check. |
| #671/GP-527 | `check:iicrc-compliance` passes CEC prose in `data/wordpress-export/`, and `inferDisciplineFromWpExport` fails open | E, B | The guard's own comment (lines 150–163) excludes that directory, relying on the seed pinning null/0. | Confirm the seed test covers it. Close, or bring the directory into scope. |
| #767/GP-562 | The WordPress seed copies IICRC CEC prose into `lms_courses` descriptions | E, B | P2 from review. | Strip the prose or pin it at seed time, with a test. |
| #723/GP-537 | The homepage shows a CEC target of 20 hours; IICRC requires 14 (20 is the MRS figure) | E, B | Filed 31/08. Not re-checked on the live site. | Check the live homepage, then fix the figure. |
| #791 | Align the SEO card IICRC non-accreditation disclaimer to the house wording | E, B | P2 from the review of #792. | Copy fix. |
| #459/GP-476 · #456/GP-473 · #458/GP-475 | New-course tickets titled "(CCT-aligned)", "(FSRT-aligned)", "(TCST-aligned)" | E, B/C | CLAUDE.md bans calling a course "[discipline]-aligned". The content needs a source from Mona and founder review. | Retitle the tickets now; build later with `cecHours: 0`. |
| BACKLOG disc. 17/08 | The compliance guard does not scan `.claude/skills/`, `skills/` or `.claude-plugin/` | E, B | `SCANNED_DIRS` on main (`check-iicrc-compliance.mjs:165`) lists no skills path. The fix branch `fix/iicrc-guard-skill-surfaces` is on neither origin nor this Mac. | Rebuild the fix with case-folded path handling, then send it to review. |
| BACKLOG disc. 26/08 | No guard rejects a non-null `iicrcDiscipline` on a catalogue course | E, B | Measured on 26/08 by planting `CCT`, which passed. Not re-verified this session. | Extend `check-designations.mjs` and add a positive control. |
| BACKLOG disc. 01/09 | The expiry date on a CEC approval is stored but never enforced | E, B | The registry expiry dates run 2027-01-18 to 2028-05-15 (read this session). | Make the resolver check expiry and fail closed, before January 2027. |
| BACKLOG disc. 26/08 | Root docs are outside guard scope, and `BACKLOG.md` contains banned phrases quoted verbatim | E, B | Low risk (these are internal files), but the repo is public. | Rewrite the quoted violations as descriptions first; widen the scope second. |
| #770/GP-564 · #779 | `test:guard-enumeration` is not in CI; one allowlist comment is wrong | E, B | Both are P2. | Wire the test into CI; correct the comment. |

## C. Needs a founder decision, credential or prod action

| ID / source | Title | Class | Evidence | Next action |
|---|---|---|---|---|
| **DECISIONS #2 · BACKLOG #4** | **Switch on the yearly subscription (Pro Annual, A$795)** | C | **Code is built and fails closed; see the pricing section.** Remaining steps: create the Stripe Price (`lookup_key carsi_pro_annual`, AUD 79500, yearly, tax-inclusive); run the Test Clock checklist; set `SUBSCRIPTIONS_ENABLED=true` on DigitalOcean. | Founder does these, **after #17**. |
| **DECISIONS #17** | **Rotate, then seal, the `monkfish-app` secrets.** A live `sk_live_` key sits in plaintext in the app spec. | C | 43 of 44 env vars were unencrypted as of 26/08. This must come before any payment flip. | Founder follows `docs/runbooks/seal-do-app-secrets.md`. |
| #735/GP-549 · DECISIONS #22 | No Stripe webhook events recorded on the platform since 29/08 | C, Urgent | Default action: a founder test purchase. If no event row appears, compare the signing secret. | Founder makes the test purchase. |
| #809 | Refund Brighttouch's second $49 charge, and only that one | C | #808 (email the 6) is CLOSED and GP-589 is Done. The duplicate-charge bug is fixed by #812. | Founder refunds in Stripe. |
| #780 | Revisit the Cursor-for-Codex review routing, which expired 12/09 | C | CLAUDE.md rule 6 says ask the founder. | Founder ruling on the review lane. |
| DECISIONS #10 | Merge lane: `main` deploys to prod with no PR review required | C | Open since 24/08. | Founder decision. |
| DECISIONS #3 · BACKLOG #5, #18 | Send the 3 outreach emails (BSCAA, RIA, SCA); then the SCA CPD application | C | Drafts are in 2nd Brain. | Founder sends. |
| DECISIONS #4 · BACKLOG #6, #16, #20 · #526/GP-502 | Approve the benchmark survey instrument, then field it and publish the report | C | DRAFT in `docs/marketing`. | Founder approves. |
| DECISIONS #8 · BACKLOG #13 | Ad budget for Google Ads and LinkedIn | C | Fix the #802 copy before any ads run. | Founder sets the spend. |
| DECISIONS #9 · BACKLOG #7 | First franchise target. The agent recommends Steamatic. | C | The letter is drafted. The association doc's seat price conflicted with the live page. | Founder picks the target. |
| Seat-price conflict · BACKLOG #9 | Three seat-price schemes exist; the live page says $299/5, $799/15, $2,499/25 | C | Also: the "+$49/seat" labels don't match checkout, which charges each extra seat at the full tier price (pricing section). | Founder confirms pricing; the agent aligns the code. |
| Trial contradiction | Checkout creates a 7-day trial, but `entitlements.ts:42` says "CARSI does not sell an individual trial today" | C | Pricing section. | Founder: trial yes or no. |
| DECISIONS #12 · BACKLOG #25 | Level names for the tier ladder | C | No default. | Founder names the levels. |
| DECISIONS #13 · BACKLOG #23 | Weekly Research Notes page | C→B | The default is YES at Gate 1. | Proceed on the default when Gate 1 is reached. |
| DECISIONS #14 | Paywalled-journal budget | C | The default is open-access only. | None. |
| DECISIONS #19 | Does CCW still owe its customers free entry? | C | A partnership term. | Founder. |
| DECISIONS #20 · branch `feat/ccw-roadshow-pay-to-play` | Roadshow pay-to-play flip | C (and partly D) | **The code is not on main:** `git grep ROADSHOW_PAYMENT_REQUIRED` finds only docs. The branch is on neither origin nor this Mac; the 26/08 handoff puts it in the `D:\CARSI` worktree on the Windows PC. Brisbane (4–5 Sep) has passed. | Founder: are more roadshows planned? If yes, recover the branch from the PC and review it; if no, close. |
| DECISIONS #21 · BACKLOG #11 | A free course to feed the email-capture funnel | C | All catalogue courses are `isFree: false`. | Founder pricing call. |
| BACKLOG #17 | RestoreAssist bundle (train, document, get listed) | C | Pricing and packaging decision. | Founder. |
| MAILTRAP boot gate | App boots without an email transport, with no alert | C, B | `boot-env.ts` does not require `MAILTRAP_API_KEY` (BACKLOG disc. 26/08). | Founder OKs making it a boot requirement; the agent implements. |
| #611/GP-509 · GP-449 | Security-remediation deploy runbook; ops window (rotate the carsi-db `doadmin` password, retire a Vercel deploy) | C | In Progress since July, `rana-handoff`. | Founder or Rana. |
| GP-439 | Lock the 6 founder inputs for the Revenue & Credential Integrity release | C | Urgent, In Progress since 15/07. | Founder. |
| #724/GP-538 | Day 0: land the directive text, gather the numbers | C | `needs-phill-signoff`. | Founder. |
| #755/GP-556 | WS3: RestoreAssist bridge (one page, one email, one webinar) | C | Needs GO. | Founder. |
| #718/GP-535 | Publish the AU/NZ Restoration AI Skill Pack ("revenue today") | C | Public publishing plus pricing. | Founder. |
| #660/GP-522 | Sector-training campaign: approve and release batch 1 | C | Urgent, In Progress. | Founder approves. |
| #795/GP-580 · #796/GP-581 | Storm-season campaign; moisture-meter courses plus the Plaud pipeline | C, B | The agent can draft; publishing needs approval. | Draft, then founder approval. |
| #474/GP-491 · #477/GP-494 · #473/GP-490 · #476/GP-493 | Certification scheme and white-label epics, plus their MVPs | C | `needs-phill-signoff`. | Founder. |
| #634/GP-516 · #635/GP-517 · #632/GP-514 | H5 course positioning, citation policy, efficacy-claim boundary | C | Compliance-adjacent. | Founder rulings. |
| #633/GP-515 | Intro-video pipeline: Remotion + Artlist or HeyGen? | C | Records conflict. | Founder. |
| #597–#601/GP-504–508 | Media wave 1: five course intro videos (Mac render) | C, B | Artlist credits cost money (cost gate); render is agent work. | Founder OKs credits; agent renders. |
| #629/GP-511 | Margot phone agent | C | New vendor or cost. | Founder. |
| #466/GP-483 | Real Gemini image generator (replace the stub) | C, B | Paid API. | Founder OKs cost. |
| #765/GP-560 · #766/GP-561 · #771/GP-565 | Goal cards: AI runtime, business coaching, insurer training | C | Drafts that need shaping. | Founder. |
| GP-448 | WS4 post-E1 dispatch: members engine and Search Authority | C | Founder acceptance first. | Founder. |
| #412/GP-464 | Unite-Group bidirectional API: design decision | C | Low priority. | Founder. |
| #451/GP-468 · #450/GP-467 · #454/GP-471 · #487/GP-495 | New courses: indoor environment, timber floor, psychrometry, documentation integrity | C, B | They need source content (Mona) and founder review. | Wait for sources. |
| Healthcare courses (BACKLOG disc. 01/09, 09/09) | Four healthcare and aged-care courses | C | Blocked on Mona's source files. | Wait for sources. |
| pilot/carsi-courses-gyb-20260724 (local) | GYB "modern-and-ai-websites" course (N6) | C | 6 commits, 14 files, no PR. Its scope may not be CARSI's. | Founder: keep or drop. |
| feat/frontdesk-phase3-voice-server (local) | Voice write-path hardening | C/D | 3 commits, no PR. Voice was decided OFF (DECISIONS #23). | Close, unless GP-511 revives voice. |

## B. An agent can finish (code, no founder input)

| ID / source | Title | Class | Evidence | Next action |
|---|---|---|---|---|
| **BACKLOG #8/#10/#11 · branch `fix/carsi-guards-metrics-proofpack`** | **RWR metric, proof-pack Unicode fix, recert email visibility: marked "done" in BACKLOG but NOT on main** | B | `git grep` on main finds no code hits for `report:rwr` or `emailsSent` (only docs). The branch is on neither origin nor this Mac; the handoff puts it on the PC at `D:\CARSI`. | Recover the branch from the PC, rebase, put it through the gate. Correct the BACKLOG rows. |
| branch `feat/carsi-leather-and-ai-courses` | Two draft courses (Leather $275, AI $220) | B, C | Not on main (no leather hit in `git grep`). On the PC only. | Recover and review. Prices are founder-set. |
| #814/GP-592 | `/courses?discipline=CCT` ignores the filter | B | `cli-agent-ready` | Fix and test. |
| #815/GP-593 | Free enrol forces a 6-step profile before the first lesson | B | `cli-agent-ready` | Fix. |
| #816/GP-594 · GP-378 | `/onboarding` and `/signup` return 404 | B | `cli-agent-ready` | Add redirects. |
| #813/GP-591 | Parent: stranger → first-course walk | B | Urgent, In Progress. | Close once the three children land. |
| #793 | 18 SEO course cards show a price of 0 for paid courses, and the parity guard can't catch it | B | Carried over from the 08/09 handoff. | Fix the cards and the guard. |
| #784 | The "Free Library" on `/pricing` promises 10 items with no delivery path | B, C | Detail is in the Linear comments. | Audit. If nothing is behind it, remove the claim (founder may want to supply content). |
| #783 | Four unauthenticated-surface findings from the 06/09 sweep | B | Detail is in the comments. | Fix all four. |
| #762 | Four student-journey fixes prepared (discovery, double charge, renewal 404, quiz lockout) | B | Not verified whether they landed; the double-charge fix is on main via #812. | Diff against main and ship what's left. |
| Renewal reminders for memberships | No `invoice.upcoming` handling and no membership renewal email | B | Pricing section: the grep found zero hits, with a positive control. | Build it before the subscription flip. |
| `verify-go-live-readiness` | The status-code check can't catch a DigitalOcean 504, and team/org routes aren't covered | B | BACKLOG note on #4, and the pricing section. | Assert the exact status; add the team and org checks. |
| BACKLOG #12 | NRPG directory launch prep | B | "ready" | Work it per the SPEC §2 audit-first sweep. |
| BACKLOG #19 | NZ locale pass | B | ready | Build. |
| BACKLOG #21 → #22, #28 | Evidence-layer template, then References block, then retrofit | B | The template as written fails `verify:standards-claim` (disc. 16/08). | Reword the template headings first. |
| BACKLOG #24, #27 | Findings-to-course mapping; E-E-A-T metrics in the Monday pulse | B | ready | Build. |
| BACKLOG #26 | Reference PDFs in the employer proof pack | B | Depends on the proof-pack Unicode fix, which is **not on main** (see the first row). | After recovery. |
| BACKLOG #15 | Telegram cockpit: RWR + approvals | B | After #4 and the RWR metric. | Blocked. |
| #776/GP-568 | Visibility ramp goal: 100% indexed, complete schema, cited in AI answers | B | goal-card | Plan and execute. |
| #652/GP-520 | Freeze the v5 source-package spec and get an independent PASS | B | Needs a review lane. | Run the gate. |
| #662/GP-524 | Replace the contaminated industrial course with a sourced AU draft | B, C | Todo, High. | Draft (`cecHours: 0`), then founder review. |
| #630/GP-512 | Seed-catalogue changes merged to main are silently inert | B | High. | Fix, or document the prod path. |
| #631/GP-513 | Learning assets marked Done never reached prod | B, C | Needs a prod seed. | Build a list; founder runs the prod seed. |
| #787/GP-575 · #788/GP-576 | npm advisories: browserslist, fflate | B | Pi-SEO | Bump the dependencies. |
| #773/GP-566 · #768/GP-563 | Orphaned-payment audit gap; wrong test path in a comment | B | P2 | Fix. |
| #742/GP-552 | Check the a11y missing-alt finding without a database | B | Low | Verify. |
| #745/GP-553 | Vercel previews return 500 (boot guard) | B/D | Hosting is DigitalOcean; Vercel is being retired. | Probably close. Confirm previews are unused. |
| #683 | GP-team routing hygiene (compliance delivery audit #2) | B | Open since 21/08. | Triage. |
| #676 · #679 | Release-gate tooling: false positives; swarm review prints PASS despite FAILs | B | These live in `~/.claude`, not CARSI. The hook blocked 4 read-only commands this session. | Move to the estate repo and fix there. |
| CRT/RRT label (BACKLOG disc. 03/09) · local branches `worktree-agent-a8ac09706e75db2a5`, `pr485`, `temp-main` | CRT is Color Repair Technician; CRT→RRT rename | B | Local branches from 08/07 carry a "CRT → RRT rename"; 64–67 of their files still differ from main. | Re-check against the current catalogue; redo on a fresh branch. |
| Team seat billing | "+$49/$39/$29 per seat" labels vs checkout billing each extra seat at the full tier price | B, C | Pricing section (`teams/checkout` :7-11). | Founder confirms pricing; agent adds per-seat Prices. |
| `pro_annual` comingSoon/href mismatch (P3) | The type comment's contract isn't enforced | B | BACKLOG disc. 26/08. | Tidy. |
| Discount fallback (P3) | A corrupted discount silently charges full price | B | `local-course-checkout.ts:70` | Add a log line. |
| LCP performance | LCP is 3.3–4.1 s against a 2.5 s target; the home page measured 38.5 s | B | BACKLOG disc. 17/08. Not re-measured. | Diagnose. |
| CI-P1-001 | `test:unit` worker-start flake under load | B | Machine-specific. | Rule: don't run the gate while a reviewer is running. |
| E2E hero copy drift | Three specs expected an old H1 (disc. 20/08) | B | Not re-checked this session. | Verify; fix if still red. |
| Five CARSI skills not on main | `feat/carsi-agent-skills-additive` | B | Branch not seen on origin in this pass. | Land the skills without the YAML guard. |
| Deploy docs | Three production deploy guides describe stacks that don't exist (banner added) | B | Low | Consolidate into one. |
| #35 scanned-count contract | Nine guards still don't report how many files they scanned | B | Standing practice. | Apply when each guard is next touched. |
| `.env` `DATABASE_URL` | Local env points at a dead Supabase pooler | B | Local setup only. | Fix the local env. |
| Local branches with no PR | `fix/ra-4190-turnstile-skip-observability` (1 commit) · `fix/carsi-cec-registry-only-gate-gp498` (4, **E**) · `fix/iicrc-cec-autosubmit-fail-closed` (2, **E**) · `pilot/carsi-cec638-20260724` (1, **E**) · `pilot/carsi-course-infra-20260724` (2, **E**, guard scope for `data/media`) · `pilot/carsi-media-manifests-20260724` (37 files) · `pilot/carsi-courses-integration-20260724` (34 commits, 73 files) · `pilot/carsi-checkout504-20260723`, `codex/carsi-checkout-release-20260724`, `fix/checkout-stripe-timeout-20260724` (checkout hardening) · `overnight/carsi-floorcare-video-20260725-020511` (5) · `audit/carsi-course-completion-20260812` (docs) · `chore/nexus-agents-bridge` · origin `carsi/t_722841fc…` (docs evidence manifest) | B (triage) | All have unique commits and no PR. Main has since moved a lot, especially checkout (#812) and the CEC seed fail-closed work (#769/#777), so several are **probably superseded. This was not proven file by file.** | Triage each: diff its intent against main, then salvage or close. |

## A. Ready to merge now

| ID | Title | Class | Evidence | Next action |
|---|---|---|---|---|
| — | **None.** | — | Zero open PRs (checked with a control, see §0). | — |

## D. Stale or superseded — recommend closing

| ID / source | Title | Class | Evidence | Next action |
|---|---|---|---|---|
| #726–#733 / GP-540–547 | WS1 fixes 1–7 plus hygiene | D | #737 merged (fix 1). **#750 merged 03/09**, bringing in #739–#748 (fixes 2–7 and hygiene). On main: `csp.ts:57-58` now allows YouTube frames and Cloudinary media. Linear still shows them "In Review"/"In Progress". | Close the GitHub issues and the Linear tickets. |
| #736/GP-550 | Voice assistant on/off | D | Decided OFF on 03/09; widget mount removed in #751 (merged). | Close. |
| #725/GP-539 | WS1 parent | D (after children) | Only #734 (E) and #735 (C) remain open. | Close when those two close, or re-parent them. |
| #806 · #807 | Guest locked out after paying; double charge | D | Fixed by **#812, merged 13/09**; #810 merged 11/09. CI on main is green (`cded8a81`). The live site was not checked this session. | Close after one live check. |
| #656/GP-521 | "Fail-closed static-copy guard — DRAFT PR #655 needs human merge" | D | `gh pr view 655`: **MERGED 25/07**. | Close. |
| #778/GP-569 | GP-567 run 1: re-run the review and push | D | PR #786 **MERGED 08/09**. | Close. |
| #494 | Truckmount course: shipped | D | The title says shipped. | Close. |
| #714/GP-534 | Day run 26/08 | D | A dated, one-off run. | Close. |
| BACKLOG #14 | AU price-anchoring page | D | **#785 merged** ("AU training-cost page"); GOAL 09/09 confirms. BACKLOG still says "ready". | Mark done. |
| DECISIONS #11 · GP-554 | Refund terms and a `/refund-policy` page | D | GP-554 Done; #757/#759 merged; `refund-policy/page.tsx` is on main. | Move to Decided. |
| DECISIONS #18 | Melbourne/Sydney dates | D (verify) | #789 merged 08/09: "correct Brisbane and Sydney dates…". | Confirm, then move to Decided. |
| DECISIONS #5, #6, #7 | Marketplace, Lucide, accessibility target | D | Their defaults were already applied (DECISIONS notes). | Move to Decided. |
| BACKLOG #37 | Lint backlog | D | Already CLOSED in BACKLOG. | None. |
| GP-355 | Adopt shadcn and an "IICRC palette" | D | Low priority, backlog since June. The name conflicts with the brand rules, and the founder dislikes the Tailwind look. | Close. |
| GP-119 | Phase 23: course idea catalogue (`unverified-complete`) | D (verify) | Backlog since July. | Verify, then close. |
| GP-354 | Dashboard design refresh (P3) | D/B | Low priority, stale since July. | Close or park. |
| Remote branches whose PRs were **squash-MERGED** (about 40 since 01/08) | e.g. `cursor/guest-checkout-lockout-d48a` (#812), `fix/guest-checkout-lockout` (#810), `fix/next-critical-rce-and-sharp` (#811), `fix/iicrc-approved-copy-forbidden` (#805), `fix/carsi-seo-card-live-defects` (#798), `feat/seo-course-cards-batch(-2)` (#790/#792), `fix/ccw-brisbane-sept-dates` (#789), `phillmcgurk/gp-567-…` (#786), `feat/au-training-cost-anchor` (#785), `fix/guards-scan-untracked-files` (#772), `fix/orphaned-payments-false-positives` (#774), `fix/live-cec-guard-inside-app` (#782/#797), `fix/live-iicrc-branding` (#763/#764), `fix/gp519-cec-seed-fail-closed` (#769/#777), `worktree-model-registry-opus5` (#760), `fix/public-copy-designation-acronyms` (#758), `worktree-ws1-integration` (#750), `feat/refund-policy-and-support-pages` (#757/#759), `fix/voice-widget-off` (#751), `fix/npm-audit-prisma-cli-overrides` (#752), `guard/live-catalogue-licence` (#674), `docs/stopper-register` (#681), `fix/guards-can-fire` (#680), `fix/gp-523-…` (#672), `fix/npm-audit-*` (#664/#673), `docs/engine-*` (#666/#667), `fix/e2e-credentials-stale-redirect` (#665/#668), `carsi/youtube-migration-video-embed` (#691), `fix/carsi-public-surface-iicrc-branding` (#657), `fix/carsi-llms-cec-claim` (#658), `docs/carsi-session-260826` (#717) | D | `scratchpad/absorb.py` shows a MERGED PR for each head. Files that still differ from main are later edits on main, not unmerged work. | Delete the remote branches. Human-gated: branch deletion. |
| Remote branches whose PRs were **CLOSED as superseded** | `worktree-ws1-{csp-media,draft-courses,quick-enrol,lesson-footer,roadshow-dates,wizard-landing,hygiene-csp,hygiene-auth,wizard-licence-copy}` (all replaced by #750); `fix/carsi-iicrc-guard-line-wrap` (#804, replaced by #805); `chore/intro-video-results-*` (#684/#685/#686/#688, plus one with no PR); `feat/carsi-ailabs-adoption` (#663); `carsi/t_3419c7d9…` (duplicate of #691) | D | The PR close comments name their replacements (e.g. #804 → #805). | Delete. |
| `archive/overnight-gate0-20260818`, `archive/vacuous-cli-guards-20260819` | Archives kept on purpose | D (keep) | The `archive/` prefix is the repo's convention. | Keep; don't merge. |
| Local branches with a merged PR (about 60, July–Aug) | e.g. `feat/carsi-static-cec-copy-guard` (#654/#655), `fix/carsi-cec-gate-clean` (#651), `overnight/…-203347` (#650), `…-234837` (#649), `codex/ccw-paperless-checkin` (#648), `recover/carsi-local-2026-07-13` (#586), and the #486–#558 series | D | The MERGED PR is listed beside each in the absorb output. | Prune locally. |
| About 170 older branches (before July locally, before August on remote) | e.g. `codex/carsi-*` (June), `pidev/*` (May), `origin/master`, `origin/baseline/pre-session`, `origin/bron/*` (March) | D (candidate) | **Not checked one by one this pass.** The only evidence is their age and the 368-commit gap to main. | Run `scratchpad/absorb.py 2026-01-01 -r` before any deletion. |
| 13 stale worktrees | `~/.codex/worktrees/*`, `~/pilot-worktrees/*`, `~/carsi-*`, `~/Documents/Codex/2026-07-*` | D (candidate) | Their HEADs are from July to early August. | Prune after triaging the B-list branches they hold. |

---

## Pricing, subscriptions, memberships — what exists and what is missing

Read from `origin/main` @ `cded8a81` by a read-only agent. File and line citations were spot-checked in part.

**What exists (built and switched off)**
- **Plans:** `src/lib/lms/pricing-tiers.ts`.
  - `pro_annual` costs $795/year (`priceCents: 79500`) and is marked `comingSoon: true`.
  - Team tiers, all yearly and all marked `comingSoon`:
    - Starter: $299 for 5 seats (+$49 per extra seat)
    - Growth: $799 for 15 seats (+$39)
    - Full library: $2,499 for 25 seats (+$29)
  - Single courses cost "from $20".
- **Routes:**
  - Individual: `app/api/lms/subscription/{checkout,enroll,status,portal}`. Checkout gives a 7-day trial, allows promo codes, and blocks duplicate memberships and duplicate open checkouts.
  - Teams: `subscription/teams/{checkout,enroll,status,expand-seats}`.
  - Organisations: `subscription/org/{checkout,enroll,status}`.
  - Team management: `app/api/lms/teams/*`, 7 routes.
- **Stripe Price names:**

  | Env var | Lookup key |
  |---|---|
  | `STRIPE_PRICE_PRO_ANNUAL` | `carsi_pro_annual` |
  | `STRIPE_PRICE_TEAMS_STARTER` | `carsi_teams_starter` |
  | `STRIPE_PRICE_TEAMS_GROWTH` | `carsi_teams_growth` |
  | `STRIPE_PRICE_TEAMS_FULL_LIBRARY` | `carsi_teams_full_library` |
  | `STRIPE_PRICE_ORG_MONTHLY` | `carsi_org_monthly` |

  All five are listed in `.env.example`. The old name `STRIPE_YEARLY_PRICE_ID` survives only in stale Fly.io docs and scripts.
- **One flag:** `SUBSCRIPTIONS_ENABLED` (`src/lib/server/subscriptions-flag.ts`, default false) switches individual, team and org plans together.
  - While it is off, checkout, portal and seat-expansion return 503, and the pricing and subscribe pages show a disabled "Coming soon".
  - There is no separate team flag.
  - `ROADSHOW_PAYMENT_REQUIRED` is not read anywhere in the code on main.
- **Webhook:** handles `customer.subscription.*`, `invoice.paid`, `invoice.payment_failed`, refunds and disputes (`subscription-webhook.ts`).
- **Access:** an active or trialing subscription unlocks every course (`entitlements.ts:167`), and past_due keeps access for 7 days. Per-course checkout returns 409 when the course is already included in the membership.
- **Models:** `LmsSubscription`, `LmsTeamSubscription`, `LmsOrgSubscription`, `YearlyMembershipGrantClaim`.
- **Admin:** a manual grant page at `/admin/yearly-membership`.
- **Renewal handling:** customer portal, cancel-at-period-end, seat-expansion proration, and a renewal analytics event.

**What is missing before yearly subscriptions can be sold**
1. **Founder-only setup** (DECISIONS #2, after #17):
   - create the Stripe Prices for the 5 lookup keys
   - enable the webhook events: the 5 subscription/invoice events plus `charge.dispute.closed`
   - run the Test Clock checklist
   - set the flag
2. **No renewal reminder for memberships.** There is no `invoice.upcoming` or `trial_will_end` handling. The only reminder emails are for certifications.
3. **No Stripe Tax** (`automatic_tax`/`tax_behavior` don't appear in code). GST is handled only by setting each Price as tax-inclusive.
4. **The team extra-seat price shown doesn't match billing.** Checkout adds extra units of the tier Price instead of a per-seat Price.
5. **The trial policy contradicts itself.** Checkout creates a 7-day trial, but the entitlements comment says there is no trial.
6. **The go-live script only checks the individual plan.** It also can't tell a DigitalOcean 504 from the expected 503.
7. **Refund policy:** the annual membership clause exists; trial and seat-reduction terms were not confirmed.
8. **Monthly membership:** none exists; only the org plan is monthly.
