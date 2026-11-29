# Response to the TCAD-style review: roadmap

**Spec:** `docs/reviews/2026-11-29-tcad-review.md`. The review recommends major revision (TCAD), reject in
the current form (DAC/ICCAD), and minor revision (MLCAD).

The review covers five independent kinds of work, so they get separate plans. This file maps every point of
the review to one phase. **Phase 1** has a detailed implementation plan:
`2026-11-29-phase1-code-for-bench3.md`. The others get their own plans when they start.

| Phase | What | Where it runs | Effort | Ends with |
|---|---|---|---|---|
| 1 | Code for the next experiments: baselines, sync sizing, controller UVLO, MC variations, long transient, statistics, screen audit, reproducibility dump | laptop (tests) | ~1 week | all tests green, dry runs, pushed |
| 2 | Experiments "bench3" on Panda with the frozen neutral prompt | Panda jobs | ~3-4 days of machine time | `runs/bench3`, `runs/audit3`, `runs/longH4` on the results branch |
| 3 | Analysis and paper rewrite | laptop | ~1 week | revised `paper/main.tex`, response letter |
| 4 (optional, strengthens) | Margin-aware sizing, electromechanical coupling, grammar/GP baseline | laptop + Panda | 2-4 weeks | separate plans |
| 5 (optional) | Board prototype of one synthesized design | lab | 4-8 weeks | measurements vs simulation |

## Every review point, mapped

| Review point | Phase / task |
|---|---|
| M1a neutral results as the main result; hinted as secondary | 2 (bench3 arms), 3 (rewrite) |
| M1b contamination probe, one-shot pass@k | 1 (Task 2, `oneshot` baseline), 2 |
| M1c rewrite Abstract/Conclusion | 3 |
| M2a random with the full budget | already true in bench2 (stagnation off, 3000 simulations); 3 states it; 2 gives random 10 seeds |
| M2b template-library baseline (the single most valuable experiment) | 1 (Task 1), 2 |
| M2c grammar/GP structural evolution baseline | 4 |
| M2d one-shot LLM + sizing, no feedback | 1 (Task 2), 2 |
| M3 ablations on unsaturated specs, 20-30 seeds, survival analysis, sync-sizing variant, CIs, TOST | 1 (Task 3 sync sizing, Task 6 statistics), 2 (ablation arms), 3 |
| M4a controller with UVLO, Vout-dependent supply current, systematic delay | 1 (Task 4), 2 (P1 and P4 rerun under `--controller uvlo`) |
| M4b SDOF transducer with coupling | 4 |
| M4c realistic witness (self-powered SSHI with vendor models) | 4 |
| M4d board prototype | 5 |
| M5a screen audit on at least 30 rejected structures, false-rejection rate with CI | 1 (Task 7), 2 |
| M5b alpha sweep | 1 (Task 7: offline, from the audit's recorded ratios), 3 |
| M5c monotonicity check at 1.8 V and 2.4 V | 1 (Task 7), 2 |
| M5d soften "necessary condition" wording | 3 |
| M6a held-out per criterion; H4 with a longer transient | 1 (Task 5 long transient, Task 6 per-criterion table), 2 |
| M6b margin-aware sizing | 4 |
| M6c MC with 200 samples, zener/diode/temperature variation, yield CI | 1 (Task 5), 2 |
| M6d H4 framed as an extrapolation test | 3 |
| M7 stratified test, balanced seeds, prompt frozen before the benchmark, prompt history, Holm | 1 (Task 6), 2 (10 seeds per arm per spec; new spec P6 never used for prompt work), 3 |
| M8 novelty, contributions reordered, Table I checked | 3 (literature search: variation-aware synthesis of McConaghy-Gielen, GA topology search for harvesting) |
| Minor 1 report Pload/Pext, repeats, Pnet/P* | 3 (columns already in measurements and candidates) |
| Minor 2 FoM definition | 3 |
| Minor 3 effective diode drop in eq. (1) vs Table V | 3 |
| Minor 4 reproducibility details | 1 (Task 8), 3 (appendix) |
| Minor 5 timestep convergence check | 2 (witness and one selected design at maxstep 0.5 us, via Task 5 `--maxstep`) |
| Minor 6-13 presentation fixes | 3 |
| Questions 1-10 | Q1 → Task 4; Q2 → 3 (first proposal family in the neutral runs, from `proposals.csv`); Q3 → Task 1; Q4 → 3 (describe `baselines.py`); Q5 → 3 (diagnosis-to-move analysis from `llm/*.json`); Q6 → Task 5; Q7 → 3 (prompt history: neutral-1, neutral-2); Q8 → Task 7; Q9 → 3 (family distribution of all proposals); Q10 → Task 8 and a second LLM in phase 4 |

## Phase 2 experiment design (for its own plan)

The neutral-2 prompt is frozen from now on. Its version string is `neutral-2`, and every run records it.

- **New spec P6**, never used while working on the prompt. It is the clean held-out benchmark for M7(iii).
- **Main arms** on P1-P6, 10 seeds each:
  - `full` (neutral-2), `hinted`, `oneshot`: these call the model;
  - `template` and `random`: no model, 10 seeds each.
- **Ablation arms** on P2, P4, P5 (not saturated), 20 seeds each: `full`, `no_screen`, `no_diag`, `sync_sizing`.
- **Controller arm:** `full --controller uvlo` on P1 and P4, 10 seeds.
- **Post-hoc jobs:**
  - screen audit of at least 30 rejected structures;
  - long-transient H4 on every selected design;
  - MC with 200 samples on one design per spec;
  - timestep check.

Rough cost:
- model arms: about 3 x 60 runs at about 35 min;
- ablations: 4 x 60 runs;
- non-model arms: about 120 runs at about 35 min;
- controller arm: 20 runs.

That is about 3-4 days of machine time with 5-6 parallel jobs. Gemma's throughput is the bottleneck.
