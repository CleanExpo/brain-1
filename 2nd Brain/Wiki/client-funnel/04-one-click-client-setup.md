# 04 One-click client setup, v2 (design only, no code)

v2 written 26/10/2026. v1 backup: 04-one-click-client-setup.md.bak-v1-20261026.
Rule: no human stickiness. Paying starts everything. A person is only needed to approve the design and to approve anything that costs money.

## What the client sees and does
1. They pay. That is the only thing they have to do.
2. Within minutes they get one message: a personal welcome video and text from Margot, plus one secure link.
3. The link shows what we already found about them. They tap "Looks right" or fix a line. Connecting accounts is one tap per provider, and it's optional.
4. The next morning they get a Margot report with their first win and approval buttons.

## Agents, in order (all start from the payment event)
- **Setup agent:** checks that the payment really went through in Stripe, opens the client account and CRM workspace, and creates the signed link.
- **Research agent:** reads their website, Google listing, reviews, competitors and social pages, then writes a one-page summary. Fills name, business, phone, address, hours and brand colours from checkout, their site and their Google listing. Takes the logo from their site, Google listing or social pages, at the best size it can find.
- **Margot welcome:** makes a short welcome video and text using the research summary. It has to pass the video quality gate and never names a niche we don't serve.
- **Connect-helper:** if a one-tap sign-in fails or is skipped, it sends a short how-to and one retry link, then tries again later. It never asks for a password.
- **Chaser:** asks for missing details one at a time, only things research could not find, by the client's preferred channel.
- **Auto-build agents** (all run overnight):
  - Card agent: makes 3 card designs.
  - Website agent: drafts the home page (if their plan includes a website).
  - CRM agent: imports their contacts and sets up pipeline stages.
  - Review agent: gets review requests ready to go to every customer, not only happy ones. Sending waits for the client to approve.
  - Watcher agent: watches their site, card and listing.
- **First win within 24 hours:** an overnight hidden-gems pass finds Google listing gaps, unanswered reviews, broken links and missing hours, and drafts the fixes.
- **Morning Margot report:** what ran overnight, the first win, and one-tap approvals: pick a card design, approve the review wording, approve the listing fixes.
- **Learning loop:** every approval, edit or rejection is saved as a lesson for that client, and also for all clients when it applies to everyone.
- **Stuck-check nudge agent:** if a step makes no progress (for example 24 hours for the client, 2 hours for a job), it nudges the client or reruns the job. It escalates to Phill only when the automatic retries have failed, money is involved, or a design needs a human eye.

## When a person is needed
- Approving the design: the client picks one, and Phill gives the final quality pass before anything goes public.
- Anything that costs money: paid ads, an NFC card, a 4th change round, or spend over the cap.

## How it maps to Phill
Phill did each of these by hand: Stripe and GitHub sign-ins, setting up Google profiles one by one, sending his logo and links, approving videos, and correcting the bots. That correction loop is the learning loop. Sources:
- /Volumes/Mini Mini 2T Storage/session-handoffs/card-paying-client-system-2026-10-25.md, steps 3-9
- GO-LIVE-CARD-AND-SITE.md, W20 and C39
- /Volumes/Mini Mini 2T Storage/ops/SHARED-KNOWLEDGE.md, the LEARNING LOOP and LESSONS sections, and the video quality gate

## Exists today vs missing
- EXISTS:
  - Stripe checkout collects email, name, business, address and phone. Card links are live.
  - The crm_leads table.
  - The card factory recipe slots, with L1 and L2 test renders on a branch that isn't merged.
  - Margot pipeline and the video gate (video-gate.sh).
  - The LESSONS learning log, used for Phill's work only.
  - Guardian watchers and the PC self-pickup overnight worker, also for Phill only.
- MISSING:
  - The Stripe webhook does nothing after a payment.
  - The signed link and the confirmation page.
  - The research agent and the logo puller.
  - One-tap sign-ins (OAuth) for Google Business Profile, calendar and email.
  - The connect-helper, chaser and stuck-check agents.
  - A per-client CRM workspace and per-client queue and watchers.
  - The 3-design card output and the home page draft agent.
  - Review sending (the wording needs Phill's approval).
  - The morning report and approval buttons.
  - A per-client lessons store.
  - Email sending (waiting on Rana's Mailtrap key).
  - Nexus scheduled jobs have been off since 05/09.

## Security notes
- The link is signed, for one client only, and expires (suggest 72 hours). It can be submitted once, and the client can ask for a new one.
- No passwords are collected, ever. Accounts connect through the provider's own sign-in (OAuth) with the fewest permissions possible. Tokens are stored encrypted on the server and can be revoked.
- Research reads only public pages. Logos and uploads are checked for file type and size. We keep only what the card and site need.
- Nothing goes public and nothing costs money without an approval.
- Every agent action is logged against the client.

## Proof check
1. A Stripe TEST payment for a fake SAMPLE client starts the setup with nobody touching it.
2. The welcome video and text arrive and pass the video gate.
3. The link opens with details and logo already filled in.
4. One failed sign-in triggers a retry from the connect-helper.
5. After one night: 3 card designs, a home page draft, a CRM import, at least one hidden-gem fix drafted, and the morning report delivered.
6. One approval is written to lessons.
7. An expired link is refused.
8. A stalled step creates a nudge, not a message to Phill.


See also: [12 UG CRM monitor and nudge](12-ug-crm-monitor-and-nudge.md). Every morning report also goes to the UG CRM, and a monitor agent nudges or escalates from there.
