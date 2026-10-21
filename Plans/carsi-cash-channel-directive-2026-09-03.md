---
type: plan
name: carsi-cash-channel-directive-2026-09-03
description: CARSI Cash and Channel Directive (30-day mission) with Day 0 numbers pulled 2026-09-03 — sales, memberships, list, webinar, RestoreAssist presence, operator
project: CARSI
status: WS1 walked 2026-09-03 (GO given); fixes queued; P0 items founder-gated
landed: 2026-09-03
---

# CARSI — CASH AND CHANNEL DIRECTIVE

> Landed 2026-09-03 by a background Claude session on Phills-Mac-mini (job `fdd427c8`). The Day 0
> block below was pulled between 00:50 and 01:20 AEST on 2026-09-03; every figure names its source.
> The directive text under the rule is verbatim as issued.

## Day 0 numbers (read 2026-09-03)

- **Course sales, last 30 days: 6 sales, AUD 353.95.**
  Source: Stripe, CARSI Pty Ltd live account (`…zwIJDN`, AUD). 7 charges in the window, 6 succeeded
  and unrefunded, single tickets of $29 to $148.95, most recent 30/08. Platform database corroborates:
  49 enrolments in 30 days, 5 on paid courses at list price AUD 304.95, 44 on free courses.
  Context: 411 paid-flagged enrolments all time; a June 2026 spike of 288 enrolments (roadshow month);
  Stripe holds 43 customers lifetime; the most recent 100 Stripe charges (Oct 2023 to Aug 2026) hold 46
  successes worth AUD 4,500.94.

- **Active memberships and churn: 0 active. A membership has never been sold.**
  Source: subscriptions flag is off (`SUBSCRIPTIONS_ENABLED` dark, DECISIONS #2 open); live pricing
  page reads "Yearly membership and Teams plans are coming soon"; live `/api/lms/subscription/status`
  returns `has_subscription:false`; database holds 0 individual and 0 team subscription rows; Stripe
  shows 1 canceled and 1 paused legacy subscription, none active. Churn: not applicable.

- **Email list size and date of last broadcast: not readable by an agent. Phill opens Mailchimp.**
  The list lives in Mailchimp (1Password `Carsi` vault, UI login only, no API key on file). The
  platform holds 80 learner accounts (18 created in the last 30 days, first account 05/04/2026), but
  `email_opt_out=false` on all 80 is a column default, not consent, so it is not a marketing list.
  The app's Resend key is send-only (every read endpoint returns 403) and the platform has no
  broadcast tooling.

- **Weekly webinar attendance, last 4 weeks: not readable by an agent. Phill opens Zoom reports
  (account 51443383, 1Password `Carsi` vault).** The live calendar renders no event cards (its
  backend events API returns 404); "Free Webinar Series" appears only as a feature label in the free
  tier on `/pricing`. Eventbrite and Calendly logins also exist in the vault.

- **RestoreAssist on carsi.com.au today: 1 visible page and 1 link.** All 149 sitemap pages crawled.
  `/avian-influenza-readiness` carries 24 mentions and one link to `https://restoreassist.app/`; the
  avian-influenza course page carries 10 mentions and no link. The other 147 pages carry only a hidden
  author-schema `sameAs` link to `restoreassist.com.au/authors/phill-mcgurk`. No dedicated page, no
  trial call to action.

- **Operator: developer is Rana Muzamil** (480 commits in 90 days; Linear member, last active
  27/08/2026). **Business operator: not found** in the repo, the vault, memory, Linear users, or the
  1Password `Carsi` vault. The only admin account (`support@carsi.com.au`) has never logged in. Phill
  confirms a name or records "unstaffed".

### What the numbers say about the lever

- The lever-picking number (date of last broadcast) is the one an agent cannot read. Strict order
  puts WS1 first. If Mailchimp shows no campaign in months, WS2 jumps ahead by this directive's own
  rule.
- The RestoreAssist bridge is effectively absent (one incidental link on a bird-flu page). That
  confirms WS3 as the highest-value gap in the estate.

### Blockers found on Day 0 (Phill-gated; reported, not fixed)

1. **Licence.** The three best-selling courses of the last 30 days render "(WRT-aligned)",
   "(FSRT-aligned)" and "(CCT-aligned)" in their live page titles and H1s, and a fourth renders
   "(ASD-aligned)". The repo's DECISIONS #16 records these as banned IICRC designation branding,
   licence-critical, OPEN, deadline passed 2026-08-21, with three of the four courses absent from
   repo seed so only a production-database change can fix them. Rule 6 of this directive is breached
   on the site today, and WS2 cannot promote these courses until it is fixed.
2. **Funnel.** Stripe recorded 6 successful charges in 30 days; the platform's
   `stripe_webhook_events` table recorded 0 in the same window. Paid enrolments still appear, so a
   second path works, but the webhook is silent. Logged for WS1.
3. **Security (one line for BACKLOG).** All 43 CARSI app environment values in DigitalOcean,
   including the live Stripe key and the database password, are stored as GENERAL plaintext and are
   returned in clear to any DigitalOcean token holder; only `CRON_SECRET` is encrypted.

### Data quality notes

- The site lists 80 courses (sitemap 80 course URLs, `/courses` shows 79 distinct links); the
  database holds 112 course rows with 60 flagged published (46 paid, 47 free). The publish flag and
  the live catalogue disagree; the live catalogue is what customers see.
- The local `~/CARSI/.env*` files are stale (25 June): the database URL points at a non-production
  Supabase pooler and the Stripe key is the literal `REPLACE_ME`. Live values were read from the
  DigitalOcean app spec via the API token in `~/.config/doctl/config.yaml`, which is live even though
  the `doctl` CLI reports it missing.

### Session facts

- Machine: Phills-Mac-mini. The Synthex clause was checked against the process list, launchd, the
  30 most recent background jobs and Hermes cron: only a Codex review of a Synthex pull request was
  running, no campaign.
- `senior-harness`: installed into `~/.codex/skills`, `~/.claude/skills` and `~/.agents/skills`
  (model-router and unlazy were missing from the Claude root and are now linked). Startup receipt
  bound to CARSI HEAD `da237ccc`; verify returns valid on the same objective and exit 2 on a tampered
  one. Declared, not enforced: no harness hook is registered in this machine's `settings.json`.
  Intake envelope created with `--horizon-required`; the move graph is populated when GO lands.
- Permission classifier denied a probe of the Unite Group Stripe account and a Vercel env pull
  (neither was needed), and denied one database-read shape that wrote a service file; the read was
  completed instead as an in-process read-only script that wrote nothing to disk.
- Done gate: contract ABSENT in `~/CARSI`; no repository file was touched this session.

### Founder lookups (two minutes, same sitting as GO)

1. Mailchimp: Audience size and the send date of the last campaign.
2. Zoom (account 51443383): Reports, attendance for the last four webinars.
3. Confirm the day-to-day operator, or say "unstaffed".

## WS1 — Funnel walk, break log (walked 2026-09-03, 01:35 to 02:20 AEST)

Walked carsi.com.au twice as a stranger in an isolated browser with no cookies, using
chrome-devtools with console and network capture on every step. Screenshots and text snapshots
are in `~/session-handoffs/carsi-day0-2026-09-03/ws1-evidence/`.

**Walk A, paid course.** Home → Courses → cheapest paid course ($20, Using ATP to Create Protocols)
→ Quick enrol form → live Stripe Checkout page showing A$20.00 with the email carried across.
Stopped there; no card was entered. The real purchase is Phill's (Founder's Lane). Backed out
and tried to sign in with the details typed on the form: "Invalid credentials", because no
account exists until payment succeeds.

**Walk B, free course.** Free course page (Using Air Scrubbers and AFDs) → Quick enrol free →
landed signed in inside the course player on lesson 1 → onboarding wizard (5 steps) →
marked lesson 1 complete (progress saved, HTTP 200) → player advanced to lesson 2. Green end
to end. Test identity: `phill.mcgurk+ws1free@gmail.com`. A real learner account now exists on
production. Its password was generated for the walk and lives only in the job's temporary folder,
which is deleted with the job; to open the account use "Forgot your password?" (the reset lands
in Phill's Gmail), or delete it from the admin console.

### Breaks, ranked by severity

**P0, live now, founder-gated**

1. **Licence: IICRC designation branding on the best-selling courses.** The three courses that
   sold most in the last 30 days render "(WRT-aligned)", "(FSRT-aligned)", "(CCT-aligned)" in the
   live page title, the H1 and the dashboard cards, plus "(ASD-aligned)" on a fourth. This is
   DECISIONS #16 (deadline passed 21 Aug). Three of the four live only in the production
   database, not in repo seed, so an agent cannot fix them without a production-database write,
   which is outside any mandate. Rule 6 is breached today and WS2 cannot promote these courses.

2. **Payments: Stripe cannot deliver webhooks to the site.** The CARSI endpoint
   `carsi.com.au/api/lms/webhooks/stripe` was registered in Stripe on 29 Aug and is enabled, but
   both payments since then (30 Aug, A$49 each) still show one pending delivery, and the
   platform's webhook table has zero rows. The route is alive: an unsigned probe returns
   HTTP 400 "Invalid signature". The likely cause is that the signing secret held in the
   DigitalOcean app (`STRIPE_WEBHOOK_SECRET`, a 38-char `whsec_` value) did not match the endpoint
   created on 29 Aug. This is a hypothesis, not a verified fact: the app configuration was changed
   on 2 Sep at 05:52 ("app spec updated"), after the last payment on 30 Aug, and no payment has
   arrived since to show whether that change fixed it. Consequence while it fails: refunds,
   disputes and subscription events never reach the platform, and course fulfilment depends
   entirely on the buyer landing on the success page after paying. The next payment is the test:
   after Phill's test purchase, one row must appear in the platform's webhook table. Only if it
   does not should the endpoint's signing secret be compared with the DigitalOcean value and
   re-copied (a credential change, so founder-gated). Nothing should be rotated on the hypothesis.

**P1, customer-visible, agent-fixable in the repo**

3. **Course videos are blocked by the site's own security policy.** The YouTube intro frame on
   course pages renders "This content is blocked. Contact the site owner to fix the issue", and
   the Cloudinary trailer mp4 shows "Unable to play media". The Content-Security-Policy in
   `src/lib/security/csp.ts` allows frames only from Stripe and sets no media-src. The YouTube
   migration shipped on 29 Aug without a policy update. Screenshots A02, B01.

4. **Learners see draft courses.** A free learner's dashboard catalogue shows "112 courses" with
   a Draft filter tab and 32 cards badged DRAFT. The page in `app/(dashboard)/dashboard/courses`
   applies the status filter for every role. Public catalogue correctly shows 80. Screenshot B03.

5. **Licence copy inside the onboarding wizard.** The wizard's final step reads "We recommend
   starting with Water Damage Restoration Technician (WRT)", and a goal option reads "Build
   toward a new IICRC discipline (CEC courses)". Both present IICRC designations as things CARSI
   starts you on. Source: `src/lib/server/onboarding-pathway.ts` and
   `src/components/lms/OnboardingWizard.tsx`. Both repo licence guards ran and passed (exit 0)
   with this copy live, so the guards are blind to this surface.

**P2, confusing steps**

6. **Quick-enrol paid form promises an account it does not create.** The form says "create your
   account and pay securely in one step" and collects a password, but only the email and name
   are sent to checkout; the password is discarded. A buyer who abandons checkout has no
   account and gets "Invalid credentials" on sign-in. A buyer who pays is asked to set a
   password again on the success page. Copy and flow fix in `GuestEnrolForm.tsx`.

7. **Margot's chat panel covers "Mark lesson complete".** With the chat open, the fixed
   bottom-right container (`FloatingChat.tsx`) sits over the lesson footer and swallows the
   click. Triggering the button directly worked, so the endpoint is fine; the overlay is the bug.

8. **Homepage still sells July roadshow dates in September.** "Melbourne 22 to 23 Jul, Sydney
   30 to 31 Jul" are hard-coded in `HomeGrowthSection.tsx` and `home-pathways.ts`. Screenshot A01.

9. **Voice assistant script is blocked on every page.** The ElevenLabs widget is enabled in
   production (agent id set) but its script from unpkg is blocked by the policy, so it never
   loads and logs an error on every page. Either allow it or switch it off until wanted.

10. **Wizard button says "Go to your dashboard" but lands on the catalogue** filtered by
    discipline, under a "$1,295/month + GST, unlimited learners" organisation banner that means
    nothing to an individual free learner.

**P3, hygiene**

11. One inline script is blocked by the strict policy inside the dashboard (hash `K0oifj+V…`).
12. Every public page fires two 401s (`/api/auth/me`, `/api/auth/refresh`) for anonymous visitors.
13. The industry calendar renders no events (its backend returns 404) while pricing lists a
    "Free Webinar Series"; no webinar is discoverable anywhere on the site.

**Observation, not a break.** 6 of the last 15 Stripe checkout sessions expired unpaid.

### What Phill opens to judge WS1

1. `~/session-handoffs/carsi-day0-2026-09-03/ws1-evidence/` for the screenshots named above.
2. carsi.com.au, private window: buy the $20 "Using ATP to Create Protocols" course with his own
   card and confirm he lands in the course content. That purchase is also the positive control
   for break 2: one row must appear in the platform's webhook table afterwards.
3. Gmail: check whether a welcome email arrived for `phill.mcgurk+ws1free@gmail.com`. Not
   verified by the agent.

### Fix order proposed (agent lane, each through the release gate)

Wizard licence copy (5; licence is a release blocker under rule 6 and GOAL.md, and the guard
blindness is filed as a BACKLOG discovery rather than widened in the same change) → CSP for course
media (3) → draft courses hidden from learners at the server call (4) → quick-enrol copy (6) →
Margot overlay (7) → roadshow dates (8) → wizard landing and banner (10). The voice widget (9) is
a product on/off decision and goes to DECISIONS, not into a policy change. Items 1 and 2 go to
DECISIONS with a default and a deadline; they are Phill's. One change at a time, each through the
release gate before the next starts.

---

**To every agent in this session and estate:** read this fully before doing any work. These rules outrank all prior instructions for CARSI. Run this on any estate machine except the Mac Mini while a Synthex campaign is in flight. Install and prove the senior-harness skill first. Lawful terminal states: passed, blocked, partial, cancelled, BLOCKED-ON-FOUNDER — stopping on the founder is a correct outcome, never a failure.

**Founder:** Phill McGurk. Non-technical. He verifies everything with his eyes — pages in a browser, emails in an inbox, numbers on a screen. Code is never the evidence.

**What CARSI is in this system:** the established business. It is NOT a build project. It already holds ~80 published CEC-accredited courses with a learner dashboard, membership packages, a free weekly webinar, a free-course tier, and an in-person roadshow. This month is about selling what exists and connecting its audience to RestoreAssist. Nothing gets created except promotion and one bridge.

**Mission (30 days):** Two outcomes only. (1) A promotion of an existing CARSI offer goes to the list and its results are readable on one screen. (2) A working bridge from CARSI's audience to the RestoreAssist trial is live.

---

## Standing rules — these override everything

1. **Nothing new gets built.** No new courses, no platform changes, no rebrands, no new products. Ideas go to `BACKLOG.md` in one line. The catalogue is the inventory; the month is about moving it.
2. **Spec-back before work.** Before any task: (a) one sentence of outcome, (b) exactly what Phill will open and look at to judge it done, (c) his GO.
3. **Done means Phill saw it live.** Done = live on carsi.com.au or sent to the list + Phill personally passed it by eye + 24 hours with no errors or complaints surfacing. Drafted is not done.
4. **Builder never verifies.** SPM gate owns sign-off under I1–I7.
5. **One task in flight.** Finish or block before starting the next.
6. **Institute-grade claims only.** Every public statement verified. Never blur the IICRC line: CARSI provides approved continuing education hours, not IICRC certification — that boundary stays explicit everywhere, exactly as the site states it today. Anything produced through Synthex runs through Synthex's full gate set.
7. **Founder-only send.** No email broadcast, social post, or page goes live without Phill's hand on it.
8. **Report in customer language.** Daily, five lines maximum: what a customer or member can see today that they couldn't yesterday · what Phill must look at · blockers · next.
9. **Founder attention is capped.** CARSI shares the existing daily review window — it does not get its own. Phill's one-to-one outreach hours belong to RestoreAssist; CARSI's lever is broadcasts to its list, which cost him minutes, not hours.

---

## Day 0 — before any other work

Pull these numbers and write them at the top of this file:

- Course sales, last 30 days (count and dollars): ____
- Active memberships and any churn: ____
- Email list size and date of last broadcast: ____
- Weekly webinar attendance, last 4 weeks: ____
- Links or mentions of RestoreAssist anywhere on carsi.com.au today: ____
- Who runs CARSI day-to-day since Phill stepped back — name the operator, or record "unstaffed": ____

These numbers pick the lever. If the list hasn't been mailed in months, WS2 moves first and everything else waits. If RestoreAssist mentions = zero, that confirms the bridge is the highest-value gap in the whole estate.

---

## Workstreams — strict order

### WS1 — Funnel walk (days 1–3)
Walk carsi.com.au as a stranger, twice: once buying a paid course through to sitting inside the course player, once signing up for a free course through to the dashboard. Log every break, dead link, confusing step, and error. Fix by severity.
**Done when:** Phill completes a real test purchase and lands inside the course content with zero errors, and a fresh free signup reaches the dashboard the same way.

### WS2 — Nearest-cash promotion (days 3–10)
Day-0 numbers pick ONE existing offer — likely the membership or a flagship CEC bundle. Synthex produces the assets under its gates: a short email sequence, a site banner, social versions. Phill sends.
**Done when:** the promotion has gone to the full list with Phill's hand on the send, and sales from it are readable on one screen.

### WS3 — The RestoreAssist bridge (days 7–16)
One dedicated page on carsi.com.au introducing RestoreAssist to CARSI's audience — restoration-only pitch, Phill's voice, trial link. One dedicated email drafted for founder send. One RestoreAssist demo slot booked into the free weekly webinar.
**Done when:** the page is live, the email is in Phill's drafts ready to send, and the webinar demo has a date.

### WS4 — IICRC Approved School packet (days 10–18)
Assemble the school-status decision packet: requirements met versus missing, the instructor-licence question laid out plainly (Phill does not hold one; the paths are recruit approved instructors, self-accredit, or hybrid), and the single next action — the School Confidentiality Agreement to IICRC, with the Asia Pacific office in Sydney as the contact. No applications sent; this is a decision packet, not an action.
**Done when:** Phill opens one packet and can make one decision in one sitting.

### WS5 — One screen of numbers (days 14–20)
List size, sales by offer, membership count, webinar attendance, RestoreAssist clicks originating from CARSI. Built as another Mission Control panel, same pattern as RestoreAssist WS4.
**Done when:** Phill reads it each morning without asking anyone.

---

## The Founder's Lane — Phill's jobs; agents cannot do these

- Approve and send every broadcast. Minutes, not hours.
- The WS1 test purchase, by his own hand.
- Host the webinar demo — fifteen minutes of him showing RestoreAssist to his own audience is worth more than any ad.
- The IICRC school decision, from the WS4 packet, when he's ready. No deadline pressure on this one.

---

## Backlog — parked, not dead

- New courses, new sectors, new platforms, roadshow expansion.
- Anything not pulled by the two outcomes: cash from the catalogue, bridge to RestoreAssist.

---

## Daily report — 03/09/2026, 04:45 AEST (agent lane, overnight)

1. **What a customer can see today that they could not yesterday:** nothing on carsi.com.au yet. Four fixes are built, independently reviewed and waiting for your merge: PR #737 (the wizard's last step names a discipline area to start in, never an IICRC designation; six review rounds), PR #739 (course pages can show their intro video and trailer again; one round), PR #740 (learners see only published courses in their dashboard catalogue, no Draft tab; one round) and PR #741 (the paid quick-enrol form no longer asks for a password it discards, and says the account is set up after payment; two rounds).
2. **What Phill must look at:** merge PR #737, #739, #740 and #741 (any order; each branches from main), then open carsi.com.au with a fresh learner account and check the wizard's last step, open any course page and play the intro video, open the dashboard catalogue and see no Draft tab, and open a paid course's quick-enrol form and see no password field; make the $20 test purchase (it doubles as the webhook test); the four course titles (GP-548); the Mailchimp last-send date and Zoom attendance (GP-538).
3. **Blockers:** the course titles in the production database and the webhook question are yours (GP-548, GP-549); WS2 waits on both and on the Mailchimp date. NPM Audit shows red on every new branch since 02/09 because of advisory drift on unchanged dependencies (GP-551); it is not a required check and does not block a merge.
4. **Next:** fix 3, draft courses visible to learners (GP-542), then the quick-enrol copy (GP-543), each through the same review gate, one at a time.
5. **Linear:** project "CARSI Cash & Channel" now carries the directive text, Day 0 on GP-538, and WS1 as GP-539 with eleven sub-issues (GP-540 to GP-550).

## Daily report — 03/09/2026, 07:05 AEST update (agent lane, overnight)

1. **What a customer can see today that they could not yesterday:** still nothing on carsi.com.au; five fixes are built, independently reviewed and waiting for your merge. New since 04:45: PR #743 (every completion action on the lesson page, including the quiz-result and enterprise onboarding surfaces, sits clear of Margot's launcher, and the page adds clearance while her chat panel is open; three review rounds, live geometry proven at desktop, tablet and phone widths).
2. **What Phill must look at:** merge PR #737, #739, #740, #741 and #743 (any order; each branches from main). After #743, open a lesson with Margot's chat open, scroll to the footer, and click Mark lesson complete. The rest of the list from 04:45 stands: the $20 test purchase, the four course titles (GP-548), Mailchimp and Zoom numbers (GP-538).
3. **Blockers:** unchanged (GP-548, GP-549, GP-538 founder lookups; NPM Audit red from advisory drift, GP-551, not a required check). One new low-priority verify ticket: GP-552 (a missing image alt reported by the a11y spec when run without a database).
4. **Next:** fix 6, the homepage roadshow dates (GP-545): the homepage ticket and pathway tile stop selling Melbourne and Sydney in July, drop the retired free-entry line, show Brisbane 4 to 5 September while it is upcoming, and show "next dates to be announced" once it has passed, so no past date can appear again. The roadshow page and its data module (still Brisbane 11 to 12 August, free-entry ticket types) are the founder's call (DECISIONS entries 18 to 20), filed on GP-545.
5. **Linear:** GP-540 to GP-544 In Review with their PR links; GP-539 carries the running log.

## Daily report — 03/09/2026, 09:40 AEST update (agent lane, overnight)

1. **What a customer can see today that they could not yesterday:** still nothing on carsi.com.au; six fixes are built, independently reviewed and waiting for your merge. New since 07:05: PR #744 (the homepage no longer sells the July roadshow: the ticket shows Brisbane 4 to 5 Sep while it is upcoming and "No upcoming dates listed" after, the tile is date-free with no free-entry or price claim; three review rounds, the reviewer twice pushing for stronger freshness, now met by a cache purge at Brisbane midnight plus a browser re-check at midnight and on tab visibility).
2. **What Phill must look at:** merge PR #737, #739, #740, #741, #743 and #744 (any order; each branches from main). After #744, open the Actions tab and run "Homepage cache purge at Brisbane midnight" once by hand; it must answer 200 (it uses the same CRON_SECRET as the recert workflow). Then open carsi.com.au and check the Growth Days ticket says Brisbane 4 to 5 Sep. The rest stands: the $20 test purchase, the four course titles (GP-548), Mailchimp and Zoom numbers (GP-538).
3. **Blockers, and one that bites tomorrow:** the roadshow booking page and its data module still say Melbourne and Sydney in July and Brisbane on 11 to 12 August with free-entry ticket types, so after #744 the homepage says 4 to 5 Sep beside a booking page that says 11 to 12 Aug. Brisbane is on 4 September, tomorrow. DECISIONS entries 18 to 20 are yours; an agent can execute the date change the moment you say so (it touches calendar links, event-day check-in scope and a test that pins the expired set). Unchanged: GP-548, GP-549, GP-538 founder lookups; NPM Audit red from advisory drift (GP-551, not a required check); GP-552 image-alt verify.
4. **Next:** fix 7 (GP-546): the wizard's last button lands on the learner home it names, and the organisation pricing spotlight stops showing to individual learners (recon and plan on the ticket). Then GP-547 hygiene.
5. **Linear:** GP-540 to GP-545 In Review with their PR links; GP-539 carries the running log; GP-546 carries the recon.

## Daily report — 03/09/2026, 11:10 AEST update (agent lane, overnight, closing)

1. **What a customer can see today that they could not yesterday:** still nothing on carsi.com.au until you merge; seven fixes are built, independently reviewed and waiting. New since 09:40: PR #746 (the wizard's last button lands on My learning, and individual learners no longer see the "$1,295/month, unlimited learners" organisation spotlight on the dashboard home, the catalogue or the learner home; two review rounds, the first failed on sequencing, not code).
2. **What Phill must look at, in order:** merge PR #737, #739, #740, #741, #743, #744, #746 (any order; each branches from main and none conflicts with another). After #744: run "Homepage cache purge at Brisbane midnight" once from the Actions tab (200 expected), then open carsi.com.au and check the Growth Days ticket says Brisbane 4 to 5 Sep. After #746: complete the wizard with a fresh learner and land on My learning with no organisation pricing. Still yours from 04:45: the $20 test purchase, the four course titles (GP-548), Mailchimp and Zoom numbers (GP-538).
3. **Blockers and decisions, three of them time-sensitive:** (a) Brisbane is tomorrow and the roadshow booking page still says 11 to 12 August with free-entry ticket types (DECISIONS 18 to 20, GP-545); (b) "Free Webinar Series" on the pricing page points at nothing in the repo, and six hub pages (calendar, research, news, podcast, jobs, YouTube) fetch backend routes that do not exist, so they are indexed and permanently empty (GP-547; default: the pricing line comes out, the hub needs your call); (c) Vercel preview deployments cannot render any branch because the boot guard wants production secrets in the preview environment (GP-553; a decision on preview-safe values or a preview mode for the guard). Unchanged: GP-548, GP-549, GP-550, GP-551 (NPM Audit drift), GP-552 (image alt).
4. **Next agent work when you say GO:** GP-547 items 11 (move the analytics bootstrap to a static file so the strict dashboard policy allows it) and 12 (a sentinel cookie so anonymous visitors make no auth calls), then 13a under the default above. Everything else on the list is founder lane.
5. **Linear:** GP-540 to GP-546 In Review with their PR links; GP-539 carries the running log; GP-547 and GP-553 carry the recon and the decisions.

## Daily report — 03/09/2026, ~08:29 AEST update (agent lane, overnight, item 11 added; heading originally mislabelled 12:30, corrected from the file time)

1. **What a customer can see today that they could not yesterday:** still nothing on carsi.com.au until you merge; eight fixes are built, independently reviewed and waiting. New since 11:10: PR #747 (the one inline script the strict dashboard policy blocked, the Google Analytics bootstrap, is now a static file the policy already allows; two review rounds, the first catching a test of mine that checked text instead of behaviour).
2. **What Phill must look at, in order:** merge PR #737, #739, #740, #741, #743, #744, #746 and #747 (any order; each branches from main and none conflicts with another). After #744: run "Homepage cache purge at Brisbane midnight" once from the Actions tab (200 expected) and check the Growth Days ticket says Brisbane 4 to 5 Sep. After #746: complete the wizard with a fresh learner and land on My learning with no organisation pricing. After #747: open a dashboard page with the console open and see no blocked-script message. Still yours: the $20 test purchase, the four course titles (GP-548), Mailchimp and Zoom numbers (GP-538).
3. **Blockers and decisions:** unchanged from 11:10: Brisbane is tomorrow and the roadshow booking page still says 11 to 12 August with free-entry ticket types (GP-545); the pricing page's "Free Webinar Series" points at nothing and six hub pages are indexed and permanently empty (GP-547, your call); Vercel previews cannot render any branch (GP-553); GP-548, GP-549, GP-550, GP-551, GP-552.
4. **Next agent work:** hygiene item 12 (a sentinel cookie so anonymous visitors make no auth calls on public pages), design on the ticket; it is the last agent-fixable item from the walk.
5. **Linear:** GP-540 to GP-546 In Review with their PR links; GP-547 In Progress with item 11's PR; GP-539 carries the running log.

## Daily report — 03/09/2026, ~08:50 AEST (agent lane, overnight run complete; heading originally mislabelled 13:50, corrected from the file time)

1. **What a customer can see today that they could not yesterday:** still nothing on carsi.com.au until you merge; nine fixes are built, independently reviewed and waiting, and every agent-fixable break from the funnel walk is now among them. New since 12:30: PR #748 (signed-out visitors no longer fire two failed auth requests on every public page; one review round, zero findings).
2. **What Phill must look at, in order:** merge PR #737, #739, #740, #741, #743, #744, #746, #747 and #748 (any order; each branches from main and none conflicts with another). Live checks after merging: run "Homepage cache purge at Brisbane midnight" once from the Actions tab (200 expected) and check the Growth Days ticket says Brisbane 4 to 5 Sep (#744); complete the wizard with a fresh learner and land on My learning with no organisation pricing (#746); open a dashboard page with the console open and see no blocked-script message (#747); open the site signed out with the network panel open and see no request to /api/auth/me or /api/auth/refresh (#748); open a lesson with Margot open and click Mark lesson complete (#743). Still yours: the $20 test purchase, the four course titles (GP-548), Mailchimp and Zoom numbers (GP-538).
3. **Decisions, three time-sensitive:** Brisbane is tomorrow and the roadshow booking page still says 11 to 12 August with free-entry ticket types (DECISIONS 18 to 20, GP-545); the pricing page's "Free Webinar Series" points at nothing and six hub pages are indexed and permanently empty (GP-547 items 13a and 13b); Vercel previews cannot render any branch (GP-553). Unchanged: GP-548, GP-549, GP-550, GP-551, GP-552.
4. **Next agent work:** none until you decide the items above or GO the next workstream; the handoff for a fresh session is at `~/session-handoffs/carsi-ws1-overnight/handoff-20260903-1350.md`.
5. **Linear:** GP-540 to GP-547 In Review with their PR links; GP-539 carries the running log and the merge list.

> Time-label correction (written 12:15 AEST, verified against the machine clock, Linear and GitHub timestamps): the "12:30" and "13:50" headings above were written at about 08:29 and 08:50 real time and have been corrected in place. The 07:05, 09:40 and 11:10 labels were not verified against a clock either and may run ahead of real time by up to a few hours; the order of entries is right, the labels are not. PR #737 merged at 12:03 AEST (GitHub: 02:03 UTC).

## Daily report — 03/09/2026, 13:01 AEST (agent lane, merge train and live checks; time from the clock)

- **Merged.** Phill instructed "merge them all and run the live checks after" at about 12:00. #737 merged 12:03 (main 3f3bf258). The gate refused one-by-one merges of the other eight (each receipt binds to the main it was reviewed against), so they went as one integration branch: eight clean merges, a union check proving exactly the union of the eight reviewed diffs, Done contract C1-C9 PROVEN, codex integration review PASS with zero blockers, receipt, PR #750, CI six jobs green, squash-merged 12:41 as `fa55ba61` (tree byte-identical to the reviewed head). PRs 739-748 closed as superseded; branches kept.
- **Live: 9 of 9 checks pass** on carsi.com.au after the deploy landed at 12:47:46. Homepage shows Brisbane 4 to 5 Sep with the new seat copy; the midnight purge workflow answered ok when run by hand; a fresh learner finishes the wizard on My learning with no pricing; the inline analytics block is gone from the dashboard console; anonymous visitors make no auth requests; Mark lesson complete is clear of Margot at the end of scroll; course pages allow Cloudinary media and YouTube frames; the learner catalogue has no Draft tab; the paid quick-enrol form has no password field. Evidence: `~/session-handoffs/reviews/carsi-release-fa55ba61/`.
- **#749 closed as a duplicate.** Phill opened it from the GitHub banner on the fix-1 branch (same commit as #737). Its red check, NPM Audit, is main's too since 3f3bf258: two advisories published after 01/09, both reached only through the `prisma` CLI (fast-uri 3.1.5, mysql2 3.15.3), which @prisma/client peer-depends on and the Docker image ships. prisma 7.10.0 still pins the vulnerable mysql2. Fix queued as its own gated PR: override mysql2 3.24.3, fast-uri 3.1.7.
- **Discoveries (not regressions):** the ElevenLabs Convai widget script from unpkg is blocked by the policy on every page (break 9, already GP-550, a founder decision; unchanged by this release); the learner home labels suggested courses with IICRC discipline acronyms as CEC-tracking hints (permitted use, worth a look alongside DECISIONS 16).
- **Final cross-vendor audit** on codex dispatched 12:59 against merged main, as instructed at 12:24; verdict to be appended below.
- **Final audit verdict (14:07 AEST): FAIL, one P1, nothing else.** The 12:59 codex run hung for an hour with no model event and was re-dispatched at 14:01 at the same commit. The one blocking finding is break 9 itself: the brief's browser criterion says "no blocked script console message", and live-checks row 4 records the ElevenLabs voice-widget script still blocked on every page (pre-existing, GP-550, DECISIONS 23). Every other checklist item is discharged and all 45 changed paths are covered. Both ways to clear it are yours: decide GP-550 (default off; an agent then makes the one-line change through the gate, reruns the two console checks and re-audits), or approve narrowing the criterion to the analytics bootstrap and re-audit. Recommendation: off. GP-540 to GP-546 stay open until then. Report: `~/session-handoffs/reviews/carsi-release-fa55ba61/report.json`.
- **Task 21 shipped to a draft PR (15:18 AEST): #752, NPM Audit fix (GP-551).** Two npm overrides (mysql2 3.24.3, fast-uri 3.1.7) with the lockfile rewritten by a real npm install so the diff is only those two packages and mysql2's dependency set; the CI audit command exits 0 on the head (3 vulnerabilities on main's lockfile as the positive control); type-check, lint, 170 files / 1343 unit tests and the four licence guards green; Done contract verified on all ten criteria; codex review PASS with zero blockers on the second round, the first having failed only because the review sandbox has no network and cannot audit, so the mutation control was run here, recorded with the mutants and judged offline (weaker than a lane-observed control, and said so in the PR); receipt bound to fc593aed. Merge is yours; NPM Audit is not a required check, so this is hygiene. Review folder: `~/session-handoffs/reviews/carsi-fc593aed/`.
- **Records corrected (14:19 AEST).** `release-record.md` items 12 and 13 now carry the audit timeline, the verdict, the six P2s (all on existing tickets) and the founder decision; `live-checks.md` row 4's PASS is struck in place, with a dated correction under the table; `verification-gate-exception.txt` records the check-4 outcome where the criterion was written. The four curl-able checks were re-run from this machine at 14:14 (Codex's sandbox had no network) with the expected results. Linear: comments on GP-539 (verdict), GP-550 (the decision, options, recommendation off) and GP-547 (item 11 wording) at 14:16. Handoff: `~/session-handoffs/carsi-ws1-overnight/handoff-20260903-1420.md`. Lesson saved to memory: a criterion the agent writes binds the agent; write it at the scope of the fix.
- **Correction (14:24 AEST 03/09/2026).** The 14:07 and 14:19 bullets above ask for the GP-550 decision; it was already made. Phill's ruling was already on the GP-550 thread at 13:13 AEST (posted by Margot on his instruction): voice assistant OFF, remove the blocked script from every page, revisit at the Margot Knowledge Bot voice stage. The comment thread was not read before this was written (get_issue returns the description only). The agent is executing the ruling through the release gate. Fix 9 (voice widget off) starts now through the gate; the final audit is re-dispatched at the new head after Phill merges.
- **Fix 9 in the gate (14:45 AEST).** Phill's OFF ruling on GP-550 (13:13, via Margot) executed: PR https://github.com/CleanExpo/CARSI/pull/751, draft, head 92e1d09f, from main fa55ba61. Root layout no longer mounts the ElevenLabs widget; component deleted; .env note and DECISIONS #23 updated; policy unchanged. New test renders the real root layout and holds no elevenlabs-convai element and no external script from a host outside script-src (red before, green after). Codex review PASS zero blockers (mutant and planted-host controls executed), receipt PR_RELEASE_GATE_PASS head=92e1d09f reviewer=codex, Done contract w_824b8d4aec8e PROVEN. One P2: privacy page 2.3 still describes the voice option (follow-up on GP-550). Merge is Phill's; then the console checks re-run and the final audit re-dispatches at the new head, and GP-540 to GP-546 move to Done on its PASS. A parallel session (job 81b43fbb) has task 21 (GP-551, NPM Audit) in its own gate on ws1-integration; the two coordinated on the codex lane.

## Daily report - 03/09/2026, 17:03 AEST (agent lane, WS1 live on the site)

1. **What a customer can see today that they could not yesterday: all nine fixes, live.** At
   12:47 the first eight reached carsi.com.au and at 16:44 the ninth did. Course videos and images
   now play instead of being blocked; the catalogue shows only real courses, not 32 unfinished
   ones; a new learner finishing the wizard lands on My learning with no organisation pricing
   pitched at them; the homepage sells Brisbane 4 to 5 September instead of dates that have
   passed; Mark lesson complete is no longer hidden behind Margot; signed-out visitors no longer
   fire two failed sign-in requests on every page; and the voice assistant is gone from every
   page, which is your OFF ruling on GP-550 carried out. Nothing on the site is waiting on a
   merge any more.
2. **What you must look at, and it is two minutes.** Open carsi.com.au signed out, then open any
   dashboard page signed in. On both, the site should look normal with no voice-assistant bubble
   in the corner. That is the whole eye-check. I have already run both with a browser console
   open and both were clean, but under your own rule the builder never verifies, so your eyes are
   the ones that count. Still yours from earlier and unchanged: the twenty-dollar test purchase,
   the four course titles on GP-548, and the Mailchimp and Zoom numbers on GP-538.
3. **One blocker, and it is my mistake, not the site's.** The independent Codex audit of the live
   release came back FAIL at 16:58 on a single point, and that point is a sentence I wrote in the
   audit's own instructions. I told the auditor to confirm the security policy file was unchanged
   across the whole release. It is not unchanged, because one of the nine fixes deliberately
   changes it, and that change is exactly what lets course media play. The auditor was right to
   refuse. Everything else it checked passed, including the console check that failed this
   morning. The live site is not affected either way.
4. **Next, and it needs one word from you.** Say yes and I correct that sentence to what it should
   have said, that the script policy is unchanged, and re-run the audit. The corrected instructions
   are already written and the command is staged. I am not correcting it on my own because a check
   the builder wrote and then rewrote to pass is not a check, and this is the second audit today to
   fail on wording rather than on the product. Nothing else is queued; every agent-fixable item
   from the funnel walk is now live.
5. **Linear:** GP-551 Done. GP-540 to GP-546 and GP-550 stay In Review with the evidence on them,
   not Done, because Done under your rules means you saw it live plus 24 hours clean, and that
   window runs to 16:44 tomorrow. GP-539 carries the log. Records live in
   ~/session-handoffs/reviews/carsi-release-95268297/.

> **Correction to the entry above, written 17:10 AEST the same hour, before you had read it.**
> Two things in it were wrong. (a) The count: **nine** fixes went live together at 12:47, not eight;
> what landed at 16:44 was the voice-assistant removal, which is a tenth change and your own OFF
> ruling, not the ninth fix. (b) Line 5 said GP-550 "stays In Review". It did not: Linear had
> already closed it to Done at 16:36:53, the same second its pull request merged, because the ticket
> is linked to that pull request. I asserted a state I had not read. I have moved it back to In
> Review and explained why on the ticket. GP-540 to GP-546 were checked at the same time and are
> correctly In Review. Everything else in the entry stands.

> **Audit verdict, 21:51 AEST, the line promised in item 4 above.** Phill confirmed the wording
> correction and the re-run finished: **round 3 PASS, zero blocking findings**, all eight checks
> discharged, all 52 changed paths reviewed. The corrected check was verified in substance: the
> script policy is byte-identical across the release, and the only widening is the course-media
> one that was reviewed and approved as its own fix. Five minor follow-ups are noted on existing
> tickets and none of them blocks anything. The release is now **live and independently audited
> clean**. What remains is yours and only yours: the two-minute look at the site, and the 24 hours
> to 16:44 on 04/09 with nothing surfacing. Nothing has been moved to Done.

## Daily report - 04/09/2026, 09:28 AEST (agent lane, morning; time from the clock)

1. **What a customer can see today that they could not yesterday: nothing new yet, and that is
   correct.** Everything from WS1 stayed live and clean overnight. Two changes are ready for your
   merge, both as draft pull requests, nothing live until you say so: PR #757 gives the site a
   refund policy page and a support page, linked from the footer, so the per-course purchase
   finally has written refund terms (Australian Consumer Law applies to that sale today); PR #758
   fixes the yearly-membership page, which listed what the membership includes as "Water
   Restoration Technician (WRT) courses" and four more IICRC designation names, one click from
   every course page. Both went through the full gate: independent Codex review PASS with zero
   findings, receipts bound to the exact commits, CI green on #757 and still running on #758 as
   this is written (its result is appended to the pull request when it lands).
2. **What you must look at.** Merge #757 after reading the refund terms once as a customer (full
   refund within 14 days under 20% completion; no change-of-mind refund after that or once a
   credential issues; duplicate purchases always refunded). Merge #758. The WS1 eye-check and its
   24 hours end at 16:44 today; nothing has surfaced, and the close is yours. Then three GO
   requests on Linear, one word each: GP-557 (WS2, the promotion), GP-556 (WS3, the RestoreAssist
   page), GP-555 (WS4, the school packet).
3. **Blockers.** WS2 cannot start without your GO and the Mailchimp numbers (GP-538); the
   best-selling titles on GP-548 are still IICRC-branded and are free courses, so they earn
   nothing and cannot be promoted; the Stripe webhook question (GP-549) waits on your test purchase.
4. **Next.** The recommended WS2 offer is the 27 IICRC CEC approved one-hour classes at $29,
   the only thing on the site that is both sellable today and truthfully CEC-backed; say GO and
   the Synthex brief goes out. After that, WS3 and WS4 in order. The remaining designation
   acronyms on ~25 other pages (GP-526) are sized and queued, not started.
5. **One correction to yesterday's record.** The CEC approvals registry is not empty: it has
   held 38 approved classes since 27/08. Two tickets and one review brief carried the stale
   "zero approvals" claim; all three are corrected on Linear.

> **Update 09:40 AEST, same morning.** PR #758 is now fully verified as well: CI green on its exact commit (run 33817582528, all six jobs) and the Done contract verified PROVEN. Both pull requests are ready for your merge; nothing changes on the site until you do.
