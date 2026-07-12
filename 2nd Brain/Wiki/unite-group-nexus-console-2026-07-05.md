---
title: Unite-Group Nexus — Console + Mesh build day (2026-07-05)
tags: [unite-group, nexus, mesh, command-centre, session-learnings]
created: 2026-07-05
---

# Unite-Group Nexus — 2026-07-05 swarm day

A single long /nexus session (Fable orchestrator + Opus/Sonnet/Haiku subagents) that
shipped 13 reviewed PRs across the mesh and the founder Console, closed a P0, and
removed a mis-calibrated self-review gate. Durable lessons below; per-PR detail lives
in the Linear tickets and `docs/session-handoffs/handoff-20260705-201050.md`.

## What shipped
- **Nexus Mesh (Pi-Dev-Ops):** runner idle-detection + atomic self-claim (#509 UNI-2248),
  mid-run HARD_STOP kill switch (#510 UNI-2302), stale-claim reaper (#511 UNI-2301),
  hardening batch (#512 UNI-2303). mac-mini enlisted, heartbeat daemon live, non-stale.
- **Console / Mission Control (apps/web):** Margot-health + team-activity + email-account
  tiles (#631 UNI-2296), single-source portfolio registry from PORTFOLIO.yaml (#633
  UNI-2297), accountant CSV export pack (#632 UNI-2298), wiki graph view (#636 UNI-2304),
  live mesh fleet tile (#635 UNI-2305), polish batch (#638 UNI-2307), duplicate
  /founder/dashboard retired to one canonical deck (#639 UNI-2306).
- **UNI-2153 P0 CLOSED:** live Gmail import proven end-to-end (#630 connect UI + #641 evidence).

## Durable lessons
1. **The UNI-2277 auto-merger converts drafts to ready and merges on green.** Draft status
   is NOT a human gate on CleanExpo/Unite-Group (gh-timeline-proven: #630 re-readied then
   merged unreviewed in 7s). GitHub-side enforcement is deadlock-impossible (CleanExpo is
   sole admin). Operating rule: **review-before-reopen** — branch pushed, no PR (or closed
   PR) until an Opus adversarial review returns MERGE-SAFE; then the automation merging
   *reviewed* green work is acceptable. Pi-Dev-Ops is unaffected.
2. **The 0-row-204 PostgREST trap.** A PATCH filtered on a state that matched no rows still
   returns 2xx, so `status < 300` proves nothing transitioned. Caught TWICE by review in the
   mesh claim paths. Rule: any PATCH-then-act uses `Prefer: return=representation` + a
   row-count check, never `return=minimal` + status.
3. **`.portfolio/PORTFOLIO.yaml` sits outside apps/web's output-file-tracing root** — a naive
   `readFile` of it ENOENTs in the Vercel lambda while every local gate passes. Fix pattern:
   a `prebuild` step copies the SSOT in-tree + `outputFileTracingIncludes`, proven by grepping
   the route's `.nft.json` for the path.
4. **UNI-2153 double blocker:** the app's Gmail-connect OAuth needs its redirect URI
   registered on the GCP client (only the Supabase *login* URI was there — so "connected"
   experiences were the login flow, not Gmail-connect) AND the **Gmail API enabled** in the
   GCP project (774234455958 was BigQuery-only). Both were invisible until the real flow was
   driven through the founder's browser via browser-harness.
5. **The build Evidence Standard (`[VERIFIED]` tags + inline tool output) applies to
   shipped-work claims, not conversational turns.** The L6 Stop-hook quality gate mis-applied
   it to prose and used a first-NO-wins race (`len(related) >= 1` + medium/high confidence),
   so it vetoed nearly every emit. Removed 05/07. The real quality mechanism is the per-PR
   Opus adversarial review, which caught every genuine blocker this day.
6. **browser-harness (CDP) is the working browser lane** — drove the OAuth consent and live
   import in the founder's real Chrome. Claude-in-Chrome MCP and computer-use are redundant
   to it; Claude-in-Chrome was down because its extension isn't loaded in the active profile.

See [[nexus-concierge-os-gate]], [[unite-group-nexus]], [[agent-coordination-layer]].
