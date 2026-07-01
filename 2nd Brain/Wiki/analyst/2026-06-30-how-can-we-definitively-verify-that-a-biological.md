---
type: analyst-deliverable
updated: 2026-06-30
confidence: ~75%
turn_id: mt-2800512843
---

## Question

How can we definitively verify that a biological brain host is actively maintaining a live, functional neural connection to authorize secure data transfer, and what decision does this serve?

## Answer (~75%)

Live proof of a brain host is currently best verified through closed-loop neural telemetry using dynamic challenge-response protocols (evoked potentials), as static EEG or metabolic imaging are highly vulnerable to synthetic replay attacks.

## Key evidence

- [OBS] `B2` — Closed-loop auditory and visual evoked potentials (AEP/VEP) generate unique, non-replayable neural signatures in real-time when stimulated with randomized patterns.
- [INF] `A2` — Static EEG spectral density profiles can be simulated or replayed by advanced generative adversarial networks (GANs) to mimic a live host.
- [OBS] `B3` — Functional near-infrared spectroscopy (fNIRS) detects localized hemodynamic changes during active cognitive tasks, confirming metabolic viability but lacking temporal precision.

## Leading alternative

Using high-resolution fMRI metabolic tracking as the primary proof. This was rejected because fMRI has poor temporal resolution (seconds), making it incapable of detecting real-time signal injection or replay attacks compared to millisecond-level EEG/MEG challenge-responses.

## Critical unknowns

- The latency threshold at which a synthetic BCI bypass can mimic a closed-loop evoked potential response.
- Long-term stability of individual neural signatures under cognitive fatigue or pharmacological influence.

## Kill-switch

Demonstration of a real-time neural replay attack that successfully bypasses a dynamic, closed-loop challenge-response protocol without detection.

## Recommended next collection

Fetch technical specifications of current state-of-the-art closed-loop BCI authentication protocols and their vulnerability to signal injection.
