---
type: pitch
component: owner-led-groups
status: draft
appetite: 2w
sketch: ../Sketches/19-owner-led-groups.md
grill: ../Grills/19-owner-led-groups.md
parent: "[[18-owners-corner]]"
rabbit_holes: ["in-app video room (Daily or LiveKit)", "host minutes vs ACCC 'fully minuted' (competition lawyer)", "eSafety moderation duty for secret groups", "open group chat", "AI inside groups", "group buying under the ACCC class exemption", "expert office hours cost"]
no_gos: ["public groups outside login", "CARSI emailing non-members", "price/cost/margin/wage/customer/territory/tender talk", "group buying inside a group", "public leaderboards", "recording or transcripts"]
linear_epic: TBD
created: 2026-09-17
---

# Pitch — Owners Corner, slice 2: owner-led groups

## Problem

Phill, 17/09/2026: owners need a way to sign up so others know someone is available to start or
join a group. Owners must be able to start a group, invite members and keep it secret.

Peer groups have the strongest evidence of anything in Owners Corner: +8.1% revenue in a
2,800-firm trial. The same trial found owners share less when the others are competitors
(Sketch 19).

## Appetite

**2 weeks**, after slice 1 merges. If it does not fit, weekly check-ins move out first. The board,
groups, invites, charter and reports are never cut.

## The moves

1. **Availability board.** An owner opts in and gives their trade, state, service postcodes,
   staff band, 1–3 goals, online or in person, time windows and cadence. The entry expires after
   60 days, and withdrawal is one click. The listing shows members only.
2. **Start a group.** Any Owners Corner member, including in the free month, can start one. They
   set a name, purpose, cadence, size (4–10) and **Listed** or **Secret**.
   - A Listed group shows on the board, and owners request to join.
   - A Secret group is hidden and invite-only.
3. **Suggested matches.** Suggestions come from goals and time windows, and never include owners
   whose service postcodes overlap.
4. **Invites.** In-app only, to existing CARSI members. Invites are single-use, expire after 7 days
   and can be revoked. If an invite creates an overlap, both owners see a warning and the host
   confirms before it is sent.
5. **Charter gate.** A member signs the charter, which carries the ACCC red list and a
   reject-and-leave script, before seeing any group content. The signature is stored with a date.
6. **Sessions.** The host schedules a session and pastes their own meeting link. Reminders go out
   24 hours and 2 hours before, through the existing notifications.
7. **Host minutes.** After each session the host records attendance, topics (from a list) and one
   commitment per member. There is no free-text transcript field.
8. **Weekly check-ins.** A member posts a short update on their commitment, and others can reply.
   There is no open chat.
9. **Safety.** Every group has a report button that goes to CARSI admin; an admin opens a group's
   content only after a report. Hosts can hand over the host role, and members can leave at any time.
   Three missed sessions mark a member inactive, and dormant groups are archived. Losing Owners
   Corner access removes the member, and a lapsed host's role passes on.
10. **Plain-words disclosure.** Sign-up states what CARSI can see in a secret group.

## Done means

- Access tests: a non-member, a lapsed member and a non-invitee are each refused on every group
  route.
- A secret group never appears in the board, search or profile output. This is tested with a
  planted secret group.
- The overlap warning fires on a planted overlapping invite.
- An expired or revoked invite is refused.
- The minutes have no transcript field, and no recording setting exists.
- Reticle flow check on the board, create-group and invite screens.
- Guards, unit tests, type-check, lint and build all pass. A Cursor review is bound to the exact
  commit.

## Roadmap after this slice (Phill, Grill 19 Q9)

1. Accountability partner: reuses the check-ins.
2. Mentor matching.
3. Benchmark Pulse: cohort bands only.
4. Expert office hours: needs cost sign-off first.

Then Clear Head (slice 3, moved by Grill 19 Q8).
