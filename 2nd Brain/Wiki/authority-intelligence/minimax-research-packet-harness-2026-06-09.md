---
type: operating-procedure
updated: 2026-06-09
status: implemented
owner: Margot / Senior Project Manager
applies_to:
  - MiniMax OAuth
  - Authority Intelligence Engine
  - Disaster Recovery
  - Synthex research operations
arr_link:
  - opex_efficiency
  - authority_engine_output
  - autonomous_ops
  - platform_narrative
related:
  - [[authority-intelligence/minimax-max-plan-agent-routing-2026-06-09]]
  - [[authority-intelligence-engine-template]]
  - [[authority-intelligence/disaster-recovery/_index]]
---

# MiniMax Research Packet Harness — Implementation Note

This page records the first working implementation of MiniMax OAuth inside the Empire profile.

## Verified state

MiniMax OAuth is linked and usable in Hermes.

Verified checks completed:

| Check | Result |
|---|---|
| Hermes model config | `provider: minimax-oauth`, `model: MiniMax-M3` |
| `hermes auth list` | `minimax-oauth (1 credentials): oauth` |
| `hermes status --all` | `MiniMax OAuth ✓ logged in`, region `global` |
| Anthropic-compatible model endpoint | OK, 8 models listed |
| OpenAI-compatible model endpoint | OK, 8 models listed |
| M3 smoke call | OK — returned exact requested response |
| M2.7-highspeed smoke call | OK — suitable for triage/extraction |
| First packet harness run | OK — wrote a MiniMax research packet into the 2nd Brain |

Available models verified through model-list endpoints:

- `MiniMax-M3`
- `MiniMax-M2.7`
- `MiniMax-M2.7-highspeed`
- `MiniMax-M2.5`
- `MiniMax-M2.5-highspeed`
- `MiniMax-M2.1`
- `MiniMax-M2.1-highspeed`
- `MiniMax-M2`

## Implemented harness

Script:

```text
/Users/phill-mac/.hermes/profiles/empire/scripts/minimax_research_packet.py
```

Output directory:

```text
/Users/phill-mac/2nd Brain/2nd Brain/Wiki/authority-intelligence/minimax-packets/
```

First generated packet:

```text
Wiki/authority-intelligence/minimax-packets/2026-06-09-pilot-minimax-for-disaster-recovery-authority-engine-what-first-research-packet-.md
```

The harness uses Hermes in safe mode:

```bash
hermes chat -Q \
  --provider minimax-oauth \
  -m MiniMax-M3 \
  -t safe \
  -q "<packet prompt>"
```

This keeps MiniMax in the correct role: evidence preparation, source extraction, missing-evidence mapping, opportunity surfacing, and high-model compression. It does **not** publish, contact clients, merge code, spend money, deploy, or make final strategic judgement.

## Usage

Run a packet with one or more context files:

```bash
/Users/phill-mac/.hermes/profiles/empire/scripts/minimax_research_packet.py \
  "Australian Disaster Restoration Standards & Inclusion-Gap Evidence Base" \
  --context "/Users/phill-mac/2nd Brain/2nd Brain/Wiki/authority-intelligence/disaster-recovery/_index.md" \
  --context "/Users/phill-mac/2nd Brain/2nd Brain/Wiki/authority-intelligence/minimax-max-plan-agent-routing-2026-06-09.md"
```

Use `MiniMax-M3` for large context and evidence synthesis.

Use `MiniMax-M2.7-highspeed` for cheap triage, dedupe, classification, SERP/source-list cleanup, and first-pass extraction.

## Packet output contract

Each packet must produce:

1. Decision question
2. Context used
3. Evidence extracted
4. Missing evidence
5. Content / authority opportunities
6. Contrarian view
7. Recommended next action
8. Five-bullet compression for high-model review

The high model should only receive the compression plus selected evidence rows, not the whole source bundle, unless a judgement dispute requires it.

## First pilot finding

The first generated DR packet recommended:

- First run: Australian Disaster Restoration Standards & Inclusion-Gap Evidence Base.
- Strong contrarian view: internal DR/CARSI/RestoreAssist content audit plus RestoreAssist field-report claim extraction may be the higher-leverage first packet because internal proof is Unite-Group's unique authority advantage.
- Practical sequence: do a short scoping pass, run the standards packet, then run the internal audit packet within 72 hours.

## Operating rule

MiniMax is now approved for **draft research packet generation inside the 2nd Brain**.

MiniMax is **not** approved for:

- public publishing
- Reddit/community replies
- client communications
- legal/reputation-sensitive claims
- spend
- production deployment
- code merge decisions
- final Board/Margot judgement

Those remain high-model / human approval gates.

## Next implementation layer

1. Add a source-list runner that produces `source_inventory.md` for each industry engine. **Implemented as:** `/Users/phill-mac/.hermes/profiles/empire/scripts/minimax_source_inventory.py`.
2. Add an evidence-ledger row generator that outputs markdown tables compatible with each engine's evidence ledger. **Implemented as:** `/Users/phill-mac/.hermes/profiles/empire/scripts/minimax_evidence_ledger.py`.
3. Add a silent cron watcher pattern: no material change = no output; material source change = packet.
4. Add usage review: packet count, accepted evidence rows, high-model calls avoided, follow-on ARR artefacts created.

## Locked-in operating suite

As of 2026-06-09 the Empire profile has three reusable MiniMax runners:

| Runner | Path | Default model | Output |
|---|---|---|---|
| Research packet | `/Users/phill-mac/.hermes/profiles/empire/scripts/minimax_research_packet.py` | `MiniMax-M3` | `Wiki/authority-intelligence/minimax-packets/` |
| Source inventory | `/Users/phill-mac/.hermes/profiles/empire/scripts/minimax_source_inventory.py` | `MiniMax-M2.7-highspeed` | `Wiki/authority-intelligence/source-inventories/` |
| Evidence ledger | `/Users/phill-mac/.hermes/profiles/empire/scripts/minimax_evidence_ledger.py` | `MiniMax-M2.7-highspeed` | `Wiki/authority-intelligence/evidence-ledgers/` |

Verification run completed:

- Source inventory generated: `Wiki/authority-intelligence/source-inventories/2026-06-09-disaster-recovery-authority-engine.md`.
- Evidence ledger generated: `Wiki/authority-intelligence/evidence-ledgers/2026-06-09-minimax-harness-implementation-evidence.md`.
- All three Python scripts passed `py_compile`.
- The first M3 source/evidence attempts timed out at 260 seconds; the suite now defaults source inventory and evidence-ledger extraction to `MiniMax-M2.7-highspeed`, reserving `MiniMax-M3` for heavier research packets and synthesis.
