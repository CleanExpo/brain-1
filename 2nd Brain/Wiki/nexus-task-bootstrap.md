---
type: wiki
updated: 2026-07-18
---

# Nexus Task-Bootstrap — control-plane research programme

`CleanExpo/nexus-task-bootstrap` — the shared task-start control plane intended to become the
single mandatory dependency for every future CLI and agent ("one foundation, many projects", so
giant prompts never get pasted again). See also [[nexus-task-bootstrap-control-plane]] framing in
memory and [[enforcement-wiring]].

## Charter (repo `CLAUDE.md` — binding)

**Research and architecture ONLY. No implementation.** The repo's canonical directive limits work
to research, architecture mapping, threat modelling, decision records, and documentation. Existing
scripts/runtime are an *unapproved prototype to study*, not the target. Moving from research to
build requires a separately approved architecture + acceptance criteria + migration plan. It also
explicitly asks agents to challenge the single-foundation proposal (trust boundary, availability,
versioning, bootstrapping, failure modes).

## Current main state (as of 18/07/2026)

- Assembled from ~10 PRs across 3 machines; concurrent multi-machine writers merge "Identity &
  Access" pilot PRs onto `main` every few minutes (main moved 375885a→44c305f→b2316e0→15e4068→
  0ad2bb0 within one working session).
- **Constitution v1.0 CLOSED**; Phase-24 signed off; foundation contracts ported. Docs/spec repo,
  **non-production**.
- **Foundation contracts v1** (`foundation/contracts/v1/*.json`, 10 files, all parse) are the
  machine-readable counterpart to the Foundation spec — but their agreement with the canonical
  prose at `docs/phase24/` is **UNVERIFIED and drifting**: 4 contracts have no phase24 counterpart,
  bootstrap-lifecycle + security-boundaries drift structurally, human-gates is stale. The contracts
  actually match the *origin lane* (`docs/foundation/` + `tools/lib/foundation-validator.mjs`), NOT
  phase24. `foundation/schemas/v1/` referenced by every `$schema` **does not exist on disk**.
- The `docs/r2/sibling/` tree is an **intentional A/B lane** (ruled by founder — keep, don't
  collapse). `AGENTS.md` ≡ `CLAUDE.md` is an intentional byte-identical mirror.
- Coherence PR **#25** (merge `6d5ba9c`, human-merged 18/07) deduped the accidental second
  `SHARED-EVIDENCE-CONTRACT.md` to the sole authoritative `docs/execution-block/wave-1/` copy and
  added honest `foundation/contracts/v1/README.md` provenance.

## Governance — the release gate

PRs here are governed by [[estate-pr-merge-standard-2026-07-13]] plus the **pr-release-gate**
(attestation-key-signed receipt binding an independent cross-vendor review + local DoD to the exact
HEAD). Human merge only; no agent self-merge. macOS-runnable DoD: `node --test` foundation suites
(12/12) + JSON-parse/dedup checks. The false "only PowerShell tests / not macOS-runnable" claim was
a real defect — the repo has macOS `node:test` suites. Cross-vendor reviewer = `gpt-oss:120b-cloud`
(headless `codex exec` is dead on both Macs); see [[verified-data-plane-2026-07-16]].

## Deferred backlog (for a later coherence pass — NOT blocking)

Status-integrity contradictions still live in source docs (cross-vendor-review DONE-vs-OWED,
who-reviewed, rulings DECIDED-vs-unresolved, HR-token collisions); stale
`docs/AUDIT-OF-MAIN-20260718.md` cites files this branch removed; the full N-3 contract↔phase24
reconciliation; missing `foundation/schemas/v1/`.
