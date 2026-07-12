---
type: wiki
updated: 2026-06-09
status: refresh-delta-appended
refreshed_by: Margot overnight-prep 2026-06-09
---

<!--
[[founder]] rulings 2026-05-10 applied:
- [[ccw]] contract value corrected: $2,400/yr → $2,750/month ($33,000/yr)
- [[ccw]] POC corrected: "Sarah Chen, ops@[[ccw]].com.au" was a wiki error — Sarah Chen is an
  ElevenLabs voice synthesizer (voiceId EXAVITQu4vr4xnSDxMaL, en-AU narration), not a
  human at [[ccw]]. Real human POC TBD by [[founder]] (tracked in SYN-957).
-->

# Operational Priorities — Q2 2026

Next 90 days. [[ccw]] is #1 — everything else is ordered relative to it.

## [[founder]] directive — 2026-05-13 (non-negotiable)

Source: [[founder|Phill]] (2026-05-13). Carried in [[pathway-to-2b-2026-2028]]:

1. **NO AD SPEND.** Marketing is 100% in-house via [[synthex|Synthex]]. CMO bot ad-spend gate auto-blocks (`TAO_NO_AD_SPEND=1`).
2. **VETTED CLIENTS ONLY.** Phill personally vets every onboarding. Quality over volume.
3. **VIDEO-FIRST for Phill** (learning-difficulty accessibility) — NotebookLM daily brief at 7am AEST + Margot ElevenLabs voice for every reply.
4. **AGENTS EXECUTE.** Phill = think tank; Margot → Pi-CEO Board → 25 senior agents own execution.
5. **Critical-only updates.** 6-pager silent-on-clean (`SIX_PAGER_SILENT_ON_CLEAN=1`); only 🔴/🚨 markers ping Telegram.

| # | Priority | Goal | Pi-CEO surface |
|---|---|---|---|
| 1 | **[[ccw]] client success** | First-client NPS ≥ 60 · zero churn-threat events · first-response < 30 min | CS-tier1 bot · [[ccw]] row top of 6-pager · Telegram alert on any [[ccw]] ticket |
| 2 | **RestoreAssist App Store** | RA-1842 closed · TestFlight → App Store · 0 P0 bugs week 1 | CTO DORA + Platform Risk lessons memo |
| 3 | **NRPG market presence** | DR-NRPG platform live · onboarding framework adoption tracked | All four senior bots |
| 4 | **[[synthex]] prosumer growth** | NRR ≥ 100% · pricing discipline · churn root-cause | CFO + CMO + CS bots |
| 5 | **[[carsi]] compliance delivery** | First implementations stable · GP-team Linear hygiene | CTO bot · [[carsi]]-team Linear routing |
| 6 | **Unite CRM dogfood** | Used internally · refined for next external deployment | All four senior bots |
| 7 | **[[ccw]] marketing reference** | Case study draft · one-pager + video short ready when [[ccw]] signs off | CMO + `marketing-orchestrator` + `remotion-*` |

## Urgent Linear Tickets (as of 2026-05-10)

| Ticket | Title | State |
|--------|-------|-------|
| RA-1718 | [V1 CUTOVER] Phase 5 — production migration + pilot cutover | Todo |
| RA-1692 | Verify faster-whisper STT path on Mac mini | Ready for Pi-Dev |
| RA-1691 | Install Voicebox on Mac mini and verify TTS REST API | Ready for Pi-Dev |

RA-1692 and RA-1691 are prerequisites for Margot voice (Wave 5.1). RA-1718 is the RestoreAssist production cutover.

## Pi-Dev-Ops Backlog State (2026-05-10 EOD)

PR #203 merged — 4 swarm dedup invariants enforced (see [[pi-ceo-architecture]]). Effect:

- Backlog: 140 open → **43**
- Urgent: 8 (all auto-flagged false positives) → **0**
- 73 duplicate `[CI FAILURE]` tickets, 25 duplicate `[SCOUT]` tickets resolved as Duplicate state
- Unite-Group main CI: red 3 days → **green** (TS interface fix)

Of the remaining 43, only ~4 are real product items: RA-2026 (Hermes deploy, in progress), RA-2141 (Task Completion Gate — CASHE eliminated per [[founder]] directive for 100% green verified handoff), RA-2142 (hourly status), RA-2162 (daily briefing). Rest are auto-generated stubs the dedup rules will keep from regrowing.

## Billing Model (updated 2026-05-10)

Starter/Growth/Pro retainer plans removed. Two real revenue streams:
1. Bespoke SaaS contracts ([[ccw]] $33k/yr ARR)
2. [[industry-association-vision-2026]] memberships — Q3 2026 launch — Base $299 / Professional $799 / Master $2,499 yearly

Stripe scaffold built; activation deferred to Q3 2026. See [[unite-crm]] for code locations.

## Open [[founder]] inputs still needed

- [[ccw]] contract shape is a 12-month SaaS contract at $2,750/month ($33,000/year) signed on 2026-05-08. <!-- corrected 2026-05-10: previously said $2,400/year ([[founder]] ruling) -->
- [[ccw]] operational state (live+paying / in implementation / pending)
- [[ccw]] point-of-contact for escalation: **Toby Bredhauer** — `tobyb@ccwarehouse.com.au`. Wired into `nexus_clients` 2026-05-10 (SYN-957 closed). Weekly 30-min cadence first call **rescheduled Tue 26 May 10am AEST** — Toby on holidays 11–25 May 2026, no [[ccw]] outreach during this window.
- Each business's current MRR (so 6-pager uses real numbers from cycle 1)
- Telegram chat for Margot (same chat as Pi-CEO bot, or separate DM thread?)

## Tooling Updates: [[NotebookLM]]

- Google fully rolled out [[NotebookLM]] source auto-categorization and labeling to all users starting April 24, 2026.
- Auto-categorization triggers at ≥5 sources, automatically grouping related items and tagging overlapping topics.
- Users can manually override AI labels, rename categories, and assign emojis.
- Source limits per notebook are 50 (Free), 300 (Pro), and 600 (True).
- Bulk sharing [[now]] supports pasting a list of emails simultaneously instead of adding users individually.

## Infrastructure baseline (2026-05-13)

- [[sandbox-wizard-2026-05-12]] is the canonical prod→sandbox mirror path (Supabase `create_branch` fails on prod's unreproducible migration history).
- [[unite-group-rls-audit-2026-05-12]] Plan 1 sweep shipped 2026-05-12 — Unite-Group advisor count 2007 → 71 (ERROR 0).
- Plan 2 Integration Mesh shipped 2026-05-12 — 9 integration sync crons live (github · vercel · railway · linear · digitalocean · stripe · supabase · composio · onepassword-via-Hermes); `/en/empire/integrations` dashboard live.
- Plan 3 Developer Activity View shipped 2026-05-13 — first-class Pi-CEO observability of engineering cadence. See [[pi-ceo-architecture]] for architecture and the live Rana snapshot (953 commits/30d).
- Plan 4 Voice Landing Rewrite shipped 2026-05-13 — public marketing site live at `unite-group.in/en/*`. Karen-opener homepage, Phill-origin About, four named-operator services pages, Phill-on-the-desk Contact. Brand-guardian 0 violations.
- Wave 5.2 [[ccw]] first-client treatment shipped 2026-05-13 — `ccw_support_tickets` ledger + toby-watch persistence + CS-tier1 provider + [[ccw]] pinned first in daily 6-pager. Migration on prod. Backfill = 0 (Toby on holidays, expected).
- Margot [[now]] has ElevenLabs voice — `MARGOT_VOICE_REPLY_ENABLED=1` + `ELEVENLABS_VOICE_ID`. 800-char cap, ≈1-minute audio per reply.
- Vercel git integration re-linked 2026-05-13 from `CleanExpo/Unite-Hub` (the wrong repo, silently failing webhooks) to `CleanExpo/Unite-Group`. Push→deploy chain restored.

## Cross-refs

[[founder]] · [[ccw]] · [[businesses-overview]] · [[wave-roadmap]] · [[NotebookLM]] · [[sandbox-wizard-2026-05-12]] · [[unite-group-rls-audit-2026-05-12]]

## Board Directives [[log]]

### 2026-05-15 — Senior Briefing Pattern: eliminate ask-the-[[founder]]-for-facts
**Decision:** Effective immediately, AskUserQuestion is banned for any question whose answer is discoverable via available tools in ≤ 3 tool calls. AskUserQuestion reserved for (a) stakeholder preferences between distinct valid options and (b) confirmation gates before irreversible actions. Every dispatched agent returns a 3-component briefing — investigated / decided-with-evidence / shipped-or-blocked-with-reason.
**Directive to:** Claude (top-of-conversation enforcement) + every dispatched subagent (top-of-brief instruction) + memory system ([[feedback_use_tools_dont_ask_questions]] in MEMORY.md).
**Condition for revisit:** Investigation-error rate climbs above 1-in-10 actions (agents shipping broken work because over-rotating toward action without evidence). If that happens, soften to "confidence < 70% must surface uncertainty and ask".

---

## Refresh delta — 2026-05-21 → 2026-06-09 (overnight-prep, Margot)

The 7 numbered priorities and 5 [[founder]] directives above remain canonical and unchanged. This delta section captures the artefacts, decisions, and blockers that emerged in the 19-day gap between the last frontmatter bump and the audit-driven refresh on 2026-06-09.

### New artefacts produced (since 2026-05-21)

| Artefact | Path | Status |
|---|---|---|
| [[nexus-authority-intelligence-wrapper-4-stage-build-2026-06-09]] | `Wiki/authority-intelligence/` | Stage 1 surface (PR #218) MERGEABLE, awaiting non-author approval |
| [[nexus-authority-intelligence-wrapper-implementation-2026-06-09]] | `Wiki/authority-intelligence/` | Implementation plan, ties to PR #218 |
| [[daily-opportunity-radar-pilot-implementation-2026-06-09]] | `Wiki/authority-intelligence/` | Daily pilot — Australian SMB trade owners, ICP defined |
| [[smb-trades-owner-target-profile-2026-06-09]] | `Wiki/authority-intelligence/` | ICP profile (AU trade SMB, <100 staff or <$10m/yr) |
| [[industry-world-hub-master-architecture-2026-06-09]] | `Wiki/authority-intelligence/` | Master architecture for the 4-vertical hub |
| [[authority-alpha-operating-doctrine-2026-06-09]] | `Wiki/authority-intelligence/` | Operating doctrine for the Authority Alpha |
| [[senior-agent-council-operating-protocol]] | `Wiki/authority-intelligence/` | How 25 senior agents coordinate |
| [[ccw-sow-v1.2-2026-06-09]] | `Wiki/` | [[ccw]] SOW v1.2 draft — `$280 AUD/hour` rate resolved from v1.1 `<TBD>` |
| [[ccw-sow-v1.2-client.md]] + [[ccw-sow-v1.2-email-draft-2026-06-09]] | `Wiki/` | Client-facing variants of v1.2 |
| 32-file vertical template set | `Wiki/authority-intelligence/{carsi,restoreassist,nrpg,disaster-recovery}/` | Per-vertical evidence-ledger + source-registry + implementation templates |
| [[minimax-research-packet-harness-2026-06-09]] | `Wiki/authority-intelligence/` | LLM research packet harness (low-cost extraction) |

### Wiki health flags (from 2026-06-09 audit)

- **[[carsi]] wiki page is dangerously out of sync** — describes a healthy LMS (Next.js 16 / Prisma 7) while the [[carsi-discovery-audit-2026-05-14]] calls it "currently un-buildable" due to unresolved `package.json:35-45` merge conflict. **Overnight fix is Step 3 of the prep pack.**
- **DR-NRPG frontmatter lag** — page frontmatter `updated: 2026-05-14` but body was extended 2026-05-20 with the Online-First Search + Onboarding Mandate. Frontmatter bumped as part of the prep pack.
- **[[ccw]] wiki page lag** — frontmatter `updated: 2026-05-13` but SOW v1.2 work on 2026-06-09 (3 new files) has not been folded back into the page.
- **[[synthex]] version contradiction unresolved** — `package.json:3` says `2.0.1`, `CHANGELOG.md:9` says `v11.1`, `PROGRESS.md` stuck at 2026-02-16. Tracked in [[synthex-evidence-brief-2026-05-13]].
- **Activity cliff** — 217 of 275 wiki files (79%) untouched since 2026-05-22. The `authority-intelligence/` scaffolding is the only fresh content.

### Linear state (as of 2026-06-09)

- 110 open issues · 7 active · 2 zombies (UNI-2054, UNI-2053 — both stale 17 days)
- Phill's personal queue: 18 issues, none blocked
- **Backlog (65 items) triage output produced in Step 6 of overnight-prep** — see `~/.hermes/profiles/empire/morning-brief-2026-06-10.md`

### PR state (as of 2026-06-09)

- **Unite-Group #218** — Nexus Authority Intelligence wrapper, MERGEABLE, REVIEW_REQUIRED, awaiting non-author approval. Phill cannot self-approve (enforced by GitHub platform + `enforce_admins: true` on main).
- **Unite-Group #219** — Closed as duplicate of #218 (overnight-prep Step 1). Both pointed to commit `49163b7`.
- **[[carsi]] #149** — "Fix dependency update frontend and Vercel gates", 22 days old, mergeability UNKNOWN. Rebase attempted in Step 7.
- **ATO #8** — "chore: add Deepsec weekly security scan cron", 22 days old, CONFLICTING. Rebase attempted in Step 7.
- **RestoreAssist Dependabot** — #1215, #1218, #1219 (8+ days old, MERGEABLE), #1227 (CONFLICTING, 55-update batch).

### Pi-CEO swarm state (as of 2026-06-09)

- **Suspended since 2026-04-15** (55 days idle). Orchestrator state: `unacked_count: 288, suspended: true`.
- Railway service `https://pi-ceo.railway.app/health` returns 200 OK in 0.36s — host is healthy, swarm process is not being driven.
- Builder has 2 ready drafts (RA-869, RA-871 — RestoreAssist Xero work) never executed.
- Guardian was 1 iteration from auto-suspend when last ran.

**Decision needed from [[founder]]:** resume swarm as a deliberate workstream, or keep suspended and drive all execution through dispatch agents? Not blocking Q2 priorities, but it is the silent gap behind the 110 open Linear tickets.

### Pending Phill calls (carried forward)

These are unchanged from the 2026-05-10 board but are [[now]] 30 days older:

- [[ccw]] operational state (live+paying / in implementation / pending)
- Each business's current MRR (so 6-pager uses real numbers from cycle 1)
- Telegram chat routing for Margot (Pi-CEO bot chat vs separate DM thread?)
- 5 TBD-by-Phill gates in [[master-plan-2b-by-2028-v3]]: RA paid-subscriber go-live, [[ccw]] NPS baseline survey date, Duncan signature no-go cutoff, NRPG/CCPA/NIEPA founding-member fee mechanism, Mac Mini RAM upgrade
- 13 RestoreAssist App Store open questions in `restore-assist.md:162` (Apple IAP pass-through, AU state content variants, NRPG content tier)
- [[ccw]] real human POC (SYN-957 originally tracked — Toby Bredhauer wired in 2026-05-10; verify the operational escalation path is actually being used)

### Hard rule reminder (from overnight-prep 2026-06-09)

**Branch protection is restored, locked, and Phill-approved as not-to-be-touched.** Margot/Margot Takeover has no authority to modify any branch protection, approval, signature, status check, restriction, or lock setting on any repo. Merges require explicit Phill command per-PR.