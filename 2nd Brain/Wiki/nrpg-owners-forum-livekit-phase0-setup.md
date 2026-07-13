---
type: wiki
updated: 2026-07-10
status: sandbox-verified
---

# NRPG Owners Forum — LiveKit Phase 0 setup evidence

## Decision

The NRPG Owners Forum transport remains an NRPG-owned LiveKit room. The first working slice is local and synthetic only. It proves the owned-room control plane without creating a LiveKit Cloud account, processing real member data or touching production.

This supports [[exit-thesis]] because it creates a reusable Unite-Hub meeting primitive rather than a Zoom bot integration. It does not yet support an acquisition claim; Phase 0 is technical evidence, not product-market or member-engagement evidence.

## Repository state

- Repository: `CleanExpo/DR-Sandbox`
- Local project: `/Users/phill-mac/DR-Sandbox`
- Branch: `feat/nrpg-livekit-phase0`
- Production repositories: untouched
- Commit/push/PR: not performed
- LiveKit Cloud account or spend: not created
- Real member data: not used

## Working artifact

The sandbox now contains:

- `docs/specs/nrpg-owners-forum-livekit-phase0.md` — checkable Phase 0 contract;
- `docs/plans/nrpg-owners-forum-livekit-phase0.md` — 18-move implementation path;
- `forum/contracts.ts` — seven-phase 60-minute forum schedule and transcript-free event contracts;
- `forum/state-machine.ts` — deterministic phase advance, pause, resume, human takeover, terminate and fail-safe controls;
- `forum/policy.ts` — deterministic competition-law/privacy hard-stop categories;
- `forum/livekit/tokens.ts` — five-minute, least-privilege room tokens;
- `forum/livekit/smoke-e2e.ts` — six-participant RTC, Margot audio and transcript-free event proof;
- `scripts/forum-livekit-smoke.sh` — exact-pinned LiveKit Server `v1.13.3`, ephemeral credentials and automatic teardown.

## Verified result — 10/07/2026

Command: `pnpm forum:smoke`

Observed:

- five synthetic owner participants joined;
- Margot joined as the sixth named participant;
- a member connection subscribed to Margot's audio publication;
- a speaker-activity event crossed the LiveKit data plane without `text` or `transcript` fields;
- Phill's accountable-human pause and terminate controls passed;
- a synthetic price-coordination utterance was blocked under category `prices`;
- evidence asserted recording not started, raw transcript not persisted and CRM write not performed;
- teardown left zero `nrpg-livekit-phase0` containers and no listeners on TCP 7880/7881 or UDP 7882.

Static gates:

- `154/154` Vitest tests passed;
- strict TypeScript compile passed for all `forum/` files;
- frozen pnpm lockfile passed;
- `pnpm audit --prod --audit-level high` returned no known vulnerabilities;
- source scan found no reusable credential values;
- no audio, video or caption artefacts were generated.

A pre-existing high-severity `form-data` advisory through `@anthropic-ai/sdk` was removed with a transitive override to patched `4.0.6`; the Anthropic SDK itself was not riskily upgraded.

## What this does not prove

- no browser member experience exists;
- Margot publishes a deterministic test tone, not STT → policy → reasoning → TTS speech;
- the full session has not run for 60 minutes;
- no interruption, jitter, packet-loss, reconnect, device or accessibility matrix has passed;
- the lexical hard-stop gate requires legal review and false-positive/false-negative evaluation;
- no avatar comparison has been run;
- no LiveKit Cloud or Australian self-hosted deployment has been tested;
- no Unite CRM identity or action-write integration exists.

## Next bounded stage

Empire should build Phase 1 in `DR-Sandbox` only:

1. browser room UI for five synthetic owners plus Margot;
2. visible accountable-human pause/takeover/terminate controls;
3. real Margot voice adapter behind the provider-neutral contract;
4. ephemeral STT processing with pre-reasoning policy stop;
5. full 60-minute synthetic rehearsal with deletion and fail-safe evidence;
6. blinded voice-only versus avatar comparison only after voice passes.

## Approval gates

Phill approval remains required before:

- creating paid LiveKit/Tavus/other vendor resources;
- processing real member data;
- enabling recording or persistent transcripts;
- writing to Unite CRM;
- inviting members;
- deploying or merging into production.

## Related

- [[nrpg-owners-forum-program]]
- [[nrpg-owners-forum-platform-market-scan]]
- [[nrpg-owners-forum-forward-plan]]
- [[dr-nrpg]]
- [[unite-crm]]
- [[exit-thesis]]
