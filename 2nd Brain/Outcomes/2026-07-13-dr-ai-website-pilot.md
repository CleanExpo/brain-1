---
type: outcome
component: ai-websites-dr-pilot
status: shipped
created: 2026-07-13
---

# DR AI-Website pilot — first slice (2026-07-13)

**What was done.** First real end-to-end exercise of the AI-Websites Phase-3 generator for
Disaster Recovery, run through the new [[mobbin-ui-patterns]] skill (its first production use).

1. **Mobbin ui-reference brief** produced (below) from the curated cache picks; Mobbin's public
   galleries 403 and the Chrome extension was disconnected, so the browser-lane verification
   pass is queued — cache picks + production knowledge carried the brief.
2. **Preview generation run** (deterministic core `generateSite`, cred-free path the module
   docstring sanctions) with DR's REAL public facts (sourced from disasterrecovery.com.au
   2026-07-13: legal name National Restoration Professionals Group Pty Ltd, ABN 85 151 794 142,
   7 services, IICRC S500:2025/S520:2025/FSRT, 24/7; **no phone number displayed — pilot gap**).
3. **Estate-blocking defect found and fixed:** all four portfolio SiteBrands ban
   FORBIDDEN_PRONOUNS, but the starter FAQ scaffolds + template default FAQ used we/us/I →
   `ok:false` brand-voice blocks for EVERY business (LLM path falls back to the same copy).
   Fixed in **Synthex PR #754** (third-person rewrites + 5-case regression suite; 29/29 jest
   green). With the fix + the DR preset (PR #751), generation returns **ok:true, zero findings**.
4. **Artifacts:** `~/.claude/jobs/80070f5d/tmp/dr-preview/` — preview HTML, JSON-LD, report.
   PREVIEW ONLY, not shippable (live GBP fetch + deploy remain gated).

## ui-reference brief — emergency service-area landing + intake for DR

Job: high-urgency home-services intake (mobile-first web); distressed property owner or
insurance-driven job; convert to a call or a minimal intake.
Comparables (vault [[mobbin-ui-library]] cache): Instacart (location-first booking flow) ·
Zip (stepped-disclosure commitment + upfront trust) · Cleo/Genie (assistant surface with
suggestion chips).
Pattern: location first as serviceability gate (suburb/postcode before any other field);
one dominant above-the-fold action with a persistent tap-to-call on mobile; progressive
disclosure intake (damage-type icon chips → urgency → contact — never one long form);
trust scaffolding adjacent to the CTA (response-time promise, IICRC certs, review count);
photo upload optional accelerator; AI assist as a secondary lane seeded with suggestion
chips ("Burst pipe", "Insurance claim"), answers as tappable action cards.
Divergence: Instacart buries phone contact (app-first); emergency restoration inverts —
call-primary for distress users, form for after-hours/insurance documentation. This build
takes call-primary.
Adaptation: DR SiteBrand preset supplies voice/forbidden words; visual tokens stay in
`dr.design.md` per the four-layer boundary. Generator currently emits a semantic article
section only — the pattern gaps below are the Phase-2/deploy surface requirements.

## Gaps the generated artifact does not yet cover (pilot findings → requirements)

- No intake form / call CTA in the generated section (lead capture = Unite-Group lanes,
  merged #807; wiring is a deploy-surface concern, not the generator's).
- No trust block (certs, response promise) — candidate generator enhancement (facts exist
  in the profile; IICRC certs currently have no BusinessProfile field).
- **DR's live site displays no phone number** — call-primary pattern needs one (founder).
- Starter FAQ set is generic; restoration starter could carry insurance-first FAQs.

## Founder gates (unchanged, from the engine tickets)

GBP OAuth connection for DR's org · Synthex PR #751/#752/#754 + Unite-Group #816 merge
clicks · SendGrid sender domain · deploy sign-off.

**Next action:** on the merge clicks + GBP OAuth, run the live capstone
(`generateSiteFromGbp`) for DR's real location and take the output through the deploy stage
with the Mobbin-brief requirements as the page-shell spec.

**Correction 19:55:** PR #753 was corrupted by a botched amend (a classifier denial killed the original commit chain; the amend rewrote the branch tip and dropped the lib fixes — CI caught it). Replaced by **PR #754** with commit content verified (3 files, +68/−8) and tests re-run under CI-equivalent module resolution. Lesson: verify commit CONTENT after every commit, and never amend after a denied command chain without checking what HEAD is.
