---
type: engineering-requirements
spec: ./spec.md
spec_sha256: bd0858a46b5f94bc797ad9761732dd56d5f322752473247da87435437b1fb461
reviewer: bench
review_round: 2
seated: [boris, eng-failure, eng-observability, eng-test, eng-authz, eng-compliance, eng-concurrency, eng-release, eng-secrets, eng-cost]
contributed: [eng-compliance, eng-release, eng-secrets, eng-cost]
reviewed_at: "2026-10-22T04:47:45+10:00"
status: PASS
categories:
  data_model:         {state: DECIDED, ref: "#data-model", by: boris, blocking: false}
  invariants:         {state: DECIDED, ref: "#invariants", by: eng-authz, blocking: false}
  failure_modes:      {state: DECIDED, ref: "#failure-modes", by: eng-failure, blocking: false}
  interface_contract: {state: DECIDED, ref: "#interface-contract", by: boris, blocking: false}
  concurrency:        {state: DECIDED, ref: "#concurrency", by: eng-concurrency, blocking: false}
  migration:          {state: N/A, reason: "Slice 1a still adds no table, column or index, and no showroom-shaped lead exists in production because capture.ts is only on the unpushed branch; nexus_service_bindings and any lead-shape change belong to Slice 1b and W1", by: boris}
  rollback:           {state: DECIDED, ref: "#rollback", by: boris, blocking: false}
  observability:      {state: DECIDED, ref: "#observability", by: eng-observability, blocking: false}
  budget:             {state: DECIDED, ref: "#budget", by: eng-cost, blocking: false}
  test_oracle:        {state: DECIDED, ref: "#test-oracle", by: eng-test, blocking: false}
disagreements:
  - "Round 1, conversion-gate predicate: eng-failure said refuse any object carrying a non-confirmed identity_status regardless of key; boris and eng-authz said use catalogue captureKeys only. Chair ruled for the union. Round 2 amended this: the union rule stands only because identity.status is canonical and identity_status is mirrored in the same CAS."
  - "Round 1, runner guard placement: exclude in the candidate query and repeat the predicate in claim and release UPDATEs (chair ruled both)."
  - "Round 2, showroom admission: boris proposed founder-entered admission facts so showroom leads could be admitted in 1b; eng-compliance said consent must come from the client. Chair ruled both: founder-entered is allowed only for facts without clientOnly, consent is clientOnly, so showroom leads wait for W1 re-consent."
  - "Round 2, budget: boris filed DEFERRED (no call in 1a); eng-cost prescribed a costBound field now so every future service carries one. Chair took eng-cost's version, non-blocking for 1a, with values as founder-changeable defaults."
  - "Round 2, data_model ownership: boris (identity fields), eng-compliance (consent shape) and eng-secrets (credential custody) each raised a data_model finding. All three are merged under boris's category, and each is credited below."
---

# Engineering requirements: SFC v1 round 2 (website-redesign as service 1; build scope Slice 0 + Slice 1a)

Round 1 is unchanged. Round 2 reviewed the new §9.2 and the changes that follow from it, with five seats: boris, eng-test, eng-compliance, eng-secrets and eng-cost. Every blocking round-2 finding was written into spec §9.2, §11.1 and §15 before this record was signed. Each category quotes the sentence that now answers it.

## Data model

> `identity.status` is canonical.

- **boris:** the capture shape keeps a flat `identity_status: "review_needed"` outside the mutable sub-object. Under the round-1 union rule, a confirmed showroom lead could never convert.
- **eng-compliance:** consent had three incompatible shapes, and the showroom boolean has no notice version. Consent is now per purpose and `clientOnly`, and the legacy boolean never satisfies service terms.
- **eng-secrets:** access grants had no valid class. They are now class C, a grant record with a `vaultRef` into Synthex's existing vault, never a token.

## Invariants

> One helper, `isFulfilmentJob(task)`, used by every caller.

> Check 6 applies only to `actor.kind === 'service'`.

- **Round 1, eng-authz:** service-role paths bypass RLS, so the code guard is the only control.
- **Round 2, boris:** check 6 would have refused the founder's own admission, because every allowed action is a worker action.

## Failure modes

> A fulfilment job **never** uses `running`

- **Round 1, eng-failure:** a running fulfilment row would fill the runner's single capacity slot.
- **Round 2, eng-compliance:** a sole trader's ABR entity name is a personal name, so its class is computed from entity type and fails closed to N. This rests on an UNCONFIRMED ABR behaviour, to be checked in W1 with a real ABN Lookup.

## Interface contract

> Check 5 requires every non-optional fact whose `neededBy` ≤ the stage of the checkpoint

- **Round 2, boris and eng-test:** fact stages and checkpoints had no join, so `missing_fact` could never be tested honestly.
- **Round 2, eng-test:** class-N facts never reach the snapshot, so they are checked through a signed `nFactsHash`.
- **Round 2, boris:** compound fact rows were split into one key per fact with exactly one class each.

## Concurrency

> The port's only state-write takes `observed` and is a conditional update

- **Round 1, eng-concurrency:** check-then-act needs the observed revision.
- **Round 2, eng-cost:** attempts are now bounded per job across revisions, and a revision during `handed_off`/`draft_ready` makes the job `stale` instead of re-dispatching.

## Rollback

> Three independently revertible commits:

- **Round 1, boris:** the guards are never behind a flag.
- **Round 2, eng-secrets:** one HMAC key now signs five purposes. The admission record carries a `keyId`, so a rotation reads `resign_required` instead of looking like tampering.

## Observability

> `recordFailure` is best effort. If it throws, the original `ok:false` code is still returned

- **Round 1, eng-observability:** unchanged. A store outage reads `store_unavailable`, never a domain code.
- **Round 1, eng-release:** Nexus has no build SHA on `/api/health`, so Slice 0 adds one.

## Budget

> Every paid or quota-bound `allowedAction` declares a `costBound`

- **Round 2, eng-cost:** the spec named an "existing spend gate" for DataForSEO, but none prices it.
- **Round 2, eng-cost:** prospect scans would share PageSpeed quota with internal audits.
- **Round 2, eng-cost:** prospect image spend would be charged to the shared system organisation's cap that CARSI and RestoreAssist work runs under.

`costBound` defaults are PRESCRIBED for the founder to change. W2 must add a priced gate before any paid call.

## Test oracle

> The test file holds its own literal key

- **Round 1, eng-test:** AC1, AC3 and AC4 could pass while the code was wrong.
- **Round 2, eng-test:** AC9 checked a hand-picked list that missed the real `economics` field in the showroom capture. It had no positive control and compared the catalogue with itself. It now uses an independent literal table, catalogue-generated sentinels with a whole-output scan, a positive control and a pass-through red run.
- **Round 2, eng-secrets:** fixtures use a non-realistic credential sentinel, and the secret scan runs with no exclusion file.
