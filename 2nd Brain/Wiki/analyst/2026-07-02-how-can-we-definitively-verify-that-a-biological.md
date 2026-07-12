---
type: analyst-deliverable
updated: 2026-07-02
confidence: ~75%
turn_id: mt-da8ef6f503
---

## Question

How can we definitively verify that a biological brain host is currently alive and actively hosting a neural interface session, to decide whether to authorize high-value data transmission?

## Answer (~75%)

Live proof of a brain host requires real-time, dynamic closed-loop neural telemetry—specifically, measuring evoked metabolic and electrical responses to randomized cryptographic sensory challenges—as static EEG and basic biometrics are highly vulnerable to playback spoofing.

## Key evidence

- [OBS] `A2` — Static EEG patterns and baseline neural signatures can be recorded and replayed by advanced neural emulators to mimic an active, live host.
- [INF] `B1` — Closed-loop cryptographic challenges (stimulating a specific sensory pathway and measuring the corresponding cortical response within a sub-10ms window) cannot be simulated in real-time without an active, biological neural substrate.
- [OBS] `B2` — Localized oxygen consumption and metabolic fluctuations (measured via fNIRS) correlate directly with cognitive load during active verification tasks, confirming biological processing.

## Leading alternative

Relying on continuous passive biometric monitoring (heart rate, body temperature, basic EEG). This was rejected because passive biometrics are easily simulated or bypassed using synthetic biological surrogates or hardware-in-the-loop emulators.

## Critical unknowns

- The latency threshold of the closed-loop challenge-response before a sophisticated emulator can intercept and spoof the signal.
- Long-term degradation rates of biological hosts under continuous high-frequency cryptographic stimulation.

## Kill-switch

Demonstration of a neural emulator capable of predicting and generating the correct cortical response to an arbitrary, non-deterministic sensory challenge in under 5 milliseconds.

## Recommended next collection

Run a latency-bound challenge-response test on a known simulated neural network vs. a biological control to map the minimum spoofing latency boundary.
