<!-- wiki-growth MERGE draft 2026-07-04 — survivor NEXUS_GAP_AND_PRIORITY_MATRIX; absorbs DISCOVERY_REPORT + NEXT_10_ACTIONS (Margot #1 struck). SANDBOX DRAFT; pilot promotes manually. -->

> **CAVEAT:** Dated 2026-06-04; several P0 rows are stale/reassigned — refresh against
> current state (Nexus ~45% autonomous, 3 critical-path blockers, 2026-07-02) before
> acting.

> **Path/name normalization applied in this merge (add, not delete):** `/Users/phillmcgurk` →
> `/Users/phill-mac` (60 occurrences corrected across the three source docs) and
> `Unite-Hub` → `Unite-Group` (27 occurrences corrected) per current canonical naming.
> Note for the record: the original Discovery Report treated **"Unite-Hub"** (CRM /
> founder cockpit, path `.../Unite-Hub`) and **"Unite-Group"** (Authority-Site / Empire
> Command Center, path `.../Unite-Group`) as two distinct repos at inspection time
> (2026-06-04). Both names are normalized to "Unite-Group" below per the 2026-06-27
> canonical naming decision; the functional distinction between the CRM/cockpit asset
> and the Authority/Empire dashboard asset is preserved in the Appendix asset-inventory
> descriptions (Appendix, rows 1–2) so this signal is not lost.

# Nexus Gap and Priority Matrix (merged)

Status: diagnostic discovery output (merged 2026-07-04 from three 2026-06-04 restatements)
Date of underlying audit: 2026-06-04
Scope: Unite-Group Nexus ecosystem local inspection
Evidence base: local filesystem inspection of `/Users/phill-mac/2nd-brain`, `/Users/phill-mac/Unite-Group`, `/Users/phill-mac/Synthex`, `/Users/phill-mac/RestoreAssist`, `/Users/phill-mac/Disaster-Recovery`, `/Users/phill-mac/Pi-CEO`; portfolio registry `/Users/phill-mac/Unite-Group/.portfolio/PORTFOLIO.yaml`; selected README/CLAUDE/docs/scripts/routes/agent files.
Guardrail: this is understanding and diagnostic mapping only. No implementation, deploy, DB write, external account, or publishing action was performed.

Scoring: Severity = Critical / High / Medium / Low. Effort = S/M/L/XL. Confidence reflects available local evidence.

Execution-detail columns (Exec. Owner / First command or file / Approval required) are
folded in from `NEXT_10_ACTIONS_FOR_AGENTIC_NEXUS.md` where that doc had a matching
numbered action. Rows with no corresponding Next-10-Actions entry show `—`.

| Gap name | Segment | Severity | Business impact | Technical impact | Revenue impact | Effort | Confidence | Owner agent | Priority | Next action | Exec. Owner (N10A) | First command/file (N10A) | Approval required (N10A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No mandatory diagnostic layer before execution | Command/orchestration | Critical | Repeated explanations and disconnected work | Agents build without context | High indirect | M | High | Context Discovery Agent | P0 | Enforce FROM_REQUEST_TO_EXECUTION workflow | — | — | — |
| CRM ownership split between Unite-Group repos | Business ops | Critical | Wrong system may receive CRM work | Duplicate routes/migrations/tests | High | M | High | CRM Ops Agent | P0 | Finish ownership map and migration plan | CRM Ops Agent (N10A #3) | `/Users/phill-mac/Unite-Group/src/app/api/crm` (both former Unite-Group and Unite-Hub CRM route paths) | No for map; yes for migration changes |
| Margot cron/model routing failure <!-- STRUCK: Next-10-Actions #1 (fix Margot routing) removed — violates the 2026-07-02 MARGOT hands-off directive (Margot owned by Codex + another LLM; Claude must not touch it). --> | Automation | Critical | PM automation unreliable | Ticks fail before work | Medium | S | High | Technical Reality Agent | P0 | STRUCK — do not action from Claude/this vault; Margot is owned by Codex + another LLM per 2026-07-02 hands-off directive. Gap identification retained for record only. | ~~Technical Reality Agent~~ STRUCK | ~~`cronjob list`; `/Users/phill-mac/Unite-Group/docs/margot/automation-logs/`~~ STRUCK | STRUCK — out of scope for Claude |
| Approval mechanisms fragmented/stale | Governance | High | Work stalls or unsafe approvals | Multiple incompatible approval stores | High | M | High | Human Clarification Agent | P0 | Define canonical approval object and stale approval handling | Human Clarification Agent (N10A #4) | `/Users/phill-mac/2nd-brain/.agentic_nexus/state/approvals.jsonl` | No |
| No single dashboard status feed | Dashboard | High | Phill cannot see whole ecosystem | Multiple dashboards duplicate logic | High | M | High | Dashboard Reporter | P0 | Create feed schema before UI work | Dashboard Reporter (N10A #2) | `/Users/phill-mac/2nd-brain/.agentic_nexus/dashboard/status.json` | No |
| Work-discovery not bridged to task execution | Project management | High | Candidate work does not become output | Manual report-to-task gap | High | M | High | Prioritisation Agent | P1 | Convert top candidates into approval-gated task drafts | Prioritisation Agent (N10A #5) | `/Users/phill-mac/2nd-brain/Outcomes/work-discovery/` | No for draft; yes for risky execution |
| Obsidian is storage not intelligence | Memory | High | Context still must be manually explained | No entity graph/index | Medium | M | High | Documentation Agent | P1 | Add project/add-on/agent/workflow links and evidence ledger | — | — | — |
| Agent registries fragmented | Agent ops | High | Wrong/missing owner assignments | Many definitions across repos | Medium | M | High | Asset Inventory Agent | P1 | Build canonical agent registry with owner/status | Asset Inventory Agent (N10A #6) | `/Users/phill-mac/Unite-Group/.claude/agents` | No |
| Local worker path portability issues | Automation | High | Workers fail across machines | Hardcoded `/Users/phill-mac` and legacy `/Users/phillmcgurk` paths | Medium | S | High | Technical Reality Agent | P1 | Replace hardcoded paths with config/env | — | — | — |
| Research ingest lacks robust evidence quality | Research | Medium | Speculative recommendations | 429s/timeouts and noisy source logs | Medium | M | Medium | Research Evidence Agent | P1 | Add source quality/backoff and confidence labels | — | — | — |
| Synthex marketing intelligence lacks live inputs | Growth | Medium | SEO/AEO/GEO actions may be DATA_REQUIRED | No GSC/GA/page inventory in vault | High | M | High | SEO Intelligence Agent | P1 | Inventory existing Google data and page lists | SEO Intelligence Agent (N10A #9) | `/Users/phill-mac/Synthex/src/skills/agentic-marketing-intelligence`, `/Users/phill-mac/Disaster-Recovery/planning/SEO_SYSTEM_README.md` | No unless external data changes |
| Revenue opportunity register missing | Revenue | High | Priorities not tied to money | No consistent ROI scoring | High | M | Medium | Business Value Agent | P1 | Add revenue opportunity links to SSOT | Business Value Agent (N10A #8) | `/Users/phill-mac/Unite-Group/.portfolio/PORTFOLIO.yaml` | No |
| RestoreAssist readiness not generalised | ShipIt | Medium | Other projects lack RA-grade gates | Inconsistent release validation | Medium | M | High | QA Agent | P2 | Extract portfolio ShipIt template | QA Agent (N10A #7) | `/Users/phill-mac/RestoreAssist/docs/production-grade-implementation/PHASE_3_RELEASE_CANDIDATE_PLAN.md` | No |
| Pi-CEO Nexus API and Agentic Nexus v0 overlap | Command/orchestration | Medium | Confusing control-plane direction | JSONL local vs Supabase API | Medium | L | High | Dependency Mapping Agent | P2 | Decide boundary: local discovery vs production client ops | — | — | — |
| Missing local context for CARSI/CCW/NRPG | Client fulfilment | Medium | Incomplete portfolio map | Cannot validate status | Medium | S | High | Asset Inventory Agent | P2 | Locate repos or mark as external/missing | Asset Inventory Agent (N10A #10) | `/Users/phill-mac/Unite-Group/.portfolio/PORTFOLIO.yaml` | No |
| Dashboard UI concepts ahead of data model | Dashboard | Medium | More UI without truth | Components may duplicate state | Medium | M | High | Dashboard Reporter | P2 | Pause UI additions until feed exists | — | — | — |
| Duplicate Margot docs across repos | Memory/docs | Medium | Conflicting updates likely | Byte-identical docs copied | Low | S | High | Documentation Agent | P2 | Choose canonical location and mirror/read-only references | — | — | — |
| Package manager/version inconsistencies | Engineering | Medium | CI/build confusion | npm/pnpm mixed and repo-specific | Low | S | High | Engineering Agent | P3 | Record per-project build contract in registry | — | — | — |
| Live-Nexus display source unclear | Dashboard | Low | Demo potential blocked | Spec without located repo | Medium | S | Medium | Asset Inventory Agent | P3 | Locate source or mark paused | — | — | — |
| Too many archived agent systems | Agent ops | Low | Cognitive clutter | Old migrations/agents archived | Low | M | High | Asset Inventory Agent | P3 | Tag archived vs active in register | — | — | — |

---

## Appendix: Asset inventory (from Nexus Ecosystem Discovery Report, 2026-06-04)

Narrative context absorbed from `NEXUS_ECOSYSTEM_DISCOVERY_REPORT.md`. Kept as an
appendix because it is asset/system inventory (what exists, where, why), not
gap/priority scoring — the Gap Matrix above is the actionable spine.

### Executive finding (verbatim, path-corrected)

Unite-Group Nexus already has many of the right building blocks: a CRM/founder cockpit,
an authority/Empire dashboard, a local Obsidian vault, Hermes command execution, Pi-CEO
swarm infrastructure, Synthex marketing intelligence, RestoreAssist release-readiness
gates, Disaster Recovery SEO/lead-gen systems, and multiple agent registries. The core
problem is not lack of ideas or assets. The core problem is that the assets are
distributed across separate repos, markdown systems, cron loops, archived agent stacks,
dashboard surfaces, and partially built control planes without a single diagnostic layer
that asks: what exists, why does it exist, what problem was it meant to solve, is it
still the right home, and what should happen next?

### Project and asset findings

| Name | Location / path | Current state | Purpose | Problem designed to solve | Connection to Unite-Group Nexus | Status | Recommended next action |
|---|---|---|---|---|---|---|---|
| Unite-Group CRM / Founder OS (formerly "Unite-Hub") | `/Users/phill-mac/Unite-Group` (CRM cockpit path, pre-consolidation `.../Unite-Hub`) | Active repo, branch `feat/migrate-crm-build`; rich founder dashboard, CRM, advisory, email, vault, kanban, campaigns, AI pipelines | AI-first marketing CRM and daily-driver founder cockpit | Centralise lead/client/opportunity operations and reduce context switching | Should become operational CRM and daily command layer | Working/partial; CRM migration in progress | Make Unite-Group the canonical CRM SSOT; finish migration; reconcile duplicated docs |
| Unite-Group Authority-Site / Empire Command Center | `/Users/phill-mac/Unite-Group` | Active repo, branch `margot/tasks-voice-schema-proposal-sync`; command-center, Empire, Pi-CEO dashboard routes; Margot voice endpoints | Public authority site plus CEO/Empire dashboard | Give Phill a high-level business command view and voice ingress | Authority/portfolio dashboard spoke, not CRM | Partial; dashboard rich but overlaps CRM cockpit | Keep as Authority/Empire surface; remove CRM ownership ambiguity |
| Portfolio registry | `/Users/phill-mac/Unite-Group/.portfolio/PORTFOLIO.yaml` | Existing SSOT lists Unite-Group, Authority-Site, RestoreAssist, Disaster-Recovery, DR-NRPG, CCW, Synthex, ATO, CARSI, Pi-Dev-Ops, Hermes | Product and deployment registry | Stop repo/name/path confusion | Should feed every diagnostic/dashboard/agent context bootstrap | Working but underused | Promote to mandatory first-read registry; mirror into Nexus dashboard feed |
| Obsidian / 2nd Brain | `/Users/phill-mac/2nd-brain` | Git-backed Obsidian-compatible vault; folders Sources, Outcomes, Decisions, Personas, Pitches, Sketches, Grills; many untracked generated notes | Durable memory layer for agents and human decisions | Prevent losing context between sessions | Knowledge/memory substrate for all Nexus work | Working as storage, partial as intelligence | Add diagnostic indexing and entity links; do not treat storage as intelligence |
| Agentic Nexus control plane v0 | `/Users/phill-mac/2nd-brain/.agentic_nexus` | Local JSONL CLI with tasks, approvals, evidence, registries, dashboard status | Local-first task/evidence/approval control plane | Coordinate autonomous workers safely without network dependencies | Prototype for Nexus command layer | Proof-of-concept; not executing real work yet | Keep; connect to discovery reports and approval resolution before expanding |
| Agentic intelligence scan | `/Users/phill-mac/2nd-brain/.agentic/scripts/agentic_intelligence_scan.py` | Local scan produces gap/command-center digests | Portfolio gap scanning | Discover issues across repos without manual digging | Diagnostic precursor | Partial; static gaps and fragmented state | Rebuild into live diagnostic layer feeding Nexus registries |
| ShipIt control outputs | `/Users/phill-mac/2nd-brain/Outcomes/shipit-control`, `Decisions/shipit-control-queue.jsonl` | Periodic status reports and queue files exist; latest ticks appear sparse | Release/readiness heartbeat | Make readiness visible and approval-gated | QA/ShipIt segment | Partial/stalled | Connect ShipIt queue to gap matrix and dashboard; define owner agent |
| Work discovery outputs | `/Users/phill-mac/2nd-brain/Outcomes/work-discovery` | Structured discovery reports with candidates, risk, effort, priorities | Autonomous task discovery | Generate practical work from ecosystem signals | Input to Agentic Nexus | Partial; not bridged to execution | Add bridge: discovery candidate -> diagnostic review -> task creation |
| Margot orchestrator <!-- see STRUCK note in Gap Matrix row above re: 2026-07-02 hands-off directive --> | `/Users/phill-mac/Unite-Group/docs/margot/*`, Hermes cron logs | Documented Senior PM/orchestrator; cron ticks firing but observed failures from unsupported `gpt-5.5-pro` model in Codex context | Portfolio PM, voice/task orchestration, reports | Reduce need for Phill to manually coordinate | Senior PM layer for Nexus | Broken/partial | Not Claude's to fix — Margot is owned by Codex + another LLM (2026-07-02 hands-off directive). Flag to that owner, do not action from this vault. |
| Margot voice ingress | `/Users/phill-mac/Unite-Group/src/app/api/pi-ceo/margot-voice/*` | Signed URL and task endpoints with tests | Voice-to-task capture | Let Phill speak tasks into CRM/Nexus | Request capture layer | Partial | Keep; route captured tasks through diagnostic workflow before execution |
| Pi-CEO / Pi-Dev-Ops | `/Users/phill-mac/Pi-CEO` | Python/FastAPI-ish server, swarm, routes, skills, Supabase migration, webhook endpoints, kill-switch | Autonomous ops/build/deploy command engine | Execute agentic work with safety controls | Execution backend for Nexus | Partial; old path refs and unclear merge state | Make it execution engine; fix path portability; connect to SSOT registries |
| Pi-CEO Nexus API | `/Users/phill-mac/Pi-CEO/app/server/routes/nexus.py` | REST API for clients, workspaces, channels, loops, approvals, outcomes, audit, webhooks | Production Nexus client onboarding/growth OS | Turn clients into managed autonomous workspaces | Business automation core | Partial; adapters/wiring unclear | Map against `.agentic_nexus`; decide canonical control plane boundaries |
| Pi-CEO swarm | `/Users/phill-mac/Pi-CEO/swarm` | Orchestrator, kill-switch, pilot, intake, nexus, schedulers, model router, wiki tools | Autonomous worker runtime | Run and coordinate agents | Worker/computer layer | Partial | Keep as runtime, not source of truth; enforce HITL and audit ledger |
| Hermes command layer | Hermes CLI/profile/tooling plus local skills | Active command execution and skill system | Direct local agent operations | Act on files, repos, desktop, cron, messages | Operator command layer | Working | Keep; add diagnostic-first skill/protocol for Nexus requests |
| Hermes Dashboard / Live-Nexus | `/Users/phill-mac/Pi-CEO/docs/superpowers/specs/2026-05-17-live-nexus-display-design.md`, dashboard dirs | Spec/design exists; live display source unclear | Real-time dashboard / meeting display | Make agent/system state visible | Dashboard visibility layer | Mostly spec/partial | Pause new UI; first wire SSOT dashboard feed from registries |
| Synthex | `/Users/phill-mac/Synthex` | Marketing platform, content, analytics, Google connection scripts; branch behind origin by 1 | AI social/content/marketing agency platform | Generate/optimise content and marketing workflows | Growth/brand/content engine | Working/partial | Use as marketing execution engine; do not duplicate CRM/dashboard logic |
| Synthex agentic marketing intelligence | `/Users/phill-mac/Synthex/src/skills/agentic-marketing-intelligence` | 7-agent research->verify->score->plan skill, confidence-gated | SEO/AEO/GEO evidence-backed prioritisation | Stop fabricated metrics and random marketing actions | Growth intelligence segment | Strong design, needs data inputs | Keep; feed outputs to Nexus gap/prioritisation matrix |
| Synthex Obsidian source map | `/Users/phill-mac/Synthex/docs/marketing-intelligence/obsidian-source-map.md` | Verified scan of vault; found Obsidian has low actual SEO/AEO/GEO source signal | Evidence boundary for marketing intelligence | Prevent treating vault noise as research evidence | Research/evidence guardrail | Working | Reuse as diagnostic pattern for all domains |
| RestoreAssist | `/Users/phill-mac/RestoreAssist` | Large mature restoration SaaS/mobile/evidence product; branch `video-real-screenshots`; release docs | Restoration software product | Commercial product for restoration workflows | Standalone product under Nexus portfolio | Working but release-gated | Keep standalone; feed readiness and revenue signals to Nexus |
| RestoreAssist ShipIt/release gates | `/Users/phill-mac/RestoreAssist/docs/production-grade-implementation/PHASE_3_RELEASE_CANDIDATE_PLAN.md` | Strong release gates: typecheck, lint, tests, build, audit, API routes, env, mobile, Supabase, TLS | Prevent false production-readiness claims | Make ShipIt evidence-backed | QA/ShipIt model for portfolio | Strong | Convert into standard Nexus ShipIt template |
| Disaster Recovery QLD / DR | `/Users/phill-mac/Disaster-Recovery` | Consumer DR product, SEO pages, voice/compliance docs, dashboard concepts, lead capture | Lead-gen and emergency restoration public product | Generate inbound leads and authority | Revenue/growth spoke | Active/partial; repo behind origin by 1 | Keep as revenue spoke; connect leads into Unite-Group CRM |
| DR SEO page generation | `/Users/phill-mac/Disaster-Recovery/planning/SEO_SYSTEM_README.md` | Location/service/property dynamic SEO architecture | Scale local SEO pages across Australia | Growth/revenue acquisition | SEO/GEO growth segment | Partial/needs current verification | Audit current implementation and performance before expanding |
| DR voice/legal/compliance docs | `/Users/phill-mac/Disaster-Recovery/docs/*voice*`, compliance docs | Multiple privacy/voice/compliance artifacts | Safe voice/agent interactions and consumer trust | Reduce legal/privacy risk | Legal/compliance awareness segment | Partial | Add to Nexus risk register and ShipIt gates |
| CARSI | Portfolio registry entry, local path null | Active registry entry; local repo not present in inspected paths | Online training LMS | Training/education product | Portfolio spoke | Missing local context | Pull/locate repo before decisions; mark DATA_REQUIRED |
| CCW / CCW-CRM | Portfolio registry entry, local repo not inspected | Client CRM product | Client fulfilment/marketing | Portfolio/client spoke | Missing local context | Locate repo or confirm inactive; do not duplicate into Unite-Group blindly |
| NRPG / DR-NRPG | Portfolio registry entry, local repo not inspected | Contractor platform | Disaster recovery contractor network | Fulfilment/revenue spoke | Missing local context | Locate repo; map relation to DR and RestoreAssist |
| Research ingest | `/Users/phill-mac/2nd-brain/Outcomes/research-ingest`, `Sources` | Automated scans and source notes; some 429/timeouts noted | External evidence gathering | Back recommendations with research | Research/evidence layer | Partial/noisy | Add source quality scoring and retry/backoff |
| Agent definitions | Unite-Group `.claude/agents`, Synthex `.claude/agents`, Pi-CEO `agentskills.yaml`, 2nd-brain `.agentic_nexus/registries/agents.json` | Multiple agent inventories | Specialist execution and review roles | Let work be assigned to specialists | Agent registry segment | Duplicated/fragmented | Create canonical agent registry in Nexus SSOT model |
| Dashboard concepts | Unite-Group command-center/empire, Unite-Group founder dashboard, Synthex dashboard, DR live-dashboard, Pi-CEO live-nexus specs | Multiple dashboards | Visibility/control | Let Phill see system state | Dashboard visibility segment | Duplicated | Define one dashboard status feed; multiple UIs can consume it |
| Approval gates | 2nd-brain Decisions, `.agentic_nexus/state/approvals.jsonl`, Pi-CEO Nexus approvals, Synthex human approval gates, RestoreAssist release ownership gates | Several approval mechanisms | Human-in-the-loop safety | Stop agents from unsafe publishing/deploy/db writes | Governance segment | Fragmented | Standardise approval object and write to evidence ledger |
| Evidence ledgers | `.agentic_nexus/state/evidence.jsonl`, Pi-CEO `nexus_audit`, RestoreAssist validation docs, Synthex claim ledgers | Evidence exists in silos | Prove work happened and decisions are justified | Ground agent recommendations | Evidence segment | Fragmented | Canonical evidence ledger + project-specific links |

### Interpretation (verbatim)

Most add-ons were created to solve the same repeated friction from different angles:
memory loss, unclear ownership, weak visibility, unsafe autonomy, and no reliable path
from idea to evidence-backed execution. The next step is not another feature. The next
step is to make the diagnostic layer the mandatory entry point before any work is
assigned.

---

## Struck item (not carried forward)

**Next-10-Actions Action #1 — "Fix Margot/Hermes model routing failure"** was in the
source doc's numbered list as the #1 priority action (Technical Reality Agent, P0,
first command `cronjob list`; `/Users/phill-mac/Unite-Group/docs/margot/automation-logs/`).

<!-- STRUCK: Next-10-Actions #1 (fix Margot routing) removed — violates the 2026-07-02 MARGOT hands-off directive (Margot owned by Codex + another LLM; Claude must not touch it). -->

It is struck from this merge and must not be actioned by Claude. The underlying gap
(Margot cron/model routing failure) remains recorded in the Gap Matrix above for
diagnostic completeness only, with its execution-detail columns marked STRUCK.
