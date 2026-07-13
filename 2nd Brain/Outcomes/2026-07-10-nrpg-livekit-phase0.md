---
type: outcome
component: nrpg-owners-forum-livekit-phase0
status: sandbox-verified
created: 2026-07-10
---

# Outcome — NRPG Owners Forum LiveKit Phase 0

## What was done

- Cloned `CleanExpo/DR-Sandbox` into a dedicated Hermes desktop project.
- Created sandbox branch `feat/nrpg-livekit-phase0`.
- Wrote a checkable specification and 18-move technical plan.
- Added provider-neutral Forum contracts, deterministic human controls and competition/privacy hard stops.
- Added exact-pinned LiveKit Server `v1.13.3`, RTC Node `0.13.31` and server SDK `2.17.0` local proof.
- Generated LiveKit credentials ephemerally per run and removed the container automatically.
- Removed a pre-existing high-severity transitive `form-data` vulnerability with patched `4.0.6`.

## Evidence

- `pnpm test`: 154/154 passed.
- strict TypeScript compile: passed.
- `pnpm audit --prod --audit-level high`: no known vulnerabilities.
- `pnpm forum:smoke`: six named participants, Margot audio observed, transcript-free speaker event observed, pause/terminate controls passed and price coordination blocked.
- post-run: zero container and no LiveKit port listeners.
- Canonical detail: [[nrpg-owners-forum-livekit-phase0-setup]].

## What broke and what was learned

- The first data-plane test raced the observer's local participant map. Server-side participant presence did not guarantee client-side readiness. The harness now waits for observer state before publishing control-plane data.
- LiveKit RTC Node marks data topics optional; safety decisions must validate event payload and sender rather than rely solely on topic metadata.
- Bash readonly credentials cannot be re-assigned in a command-local environment. The harness exports runtime-generated credentials instead.

## Still missing

- Browser room UI.
- Real Margot voice, ephemeral STT and pre-reasoning policy gate.
- One-hour synthetic rehearsal and adverse-network matrix.
- Cloud/Australian-hosting decision evidence.
- Real-member privacy, legal and usability approval.

## Next action

Empire executes the Phase 1 sandbox slice. No vendor spend, real member data, CRM writes, production deployment or merge is authorised by this outcome.
