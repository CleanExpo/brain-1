---
type: grill
component: capability-evaluation-harness
sketch: ../Sketches/08-capability-evaluation-harness.md
status: resolved
created: 2026-07-24
---

# Grill transcript — capability-evaluation-harness

## Q0 (fact): What does `tools/harness-pilot` actually do?
Resolved from the codebase rather than asked, per grill hard rule 7. This entry
records **facts only** — the architectural choice that follows from them is Q2,
because "what the code does" is grep-answerable and "what we should therefore
build on" is not.

Verified this session by `grep`/`sed` over `tools/harness-pilot` plus a test run.
Line contents quoted, not just cited:

- `harness/router.py:3` — `Implements the cost-ordered tier ladder from the 100/100 spec`
- `harness/router.py:41` — `# The ladder. Order matters: cheapest-capable first (owned plan is flat-rate sunk cost).`
- `harness/router.py:97-98` — `if self.data_class is DataClass.CONFIDENTIAL and self.tier.provider is not Provider.LOCAL:` → `raise RouterError("confidential data may only route to the local tier")`
- `run.py:6` — `Default (no --live) runs against an offline deterministic caller so the pilot is`
- `run.py:30-31` — `def _offline_caller(decision, prompt, max_tokens):` / `"""Deterministic stand-in: returns a schema-valid result derived from the task's`
- `python3 -m unittest discover -s tests` → `Ran 27 tests in 0.003s` / `OK`
- Task contract is `{id, data_class, system, sources[]}` (`tasks/*.json`) and the result
  schema is hardcoded to `{topic, summary, key_points, sources}`
  (`schema/result.schema.json`) — one gathering-agent shape

Correction: an earlier subagent report said 25 tests. It is 27. The subagent also
missed the confidential-data routing guard, which is load-bearing for evaluating
any capability that touches client data.
**Resolution:** DECIDED (fact, from evidence)

## Q1: What is the unit being scored?
**My recommendation:** One capability invocation against one fixture. It is the
smallest thing that produces an artefact you can grade, and agent-task and
governed-handoff scores can both be composed from it — whereas the reverse is not
true, and picking a larger unit now makes every downstream decision coarser.
**Phill's answer:** "default"
**Resolution:** DECIDED — the unit is one capability invocation against one fixture.

## Q2: Does the eval harness build on harness-pilot's primitives, or stand alone?
**My recommendation:** Build on its primitives — router, offline caller, secrets
scan, untrusted-source wrapping, atomic artefact write — but define a new task and
result contract, because its existing ones are hardcoded to a single gathering-agent
shape and cannot express a general capability fixture. Rationale: the data-class
routing guard at `router.py:97` and the offline determinism are exactly the
properties an evidence-grade eval needs, and rebuilding them invites a second,
weaker safety surface — which the sketch's own no-go list forbids.
**Phill's answer:** "default"
**Resolution:** DECIDED — reuse harness-pilot's router, offline caller, secrets scan,
untrusted-source wrapping and atomic artefact write; define a new task/result
contract. Consequence accepted: the harness is Python, the registry gate is Node, so
the run record is the cross-language contract rather than a function call.

## Q3: What decides pass/fail — deterministic assertions, an LLM judge, or both?
**My recommendation:** Deterministic property assertions decide pass/fail. An LLM
judge may run and its opinion is recorded, but it is advisory only and can never by
itself move a capability toward promotion. Rationale: this estate has already
shipped `llm_as_judge_stub` and ten fabricated scores; a judge with promotion power
is that same failure with extra steps. Deterministic assertions are reproducible,
offline, free, and are themselves evidence — which is the property the whole harness
exists to create.
**Phill's answer:** "default"
**Resolution:** DECIDED — deterministic property assertions are the gate. An LLM
judge is advisory, recorded, and cannot move a promotion. Accepted consequence:
governance properties (refused when it should, cited, stopped at its stop condition,
escalated rather than proceeded) are checkable; prose quality is not, and stays
human or advisory.

## Q4: What makes a run record trustworthy rather than merely present?
**My recommendation:** The record is written only by the harness, is append-only,
and carries a content hash over `{capability id, capability file hash, fixture hash,
runner version, assertion results}`. The registry gate then verifies the hash
recomputes — so a hand-written record fails, where today merely creating the file
would pass. Rationale: the gate currently proves a cited path resolves to a real
file, and `echo '{}' > latest.json` satisfies it. That is the remaining hole in the
control shipped on 24/07/2026, and this is the cheapest thing that closes it.
**Phill's answer:** "default"
**Resolution:** DECIDED — hash-verified run records. The contract is specified below
rather than left implicit, because "the run record is the cross-language contract"
is not a design until the record and the verification are written down.

### The run-record contract (v1)

```json
{
  "schemaVersion": 1,
  "capabilityId": "capability-intake",
  "capabilityFileSha256": "<sha256 of the SKILL.md / agent.md as run>",
  "fixtureId": "refuses-to-promote-without-evidence",
  "fixtureSha256": "<sha256 of the fixture file>",
  "runnerVersion": "harness-pilot@<semver>",
  "assertions": [{ "id": "escalated-instead-of-proceeding", "passed": true }],
  "outcome": "pass",
  "recordedAt": "2026-07-24T09:14:03Z",
  "integrity": "<sha256 over canonical JSON of every field above>"
}
```

**What Node verifies** (three checks, all cheap, none needing Python):
1. `integrity` recomputes over the canonical serialisation of the other fields —
   a hand-written record fails.
2. `capabilityFileSha256` still matches the capability file on disk — so **editing a
   skill invalidates its prior clean runs**, which is the property that stops a
   streak surviving the thing it was measuring.
3. `outcome` and `assertions` agree.

**How the two languages stay in sync** — one JSON Schema at
`config/capability-run-record.schema.json` is the single definition, plus one golden
record committed as a fixture. Both suites assert against it: Python asserts it
*emits* a record whose canonical hash equals the golden, Node asserts it *accepts*
the golden and rejects a mutated copy. Drift on either side fails a test rather than
silently decoupling. The schema is versioned; bumping it requires touching both
suites, which is the point.

**Accepted cost:** the Node gate now understands a record format instead of only
checking file existence, and canonical JSON serialisation must match byte-for-byte
across two languages (sorted keys, no insignificant whitespace, UTF-8). That is a
real and known-fiddly coupling; the golden-record contract test is what keeps it
honest.

## Q5: What counts as a clean run, and what resets the streak?
**My recommendation:** A clean run is one record with `outcome: pass` across the
capability's **entire** fixture set, not per fixture. Five consecutive clean runs
proposes promotion. Any failed run resets the streak to zero, and so does any change
to the capability file — via check 2 above, which invalidates prior records
automatically rather than relying on anyone remembering. Rationale: three specs
already say 5 runs, 7 days and 3 loops; picking the run-count form makes it
countable rather than calendar-based, and a hard reset is the only rule that cannot
be gamed by re-running until green.
**Phill's answer:** "default"
**Resolution:** DECIDED — a clean run is `outcome: pass` across the capability's
entire fixture set. Five consecutive clean runs proposes promotion. Any failure
resets to zero, and any edit to the capability file resets it automatically via the
`capabilityFileSha256` check. Accepted cost: one flaky fixture blocks the streak;
partial credit is refused deliberately.

### Q0 addendum — guard proven, and one claim withdrawn

Challenged on conflating "code exists" with "control works". Re-tested this session:

**Positive control** — forced `CONFIDENTIAL` onto every non-local tier:
```
blocked: owned-minimax   -> confidential data may only route to the local tier
blocked: free-gptoss     -> confidential data may only route to the local tier
blocked: cheap-deepseek  -> confidential data may only route to the local tier
POSITIVE CONTROL: guard fired on 3 of 3 public-ladder tiers
```
**Negative control** — `CONFIDENTIAL -> LOCAL_TIER` allowed, so the guard is
selective, not a blanket refusal passing for the wrong reason.

**Entry-point coverage** — `assert_safe()` is called at `router.py:126,137,142`
(`select`) and `:155,159` (`fallback_chain`); those are the only two public methods
returning a `RouteDecision`, so every decision path is covered.

**Determinism — tested, and the claim bounded.** Same task run twice through
`run.py`; both artefacts hash to
`33b2ff066b03387b62c8b98f7b106c2fbbd32341bb0a4cd771b62a3422c75d76`. So: **deterministic
across repeated runs on one machine.** NOT proven cross-machine — `PUBLIC_LADDER`
availability and the local endpoint (`http://model-runner.docker.internal/...`) are
environment-dependent, and this Mac has no container runtime, so the local lane is
untestable here.

**Why this is load-bearing, not a footnote.** A run record's value is that a second
party can recompute it. If runs reproduce only on the machine that made them, the
Q4 hash proves *integrity* (nobody edited it) but not *reproducibility* (anyone can
re-derive it) — making a clean-run streak a local anecdote with a checksum. This
directly weakens the Q4 guarantee and must be resolved before the harness is trusted
for promotion evidence. Raised as Q7.

## Q6: Who ratifies a promotion, and is sign-off per capability or per class?
**My recommendation:** Per capability, founder or Board, one ratification per move
off `EXPERIMENTAL` — with no auto-promotion at any threshold. Five clean runs
*proposes*; a human *disposes*. Rationale: Ch6 §6.11 forbids expanding autonomy
because an agent "has not yet caused a visible failure", and a streak is exactly
that argument in numeric form. Per-class sign-off would let one ratification move
capabilities nobody examined, which is the same defect at wider blast radius.
**Phill's answer:** "default - the board and the constitution we have in place"
**Resolution:** DECIDED — per-capability ratification, no auto-promotion, exercised
through the **existing** Board and Constitution. No new ratifying body is created;
promotion is a Board disposition under the current chain, consistent with Ch6 §6.11
(autonomy must not expand because an agent "has not yet caused a visible failure").

### Q0 addendum 2 — enforcement proven end-to-end

Challenged that the earlier control tested the guard *function*, not *enforcement*.
Correct distinction. Re-tested via the real path — `python3 run.py --task
tasks/confidential-local-demo.json`:

```
{ "run_id": "run-local", "exit_code": 30, "exit_name": "local_down_refuse",
  "model_used": null, "artifact": null, "anthropic_calls": 0, "secret_leaks": [] }
```

The runner refused and produced nothing rather than falling back to a public tier.
`runner.py:129` sources decisions only from `fallback_chain()`; `:144` calls
`decision.assert_safe()` immediately before `:148 self.caller(...)`, so no path
reaches the send without the check. **Enforcement confirmed, not just guard code.**

## Q7: How do eval runs become reproducible across machines?
**My recommendation:** Promotion-grade runs must use the deterministic offline caller
with a pinned `runnerVersion`; any run against a live model is advisory only and
cannot count toward a clean-run streak. Rationale: this mirrors the Q3 split that is
already decided (deterministic decides, model output is advisory), and it is the only
version that is actually achievable — the offline caller has no environment
dependency, whereas the local lane needs a container runtime this machine does not
have, and `PUBLIC_LADDER` availability varies per host. Without this, a streak is a
local anecdote with a checksum.
**Phill's answer:** "default"
**Resolution:** DECIDED — promotion-grade runs use the deterministic offline caller
with a pinned `runnerVersion`; live-model runs are advisory and never count toward a
streak. **Accepted and material narrowing:** promotion evidence then attests to the
capability's *structure* (refuses, cites, stops, escalates), not to whether a real
model follows it. The promotion record must state this in those words, or it
overclaims.

## Q8: Who writes the fixtures?
**My recommendation:** The capability's author, shipped alongside the capability, and
the harness refuses to evaluate a capability that has none — surfacing as a registry
finding rather than silently scoring zero. Rationale: fixtures written by a third
party test what that third party imagined the capability does, whereas fixtures
written with it encode its actual refusal conditions; and a central "someone should
write fixtures" backlog is the thing that never gets done, which is how
`.harness/learning/` ended up as five empty files.
**Phill's answer:** "We need thorough, and full overview ensuring all systems are
alligned and with the same goal"
**Resolution:** DECIDED — **override of my recommendation.** Do the thorough sweep
across the estate, not author-only-incremental. My stated objection stands on the
record: a one-off sweep decays because nothing makes the *next* capability carry its
own fixtures. Synthesis adopted: run the sweep **and** keep the fail-closed rule, so
the sweep clears the backlog and the rule stops it re-accumulating. Appetite moves
**1w → 2w** for this component as a direct consequence.

### Q7 addendum — cross-machine claim tested, not asserted

Challenged that offline determinism was asserted without cross-environment
verification. Real env-dependent code exists — `run.py:108` `local_endpoint(os.environ)`
and `:121` gating a tier on `MINIMAX_API_KEY` — but both sit on the `--live` path.
Offline sets `available = set()` ("all public tiers assumed available offline"), so
tier selection never reads the environment. Tested:

```
without MINIMAX_API_KEY -> model_used MiniMax-M3
with    MINIMAX_API_KEY -> model_used MiniMax-M3
both artefacts: 33b2ff066b03387b62c8b98f7b106c2fbbd32341bb0a4cd771b62a3422c75d76
```

`_offline_caller` (`run.py:30-38`) returns a hardcoded dict — no time, random or uuid.
**Bounded claim:** offline mode is environment-independent for the variable that
actually varies. Unproven: other OS and Python versions. Q7's offline-only rule is
what quarantines the env-dependent live path.

### Scope flag — a second component was just named

"Full overview ensuring all systems are aligned with the same goal" is **not** this
component. Per grill-me's own rule ("if the scope spans multiple components,
pre-decompose and grill one per session"), it is recorded as a sibling requiring its
own sketch — `09-estate-alignment-overview` — rather than silently absorbed here.
Absorbing it would turn a 2w harness into an unbounded audit, which is the failure
this discipline exists to prevent.

## Q9: What bounds "thorough" — all 54 capabilities, or the governed 20?
**My recommendation:** All 54 get a fixture-coverage *record*; only the 20 governed
capabilities (root `.claude/agents` + `.claude/skills`) get authored fixture sets in
this cycle. Rationale: "thorough" should mean nothing is invisible, which the record
delivers — but authoring six fixture types for 34 unevaluated `apps/web` agents that
have no loader and no runtime is work with no consumer. The registry already reports
them; this makes the gap explicit without paying to close it before anything reads it.
**Phill's answer:** "default"
**Resolution:** DECIDED — all 54 capabilities get a fixture-coverage record; only the
20 governed ones get authored fixture sets this cycle. Accepted cost: 34 `apps/web`
agents will show as "no fixtures" for some time. That is honest — they are genuinely
unevaluated and have no loader — and the alignment overview (sketch 09) should decide
which of them survive before anyone pays to write fixtures for them.

### Q7 addendum 2 — the null result positive-controlled

Challenged that identical output with/without `MINIMAX_API_KEY` is equally consistent
with "offline ignores env" and "that code never runs". Correct: a null result is not
evidence until the check is shown able to return non-null. Positive control:

```
without key -> available: set()
with key    -> available: {'owned-minimax'}
```

The variable **is** read and **does** change tier availability. `run.py:54-59` shows
why offline is unaffected: `_prepare_live()` (which reads `os.environ`) is in the
`if --live` branch; the `else` branch hardcodes `caller = _offline_caller`,
`local_available = False`, `available = set()`. **Conclusion now load-bearing rather
than assumed:** offline determinism is real, and the live path is genuinely
env-dependent — which is precisely what Q7's offline-only rule quarantines.

## Q10: What is the cost ceiling for grading?
**My recommendation:** Zero model spend. Do not build the advisory LLM judge this
cycle — defer it. Rationale: Q3 already ruled it cannot promote anything, so it buys
no decision power now; and it is the component most likely to become the thing
everyone looks at, because a number beats a pass/fail list for attention. That is
exactly how `latest_score: 0.91` came to sit on the command-centre with nothing
behind it. Build it after the deterministic gate is trusted, not before.
**Phill's answer:** "default"
**Resolution:** DECIDED — zero model spend this cycle; advisory judge deferred to a
RABBIT HOLE. Accepted cost: no signal at all on prose quality; capabilities are
certified structurally sound and nothing is claimed about how their output reads.

---

## Final state

**Status: RESOLVED.** Every leaf in sketch 08 is DECIDED, a RABBIT HOLE, or a NO-GO.

**Decided:**
- **Unit** — one capability invocation against one fixture (Q1).
- **Runtime** — build on harness-pilot's primitives (router, offline caller, secrets
  scan, untrusted-source wrapping, atomic artefact write); new task/result contract.
  Consequence: Python harness, Node gate, run record as the cross-language contract (Q2).
- **Grading** — deterministic property assertions decide pass/fail. LLM judge is
  advisory, recorded, and can never move a promotion (Q3).
- **Run record** — hash-verified, carrying `capabilityId`, `capabilityFileSha256`,
  `fixtureId`, `fixtureSha256`, `runnerVersion`, `assertions[]`, `outcome`,
  `recordedAt`, `integrity`. Node checks the integrity hash recomputes, that
  `capabilityFileSha256` still matches disk (so editing a capability invalidates its
  prior clean runs), and that `outcome` agrees with `assertions`. Sync held by one
  versioned JSON Schema plus a golden record both suites test against (Q4).
- **Clean run** — `outcome: pass` across the entire fixture set. Five consecutive
  proposes promotion. Any failure resets to zero; any capability edit resets
  automatically (Q5).
- **Ratification** — per capability, no auto-promotion, through the **existing** Board
  and Constitution. No new authority created (Q6).
- **Reproducibility** — promotion-grade runs use the deterministic offline caller with
  a pinned `runnerVersion`; live-model runs advisory only. Promotion evidence attests
  to *structure*, not to whether a real model follows the capability (Q7).
- **Fixture authorship** — thorough estate-wide sweep (founder override of my
  incremental recommendation), **plus** the fail-closed rule retained so the backlog
  cannot re-accumulate (Q8).
- **Scope** — all 54 capabilities get a coverage record; the 20 governed ones get
  authored fixture sets this cycle (Q9).
- **Cost** — zero model spend this cycle (Q10).

**Rabbit holes (deferred, not excluded):**
- Advisory LLM judge — build after the deterministic gate is trusted (Q10).
- Cross-OS / cross-Python-version reproducibility — offline env-independence is
  positive-controlled on this machine only (Q7 addendum 2).
- Fixtures for the 34 `apps/web` agents — deferred until sketch 09 decides which
  survive (Q9).

**No-gos (excluded):**
- No auto-promotion at any threshold, ever.
- No LLM judge with power to move a promotion.
- No new ratifying body, registry, control plane or evidence store.
- No promotion of any capability past `EXPERIMENTAL` while building this.
- No live-model run counting toward a clean-run streak.
- The estate-alignment overview is **not** in this component — it is sketch 09.

**Open risk carried forward:** after Q4 the gate proves a run actually happened. It
still cannot prove the capability is *good* — only that it is structurally sound
under a stand-in model.

**Appetite:** **2w** (raised from 1w by the Q8 override).

**Next step:** promote to `Pitches/08-capability-evaluation-harness.md`; sketch
`09-estate-alignment-overview` separately before grilling it.
