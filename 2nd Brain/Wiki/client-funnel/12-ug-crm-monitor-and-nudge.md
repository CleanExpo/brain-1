# 12 UG CRM monitor and nudge (design only, no code)

Written 26/10/2026. Links: [04 setup](04-one-click-client-setup.md), [08 CRM agents](08-crm-agents-on.md), [10 background system](10-ongoing-background-system.md).

## What it is
Every client's morning Margot report, including its one-tap approvals, is also sent to Unite-Group's own side. It lands in the Unite-Group CRM (still being built) as one record per client per day. A monitor agent reads every report and starts the nudge system. Goal: the UG CRM takes the person out of the loop and keeps every client moving.

## Data each report carries (one record per client per day)
- Client id, plan, day number since payment, report date (AEST)
- Jobs run overnight: name, status (done, failed, retried), proof link, run time
- Errors and failed jobs, with the error text and number of attempts
- Approvals sent: what each one is, when it was sent, its age in hours, and whether it was approved, edited, rejected or is still waiting
- First win and hidden gems found or fixed
- Watcher alerts (site, card, listing) and whether each one is fixed
- Missing info still being chased, and connections still not made
- Last client activity (time of the last tap, reply or login)
- Spend used against the cap
- Lessons saved that day

## Monitor rules and thresholds (starting values, Phill to tune)
| Signal | Threshold | Action |
|---|---|---|
| Failed job | 1 failure | Rerun automatically |
| Same job failed | 3 times, or 2 nights in a row | Internal fix job on the board |
| Approval waiting | 24 h | Margot nudge (text) |
| Approval waiting | 72 h | Second nudge (email), plus the default safe option offered |
| Client stalled (no activity) | X = 3 days | Margot check-in |
| Client stalled | 7 days | Board item for the account owner agent; Phill only if they are a paying client at risk |
| Missing info | 48 h after the chaser asked | Ask a different way or use a different channel |
| Watcher alert not fixed | 12 h | Internal fix job |
| Report missing | No record by 08:00 AEST | Pipeline fix job (the monitor watches itself) |
| Spend | 80% of the cap | Hold and escalate |
| Same error on 3 or more clients | Same day | One shared fix job, not one per client |

## Nudge ladder
1. Rerun the job automatically, with backoff.
2. Margot nudges the client by text, short, with one tap.
3. Margot follows up by email with the default option.
4. An internal fix job goes on the board, assigned to a real worker (the PC self-pickup worker).
5. Escalate to Phill (see below).
Every rung is logged on the client record. There is at most one nudge per client per day, and none during quiet hours (21:00 to 07:00 client time). The Spam Act rules apply.

## Escalation to Phill (only)
- Money: any spend, a refund, a paid add-on, or crossing the cap.
- Repeated failure: the fix job itself failed, or the same issue keeps coming back after rung 4.
- Design judgement: the final quality pass before anything goes public.
Escalations come as one daily digest. Urgent items, such as money at risk or a site down, are sent right away.

## Exists today vs missing
- EXISTS:
  - The ops board (jobs.json) and the PC self-pickup worker.
  - The LESSONS loop.
  - Guardian watchers. Today they write a watch.log nobody reads (GROK-NOTES gap 4).
  - The crm_leads table and the Nexus CRM inbox design (W8).
  - The Proof Loop spec for false positives (M-PROOF-LOOP-SPEC).
- MISSING:
  - The UG CRM daily-report record type.
  - Per-client morning reports.
  - The monitor agent and its rules engine.
  - The nudge sender: Margot text needs the Twilio upgrade, and email needs the Mailtrap key.
  - Writing fix jobs onto the board automatically.
  - The escalation digest.
  - Quiet hours and Spam Act handling.
  - Scheduled jobs: Nexus crons have been off since 05/09.

## Proof check
1. Two fake SAMPLE clients produce two reports, which make two UG CRM records for the day.
2. A forced failed job gets rerun. A third failure creates a board fix job.
3. An approval left for 24 hours sends one Margot nudge, and it's logged.
4. A client with no activity for 3 days gets a check-in.
5. A spend over 80% creates one escalation to Phill. Nothing else reaches him.
6. A missing report by 08:00 creates a pipeline fix job.
7. Watcher results go through the Proof Loop, so a false "done" is not counted.

Sources: /Volumes/Mini Mini 2T Storage/ops/jobs.json; ops/SHARED-KNOWLEDGE.md (LEARNING LOOP); session-handoffs/GROK-NOTES.md (watcher gaps); GO-LIVE-CARD-AND-SITE.md (W8, C3).
