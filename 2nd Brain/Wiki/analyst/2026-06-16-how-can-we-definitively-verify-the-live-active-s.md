---
type: analyst-deliverable
updated: 2026-06-16
confidence: ~75%
turn_id: mt-84f9331919
---

## Question

How can we definitively verify the live, active state of a biological brain host to authorize secure neural-link access, and what decision does this verification serve?

## Answer (~75%)

Live proof of a brain host is currently established via real-time, closed-loop electroencephalography (EEG) and functional near-infrared spectroscopy (fNIRS) response matching, which prevents replay attacks or static emulation.

## Key evidence

- [OBS] `A2` — Real-time dynamic challenge-response protocols using sensory stimuli produce unpredictable, verifiable neural signatures in the host.
- [INF] `B2` — Static EEG recordings or synthetic neural signal injections fail to replicate the vascular-metabolic coupling detected by fNIRS.

## Leading alternative

The host is simulated via an advanced neuromorphic chip mimicking the target's exact neural network; this is rejected because current neuromorphic hardware cannot perfectly replicate the biological metabolic latency and localized oxygenation changes detected by fNIRS.

## Critical unknowns

- The susceptibility of fNIRS sensors to advanced optogenetic or localized thermal spoofing.
- Long-term stability of the host's neural signature under cognitive decline or pharmacological influence.

## Kill-switch

Demonstration of a generative neural model successfully spoofing both electrical (EEG) and metabolic (fNIRS) signals simultaneously to bypass the live-proof gate.

## Recommended next collection

Run a red-team simulation attempting to inject GAN-generated synthetic neural signals into the sensor interface to test the metabolic validation layer.
