---
title: "Rate of capillary rise and building material durability (ETH Zurich, Physical Chemistry of Building Materials)"
slug: ethz-rate-of-capillary-rise-and-building-material-durability
domain: engineering-physics
subtopic: moisture-in-materials
source_type: lecture-series
institution: "ETH Zurich, course Physical Chemistry of Building Materials"
authors: ["lecturer not named in the captions or description read"]
url: "https://www.youtube.com/watch?v=1rTcDP4XB5U"
published: 2022-08-29
retrieved: 2026-10-23
evidence_grade: B2
jurisdiction: [global]
game: [building-model, hazard, scenario]
apprentice_year: 3
grounds: [restoration-world, restoreassist, carsi]
tags: [video, capillary-rise, sorptivity, washburn, pore-size, contact-angle, hydrophobic-treatment, rising-damp, durability]
status: draft
---
# Rate of capillary rise and building material durability (ETH Zurich)

> **Source:** ETHZ - Physical Chemistry of Building Materials YouTube channel · lecture video, 9 min 2 s · [YouTube 1rTcDP4XB5U](https://www.youtube.com/watch?v=1rTcDP4XB5U) · upload date 2022-08-29 per YouTube metadata (read with yt-dlp on the Mac Mini, 2026-10-23) · retrieved 2026-10-23
> **Evidence grade:** B2 — a university course video on standard physics; graded B because the transcript is the auto-generated caption track, not an official transcript. Read: the description and the whole caption track (6,555 characters). The lecturer is not named.

**Timestamps:** a stamp in square brackets is the start of the caption block (about 20 seconds long) in which the words are spoken; about m:ss marks a time located word by word in the caption track. In a range, the last stamp is the start of the last block, so the words can run up to 20 seconds past it.

## Why this matters
It turns capillary rise into a rate law with named material and fluid terms, and shows how pore size, contact angle and cover depth change how soon water reaches a critical depth. This is the physics under rising damp, wet masonry and concrete durability.

## Key claims
- **Square-root-of-time law.** [0:24-1:09] Both the height of rise h and the mass gained per unit area increase with the square root of time; the proportionality constant is the sorptivity, which depends on the pore radius, the fluid's viscosity and surface tension, and the contact angle. The rate falls with time because friction rises as the water front advances.
- **Critical time.** [1:30-2:35] If damage starts when water or chlorides reach a critical depth, the service life is t_crit = (h_crit / sorptivity)^2.
- **Cover depth.** [about 2:35-2:46] Because t_crit depends on the second power of depth, doubling or tripling the concrete cover multiplies the life by 4 or 9.
- **Sorptivity formula and pore radius.** [about 3:18-4:07] For height, the sorptivity is the square root of (r_p gamma cos theta / (2 eta)) as spoken; combined with t_crit this gives lifespan inversely proportional to pore radius, so halving the pores doubles the life. DERIVED check: this is the standard Washburn form, h = sqrt(r_p gamma cos theta t / (2 eta)).
- **Mix design.** [4:20-4:43] More mix water raises porosity and average pore size and lowers strength; less water does the opposite; so cover depth and water-to-cement ratio both set the life.
- **Contact angle.** [5:04-5:49] Wetting fluids enter faster than less wetting ones; raising the contact angle lowers both the rate and the maximum height. Larger pores raise the rate but lower the maximum height: small pores are slow and rise high, large pores are fast and rise low.
- **Hydrophobic treatment risk.** [6:10-6:54] Hydrophobic coatings can help durability, but on walls they risk trapping water below the surface and raising the risk of frost or salt-crystallisation damage, especially when they seal off the porosity and prevent evaporation.
- **Mitigation.** [6:54-7:58] Cut off the source with dense, poorly sorptive materials such as granite in stone-building basements, or polymer membranes against groundwater; in masonry, mortar should be more sorptive and more compliant than the units so water travels through the mortar.
- **Limit of the law.** [8:18-8:39] The equations hold while the hydrostatic pressure from gravity is much lower than the capillary pressure, which holds up to several metres for most porous construction materials; then they apply in all directions, including downwards.
- **DERIVED worked example (ours, not in the video).** With water at 20 C taken as surface tension 0.0725 N/m (the value Hagentoft gives in [[hagentoft-surface-tension-and-capillarity]]) and viscosity 1.0e-3 Pa s, contact angle 0 and a pore radius of 1 micrometre, the sorptivity is 6.0e-3 m per square-root second and the rise after 1 hour is 0.36 m. Real masonry pores are not straight tubes (our reading), so measured sorptivity values are needed.

## Durable principles
1. Capillary uptake depth grows with the square root of time, so the wet front slows as it advances.
2. Pore size, fluid properties and contact angle set the rate; lowering the pore size slows ingress but raises the final height.
3. A treatment that blocks evaporation can trade one durability problem for another.

## Key quotes (fair use, short)
None kept; auto-caption text.

## In the game
- **building-model: rising damp front (our design):** wet-front height = sorptivity x sqrt(time) for each material until it meets an evaporation limit or the maximum height; sorptivity is a material property the player cannot see but can infer from the speed of the front.
- **decision: hydrophobic or sealing treatment (our design):** applying a sealing treatment to a wet masonry wall slows drying; the lecturer's warning supports a penalty for sealing before the wall has dried.
- **scenario: cover depth and service life (our design):** a concrete element's remaining life to the first corrosion event scales with the square of cover depth over sorptivity.
- **limit:** no sorptivity values for real bricks or concrete are given; the 0.36 m figure is a straight-tube idealisation.

## Links
- Source: [YouTube 1rTcDP4XB5U](https://www.youtube.com/watch?v=1rTcDP4XB5U)
- Related: [[hagentoft-surface-tension-and-capillarity]], [[aalto-what-is-wood-11-sorption-isotherms]]
