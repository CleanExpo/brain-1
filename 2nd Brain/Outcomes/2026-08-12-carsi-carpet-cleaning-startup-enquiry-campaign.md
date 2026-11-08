---
type: outcome
component: carsi-demand-campaign
status: draft
created: 2026-08-12
linear_epic: GP-522
---

# CARSI demand signal: start a carpet cleaning business — 12/08/2026

## Source receipt
- Channel: CARSI production admin contact inbox (`/admin/contacts`).
- Received: 12/08/2026 22:11 AEST.
- Sender: Clifford Gonsalves (email retained in the CARSI production contact record; not duplicated here).
- Status at read-back: `new`; no pending reply draft.
- Question, paraphrased for privacy: first-time operator wants to learn carpet cleaning, start a business and understand where to begin.
- Second awaiting-reply record was unsolicited website-sales outreach and is not a customer demand signal.

## Direct response — approval draft

Hi Clifford,

Thanks for getting in touch. If you're starting from zero, the safest order is to learn the service before buying equipment or advertising paid work.

I'd suggest this starting sequence:

1. Read CARSI's beginner Start Smart guide. It walks through service models, equipment, chemistry, quoting and the decisions to make before spending money:
https://carsi.com.au/start-carpet-cleaning-business/no-experience

2. Take our free Commercial Carpet Care foundation course. It covers fibres, soil, pre-inspection, extraction, low-moisture methods, spotting and maintenance planning:
https://carsi.com.au/courses/cct-commercial-carpet-core

3. If you want a more structured beginner programme, Carpet Cleaning Basics is a 16-module online course covering chemistry, safety, fibre identification, equipment, methods and operating procedures. It is currently $55 AUD:
https://carsi.com.au/courses/carpet-cleaning-basics-b66757ce

4. Before buying larger equipment, choose the type of work you want to offer—residential carpet, commercial maintenance, upholstery, rugs or restoration-adjacent work. CARSI's equipment guide explains why the service model should come first:
https://carsi.com.au/start-carpet-cleaning-business/equipment-before-you-buy

When you're ready for hands-on guidance, CARSI also has a two-day carpet-cleaning workshop with Carpet Cleaners Warehouse covering fibres, chemistry, methods, upholstery, hard floors, business and maintenance:
https://carsi.com.au/ccw-training

If you reply with your suburb or state, whether you already run a cleaning business, and the type of customers you want to serve, we can point you to the most suitable next step without pushing you into equipment you don't need.

Kind regards,
CARSI Team

*System note:* CARSI's reply endpoint automatically appends the approved advisory disclaimer and audit receipt. Do not manually add competing credential/CEC claims.

## Campaign contract
- **Campaign:** Start Smart — Start a Carpet Cleaning Business.
- **Owner:** CARSI growth specialist; Synthex owns distribution/attribution; CCW subject-matter support is conditional on verified current participation.
- **Demand hypothesis:** first-time operators search for a safe sequence from zero to first paid job, but suppliers and training sites fragment education, equipment and business setup. A trust-first pathway will convert more qualified beginners than a generic catalogue page.
- **Audience:** Australian first-time carpet-cleaning operators; existing cleaners adding carpet; micro-business owners choosing a service model.
- **Offer:** free Start Smart decision pathway → free foundation course → $55 structured beginner course → optional hands-on workshop/readiness guidance.
- **Primary conversion:** paid enrolment in Carpet Cleaning Basics, net of refunds.
- **Activation:** starts and completes the free foundation course; then views the paid beginner course.
- **Guardrails:** no claim that CARSI provides IICRC certification; no unapproved CEC-hour claim; no equipment recommendation before service-model fit; no debt/income guarantee; no fake learner result; no unsupported CCW availability.

## Verified product links
All returned HTTP 200 on 12/08/2026:
- Hub: https://carsi.com.au/start-carpet-cleaning-business
- First-time starter: https://carsi.com.au/start-carpet-cleaning-business/no-experience
- Equipment before buying: https://carsi.com.au/start-carpet-cleaning-business/equipment-before-you-buy
- Chemistry for beginners: https://carsi.com.au/start-carpet-cleaning-business/chemistry-for-beginners
- Quoting and pricing: https://carsi.com.au/start-carpet-cleaning-business/quoting-and-pricing
- Service models: https://carsi.com.au/start-carpet-cleaning-business/service-models
- Free foundation: https://carsi.com.au/courses/cct-commercial-carpet-core
- Paid beginner course: https://carsi.com.au/courses/carpet-cleaning-basics-b66757ce
- Short paid introduction: https://carsi.com.au/courses/introduction-to-basic-carpet-cleaning-and-drying
- CCW workshop: https://carsi.com.au/ccw-training
- Membership: https://carsi.com.au/pricing

## Funnel and attribution
`start_smart_view` → `no_experience_view` → `free_course_view` → `free_enrolment` → `free_course_started` → `free_course_completed` → `paid_course_view` → `checkout_started` → `payment_succeeded` → `paid_course_started` → `paid_course_completed` → `workshop_intent`.

Every event: `campaign_id=carsi_start_smart_carpet_2026q3`, `source_asset_id`, `channel`, `content_variant`, `anonymous_id/person_id`, `occurred_at_utc`, `evidence_ref`. Revenue counts only settled Stripe payment net of refund.

## Six-week content and channel system
### Parent asset
**The safest order to start a carpet-cleaning business in Australia**: choose service model → learn fibres/chemistry/safety → practise method → price work → buy fit-for-purpose equipment → take first bounded job.

### Website/AEO/GEO
- Make `/start-carpet-cleaning-business/no-experience` the canonical first-time answer.
- Add a visual “Start here” five-step pathway with actual CARSI links and a single `Begin free course` CTA.
- Add answer blocks: startup order, equipment timing, training limits, service models, first customer readiness.
- Add FAQ schema only for answers visibly present on page.
- Internal links: hub → beginner page → free course → paid beginner course → equipment/workshop.

### Social drafts
1. LinkedIn carousel: “Do not buy the machine first: five decisions before a carpet-cleaning startup spends money.”
2. YouTube explainer: “From zero to first carpet-cleaning job: the safe learning order.”
3. Instagram/TikTok: 30-second “equipment follows the service model” lesson using real equipment only.
4. Facebook: beginner checklist with discussion prompt on intended service type.
5. Pinterest: evergreen startup sequence infographic.
6. X/Threads: one claim—“Your first equipment decision is actually a service-model decision”—linked to the full guide.
7. Reddit: research-only unless separately approved; no promotional link drops.

### Backlink/authority asset
Create an **Australian Carpet Cleaning Startup Readiness Checklist** with equipment-neutral sections: service scope, fibre/chemistry knowledge, safety/SDS, quoting, insurance/business checks, documentation, escalation and training evidence. Link-earning audiences are cleaning associations, small-business resource pages, equipment educators and trade media; outreach remains separately gated.

## Experiment
- **Variant A:** current Start Smart beginner page.
- **Variant B:** evidence-first five-step visual + free foundation CTA + paid-course progression.
- **Unit:** consented/anonymous visitor, assigned once before exposure.
- **Duration:** minimum 6 weeks and 100 eligible starts; continue as descriptive counts if volume is lower—do not claim lift.
- **Primary metric:** net collected CARSI revenue per eligible Start Smart visitor.
- **Secondary:** free-course enrolment, free-course start/completion, paid-course view, checkout start, payment, time to first lesson.
- **Scale:** positive incremental net revenue, refund/chargeback non-inferior, completion non-inferior and evidence pipeline reconciles.
- **Stop:** misleading claim, accreditation/CEC breach, checkout defect, refund/complaint increase, or fewer than 20 pathway starts after six weeks without a distribution remedy.

## Compliance finding
The live catalogue and several live course pages use `CCT-aligned`/discipline acronym branding. This conflicts with the later CARSI designation rule in the repository governance: CARSI courses must not be branded with IICRC RTS discipline acronyms or described as `[discipline]-aligned`. The reply and campaign avoid that wording. This requires a separate compliance repair; it is not silently fixed or published here.

## Evidence/read-back
- Live CARSI admin contact inbox read through authenticated Chrome accessibility tree at 23:52–23:58 AEST.
- Live catalogue read-back reported 80 published courses; admin dashboard reported 112 seed courses. The older Wiki claim of 37 is stale.
- All linked CARSI URLs above were resolved live; primary recommended URLs returned HTTP 200.
- No email sent, no status changed, no page edited, no campaign published and no ad spend incurred.

## Approval gate
Customer reply remains unsent until Phill approves the exact recipient and wording. External publishing/outreach, production instrumentation, compliance repairs and customer identity use each remain separately gated.
