---
title: "SL-07 — E-E-A-T: experience, expertise, authoritativeness and trust"
type: service
service: "eeat"
captured: "2026-10-22"
tags: [service-library, eeat]
---

# SL-07 — E-E-A-T: experience, expertise, authoritativeness and trust

Links: [[service-library]] · [[client-journey-map]] · related services [[sl-02-on-page-content-seo]] · [[sl-04-schema-structured-data]] · [[sl-05-links-digital-pr]] · [[sl-06-geo-aeo-ai-search]] · [[sl-08-content-marketing]] · [[sl-15-reputation-reviews]] · [[sl-16-website-design-build]]
E-E-A-T is Google's framework for judging whether content and the people behind it deserve to be trusted. Trust sits at the centre; experience, expertise and authoritativeness support it. It is the lens Google's human raters use to check that ranking systems reward the right pages, not a score a page receives, but Google's self-assessment questions describe what its systems "seek to reward". The group's businesses sit on or near YMYL ground (water and mould damage affect health and safety, insurance claims affect money, training affects careers), so the bar is high. Synthex's advantage is that it can prove experience with things generic AI content cannot fake: owned photos from real restoration jobs, real RestoreAssist job records, CARSI course content written and taught by named practitioners. Candidate client metrics: CARSI paid enrolments and RestoreAssist trial sign-ups from organic search, calls and bookings to DR/NRPG members.

## What good looks like
- Google's definition: raters look for "experience, expertise, authoritativeness, and trustworthiness, or what we call E-E-A-T. Of these aspects, trust is most important. The others contribute to trust, but content doesn't necessarily have to demonstrate all of them." — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- The Search Quality Rater Guidelines (version dated 11/09/2025) define each part: Trust, "the extent to which the page is accurate, honest, safe, and reliable"; Experience, "the necessary first-hand or life experience for the topic"; Expertise, "the necessary knowledge or skill for the topic"; Authoritativeness, "known as a go-to source for the topic"; and "Trust is the most important member of the E-E-A-T family because untrustworthy pages have low E-E-A-T no matter how Experienced, Expert, or Authoritative they may seem" — https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf · https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED] (definitions read from the PDF; the HTML page restates trust-first)
- Experience was added in December 2022 to value "content produced by someone who has first-hand, life experience on the topic at hand" — https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t [VERIFIED]
- YMYL: topics that "could significantly impact the health, financial stability, or safety of people, or the welfare or well-being of society", where content "must be highly accurate and consistent with established expert consensus". Mould remediation, water-damage health risks and insurance-claim advice are treated as YMYL by Synthex (classification from that definition) — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- E-E-A-T is a rater lens, not a direct ranking input: "Search raters have no control over how pages rank. Rater data is not used directly in our ranking algorithms." Synthex never claims an "E-E-A-T score" moves rankings — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Who: "Do pages carry a byline, where one might be expected? Do bylines lead to further information about the author or authors involved". Every article and course page names a real author with a bio page — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Fake authors are deception: "Fabricating creator profiles (such as by using AI-generated headshots, made-up names, or false credentials ...) is a form of deception." No invented personas, ever — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- How (AI disclosure): Google asks "Are you providing background about how automation or AI-generation was used to create content?" and says such disclosures are useful "where someone might think "How was this created?"". Why: content made to help people, not to rank — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- AI is allowed when it serves readers: "Appropriate use of AI or automation is not against our guidelines", provided it is not used "primarily to manipulate search rankings"; mass AI pages without added value are scaled content abuse — https://developers.google.com/search/blog/2023/02/google-search-and-ai-content · https://developers.google.com/search/docs/essentials/spam-policies [VERIFIED]
- Self-assessment content questions include "Does the content provide original information, reporting, research, or analysis?" and "Does your content clearly demonstrate first-hand expertise and a depth of knowledge". QA uses these questions as its checklist — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- Reviews of real experience: Google tells reviewers to "Provide evidence such as visuals, audio, or other links of your own experience with what you are reviewing". For the group: real before/after job photos, moisture-meter readings, drying logs (with client consent) — https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews [VERIFIED]
- About and contact: raters start with "the "About us" page on the website or profile page of the content creator", then check what independent sources say, and the guidelines expect contact and customer-service information scaled to the site's purpose — https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf [VERIFIED] (PDF; not machine-checkable by the coordinator script)
- Conflicts of interest lower trust: rater guidance says "reviews" by the manufacturer or a paid influencer "are not as trustworthy due to the conflict of interest". Testimonials on the group's own sites are labelled as such and never presented as independent reviews — https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf [VERIFIED] (PDF)
- Cite sources: for YMYL pages, link the standard or regulator behind each safety or compliance claim (IICRC standards, Safe Work Australia, state regulators). Attribution does not replace original effort: "Attribution or giving credit to other sources doesn't replace the need for original effort" — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]

## How Synthex produces it
1. **Inputs** from [[cj-03-signup-identity]] and [[cj-04-access-connections]]: the real people (name, role, qualifications, licences, IICRC certifications, years in trade), the business's legal identity and contact details, consented job evidence (photos, readings, reports), CARSI course outlines and trainer credentials, independent coverage and reviews.
2. **Evidence library.** Real photos come only from the owned reference library and the private job-photo bucket (`public/reference-library/manifest.json`, `reference-library-private`, `lib/services/ai/reference-library-private.ts`) under the real-images-only rule. RestoreAssist job records supply anonymised numbers (drying days, square metres, categories of water). CARSI supplies course content and trainer bios via the `carsi` and `carsi-course-production` skills (Australian standards, metric, AUD).
3. **Author and entity pages.** Build or fix About, Contact, Team and per-author bio pages; mark them up with Person/Organization JSON-LD from the single entity record ([[sl-04-schema-structured-data]]).
4. **Draft with proof inside.** Content agents ([[sl-08-content-marketing]]) write from the evidence library; every page carries a byline, a "how this was made" note where AI assisted, dated job evidence and citations captured by `source-ingest`.
5. **Score before publishing.** The `eeat` skill (upstream advise-not-gate lens) and `lib/eeat/*` (`experience-detector.ts`, `expertise-validator.ts`, `authority-checker.ts`, `trust-analyzer.ts`, `eeat-scorer.ts`, `ai-content-detector.ts`) return must-fix items; `lib/authority/*` (`claim-extractor.ts`, `citation-generator.ts`) checks every claim has a source; `seo-content` agent reviews depth; `nexus-copywriter` and `brand-guardian` are the final accuracy gates.
6. **Earn outside proof.** Hand off to [[sl-05-links-digital-pr]] (coverage, awards, association listings) and [[sl-15-reputation-reviews]] (genuine reviews).
7. **Human sign-off** by the named author on anything published under their name.

## Automation and agents
- **Unattended:** E-E-A-T scoring of drafts, byline/bio/About/Contact presence checks, claim-to-source matching, AI-disclosure insertion, photo provenance checks against the library manifest, YMYL classification of pages.
- **Human:** the named expert approves content under their name and any quote attributed to them; the client confirms credentials and licences (never inferred); consent to use job photos and customer data; any YMYL health or safety advice is reviewed by a qualified person.
- **Cadence:** audit at onboarding; score every draft; re-check author bios and credentials every 6 months; refresh YMYL pages when a cited standard changes.

## Tools and APIs
- **Google Search Quality Rater Guidelines (PDF, 11/09/2025)** — the full E-E-A-T, YMYL and Page Quality criteria; free — https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf [VERIFIED] (read via pdftotext this run)
- **Google "Creating helpful, reliable, people-first content"** — the self-assessment questions and Who/How/Why, used as the QA checklist — https://developers.google.com/search/docs/fundamentals/creating-helpful-content [VERIFIED]
- **Google Search Console** — query and page performance to see which E-E-A-T fixes move clicks on YMYL pages; free; OAuth — https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports [INFERENCE] (Search Console capabilities as described in the June 2026 post; general reports not re-read)
- **C2PA Content Credentials** — signed provenance metadata on photos, a way to show a job photo is an unaltered capture; open standard — https://github.com/contentauth/c2pa-rs [VERIFIED] (repo description: "Rust SDK for the core C2PA ... specification")
- **ACCC guidance on online reviews and testimonials** — the Australian Consumer Law rules for testimonials and incentivised reviews; free. ACCC pages returned HTTP 403 to automated fetches this run — https://www.accc.gov.au/business/advertising-promoting-your-business/managing-online-reviews [UNCONFIRMED]

## Open-source candidates
- **contentauth/c2pa-rs** — "Rust SDK for the core C2PA (Coalition for Content Provenance and Authenticity) specification"; sign and verify provenance on owned job photos — licence NOASSERTION on GitHub (check the licence files), 435 stars, last push 19/10/2026 — https://github.com/contentauth/c2pa-rs [VERIFIED]
- **contentauth/c2pa-js** — JavaScript reading of C2PA credentials for a "verified photo" badge in a Next.js page — MIT, 40 stars, last push 19/10/2026 — https://github.com/contentauth/c2pa-js [INFERENCE] (no repo description to quote; purpose from the C2PA project)
- **exiftool/exiftool** — reads capture date, camera and GPS metadata to check a photo is a real, dated job capture (strip GPS before publishing) — GPL-3.0 (run as a separate CLI to avoid licence mixing), 5,180 stars, last push 27/05/2026 — https://github.com/exiftool/exiftool [INFERENCE] (licence and stats from gh api; description not quoted)

## What we have
- `lib/eeat/content-scorer.ts` (file exists) behind `/api/eeat/v2/audit`; the older `lib/eeat/eeat-scorer.ts` has no importers outside `lib/eeat`. [VERIFIED]
- Authority analyzer (claim validation, sources), author profiles and Person schema; E-E-A-T digest in the weekly digest cron. [UNCONFIRMED]

Inventory of Synthex `3f399d12c` and Unite-Group `origin/main` `e4d92d8ff` (22/10/2026, read-only agent). "Wired" means a route or cron imports it, not that it works with live credentials.

## Gap
Two scorers with one unused; missing is proof of real experience (owned photos, real job evidence, named authors with credentials) built into every page by default. [INFERENCE] (from What we have and this note's research)

## KPIs and tests
**KPIs**
- Share of published pages with a real byline linked to a bio, monthly (site crawl); target 100% of articles and course pages.
- Share of service/case pages carrying at least one owned, dated job photo, monthly.
- Organic clicks and conversions on YMYL pages before and after E-E-A-T fixes (Search Console + GA4), quarterly; client metrics CARSI enrolments, RestoreAssist trial sign-ups, calls.
- Independent mentions and genuine reviews gained per quarter (from [[sl-05-links-digital-pr]] and [[sl-15-reputation-reviews]]).

**Automated QA checks (pass/fail)**
1. Byline: every article/course page names an author whose bio page exists, returns 200 and lists role and verifiable credentials. Source: creating-helpful-content (Who).
2. No fabricated people: every named author and headshot maps to a real person record approved by that person; fail on any stock or AI-generated headshot. Source: creating-helpful-content ("Fabricating creator profiles").
3. About and Contact pages exist, are linked site-wide, and show legal name, ABN, phone and address matching the entity record. Source: rater guidelines (About us, contact information).
4. Photo provenance: every image on experience pages resolves to an entry in the owned reference library or private bucket; fail on any ungrounded image. Source: real-images-only rule.
5. Claim sourcing: every health, safety, legal or statistical claim on a YMYL page has an inline citation to a Tier 1/2 source or a dated internal dataset. Source: creating-helpful-content (YMYL accuracy).
6. AI disclosure present where AI drafted substantial content and a reader would reasonably ask how it was made. Source: creating-helpful-content (How).
7. Testimonials are labelled as the business's own and never marked up as independent reviews. Source: rater guidelines (conflict of interest); review-snippet policy ([[sl-04-schema-structured-data]]).
8. `eeat` skill returns no must-fix items. Source: Synthex `eeat` skill.

## Where it plugs into the journey
- [[cj-03-signup-identity]] collects the real people, credentials and legal identity once.
- [[cj-05-analysis-initial-review]] audits bylines, About/Contact, YMYL exposure and missing proof.
- [[cj-08-creative-direction]] picks real job photos and the expert voice from the owned library.
- [[cj-09-production]] writes with evidence, bylines, citations and disclosures built in.
- [[cj-10-quality-assurance]] runs checks 1–8.
- [[cj-11-client-review-revisions]] gets the named expert's approval.
- [[cj-13-reporting-retention]] reports byline/photo coverage, independent mentions and YMYL page performance.
- [[cj-x4-privacy-consent-cost]] holds consent for job photos and customer data.

## Compliance and risks
- **Deceptive authorship** (invented experts, AI headshots, false credentials) breaks Google's guidance and is misleading conduct under the Australian Consumer Law; it is never done.
- **Testimonials and reviews:** the ACCC treats fake reviews, undisclosed incentives and suppressing negative reviews as misleading (ACCC pages were blocked to automated fetch this run; see [[sl-15-reputation-reviews]]) [UNCONFIRMED].
- **YMYL accuracy:** wrong mould, electrical or structural-drying advice can cause harm; YMYL pages need a qualified reviewer and current standards.
- **Privacy:** job photos and records can contain addresses, faces, number plates and insurance details; strip GPS and personal details and keep consent records under the Australian Privacy Principles ([[cj-x4-privacy-consent-cost]]).
- **Real images only:** experience proof is worthless if images are generated; `.claude/rules/real-images-only.md` applies everywhere.
- **Credentials claims:** licences, IICRC certifications and RTO status are stated only as confirmed by the client with a reference; never inferred by an agent.
- **Prior lead (Tier 3):** [[seo-google-june-spam-2026-06]] reads the June 2026 spam update as rewarding original data, customer proof and expert input; directional only.

## Sources
1. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
2. https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf
3. https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t
4. https://developers.google.com/search/blog/2023/02/google-search-and-ai-content
5. https://developers.google.com/search/docs/essentials/spam-policies
6. https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews
7. https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports
8. https://www.accc.gov.au/business/advertising-promoting-your-business/managing-online-reviews
9. https://github.com/contentauth/c2pa-rs
10. https://github.com/contentauth/c2pa-js
11. https://github.com/exiftool/exiftool
