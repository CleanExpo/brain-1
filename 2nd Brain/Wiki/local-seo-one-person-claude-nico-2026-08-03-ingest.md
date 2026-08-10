---
type: wiki
source: "How I'd Start a 1-Person Local SEO Business With Claude AI in 30 Days — Nico / AI Ranking (YouTube OgPrkwqPsko, published 2026-06-20)"
integrated: 2026-08-08
tags: [local-seo, claude-code, agency, automation, gbp, dataforseo, retainer]
updated: 2026-08-08
---

# One-Person Local SEO Agency — Claude Code Stack

Local businesses pay **$1,000–$2,000/month** for map-pack and organic visibility; most providers under-deliver because ops don't scale. Nico's model: **one operator + Claude Code skills** wired to live data sources handles recon → audit → fix → automate → report — the work agencies staff with 3–5 people. Claude executes; the human sells, onboards, and approves edge cases.

## Phase 0 — Data wiring (prerequisite)

Three connections before any client work:

| Integration | Purpose | Setup |
|---|---|---|
| **Google Cloud Console** | Search Console + Analytics (free) | Enable Search Console API + Analytics Admin/Data/API; OAuth desktop client JSON dropped into Claude Code project folder |
| **DataForSEO** (MCP) | Keywords, difficulty, volume, backlinks, schema | Pay-as-you-go API login + password; official MCP install instructions |
| **Zernio** | GBP, Instagram, Meta/LinkedIn ads, social APIs | OAuth per client property; 2 free connections then ~$6/additional |

Without all three, audit skills lack ranking data (DataForSEO), conversion truth (GSC/GA), and GBP automation (Zernio).

**Cost note:** Deep audit skills can spawn 100+ sub-agents — viable on Claude Max ($200/mo); $20 tier may exhaust credits on one audit run.

## Client lifecycle

### 1. Recon (pre-sale / pre-onboarding)

Run **local SEO recon skill** on prospect URL → two HTML outputs:

- **Health check** — on-site basics, mobile/desktop, keywords currently ranking, trust signals, core issues
- **Question doc** — client-only answers the scrape can't infer (review process, priority services, missing GBP categories vs site pages)

Recon feeds a natural onboarding call; questions are asked live, recorded via **Fathom** (transcript → Claude via API key for later reference).

### 2. Access onboarding

Non-technical clients need frictionless handoffs:

- **Scribe** (or Tango) — step-by-step click captures for GSC, GA, GTM, GBP user invites
- **Loom/Tella** — video walkthrough of same steps (reuse across clients)

Goal: eliminate the "waiting a week for access" failure mode.

### 3. Deep audit

**Local SEO audit skill** pulls GSC + GA + DataForSEO + fan-out query research (AEO layer). Typical critical findings:

- No conversion tracking (forms, phone taps)
- Thin backlink/citation profile
- Zero or few GBP reviews
- Unindexed suburb/location pages
- Slow homepage

Output: client-facing HTML + MD reference file dated for month-over-month comparison.

### 4. Fix layer

Priority order from audit (varies per site):

- **Tracking** — GTM events for form submit + click-to-call before any optimization claims
- **Local citations** — NAP-consistent listings on general (Google, Apple, Bing, Yellow Pages) + industry-specific + regional directories via **local citations skill**; at 3+ clients, outsource to **BrightLocal** (~$3.20/citation one-time) over Fiverr bulk spam
- **On-site** — schema, speed, missing service/location pages per audit
- **Reviews** — see automations

### 5. Automations (retainer value)

**Review workflow** (Zernio GBP connection + cron/schedule):

- Post-service email: thumbs up / thumbs down only
- Positive → direct to Google review URL; negative → private feedback form (industry-standard gating — Google policy gray area)
- Cron checks new reviews daily/weekly; Claude drafts responses
- Positive: auto-post warm reply embedding **target service + location keywords** (prep for Google Ask Map mode)
- Negative: draft only → **owner approval** before posting; acknowledge + route to direct contact

**GBP posts from blog** — cron after publish day: summarize post <1,500 chars, reuse featured image, CTA to original URL.

**Social → GBP photos** — pull latest Instagram/Pinterest/Facebook image via Zernio; schedule weekly upload (100+ photos correlates with GBP engagement).

Cron on local machine requires device online; cloud schedule avoids that constraint.

### 6. Reporting

**SEO report skill** merges GSC + GA + GBP (+ optional Bing Webmaster):

- Impressions, clicks, AI search visits (filtered GPT/Bing traffic)
- Closest wins + next actions
- Customize per client (some want keywords; others only leads)

Weekly loop: **measure → decide → act → measure**. Template once, refresh data on schedule.

## Commercial model

**Three tiers:** ~$1,000 / $1,500 / $2,000 (anchor ~$3,000 to push middle). Heavy lift is months 1–3 (setup); months 4+ is maintenance + reporting.

**Setup fee = 3× monthly** unless client commits **6 months** (fee waived). Rationale: SEO needs runway; short engagements churn before results.

**Niche down hard:** "We rank plumbers in Austin" — not "local SEO." Repeatable deliverables, instant credibility, premium pricing vs generalists.

## Client acquisition

1. Claude + DataForSEO generates lead list: businesses in target geo + vertical with weak/no GBP or poor rankings
2. Run recon on each prospect
3. **Record personalized Loom** walking through their specific issues — give the audit free, no pitch on first touch
4. "If you want to talk, email us" — give-first outbound beats cold "we'd love to help" emails

First 10 clients come from Loom volume, not automation shortcuts.

## Estate relevance

- **[[ccw]]** / **[[restore-assist]]** — same stack applies to ANZ trade/service locals; DataForSEO aligns with existing [[marketing-brain-system]] API choice over expensive Ahrefs seats for agent workflows.
- **[[marketing-agency-blueprint-2026]]** — productized **Done-for-You local SEO retainer** with Claude ops backbone; association Wave 2 can white-label the skill pack + Zernio wiring for member onboarding.
- **[[industry-association-vision-2026]]** — member-services marketing layer: recon-as-lead-magnet mirrors association's "audit before pitch" ethos.
- **[[synthex]]** — pattern for client-scoped agent folders (GSC/GA credentials per tenant) matches multi-brand runtime; fan-out query research in audit skill feeds [[synthex-seo-aeo-geo-master-generator-2026-05-18]] AEO track.
- **[[claude-marketing-full-course-mesarich-2026-07-08b-ingest]]** — complementary: Mesarich teaches Cowork marketing workspace; Nico teaches Code + MCP ops stack for recurring SEO delivery.

## Related

- [[local-seo-rank-fast-ulku-2026-08-03-ingest]]
- [[aeo-course-ahrefs-2026-08-03-ingest]]
- [[marketing-brain-system]]
- [[marketing-agency-blueprint-2026]]
- [[claude-marketing-full-course-mesarich-2026-07-08b-ingest]]
- [[ccw]]
- [[restore-assist]]
- [[industry-association-vision-2026]]
- [[synthex-seo-aeo-geo-master-generator-2026-05-18]]
