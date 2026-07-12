# BUDGETS.md — token & cost discipline (§B)

Honesty first: this build runs inside **Claude Code on the Max plan**, not raw API. Several
brief levers are API-side; the table says which lever applies where so nobody "budgets"
with a dial that doesn't exist in this harness.

## Lever applicability

| § B lever | In Claude Code (this build) | API-side only (margot/hermes/SDK runs) |
|---|---|---|
| 3-level progressive disclosure | ✅ native — skills already load metadata→body→references | — |
| Subagent context isolation | ✅ Agent tool; each seat returns ≤1–2k tokens distilled | — |
| Complexity-gated convening | ✅ encoded in pantheon's trigger + body gate | — |
| effort/model tiering | ✅ Agent `model:`/`effort:` opts (haiku for mechanical, opus for §E fallback) | ✅ |
| Bounded rounds | ✅ word caps in pantheon round prompts (400/300/100) | — |
| Server-side context editing (beta header) | ❌ not exposed in harness | ✅ note for SDK runs |
| Memory tool | harness memory system already live (estate memory + vault) | ✅ GA client-side tool |
| Tool Search / defer_loading | ✅ already on — this session's MCP tools are deferred | ✅ |
| Programmatic tool calling | ≈ Workflow scripts / Bash-side loops (bulk stays out of context) | ✅ |
| Prompt caching (stable prefix, 0.1× reads) | automatic in harness; rule enforced: volatile evidence NEVER goes in skill bodies/references (they're cached-prefix-adjacent) | ✅ explicit cache_control |

## Ceilings (per run)

| Component | Ceiling | Mechanism |
|---|---|---|
| nexus router overhead | ~0 new | router row only; skill bodies load on trigger |
| pantheon SKILL.md | ≤150 lines | authoring standard; depth in references/ |
| forge SKILL.md | ≤200 lines | authoring standard cap |
| Persona research (per seat) | 1 subagent, ≤2k-token return | Agent isolation; raw browsing never re-enters |
| Seats per council | 3–5 default; 7 max + living-domain (1.5×) + outsider; convening gate must be passed first | complexity gate in body |
| Round outputs | R1 ≤400 words · R2 ≤300 · R3 ≤100 per seat | prompt caps |
| grill-me R2 + judge chairman | reuse existing skills at their own budgets | no reimplementation |
| forge scanner/eval | scripts (zero context until run); outputs summarised ≤300 tokens | scripts/ + evidence dir |
| Evidence artifacts | on disk (`evidence/`), referenced by path, never inlined wholesale | §C uncacheable-by-design |
| Trivial-query rule | council NEVER convenes for a question one skill answers — nexus G1 already enforces; acceptance test proves it | G1 gate |

## Cost routing
Max plan is the workhorse (locked memory). Batch API only for genuinely non-interactive,
API-credit-approved council runs — off by default. Long runs checkpoint to disk
(`evidence/` + task list) and resume; never block a terminal for hours.
