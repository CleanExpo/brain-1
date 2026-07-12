---
type: template
updated: 2026-06-09
status: draft
used_by:
  - Daily Opportunity Radar
  - Authority Intelligence Engine
  - Synthex
---

# Daily Opportunity Radar Template

Use this template only when a daily scan finds a material signal. If no signal crosses threshold, output exactly:

```text
[SILENT]
```

## Target audience filter

This radar is for **small to medium trade business owners**:

```text
Under 100 staff nationally OR under AUD $10m/year revenue.
```

Prioritise signals that help owners in trades make practical decisions about cashflow, compliance, payroll, grants, hiring, quoting, field operations, customer trust, documentation, marketing and owner bottleneck relief.

## Daily Radar Brief

```markdown
---
type: daily-opportunity-radar
status: draft-for-review
date: <yyyy-mm-dd>
primary_audience: small-to-medium trade business owners under 100 staff nationally or under AUD $10m/year revenue
sector: <sector or cross-sector>
score_threshold: 15
approval_gate: <none / high-model / human / legal / client / publish>
---

# Daily Opportunity Radar — <dd/mm/yyyy>

## Verdict
<One sentence: why this matters or why it should remain silent.>

## Top signals
| Score | Signal | Source | Who it helps | Why it matters | Action this week | Approval gate |
|---|---|---|---|---|---|---|
| <15+> | <event/change/deadline> | <URL/title/date> | <business owner segment> | <commercial implication> | <one action> | <gate> |

## Opportunity lesson candidates
| Lesson | Learner segment | Zone of proximal development | Asset to create | Synthex route |
|---|---|---|---|---|
| <lesson title> | <audience> | <next useful concept/action> | <checklist/script/blog/white paper> | <campaign/segment/social/community> |

## Evidence and caveats
- <source row>
- <what is not yet verified>

## Recommended next action
- **Owner:** <role>
- **Action:** <single action>
- **Due:** <date/time>
- **Success metric:** <accepted evidence row / booked event / published asset after approval / new lead / saved founder time>
```

## Opportunity Lesson Block

```markdown
# Opportunity Lesson — <event title>

## Mission
<What this business owner is trying to achieve.>

## Current level
<What they likely already know.>

## Zone of proximal development
<The next useful thing they can understand and act on.>

## What happened
<Plain-English summary.>

## Why it matters
<Commercial implication.>

## Action card
1. <Do this>
2. <Check this>
3. <Avoid this>

## Script / checklist / worksheet
<Reusable business-owner tool.>

## Evidence
| Source | Claim supported | Confidence | Caveat |
|---|---|---|---|

## Community step
<Where to attend, ask, observe or contribute.>

## Synthex outputs
- Blog angle:
- Social post angle:
- Reddit/community question:
- White paper row:
- CRM segment / campaign trigger:
```
