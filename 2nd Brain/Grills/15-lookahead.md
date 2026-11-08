---
type: grill
session_id: 0f6ee1a6028a98c5
sketch: /Users/phillmcgurk/2nd-brain/2nd Brain/Sketches/15-lookahead.md
sketch_sha256: sha256:980e409b7befe52efac2a46a79a18fe4283e2868bca00d22069df66022e56125
status: resolved
---

# Grill transcript

**Objective:** Resolve lookahead: how the queue reaches 15-20 moves ahead instead of only as deep as today's defects

## Q1: Does a 15-move horizon already exist in the producer, or does it need building?

**Evidence sources:** /Users/phillmcgurk/.claude/scripts/queue_refill.py, /Users/phillmcgurk/.claude/skills/wayfinder/SKILL.md, /Users/phillmcgurk/.claude.json
**Answer (verbatim):** IT ALREADY EXISTS AND IS ALREADY 15. queue_refill.py line 398 declares --horizon with default=15; render() at 279 slices active items to it. So '15-20 moves ahead' is already the configured setting and the horizon was never the constraint.
**Resolution:** EVIDENCED

## Q2: Do the producer's sources project forward, or do they only report current and past state?

**Evidence sources:** /Users/phillmcgurk/.claude/scripts/queue_refill.py, /Users/phillmcgurk/.claude/skills/wayfinder/SKILL.md, /Users/phillmcgurk/.claude.json
**Answer (verbatim):** THEY ONLY REPORT THE PRESENT AND THE PAST. All four sources measure current state: source_wired runs check-wired.py now; source_enforcement runs check-enforcement-wiring.py now; source_unpushed runs git rev-list --count now; source_last_gate_run reads the newest .handoff-logs file, which is the PAST. Not one projects forward. So the queue can only ever be as deep as today's defects - tonight three items, then zero - while the horizon sits at 15 and is never filled. That is the whack-a-mole mechanism stated mechanically: it is a SOURCE problem, not a horizon problem, and a bigger horizon fixes nothing.
**Resolution:** EVIDENCED

## Q3: Is the Linear MCP that wayfinder writes decision tickets to reachable estate-wide, or scoped to one project?

**Evidence sources:** /Users/phillmcgurk/.claude/scripts/queue_refill.py, /Users/phillmcgurk/.claude/skills/wayfinder/SKILL.md, /Users/phillmcgurk/.claude.json
**Answer (verbatim):** SCOPED TO ONE PROJECT. Read from ~/.claude.json: top-level mcpServers holds railway, exa, x-docs, xapi, second_brain - no Linear. The only linear-server entry sits under projects['/Users/phillmcgurk/RestoreAssist']. So wayfinder, whose whole design writes decision tickets to Linear, can chart RestoreAssist and no other project in the estate.
**Resolution:** EVIDENCED

## Q4: Where does a FORWARD move come from, given every existing source only reports the present?

**My recommendation:** Add one projecting source that reads NORTH_STAR's goal and asks 'what must be true before this' recursively, emitting each unmet precondition as a move.
**Rationale:** The goal is the only forward-facing thing already written down, and a precondition chain produces depth without inventing work - each move still has to name a proof command or be rejected by the producer.
**Answer (verbatim):** A projecting source that DISCOVERS a goal file per project and walks 'what must be true before this' recursively, emitting each unmet precondition as a move. Corrected mid-grill: I was about to root it in ~/NORTH_STAR.md alone. That file's goal is RestoreAssist WATER DAMAGE only - it states its own canonical V1 boundary and says fire, storm, mould and biohazard must not set delivery priority - so a single-root projection would plan 15 moves for one lifecycle of one project and produce NOTHING for the other four. Measured: ~/NORTH_STAR.md (derived 10/08, unchanged), Unite-Group/NORTH-STAR.md (44 lines, a real business end goal), Synthex has a north-star skill, and CARSI - the estate's only income - has NO goal artefact at all (find across CARSI at depth 3 for north-star/GOAL/VISION returned nothing; positive control on the same search shape found QUEUE.md). So the source discovers per project, and REFUSES BY NAME where a project has no goal, which surfaces CARSI's missing goal as a visible blocked item instead of silently emitting an empty plan for it.
**Resolution:** DECIDED

## Q5: A move 15 deep is a guess. How is a projected move kept distinguishable from a measured one?

**My recommendation:** Projected moves carry a distinct source tag and a depth number, and NEVER enter the unchecked set beyond depth 1 - depth 2+ render as a separate PROJECTED section.
**Rationale:** This estate's whole failure mode is a guess rendered as a fact; the Stop hook must only ever act on measured work, so depth must gate the unchecked set the same way founder-only class does.
**Answer (verbatim):** Projected moves carry a source tag and a DEPTH number, and depth 2+ NEVER enters the unchecked set - it renders in a separate PROJECTED section. Depth gates the unchecked set exactly the way founder-only class already does, and for the same reason: keep-going.sh acts on unchecked items, so the Stop hook must only ever be driven by measured work. A guess rendered as a fact is this estate's defining failure mode; a plan 15 deep is mostly guesses and must look like one.
**Resolution:** DECIDED

## Q6: What triggers a re-plan of the projected moves?

**My recommendation:** Re-project on every refill, and treat the whole projection as disposable rather than as state to maintain.
**Rationale:** A stored plan is another document that goes stale and cannot notice; regenerating from the goal each time means the plan is always as current as the measurement it rests on.
**Answer (verbatim):** Re-project on EVERY refill; the projection is disposable, never stored state. A stored plan is one more document that goes stale and cannot notice - the estate lost a night to exactly that with the communication-contract note. Regenerating from the goal each run means the plan is never older than the measurement under it, and there is no second copy to drift.
**Resolution:** DECIDED

## Q7: Does 'grill Phase 2 while Phase 1 builds' mean two concurrent controller sessions, or one session emitting a Phase 2 sketch?

**My recommendation:** Two concurrent controller sessions, one state file each - the controller already supports it and nothing has ever run two at once.
**Rationale:** The mechanism exists and is untested rather than absent, so this is a proving exercise, not a build; a single session emitting a sketch would serialise the very thing the founder asked to parallelise.
**Answer (verbatim):** Two concurrent controller sessions, one state file each. The mechanism already exists and is merely untested - grill_session.py takes --state per session and refuses to overwrite an existing one, so parallel sessions are supported by construction and nothing has ever run two at once. This is a proving exercise, not a build. One session emitting a Phase 2 sketch would serialise precisely the thing the founder asked to parallelise.
**Resolution:** DECIDED

## Q8: What test proves this is no longer whack-a-mole, and can that test fail today?

**My recommendation:** The queue must contain at least one item that NO current-state source could have produced, and the test must be watched failing on tonight's reactive-only producer first.
**Rationale:** Without a red observation the claim 'we plan ahead now' is exactly the unfalsifiable assertion the previous grill declared a NO-GO.
**Answer (verbatim):** The queue must contain at least one item that NO current-state source could have produced, and the test must be WATCHED FAILING against tonight's reactive-only producer before the projecting source is added. Without that red observation, 'we plan ahead now' is exactly the unfalsifiable claim the lexicon grill declared a NO-GO. The red is cheap to obtain because it is today's state: horizon 15, three items, zero projected.
**Resolution:** DECIDED

## Q9: Does Linear become the estate-wide task store so wayfinder can chart every project?

**My recommendation:** NO-GO for now.
**Rationale:** It is scoped to one project, moving it needs a founder-only OAuth grant, and making the estate's whole backlog depend on a single remote service that has already failed in production is the wrong foundation.
**Answer (verbatim):** NO-GO. Linear stays scoped to RestoreAssist. Making the estate's whole backlog depend on it would require a founder-only OAuth grant, a config move to top-level mcpServers, and project-id routing that does not exist for CARSI, Unite-Group or DR-NRPG - and Linear MCP has already failed in production once. The projecting source reads goal files from git-tracked disk, which needs no auth and works in every worktree.
**Resolution:** NO_GO

## Domain updates

- None.

## Shared understanding

I confirm this is our shared understanding.
