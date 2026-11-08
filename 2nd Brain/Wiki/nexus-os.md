---
type: wiki
updated: 2026-10-24
owner: Phill McGurk
status: charter v0 (founder intent recorded 24/10/2026 ~00:45; build in progress)
---

# Nexus OS

Phill, 24/10/2026: "work on your own operating system while in conjunction you have orchestrator agents, senior agents, board members ... that are also at the same time updating your operating system ... so my front end systems can operate at an extremely high engineering back end level."

## What it is
**Nexus OS** is the engine behind every Unite-Group business. The front ends are what Phill sells. Nexus OS is the backend they all stand on:
- the memory
- the rules
- the agents
- the locks
- the loops that keep improving it

One name and one home, so it never splinters into separate tools again.

## Five layers
1. **Memory: the 2nd Brain wiki.** The source of truth for brand, story, decisions and references. Agents must read from it before building (enforced, not optional).
2. **Framework: how it thinks.** The [[nexus-doctrine]] (Phill's rules beat model defaults), plus the Moves-Ahead layer below.
3. **Harness: what makes agents behave.** Locks, gates and checks, each built as a tested skill in the skills library and installed the same way on every machine. Current parts:
   - Generation brief lock: built 24/10, not enabled.
   - 1% loop: being built 24/10.
   - Release gate, Done gate, secrets gate: live.
4. **Crew: who does the work.** Roles below. They work in parallel, each in its own lane.
5. **Ledger: what changed and why.** Every change is recorded with its proof, so the OS can learn from its own history.

## The crew, working at the same time
| Role | Who | Job |
|---|---|---|
| Orchestrator | Claude (runs on the 2nd Max account from 24/10) | Holds Phill's goals, hands work out, checks results against the goals, never builds alone |
| Senior builders | Claude and Codex | Build one change each, on its own branch, with tests and a red control |
| Independent reviewers | Cursor and Codex (never the builder's own model) | Review at the exact commit; at most 2 rounds, then re-spec |
| Red team | security agent | Attacks the OS like a hacker would and files every hole into the 1% loop |
| 1% loop | scheduled | Finds small recurring faults, ranks them, has them fixed and reviewed |
| Board | ceo-board | Decides direction and anything strategic or above $1k; challenges plans with the Moves-Ahead map |
| Phill | founder | Sets the goals, approves merges, money and secrets. Not a babysitter |

## How a change gets into the OS (one path, no exceptions)
1. Finding or goal
2. Moves-Ahead map
3. Build on a branch
4. Tests plus a red control
5. Independent review
6. Done gate
7. Phill's yes to merge or install

The crew can run steps 1 to 6 all night. Step 7 stays with Phill.

## Moves-Ahead layer (the depth Phill asked for)
Phill's model: smart people think 6 to 8 moves ahead, chess grandmasters 9 to 12, Trump about 10 to 12, Musk about 13 to 14. **Nexus OS should think 15 to 20 moves ahead, in every direction.**

In practice: before anything non-trivial is built, the crew maps what follows from it, step by step, along these directions:
- **Customer:** what they do next, what breaks for them, what makes them pay again.
- **Competitor:** how make.com, Bolt or Replit would answer, and where we stay ahead.
- **Attacker:** how it could be abused, what a hacker tries first, second and third.
- **Money:** cost per use, what scales badly, what earns.
- **Operations:** what fails at 2am, who notices, how it recovers.
- **The OS itself:** what this change teaches the system, and what it makes easier or harder next.

How it works:
- Each direction is followed as far as it stays useful, aiming for 15 to 20 steps on anything strategic.
- The map is stored with the change, so later moves are checked against earlier predictions. That is how the depth compounds.
- **Honest limit:** depth comes from evidence (logs, the wiki, live references and the ledger), not imagination. A step with no evidence behind it is marked as a guess.

**Already in the estate (archive search, 24/10):** the earlier "15 to 20 moves" conversation was turned into two skills, which this layer reuses instead of rebuilding:
- `analyst` skill, `references/consequence-and-strategy.md` section 8, "Thinking 15-20 moves ahead":
  - ask "and then what?" at least 3 times
  - model how competitors, customers and regulators respond, then how they respond to that
  - write 3 to 4 scenarios, each with early warning signs
  - sort one-way doors from two-way doors
- `forward-planner` skill: sets the finish line, reads the board, lays out 15+ moves with what each one unlocks and requires, forks the branches that depend on an outcome, and red-teams the plan.
- The Board's proposed change (a prediction ledger: 6 directions x 3 moves, dated yes/no predictions scored weekly) sits on top of these two skills and waits for Phill's ratification.

## Standard the backend must meet for any front end
- Every action a client can take has a real, tested backend path. Advertised equals shipped.
- A failed read never shows as empty, and a check that never ran never shows as passed.
- Spend is capped per job, and no generation runs without an approved, wiki-grounded brief.
- Secrets never enter logs, transcripts or prompts.
- Every client-facing output is checked against a named reference before it ships.

## Status log
- 24/10 00:45: charter written. Generation brief lock built and tested (39 tests, red control proven, branch feat/generation-brief-gate, commit 8d190c92, not enabled). 1% loop build running (Codex builds, Cursor reviews). Red-team sweep started.
