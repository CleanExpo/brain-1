---
type: grill
session_id: 118aedb0bda128e9
sketch: /Users/phillmcgurk/2nd-brain/2nd Brain/Sketches/14-lexicon-vocabulary-layer.md
sketch_sha256: sha256:8ffba19a18f0b6cc5c7608886957926bac8c55e65b706107ebc7268aa2de4910
status: resolved
---

# Grill transcript

**Objective:** Resolve the lexicon/vocabulary layer: what 'build it' means, and what its finish line binds to

## Q1: Does the delivery ladder BUILT -> RELEASED_AWAITING_OUTCOME -> OUTCOME_PROVEN actually exist in done-harness, as the earlier plan file asserted?

**Evidence sources:** skills/done-harness/scripts/donectl.py
**Answer (verbatim):** NO - it does not exist. RELEASED_AWAITING_OUTCOME appears in ZERO files estate-wide (grep -rl across *.py *.md *.json *.ts, node_modules excluded). Inside skills/done-harness the ONLY delivery_status value present is NOT_STARTED. Positive control: the identical command shape searching NOT_STARTED returned hits, so the null is a real absence and not a broken query. The earlier plan file's claim that this ladder exists 'as machine-checkable states already' was FALSE.
**Resolution:** EVIDENCED

## Q2: Is 'build' or 'ship' defined as a scope word in any CONTEXT.md or UBIQUITOUS_LANGUAGE.md in the estate?

**Evidence sources:** /Users/phillmcgurk/Pi-Dev-Ops/adrs/CONTEXT.md, /Users/phillmcgurk/Disaster-Recovery/UBIQUITOUS_LANGUAGE.md
**Answer (verbatim):** NO - the scope vocabulary does not exist anywhere. grep -rniE for build|ship used as a defined term across every CONTEXT.md and UBIQUITOUS_LANGUAGE.md in the estate returned nothing. The glossaries themselves are real and populated - Disaster-Recovery/UBIQUITOUS_LANGUAGE.md carries locked domain disambiguations, and Pi-Dev-Ops/adrs/CONTEXT.md is one of 15+ populated ones - so the search surface exists and the absence is genuine. Domain NOUNS are well covered; the founder's SCOPE words (build, ship, foundation, frontend, backend, connectors) are defined in none of them. His own example was the real hole.
**Resolution:** EVIDENCED

## Q3: Is the lexicon a document the agent reads, or a script that resolves and can REFUSE?

**My recommendation:** A script that resolves and refuses, with the vocabulary as data inside it.
**Rationale:** Every document in this estate that stated a fact went stale and could not notice; a resolver that exits non-zero on an unresolvable phrase is a control that can fail.
**Answer (verbatim):** default
**Resolution:** DECIDED

## Q4: What does the WHICH term ('remaining tasks' / 'to a paying customer' / 'friction-tested') bind to, now that the delivery ladder turns out not to exist?

**My recommendation:** Bind each WHICH term to an existing proof command that already returns an exit code, and build no new state machine.
**Rationale:** The estate already fails on unexecuted abstractions; a term that resolves to a runnable command is observable today, whereas a new ladder is another thing to keep in sync.
**Answer (verbatim):** default
**Resolution:** DECIDED

## Q5: When a phrase cannot be resolved, does the layer refuse, or default and say so?

**My recommendation:** Refuse, and emit the two or three candidate readings it was choosing between.
**Rationale:** A silent default is the fake-as-real failure this estate keeps hitting; naming the candidates costs one line and keeps the founder out of the loop on everything else.
**Answer (verbatim):** REFUSE, naming the candidate readings - and it maps onto the EXISTING 'blocked' class, never a new third class. Proven necessary this session: queue_refill.render() filters only class=='active' and class=='blocked' (lines 279-280), so an item carrying a third class 'refuse' appears in NEITHER section. Test run: active item rendered True, blocked item rendered True, refuse item rendered False. A refusal that vanishes from the queue is worse than a silent default, because nothing surfaces at all. Every refusal is logged; three refusals on the same phrase is a missing term with evidence, and widening the vocabulary is then a lane rather than a question.
**Resolution:** DECIDED

## Q6: Are the four WHAT layers (foundation / frontend / backend / connectors) the closed set, or does the list need a fifth?

**My recommendation:** Treat the founder's four as closed, and make an unmatched layer a REFUSAL that names the input rather than silently adding a category.
**Rationale:** A closed set is testable and the refusal surfaces a missing fifth the first time it is genuinely needed, with evidence.
**Answer (verbatim):** FIVE layers, not four: foundation / frontend / backend / connectors / content. Founder confirmed 'content is right'. Evidence for the fifth: brand-video, content-cascade, nexus-copywriter and video-director are live skills, and CARSI's actual product - the estate's only income - is course content, which fits none of the original four. Under the founder's own paying-customer definition the gap bites immediately: a course advertised in the catalogue but not produced is 'advertised ahead of shipped', and the vocabulary had no word for the work that fixes it. An unmatched layer still REFUSES by name rather than silently inventing a sixth.
**Resolution:** DECIDED

## Q7: Does WHICH apply per queue item, per session, or per project?

**My recommendation:** Per queue item, defaulting to the project's standing WHICH when the item does not carry one.
**Rationale:** The proof command lives on the item, so the finish line has to live there too, and the project default stops every item needing a restatement.
**Answer (verbatim):** PER ITEM, and WHICH is NOT new metadata - it is a reading of the proof command the item ALREADY carries. My tree recommendation ('per item, defaulting to the project's standing WHICH') is withdrawn: queue_refill.item() returns title/why/proof/source/class/blocked_reason/rank and NO project field, so there is nothing for a project default to read, and adding one is scope creep. But every item is guaranteed to carry a proof command - item() returns None and rejects the item when proof is empty (lines 137-138). So WHICH classifies the STRENGTH of that existing proof: 'remaining tasks' = the proof exits 0; 'friction-tested' = the proof is a browser/e2e run; 'to a paying customer' = the proof includes the advertised-subset-of-shipped check. An item whose proof is WEAKER than the WHICH being asked for is what refuses. No new field, no new state, and it cannot jam the queue by refusing everything - which it would have done under the withdrawn version, since no existing item carries a WHICH.
**Resolution:** DECIDED

## Q8: Does the layer read the founder's raw message, or only queue items after the producer has written them?

**My recommendation:** Queue items only, for now.
**Rationale:** The producer already rejects any item with no proof command, so it is a narrow and testable surface; reading raw messages adds an interpretation step with no oracle.
**Answer (verbatim):** QUEUE ITEMS ONLY, for Stage 1. The producer already guarantees every item carries a proof command, so the surface is finite and testable: the resolver reads a written item and classifies its proof, never an unstructured sentence. Reading the founder's raw message adds an interpretation step with no oracle - there is nothing to check the interpretation against, which is precisely the fake-as-real failure the layer exists to prevent. Stage 2 can add the raw-message surface once the item surface has a refusal log showing which phrases actually recur; that log is the evidence for widening, and it does not exist yet.
**Resolution:** DECIDED

## Q9: Is a general natural-language understanding layer in scope, or explicitly excluded?

**My recommendation:** Explicitly excluded - NO-GO.
**Rationale:** This is a fixed, finite vocabulary; a general NLU layer has no failing test and would make every resolution unfalsifiable.
**Answer (verbatim):** NO-GO - explicitly excluded. This is a fixed, finite vocabulary: five WHAT layers and three WHICH finish lines. A general NLU layer has no failing test, so every resolution it produced would be unfalsifiable, and an unfalsifiable resolver is indistinguishable from a plausible guess. That is the same defect as brain.js returning a nearest match for nonsense, which this session already had to gate with a relevance floor.
**Resolution:** NO_GO

## Domain updates

- None.

## Shared understanding

I confirm this is our shared understanding.
