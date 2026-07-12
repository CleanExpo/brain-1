---
title: "Chloride-Exposed Steel-Reinforced Concrete Service Life Prediction Program"
slug: nist-chloride-concrete-service-life-prediction
domain: property-durability
subtopic: concrete-corrosion-chloride-ingress
source_type: study
institution: "National Institute of Standards and Technology (NIST)"
authors: ["NIST Engineering Laboratory, Materials and Structural Systems Division, Infrastructure Materials Group"]
url: "https://www.nist.gov/services-resources/software/chloride-exposed-steel-reinforced-concrete-service-life-prediction"
published: 2013
retrieved: 2026-07-12
evidence_grade: A2
grounds: [restoreassist, carsi]
tags: [concrete, chloride-ingress, reinforcement-corrosion, service-life-prediction, nist]
status: verified
---

# Chloride-Exposed Steel-Reinforced Concrete Service Life Prediction Program

> **Source:** National Institute of Standards and Technology (NIST) · study/tool · [link](https://www.nist.gov/services-resources/software/chloride-exposed-steel-reinforced-concrete-service-life-prediction) · retrieved 2026-07-12
> **Evidence grade:** A2 — produced by a US federal measurement-science laboratory (NIST), grounded in the lab's published diffusivity/corrosion-initiation research; distributed as a public-domain experimental tool rather than a peer-reviewed article, hence A2 not A1.

## Why this matters
This tool operationalises the physical mechanism of chloride-driven reinforcement corrosion — the dominant durability failure mode for coastal and de-icing-salt-exposed concrete — giving RestoreAssist and CARSI a research-grade model of *how long* corrosion initiation actually takes as a function of mix and exposure, not just a qualitative description.

## Key claims
- **Purpose.** The program predicts the service life of steel-reinforced concrete exposed to chloride ions, from initial mixture proportioning through to a predicted time to corrosion initiation.
- **Mechanistic chain modelled.** The tool models mixture proportioning → predicted chloride ion diffusivity coefficient → chloride ingress profile over time → predicted time to corrosion initiation at the reinforcement depth.
- **Corrosion initiation is the defined failure criterion.** Service life in this model is defined as the time until chloride concentration at the rebar reaches a threshold sufficient to depassivate the steel and initiate corrosion — not the time until visible damage appears.
- **Public, unit-flexible tool.** The program supports both SI and inch-pound units and is provided freely as an experimental, public-domain system by NIST's Infrastructure Materials Group.
- **Maintained long-term.** Originally released in 2013 and still maintained (last updated 2022), reflecting ongoing institutional confidence in the underlying diffusion-based model.

## Durable principles (the teaching)
1. Chloride-induced reinforcement corrosion has a predictable, diffusion-governed time lag — cover depth and mix permeability directly determine years-to-corrosion-initiation, not just probability of eventual damage.
2. "Service life" for chloride exposure is best defined at corrosion *initiation* (depassivation), which precedes visible spalling/staining by a further propagation period — visible damage is a lagging indicator.
3. Mixture design (diffusivity) and cover depth are the two dominant, quantifiable variables controlling chloride-driven service life, mirroring AS 3600's cover/mix-based durability provisions.

## Applicability
- **RestoreAssist** — Supports estimating whether chloride-related concrete corrosion observed in a coastal or salted-road property is consistent with the structure's age/exposure (normal end-of-service-life corrosion) versus premature failure from inadequate cover or mix design.
- **CARSI** — Provides a quantitative, mechanistic backbone for teaching chloride-induced reinforcement corrosion, complementing AS 3600's prescriptive cover/exposure-class rules with the underlying diffusion physics.

## Links & further reading
- [NIST Chloride-Exposed Steel-Reinforced Concrete Service Life Prediction](https://www.nist.gov/services-resources/software/chloride-exposed-steel-reinforced-concrete-service-life-prediction)
