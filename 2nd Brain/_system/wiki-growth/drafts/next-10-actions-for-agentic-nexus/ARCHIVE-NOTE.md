# Archive draft — NEXT_10_ACTIONS_FOR_AGENTIC_NEXUS.md (row 12, APPROVED 2026-07-04)

**Verdict:** Archive. Unsafe to resurrect as a live punch list.

**Why (wiki-growth scan 2026-07-04):**
- P0 action #1 ("fix Margot/Hermes model routing") violates the standing boundary: Margot is
  owned by Codex + another LLM in-flight — Claude must not touch anything Margot. Its cited
  root cause is also stale (superseded by the LaunchAgent env-loading diagnosis).
- Action #6 (canonical agent registry) duplicates `AGENT_REGISTRY.md`, already at vault root.
- Action #2 (dashboard status feed schema) duplicates `DASHBOARD_COMMAND_CENTER_SPEC.md` and
  the populated `.agentic_nexus/dashboard_status_feed.jsonl`.
- The named owner agents (Technical Reality Agent, Dashboard Reporter, …) exist in no skill
  catalog; the list is unexecutable as written.

**Proposed action (pilot applies):** prepend to the live file:
```markdown
> **ARCHIVED 2026-07-04 — do not execute.** Derived from the stale 2026-06-04 discovery
> snapshot. ≥3 actions shipped under other names; P0 #1 breaches the Margot hands-off
> boundary. Regenerate from current state if a punch list is needed.
```
and set frontmatter `status: retired` (or move the file to an archive folder — pilot's call).
