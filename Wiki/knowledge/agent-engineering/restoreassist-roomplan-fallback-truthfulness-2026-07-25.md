---
title: RestoreAssist RoomPlan fallback truthfulness
status: active
business: RestoreAssist
date: 2026-07-25
tags:
  - restoreassist
  - roomplan
  - lidar
  - manual-fallback
  - evidence-integrity
---

# RestoreAssist RoomPlan fallback truthfulness

## Durable rule

A fail-closed RoomPlan capability result of `manual` does **not** always mean the device is unsupported.

- `not_native_ios` and `probe_unsupported` describe a known platform/support outcome.
- `probe_error` and `probe_malformed` mean RestoreAssist could not confirm native capability for that session.

Operator-facing copy must preserve the machine-readable reason and use conservative language such as “could not confirm native LiDAR capture for this session”. It must not convert probe failure into a hardware claim.

## Required fallback contract

Every unsupported or unconfirmed path must:

1. return `manual_required` with `captureAdapter: manual`;
2. preserve the exact capability reason;
3. continue the inspection through the existing Floor Plan manual drawing and entered-measurement workflow;
4. avoid claiming a scan started or native support was confirmed;
5. avoid survey-grade, millimetre-accuracy, signing or custody claims.

Regression tests should cover `probe_error` and `probe_malformed` explicitly and reject phrases such as “unsupported device” or “not available on this device”.

## Governance boundary

Native Apple RoomPlan + ARKit remains the only permitted LiDAR path. Matterport is prohibited. RA-7090 remains the prerequisite for stronger exact-stored-byte, signing or evidence-custody claims.
