# 10 Ongoing background system (the white rabbit)

## What the client sees and does
Gets a short monthly report: what ran overnight, what was fixed, what improved, hidden gems found.

## What the system does in the background
Overnight queue finishes jobs; learning loop saves lessons; watchers catch failures; monthly report.

## How it maps to what Phill did
Phill's fleet: PC self-pickup worker, LESSONS log, Guardian watchers, Proof Loop spec.
Source: /Volumes/Mini Mini 2T Storage/ops/SHARED-KNOWLEDGE.md (LEARNING LOOP, LESSONS); /Volumes/Mini Mini 2T Storage/ops/jobs.json (M-NEXUS-CRON-HEALTH crons OFF since 05/09, M-PROOF-LOOP-SPEC doing); /Volumes/Mini Mini 2T Storage/session-handoffs/GROK-NOTES.md (watcher gaps, overnight operator stall)

## Exists today vs missing
EXISTS: internal versions for Phill. MISSING: per-client queue, client-facing report, crons off, watchers have false positives.

## Proof check
One client's report shows real overnight jobs with proof links, no false 'done'.


See also: [12 UG CRM monitor and nudge](12-ug-crm-monitor-and-nudge.md). Every morning report also goes to the UG CRM, and a monitor agent nudges or escalates from there.
