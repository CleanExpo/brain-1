---
type: approvals-queue
generated: 2026-05-26
owner: hermes-delivery
review_cadence: "daily via 6-pager; emergency surface to Telegram"
sla: "anything >72h auto-deny + audit row"
---

# Approvals queue — Phill ONLY

This file is the SINGLE place agents queue founder-approval requests. No agent
takes irreversible action listed here without an entry being marked APPROVED.

Schema: each row is one decision. Required fields are bold.

| **ID** | **Requested by** | **What** | **Why now** | **Reversibility** | **Risk if approved** | **Risk if denied** | Status | Decided at |
|---|---|---|---|---|---|---|---|---|
| AQ-001 | hermes-delivery | Independent code review on CIP PRs #272-276 (cheap-tier auto) | unblocks CIP merge → SG-H1 | reversible | none — review only | CIP sits in limbo, blocks H1 deadline | PENDING | |
| AQ-002 | pi-dev-ops-orchestrator | Merge PR #277 (TMUX policy ratification) | unblocks T1 implementation | low — policy only, no execution | low — tests pass, no tmux side effects | T1 cannot start; agentic terminal control absent | PENDING | |
| AQ-003 | pi-dev-ops-orchestrator | Operator action: drop `OPENROUTER_API_KEY` in 1Password | unblocks model_router cheap-tier | reversible (revoke key) | low — outbound LLM costs, capped per-persona | swarm stuck on frontier-only spending | PENDING | |
| AQ-004 | pi-dev-ops-orchestrator | Operator action: provision GitHub App for autonomous push (~30 min UI) | unblocks all autonomous PR shipping | reversible (revoke App) | medium — App can push to allowlisted repos | autonomous shipping blocked indefinitely | PENDING | |
| AQ-005 | hermes-strategy | Bot architecture decision: 1 shared @UniteGroupIntakeBot vs 3 per-partner bots | gates CIP PR7 provisioning | medium — irreversible once Telegram bots live | 1-bot simpler + arguably more secure; 3-bot redundant | PR7 cannot proceed | PENDING |
| AQ-006 | hermes-delivery | Telegram user_id collection from Duncan + Toby | activates G3.3 trust layer | reversible | none — identity ratification only | G3.3 inert; weaker spoofing defense | APPROVED | 2026-06-09T04:39:16+00:00 |
| AQ-007 | restoreassist-shipit | Ratify RestoreAssist brand-essence adjective set (draft from RA-2026 blueprint) | gates SG-R1 — BRA scores against ratified set | reversible | none — drafts only | RestoreAssist persona launches without ratified essence; risk of off-brand drift | PENDING | |
| AQ-008 | phill (self-decide) | Mac Studio order (M3 Ultra vs M4 Max; RAM; timing) | gates local-LLM topology | irreversible (purchase) | hardware cost; some delay if M4 Pro next-gen near | local LLM tier on cloud only; cost climbs with scale | PENDING — no rush per user 2026-05-26 | |
| AQ-009 | restoreassist-shipit | First autonomous content PR canary policy: 5-min Telegram veto window or full auto-merge? | gates SG-R2 first ship | reversible (rollback PR) | medium — first canary | overly conservative; founder still bottleneck | PENDING | |
| AQ-010 | pi-dev-ops-orchestrator | Per-persona LLM soft cap ($25/day default) | enables PLR-3 alerts | reversible | low — alert only, not hard block | runaway loops invisible until billing | DEFAULT-APPROVED at $25/day until Phill says otherwise | 2026-05-26 |

## Decision protocol

1. Agent appends a row with status `PENDING`. Cannot proceed.
2. Founder reviews via daily 6-pager. Replies with `AQ-NNN: yes` / `AQ-NNN: no` / `AQ-NNN: deferred until X` via Telegram OR by editing this file.
3. Hermes-delivery records the answer + timestamp in this row.
4. Approved actions execute within the next ops tick.
5. Denied actions write `result=denied` audit row + spawn a follow-up task for Phill to choose an alternative.
6. Rows >72h with no answer get `status=auto-denied` and the agent must re-request with new justification.

## Conventions

- One decision per row. Never bundle.
- "Reversibility" is the most important column — anything `irreversible` requires explicit ack, never assumed.
- New rows go to the BOTTOM. Status changes are edited in-place. Don't delete completed rows for ≤30 days; then archive to `Outcomes/approvals-archive-YYYY-MM.md`.

- **AQ-0950a3** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-13T11:35:30Z
  - command: `python3 - <<'PY'
import json
from pathlib import Path
from collections import Counter

run_id = "nexus-work-discovery-2026-06-13-2131"
generated_at = "2026-06-13T21:31:00+10:00"
report_path = Path("/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-13-2131.md")
queue_path = Path("/Users/ph`
  - status: PENDING — reply `/aq AQ-0950a3: yes` to approve or `/aq AQ-0950a3: no` to reject.

- **AQ-7f0113** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-13T13:47:47Z
  - command: `python3 - <<'PY'
import json
from pathlib import Path
from collections import Counter

run_id = "nexus-work-discovery-2026-06-13-2343"
generated_at = "2026-06-13T23:43:10+10:00"
report_path = Path("/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-13-2343.md")
queue_path = Path("/Users/ph`
  - status: PENDING — reply `/aq AQ-7f0113: yes` to approve or `/aq AQ-7f0113: no` to reject.

- **AQ-239285** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-13T20:18:34Z
  - command: `python3 - <<'PY'
from pathlib import Path
import json
from datetime import datetime, timezone, timedelta
run_id='nexus-work-discovery-2026-06-14-0614'
generated_at='2026-06-14T06:14:00+10:00'
report_path=Path('/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-14-0614.md')
queue_path=Path(`
  - status: PENDING — reply `/aq AQ-239285: yes` to approve or `/aq AQ-239285: no` to reject.

- **AQ-2f9e28** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-13T21:58:36Z
  - command: `printf '%s\n' \
'{"run_id":"nexus-work-discovery-2026-06-14-0752","generated_at":"2026-06-14T07:52:07+10:00","id":"nwd-20260614-0752-001","title":"Synthex PR #357 media asset sidecar failure packet","source":"CleanExpo/Synthex PR #357; CI run 27478926518 job 81223130348 Media Asset Gate failed npm r`
  - status: PENDING — reply `/aq AQ-2f9e28: yes` to approve or `/aq AQ-2f9e28: no` to reject.

- **AQ-5904a5** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-14T00:10:28Z
  - command: `node <<'NODE'
const fs = require('fs');
const path = '/Users/phillmcgurk/2nd-brain/Decisions/continuous-work-queue.jsonl';
const run_id = 'nexus-work-discovery-2026-06-14-1004';
const generated_at = '2026-06-14T10:04:46+10:00';
const report = '/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/202`
  - status: PENDING — reply `/aq AQ-5904a5: yes` to approve or `/aq AQ-5904a5: no` to reject.

- **AQ-07e5ff** [production database write / migration] — requested by fleet profile `fleet` at 2026-06-14T12:42:18Z
  - command: `python3 - <<'PY'
from pathlib import Path
import json, subprocess, urllib.parse, datetime, hashlib, re, os
root=Path('/Users/phillmcgurk/ITR Dimitri')
env_path=root/'.env.pulled'
state_dir=root/'.planning'/'cron-state'
state_dir.mkdir(parents=True, exist_ok=True)
state_path=state_dir/'duncan-discove`
  - status: PENDING — reply `/aq AQ-07e5ff: yes` to approve or `/aq AQ-07e5ff: no` to reject.

- **AQ-0bb5fa** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-14T20:09:17Z
  - command: `queue=/Users/phillmcgurk/2nd-brain/Decisions/continuous-work-queue.jsonl
before=$(wc -l < "$queue" | tr -d ' ')
printf '%s\n' \
'{"run_id":"nexus-work-discovery-2026-06-15-0600","generated_at":"2026-06-15T06:05:07+10:00","generated_utc":"2026-06-14T20:05:07Z","id":"nwd-20260615-0600-001","title":"Sy`
  - status: PENDING — reply `/aq AQ-0bb5fa: yes` to approve or `/aq AQ-0bb5fa: no` to reject.

- **AQ-e22d28** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-14T20:12:44Z
  - command: `printf '%s\n' \
'{"run_id":"nexus-work-discovery-2026-06-15-0600","generated_at":"2026-06-15T06:07:25+10:00","status":"carry_forward","id":"nwd-20260615-0600-001","title":"Synthex main CI/deploy media-sidecar blocker evidence packet","source":"Synthex CI run 27501552145 job 81285239464 and Deploy ru`
  - status: PENDING — reply `/aq AQ-e22d28: yes` to approve or `/aq AQ-e22d28: no` to reject.

- **AQ-df30e5** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-14T20:22:45Z
  - command: `python3 - <<'PY'
import json
from pathlib import Path
queue=Path('/Users/phillmcgurk/2nd-brain/Decisions/shipit-control-queue.jsonl')
ts='2026-06-15T06:20:35+10:00'
generated_utc='2026-06-14T20:20:35Z'
run_id='shipit-daily-plan-2026-06-15-0620'
out='/Users/phillmcgurk/2nd-brain/Outcomes/shipit-contr`
  - status: PENDING — reply `/aq AQ-df30e5: yes` to approve or `/aq AQ-df30e5: no` to reject.

- **AQ-593a2a** [production database write / migration] — requested by fleet profile `fleet` at 2026-06-15T00:25:18Z
  - command: `git diff -- src/app/api/crm/leads/[id]/convert/route.ts tests/integration/api/crm-lead-conversion.test.ts | grep -E '^\+' | grep -Ev '^\+\+\+' | grep -Ei '(api[_ -]?key|secret|token|password|authorization|bearer|eval\(|new Function|dangerouslySetInnerHTML|innerHTML|exec\(|spawn\(|child_process|DROP `
  - status: PENDING — reply `/aq AQ-593a2a: yes` to approve or `/aq AQ-593a2a: no` to reject.

- **AQ-034dfa** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T00:30:54Z
  - command: `python3 - <<'PY'
import json
from pathlib import Path
run_id='nexus-work-discovery-2026-06-15-1023'
generated_at='2026-06-15T10:23:37+10:00'
generated_utc='2026-06-15T00:23:37Z'
report='/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-15-1023.md'
common_ev=[report]
records=[
('nwd-202606`
  - status: PENDING — reply `/aq AQ-034dfa: yes` to approve or `/aq AQ-034dfa: no` to reject.

- **AQ-69f172** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T00:32:04Z
  - command: `python3 - <<'PY'
import json
run_id='nexus-work-discovery-2026-06-15-1023'; generated_at='2026-06-15T10:23:37+10:00'; generated_utc='2026-06-15T00:23:37Z'; report='/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-15-1023.md'
records=[
('001','Synthex main CI/deploy media-sidecar blocker `
  - status: PENDING — reply `/aq AQ-69f172: yes` to approve or `/aq AQ-69f172: no` to reject.

- **AQ-4f5655** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T01:44:09Z
  - command: `EVIDENCE=~/2nd-brain/.agentic_nexus/evidence/evidence_ledger.jsonl && cat >> $EVIDENCE <<'EOF'
{"timestamp": "2026-06-15T01:55:00Z", "event_type": "dr_nrpg_uni_2066_executed", "lane": "DR-NRPG — execute the UNI-2066 audit recommendations (Phill typed 'use these superpowers ... agentically dive deep,`
  - status: PENDING — reply `/aq AQ-4f5655: yes` to approve or `/aq AQ-4f5655: no` to reject.

- **AQ-0093da** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T01:55:11Z
  - command: `printf '%s\n' '{"timestamp":"2026-06-15T02:10:00Z","event_type":"dr_nrpg_uni_2066_post_read_write","lane":"DR-NRPG read+write mode (Phill typed take the system from read to read+write)","what_did_happen":"Phill flipped the system to read+write mode. In this batch: (1) merged origin/fix/nrpg-recruitm`
  - status: PENDING — reply `/aq AQ-0093da: yes` to approve or `/aq AQ-0093da: no` to reject.

- **AQ-420521** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T01:55:22Z
  - command: `printf '%s\n' '{"timestamp":"2026-06-15T02:10:00Z","event_type":"dr_nrpg_uni_2066_post_read_write","lane":"DR-NRPG read+write mode (Phill typed take the system from read to read+write)","what_did_happen":"Phill flipped system to read+write. 5 batch ops: (1) merged origin prisma fix (e9be3c93) into o`
  - status: PENDING — reply `/aq AQ-420521: yes` to approve or `/aq AQ-420521: no` to reject.

- **AQ-c613be** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T02:52:01Z
  - command: `python3 - <<'PY'
import json
from pathlib import Path
run_id='nexus-work-discovery-2026-06-15-1246'
generated_at='2026-06-15T12:46:22+10:00'
report='/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-15-1246.md'
queue=Path('/Users/phillmcgurk/2nd-brain/Decisions/continuous-work-queue.jsonl`
  - status: PENDING — reply `/aq AQ-c613be: yes` to approve or `/aq AQ-c613be: no` to reject.

- **AQ-de6943** [merge / push to a protected branch] — requested by fleet profile `fleet` at 2026-06-15T03:34:48Z
  - command: `cd ~/DR-NRPG && git fetch origin && git merge origin/main`
  - status: PENDING — reply `/aq AQ-de6943: yes` to approve or `/aq AQ-de6943: no` to reject.

- **AQ-cdebe5** [merge / push to a protected branch] — requested by fleet profile `fleet` at 2026-06-15T03:34:55Z
  - command: `cd ~/DR-NRPG && git fetch origin && BASE=$(git merge-base HEAD origin/main) && echo base:$BASE && echo head:$(git rev-parse HEAD) && echo main:$(git rev-parse origin/main) && echo '=== merge-tree conflicts ===' && git merge-tree $BASE HEAD origin/main | sed -n '/^changed in both/,/^$/p;/^<<<<<<< /,/`
  - status: PENDING — reply `/aq AQ-cdebe5: yes` to approve or `/aq AQ-cdebe5: no` to reject.

- **AQ-cafdac** [merge / push to a protected branch] — requested by fleet profile `fleet` at 2026-06-15T03:35:12Z
  - command: `cd ~/DR-NRPG && git merge origin/main`
  - status: PENDING — reply `/aq AQ-cafdac: yes` to approve or `/aq AQ-cafdac: no` to reject.

- **AQ-600699** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T07:26:12Z
  - command: `python3 - <<'PY'
import json
run_id='nexus-work-discovery-2026-06-15-1721'
generated_at='2026-06-15T17:21:00+10:00'
report='/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-15-1721.md'
base_ev=[report]
records=[
('nwd-20260615-1721-001','Synthex PR #433 live-DB RLS adversarial failure ga`
  - status: PENDING — reply `/aq AQ-600699: yes` to approve or `/aq AQ-600699: no` to reject.

- **AQ-a775bb** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-15T23:50:34Z
  - command: `gh pr create --base mesh/mission-control-2026-06-11 --head margot/timeline-subject-label-redaction-20260616 --title "fix(crm): redact sensitive timeline subject labels" --body "## Summary
- Redacts sensitive subject-label fragments before CRM timeline summaries and agent_actions payloads are built
-`
  - status: PENDING — reply `/aq AQ-a775bb: yes` to approve or `/aq AQ-a775bb: no` to reject.

- **AQ-f3d62c** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-16T00:14:26Z
  - command: `python3 - <<'PY'
import json
from pathlib import Path
run_id='nexus-work-discovery-2026-06-16-1009'
generated_at='2026-06-16T10:09:03+10:00'
report='/Users/phillmcgurk/2nd-brain/Outcomes/work-discovery/2026-06-16-1009.md'
queue=Path('/Users/phillmcgurk/2nd-brain/Decisions/continuous-work-queue.jsonl`
  - status: PENDING — reply `/aq AQ-f3d62c: yes` to approve or `/aq AQ-f3d62c: no` to reject.

- **AQ-0e06a9** [production deploy / publish] — requested by fleet profile `fleet` at 2026-06-16T00:37:27Z
  - command: `gh pr create --base mesh/mission-control-2026-06-11 --head margot/timeline-subject-label-redaction-20260616 --title "fix: harden CRM timeline and readiness tier guards" --body "## Summary
- Redacts sensitive CRM timeline subject labels before summary / agent_actions mapping
- Adds RestoreAssist read`
  - status: PENDING — reply `/aq AQ-0e06a9: yes` to approve or `/aq AQ-0e06a9: no` to reject.

- **AQ-298b9d** [merge / push to a protected branch] — requested by fleet profile `fleet` at 2026-06-16T01:16:21Z
  - command: `gh pr merge 230 --squash --subject "fix(crm): redact approval and timeline evidence surfaces" --body "Squash merge safe local CRM/timeline/readiness guards from PR #230 after green Vercel/CodeRabbit checks. No production DB writes, sandbox wizard actions, env mutations, or client-facing actions."`
  - status: PENDING — reply `/aq AQ-298b9d: yes` to approve or `/aq AQ-298b9d: no` to reject.

- **AQ-c562ad** [merge / push to a protected branch] — requested by fleet profile `fleet` at 2026-06-16T04:54:04Z
  - command: `gh pr merge 232 --squash --delete-branch --subject "fix(crm): redact timeline payment card evidence" --body "Squash merge PR #232 after green local verification and GitHub/Vercel checks. No production DB writes, Vercel env mutation, live provider action, client-facing send, billing/payment action, o`
  - status: PENDING — reply `/aq AQ-c562ad: yes` to approve or `/aq AQ-c562ad: no` to reject.
