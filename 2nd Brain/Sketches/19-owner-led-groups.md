---
type: sketch
component: owner-led-groups
status: fat-marker
business: carsi
parent: "[[18-owners-corner]]"
rabbit_holes: [minutes-vs-no-recording-legal-advice, secret-group-moderation-duty, group-buying-class-exemption-flow, video-provider-contract]
no_gos: [public-groups-outside-login, platform-emails-to-non-members, group-price-or-margin-discussion, group-buying-inside-a-group, public-leaderboards, cloud-recording-by-default]
created: 2026-09-17
---

# Sketch 19 — Owner-led groups and the availability board (Owners Corner)

Phill, 17/09/2026: *"there needs to be a method where business owners signup to group meetings so
others know someone is also available to start or join a group. The owners have the ability to
start a group, invite members, keep it as a secret group, etc."*

Research: agent sweep 17/09/2026 (Exa). Grades and sources are in the tables below.

## The finding that shapes everything

**Owners share less, and gain less, when the others in the group are their competitors.**
- Cai & Szeidl ran a trial with 2,800 firms whose owners met monthly. Revenue rose 8.1% and the
  gain lasted a year after the groups ended. Owners shared less when their peers were competitors.
  (doi.org/10.1257/rct.1859) *Established.*
- A Ghana trial with WhatsApp groups of 8 owners found profits rose 21%. More same-industry peers
  went with worse business practices. (J-PAL/PEDL, April 2023) *Single-sourced.*
- The ACCC says a trade association or intermediary can itself be a party to a concerted practice
  (s45(1)(c)). One disclosure can be enough. Future pricing intentions are risky even when they
  are aggregated. *Established.*

So groups match owners who **do not share service areas**, and the board warns when they do.

## The shape

```
  AVAILABILITY BOARD (opt-in, expires after 60 days)
     "I'm available"  →  trade · state/metro · service postcodes · staff band
                          1–3 goals · online/in person · time windows + timezone
                          cadence · earliest start
     │
     ├── Margot suggests matches: goals and times line up, service areas don't overlap
     │
     ▼
  START A GROUP (any Owners Corner member)
     host · name · purpose · cadence · size 4–10 · Listed or Secret
     │
     ├── LISTED  shows on the board; owners request to join; host approves
     └── SECRET  hidden from the board, search and profiles; invite only
     │
     ▼
  INVITE   in-app to existing CARSI members only
           single-use or capped links · expire after 7 days · host can revoke
     │
     ▼
  JOIN     accept the group charter (ACCC red list) before seeing anything
     │
     ▼
  MEET     scheduled sessions · reminders 24 h and 2 h before
           video room pinned to Sydney · recording off
           Margot (on the host's own AI key) can run the agenda and flag red-list topics
```

## Visibility tiers

| Tier | Who can find it | Who sees members | How you get in |
|---|---|---|---|
| Listed | All Owners Corner members | Group members only | Request, then host approves |
| Secret | Members and invitees only | Group members only | Invite only |

There is no public tier; everything sits behind login.

**What CARSI still sees for a secret group:** that it exists, its name, host, members, size and
cadence, each member's signed charter, and any reports. **CARSI never sees what is said.** Circle
works the same way, since its admins can open secret spaces.

## Safety controls

- A report button in every group, which goes to CARSI.
- Every member signs the charter before joining. It carries the ACCC red list: no prices, costs,
  margins, wages, customers, territories or tenders.
- A reject-and-leave script for anyone who receives sensitive information.
- No recording by default. The host writes short topic minutes, never a transcript.
- A member is marked inactive after 3 missed sessions, following Donut's rule.
- Dormant groups are archived.
- Hosts can hand the host role to someone else, and members can leave at any time.
- Invites never email people outside CARSI. ACMA held that a business providing a "send to a
  friend" tool causes the message (McDonald's, 2012).
- Availability data needs express opt-in, a stated expiry and one-click withdrawal (OAIC APP 3
  and consent guidance).
- The eSafety Basic Online Safety Expectations expect proactive steps and a clear reporting path.
  Secret groups cannot be run blind.

## Video room

**Recommendation: Daily.** It pins to Sydney (`ap-southeast-2`), recording is off by default, and
it includes 10,000 free participant-minutes a month, then US$0.004 per minute.
- LiveKit Cloud has an "aus" region, but it is a single location and support must switch it on.
  Our existing Phase 0 prototype is LiveKit, so this is a real choice to make.
- Whereby stores account data in Ireland.
- Jitsi-as-a-service costs US$99 a month.

## Add-ons ranked by evidence (for Owners Corner generally)

1. **Structured small peer groups.** +8.1% revenue in an RCT. *This sketch.*
2. **Mentor matching**, meeting on a regular cadence. +20% profit in an RCT, but the gains faded
   once meetings stopped.
3. **Peer advice with an active manager**, stronger in the same city. Firms grew 28% larger.
4. **Templates plus hands-on help.** A handbook alone did nothing. Adding help raised profit 35%.
   This supports Margot turning lessons into tailored practice.
5. **Accountability partner** with weekly written check-ins. Goal success was 76% against 43%, from
   one small study. The popular "95%" figure has no source.
6. **Local meetups.** Same-city evidence exists, but so does competitor risk.
7. **Group chat between meetings.** +21% profit in the Ghana trial.
8. **Expert office hours.** *Contested*: the Ghana arm lowered collaboration.
9. **Short challenges with streaks.** Small effects that fade over long programmes. No public
   leaderboards.
10. **Supplier discounts via group buying.** Legal only through the ACCC small-business collective
    bargaining class exemption, which needs a notice lodged. Keep it out of groups.
11. **Benchmark Pulse.** Only as operator-aggregated historical bands, never forward prices.

No rigorous evidence was found for wins feeds, health checks or certificates.

## RABBIT HOLES:

- The ACCC cartels guide says association-facilitated meetings should be "fully minuted". Our rule
  is no recording. Host topic minutes may be the reconciliation. **Needs a competition lawyer.**
- What CARSI must do to moderate secret groups under the eSafety expectations. No direct guidance
  was found.
- A group-buying flow under the class exemption: notice, supplier copy, turnover under $10m.
- Daily or LiveKit: cost, Australian pinning, and reuse of the Phase 0 code.
- Whether Margot in a group runs on the host's key, or each member's.

## NO-GOS:

- Public groups visible outside login.
- CARSI emailing invites to people who are not CARSI members.
- Any group discussion of prices, costs, margins, wages, customers, territories or tenders.
- Group buying inside a group.
- Public leaderboards.
- Cloud recording on by default.
