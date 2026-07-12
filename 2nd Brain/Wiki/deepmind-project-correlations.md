---
type: wiki
updated: 2026-07-08
description: "DeepMind technique × 9 portfolio projects — the load-bearing correlations, each with mechanism, confidence, and build-type. Source of the enhancement/course/equation backlog. Derived from [[deepmind-research]] and the five domain hubs."
---

# DeepMind × Our Projects — Correlation Matrix

The load-bearing correlations between the [[deepmind-research]] batch and the 9 portfolio projects. Each row names a concrete mechanism (not a theme), a confidence tag, and a build-type (harden / spec / content / reference). This page is the source of the Phase-4 Board backlog. Vague or decorative correlations are excluded on purpose.

Projects: Pi-Dev-Ops · RestoreAssist · Disaster-Recovery · DR-NRPG · NRPG-Onboarding · Synthex · Unite-Group · CCW-CRM · CARSI.

## Priority correlations (ranked by leverage)

| # | DeepMind technique | Project | Concrete mechanism | Conf. | Build-type |
|---|---|---|---|---|---|
| 1 | [[deepmind-computer#AlphaEvolve]] evolve-via-evals | Pi-Dev-Ops | Generator→evaluator→best-selection loop is the operational twin of the planned **eval-healer** (RA-7014 slice 5): failing golden test → LLM proposes fix → re-score → keep winner. AlphaEvolve is external proof the pattern scales. | HIGH | spec/harden |
| 2 | [[deepmind-science#Co-Scientist]] tournament ranking | Pi-Dev-Ops | Add Elo/tournament-style ranking of candidate proposals to `ceo-board` / `specialist-council` — pairwise "which is better" beats single-shot scoring for surfacing high-confidence candidates. | HIGH | spec |
| 3 | [[deepmind-video#PaLM-SayCan]] affordance gate | Pi-Dev-Ops | Formalise the autonomy-ladder as `score = p_LM(action｜goal) · p_afford(action｜state)` — the "say × can" product. Gives the decision-rights gate a first-principles scoring model instead of ad-hoc rules. | HIGH | spec/harden |
| 4 | [[deepmind-math#AlphaGeometry]] / [[deepmind-math#AlphaCode]] propose-then-verify | Pi-Dev-Ops | The sample-many → cluster → filter → verify discipline extends `evals/golden`: generate N candidate solutions, deterministically filter, judge the shortlist. Hardens the generator+evals contract. | HIGH | harden |
| 5 | [[deepmind-science#GenCast]] + [[deepmind-science#GraphCast]] weather | DR-NRPG / Disaster-Recovery | Probabilistic 15-day (GenCast) + fast deterministic 10-day (GraphCast) extreme-event forecasting → response-planning surface: early-warning, resource pre-positioning, evacuation timing. The clearest *product* correlation in the batch. | HIGH | spec/content |
| 6 | [[deepmind-science#AI Co-Clinician]] Planner/Talker safety | Pi-Dev-Ops / RestoreAssist | Dual-agent safety supervision (Planner monitors, Talker acts) ≡ evaluator + kill-switch; the triadic-authority + evidence-grounding pattern transfers to RestoreAssist damage-severity/compliance reasoning. | MED-HIGH | reference/content |
| 7 | [[deepmind-audio#Universal Speech Model]] multilingual ASR | Unite-Group | 300+-language transcription for Plaud intake + Margot conversation-OS voice layer; widens addressable non-English intake. | MED | reference |
| 8 | [[deepmind-computer#RT-2]] actions-as-tokens | Pi-Dev-Ops | VLA grounding of language→discrete actions is the same bridge as computer-use / browser-harness turning instructions into UI actions; a design reference for the action encoding. | MED | reference |
| 9 | [[deepmind-audio#PaLM 2]] non-Anthropic reasoning | Pi-Dev-Ops | Concrete `provider_router` fallback option when Anthropic quotas constrain; comparative multilingual/coding/math benchmarking informs routing. | MED | reference |
| 10 | [[deepmind-video#Genie 2]] world model | Pi-Dev-Ops | Foundation world model ≡ an evals-scenario generator: synthesise diverse unseen environments to stress agent robustness across decision-rights boundaries. | MED | spec |
| 11 | [[deepmind-computer#SIMA 2]] self-improvement | Pi-Dev-Ops | Self-play → experience bank → next-gen training is the conceptual twin of the eval-healer self-optimizer; informs its data-generation loop. | MED | reference |
| 12 | [[deepmind-science]] biology (AlphaFold/Genome/Proteo/Missense) | RestoreAssist / CARSI | Health-standards + occupational-safety **course/content**: genetic-susceptibility framing for exposure guidelines and training curricula — authority content, not a build. | MED | content/course |
| 13 | [[deepmind-video#Phenaki]] text-to-video | Synthex / marketing | Frontier reference for narrative marketing video; Remotion stays the deterministic scaffold, generative tools the enhancement layer. | LOW-MED | reference |
| 14 | [[deepmind-computer#AlphaQubit]] quantum EC | CARSI | Science-authority / thought-leadership evidence of ML on hard physical systems; long-horizon tracking, no near-term build. | LOW | content |

## Per-project rollup

- **Pi-Dev-Ops** — the centre of gravity (rows 1,2,3,4,6,8,9,10,11). The batch is, in effect, a validation and roadmap for the TAO engine: eval-healer (AlphaEvolve), tournament ranking (Co-Scientist), affordance-scored autonomy (SayCan), sample-and-filter evals (AlphaGeometry/AlphaCode), world-model scenario generation (Genie 2).
- **DR-NRPG / Disaster-Recovery** — weather forecasting (GenCast/GraphCast) is the standout product opportunity: an early-warning + response-planning surface grounded in SOTA models.
- **RestoreAssist** — evidence-grounded clinical/compliance reasoning (Co-Clinician) + health-standards content (biology systems).
- **CARSI** — course/curriculum + thought-leadership: AI-in-safety-science modules drawing on the biology and quantum systems.
- **Unite-Group / CCW-CRM** — multilingual voice intake (USM) + reasoning depth (PaLM 2) on operator/CRM surfaces.
- **Synthex** — weather-window signals into opportunity ranking (GenCast/GraphCast); text-to-video as a content-frontier reference.
- **NRPG-Onboarding** — inherits the DR-NRPG response-planning and autonomy-gating patterns.

## Mathematical building blocks (the equations to encode)

The user's "mathematical equations that build our systems" — the batch yields four formalisms directly encodable into the harness:

1. **Affordance-gated action selection (SayCan).** `a* = argmax_a [ p_LM(a｜goal) · p_afford(a｜state) ]`. Encode into `autonomy-ladder`: `p_afford` = the decision-rights/permission + operational-state check (0 when out of tier or unsafe), `p_LM` = the model's goal-relevance. An action fires only when both are high. Replaces boolean gates with a scored gate that also *ranks* permissible actions.
2. **Correctness-first eval reward (AlphaDev).** `R(candidate) = 𝟙[correct] · (α − β·cost)`, cost = latency/tokens/$. Correctness is a hard multiplier (a wrong-but-fast answer scores 0); among correct candidates, minimise cost. Encode into `evals/golden` scoring and `tao-judge` selection.
3. **Sample-and-filter synthesis (AlphaCode).** `shortlist = top_k( rerank( cluster( sample_N(model) ) ) )`. Generate N, cluster near-duplicates, rerank, keep k for the judge. Encode as the generator→evals contract for hard tasks (raise N, filter deterministically, judge the shortlist).
4. **Tournament ranking of candidates (Co-Scientist).** Maintain an Elo/Bradley-Terry score over candidates via pairwise "which is better" LLM judgements; promote the top of the ladder. Encode into `ceo-board` / `specialist-council` for decision-grade artifacts where single-shot scoring is noisy.

These four are the concrete, buildable outputs — each maps to a named existing surface (`autonomy-ladder`, `evals/golden`, generator/`tao-judge`, `ceo-board`) and becomes a Phase-4 backlog item.

## Phase-4 backlog (filed 2026-07-08)

The board pass turned the equations + top correlations into routed Linear tickets. Each carries a `/judge` → `/spm` gate before implementation.

| Ticket | Item | Project | Priority |
|---|---|---|---|
| RA-7020 | Correctness-first eval reward `R=𝟙[correct]·(α−β·cost)` (AlphaDev) → `evals/golden` + `tao_judge` selection | Pi-Dev-Ops | High |
| RA-7021 | Affordance-gated action selection `a*=argmax[p_LM·p_afford]` (SayCan) → `autonomy-ladder` | Pi-Dev-Ops | High |
| RA-7022 | Tournament/Elo ranking of candidates (Co-Scientist) → `ceo-board` / `specialist-council` | Pi-Dev-Ops | Medium |
| RA-7023 | Sample-and-filter synthesis `top_k(rerank(cluster(sample_N)))` (AlphaCode) → generator→evals contract | Pi-Dev-Ops | Medium |
| DR-933 | GenCast + GraphCast weather early-warning + response-planning surface | DR-NRPG | Medium |

## Ship status (updated 2026-07-08)

- **RA-7020** — MERGED (PR #544). `app/server/tao_reward.py` + `evals/golden/reward_ranking.yaml` + golden test. Correctness-first reward with lexicographic `select_best`.
- **RA-7021 / RA-7022 / RA-7023** — In Progress, PR #545 (gate-green: 120 passed/1 skipped, ruff clean). New modules `tao_affordance.py` (SayCan veto), `tao_tournament.py` (Co-Scientist Elo), `tao_sample_filter.py` (AlphaCode cluster→rerank→top_k), each with a golden YAML + pytest.
- **DR-933** — decision-grade spec written: [[deepmind-weather-response-spec]]. Findings: model weights are CC BY-NC-SA (NonCommercial) → self-hosting rejected; licensed path is WeatherNext 2 outputs (BigQuery/Earth Engine); BOM stays the authoritative AU warning source, AI forecast is advance-signal only. Next step is a Phase-A WeatherNext-2 data spike in the DR-NRPG repo.
