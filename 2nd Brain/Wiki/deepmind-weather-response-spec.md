---
type: wiki
updated: 2026-07-08
description: "DR-933 decision-grade spec — GenCast/GraphCast (WeatherNext) weather early-warning + response-planning surface for DR-NRPG. Scopes model access/licensing (CC BY-NC-SA weights vs WeatherNext managed outputs), the authoritative-source liability boundary, and a phased build. Gates: /judge → /spm. Part of [[deepmind-project-correlations]] row 5 / [[deepmind-science]]."
---

# DR-933 — Weather early-warning + response-planning surface (spec)

Decision-grade spec for the DR-NRPG ticket **DR-933**. Source correlation: [[deepmind-science]]
(GenCast, GraphCast) + [[deepmind-project-correlations]] row 5. Ground-truthed 2026-07-08 against
the live DeepMind/Google licensing + access facts (below). Gates required before build: `/judge`
→ `/spm` (this document is the `/spm` output).

## Executive Read

- **Decision:** Build a "response-planning" surface for DR-NRPG that surfaces AI extreme-weather
  forecasts as an *advance-planning signal* — but **do not self-host the GenCast/GraphCast model
  weights, and never let the AI forecast be the evacuation trigger.**
- **Why it matters:** DR-NRPG's whole value is disaster response. SOTA 15-day probabilistic
  forecasting (GenCast) is a genuinely credible input to pre-positioning crews, stock, and timing.
  It is the clearest *product* correlation in the whole DeepMind batch.
- **Risk (two hard blockers found):** (1) The model weights are licensed **CC BY-NC-SA 4.0 —
  NonCommercial**. DR-NRPG is a commercial product, so shipping the weights is a licence breach.
  (2) In Australia the **Bureau of Meteorology (BOM) is the legal authoritative warning source**;
  an AI forecast presented as an evacuation/response trigger is a liability trap if it is wrong.
- **What I'd do next:** Consume forecast *outputs* through Google's **WeatherNext** managed data
  (BigQuery + Earth Engine) — that is the licensed commercial path — and render them **underneath**
  the authoritative BOM warning, framed as "advance signal, plan not trigger". Target **WeatherNext
  2**, because the older WeatherNext Gen dataset **deprecates 2026-07-15** (7 days out).

---

## 1. Problem statement

DR-NRPG operators make pre-positioning and timing calls (crews, stock, evacuation messaging) off
authoritative warnings that arrive relatively late. GenCast/GraphCast push credible extreme-event
signal out to 10–15 days. The opportunity is to give operators that lead time — without either
breaching a model licence or creating a false-authority liability.

## 2. Desired outcome

An operator-facing surface that shows, for each DR-NRPG service region: the current authoritative
BOM warning (source of truth), and below it an AI-forecast "advance signal" panel (probability of
an extreme event in the 10–15 day window, with the model + issue-time labelled), driving a
pre-positioning checklist — not an evacuation instruction.

## 3. Scope / non-goals

- **In scope:** ingest of WeatherNext 2 forecast outputs for AU regions; a probability/lead-time
  panel; a pre-positioning checklist keyed off thresholds; clear provenance + "advance signal"
  framing; BOM authoritative warning as the primary element.
- **Non-goals:** self-hosting/retraining GenCast or GraphCast; issuing evacuation instructions;
  replacing or restating BOM warnings; any surface that reads as an official warning.

## 4. Model access & licensing (the load-bearing scope — DONE)

| Path | What it gives | Licence / access | Verdict for DR-NRPG |
|---|---|---|---|
| **Self-host GenCast/GraphCast weights** (github.com/google-deepmind/graphcast) | Run inference yourself | Code Apache-2.0; **weights CC BY-NC-SA 4.0 — NonCommercial** | **REJECTED** — commercial product; NC breach. Also needs ERA5/HRES initial conditions + GPU/TPU. |
| **WeatherNext managed outputs** (BigQuery + Earth Engine) | Forecast *data products* (Graph = GraphCast, Gen = GenCast) | Google Cloud terms on the *outputs* (not the NC weights) | **RECOMMENDED** commercial path. |
| **Vertex AI early-access** (custom inference) | Run custom inference on Google infra | Early-access programme | Optional later; overkill for v1. |
| **WeatherNext Gen dataset** | Legacy GenCast outputs | **Deprecates 2026-07-15** | **AVOID** — migrate to WeatherNext 2. |

**Key finding:** the NonCommercial weight licence means the *only* clean commercial route is
consuming WeatherNext outputs. That is a data-integration job (BigQuery/Earth Engine), not an ML
hosting job — materially smaller and lower-risk than the ticket's "run the model" framing implied.

## 5. Authoritative-source boundary (the liability scope)

BOM is the legal warning authority for Australia. The surface must:
- render the BOM warning as the primary, authoritative element;
- label every AI panel with model name + issue time + "advance signal, not an official warning";
- never auto-issue an evacuation or response instruction from an AI forecast;
- degrade to BOM-only if WeatherNext data is stale/unavailable (fail toward the authority).

## 6. Existing capability review

DR-NRPG already runs `dr-nrpg-daily-weather-events` (BOM monitor, 6 AM AEST — see DR-471). v1
should **extend that pipeline** (add a WeatherNext advance-signal step), not stand up a parallel
system. Reuse the existing event-detection + region model.

## 7. Proposed build (phased)

- **Phase A — data spike (reversible, no user surface):** request WeatherNext 2 access; pull a
  sample AU region forecast via BigQuery; confirm variables (precip, wind, cyclone-relevant
  fields), cadence, and licence terms on the outputs. Exit: one region's 10–15 day signal in a
  notebook.
- **Phase B — signal layer:** a scheduled job that writes per-region extreme-event probability +
  lead time to the DR-NRPG store, keyed to existing regions. Threshold config drives the
  pre-positioning checklist.
- **Phase C — operator surface (RA-1109-compliant):** BOM warning primary; AI advance-signal panel
  below with full provenance; checklist state changes visibly on threshold crossing. Manual
  verification path: a test region with a synthetic high-probability event shows the panel +
  checklist and does **not** render as an official warning.

## 8. Verification / acceptance

- Licence: only WeatherNext *outputs* are used; no NC-licensed weights in the repo. ✅ (design)
- Authority: automated check that the BOM element is present and primary; AI panel carries the
  "advance signal" label; no evacuation instruction is auto-emitted.
- Surface (RA-1109): a click-test on a live deploy shows the panel + checklist reacting to a
  seeded event — a user-visible outcome, not HTTP 200.
- Freshness: system targets WeatherNext 2 (not the 2026-07-15-deprecated Gen dataset).

## 9. Final recommendation

**Build it, scoped to WeatherNext-2 outputs as an advance-signal layer under authoritative BOM
warnings.** Confidence HIGH on the correlation and the access path; the two blockers (NC weight
licence, BOM authority boundary) are fully identified and designed around. Next concrete step is
Phase A (WeatherNext 2 access request + BigQuery data spike) in the DR-NRPG repo — a reversible
spike that needs no user surface and proves the data path before any build.

## Sources
- GenCast/GraphCast weights licence (CC BY-NC-SA 4.0): https://github.com/google-deepmind/graphcast
- GenCast announcement: https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy/
- WeatherNext open-source models: https://developers.google.com/weathernext/guides/osmodel
- WeatherNext Gen forecasts (Earth Engine catalog; deprecation 2026-07-15): https://developers.google.com/earth-engine/datasets/catalog/projects_gcp-public-data-weathernext_assets_126478713_1_0
- WeatherNext 2 (8× faster, 1-hour resolution): https://blog.google/innovation-and-ai/models-and-research/google-deepmind/weathernext-2/
