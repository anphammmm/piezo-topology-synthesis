# Progress report: LLM-guided topology synthesis of piezoelectric harvesting interfaces

Status on 2026-11-30. Every number below comes from runs on Panda (CAIR), published on the `results`
branch of the repository, or from the logs of the first runs.

## 1. Goal

Automatically find the **structure** (connectivity) and component values of an interface circuit
between a piezoelectric transducer and a sensor-node load. The circuit must keep the supply in a
1.8-3.6 V window with small ripple, start within 0.4 s and settle, under six operating conditions that
vary load, excitation, frequency, piezo capacitance and temperature. Four further conditions are
**held out**: the method never sees them, and they are used only to check the final design.

## 2. Method (implemented, 276 unit tests)

1. **Gemma 4 31B proposes structures**, up to three per round. Each proposal is a JSON component list
   over R, C, L, diodes, switches and an ideal synchronous switch controller. Proposals are validated,
   including diode orientation, before any simulation. Repeated structures are detected by a canonical
   graph hash.
2. **Power screen**: the storage node is fixed at 1.8 V and the net power delivered into it is measured
   in short runs. For interfaces whose output current does not grow with storage voltage, net power at
   1.8 V of at least V^2/R_L is a **necessary condition** for holding 1.8 V. A screen run costs about one
   eighth of a full evaluation.
3. **Full evaluation**: 0.8 s cold-start LTspice transients on the six search conditions, then
   **sizing** by a (1+8) evolution strategy that runs while the model is reasoning.
4. Feedback to the model includes per-condition tables, screen powers and plain-language diagnoses.
5. After the search: held-out check, then a Monte Carlo robustness check (R +/-5 %, C +/-20 %,
   L +/-10 %, switch timing +/-2 % of a period).

The evaluation pipeline follows Zhao and Zhang (TCAD 2022): hash table, relaxed fast filter for unsized
topologies, and feasibility sizing. The proposer is a pretrained language model instead of a policy
network trained per specification.

## 3. Results so far

### 3.1 Calibration (smoke test, corrected device models)

26 simulations, 32 s wall time with 8 in parallel (about 4.7 s of simulator time per simulation).

| | search conditions passed | held-out passed |
|---|---|---|
| Reference: full-bridge rectifier, 4 Schottky, 2.2 uF | 1 / 6 (S6) | 1 / 4 (H2) |
| Witness: hand-designed SSHI + bridge + 3.3 V zener clamp | 6 / 6 | 3 / 4 (fails only "settled" at H4, 85 C) |

Reference failures, all consistent with the FBR power limit:
- S2 and S4: mean output 1.76 V and 1.51 V, below 1.8 V.
- S3 and H3: overvoltage, 5.7 V and 6.9 V.
- S1 and S5: inside the voltage window but not settled at 0.8 s.

The specification is therefore **feasible but not trivial**: the standard circuit fails it, and an
expert circuit meets it on the search conditions. The held-out set is not trivial either: it catches
the witness at H4.

### 3.2 The screen agrees with full simulation (6 / 6 cases)

| circuit | cond. | net power at 1.8 V | load need | ratio | gain over ideal FBR | screen predicts | simulated mean V(out) |
|---|---|---|---|---|---|---|---|
| FBR | S2 | 20.8 uW | 21.6 uW | 96 % | 0.82 | < 1.8 V | 1.76 V |
| FBR | S4 | -0.1 uW | 3.2 uW | -3 % | -0.01 | < 1.8 V | 1.51 V |
| FBR | S6 | 13.8 uW | 9.8 uW | 141 % | 0.66 | >= 1.8 V | 1.93 V |
| Witness | S2 | 54.3 uW | 21.6 uW | 251 % | 2.14 | >= 1.8 V | 3.35 V |
| Witness | S4 | 31.4 uW | 3.2 uW | 968 % | 3.44 | >= 1.8 V | 3.37 V |
| Witness | S6 | 50.6 uW | 9.8 uW | 516 % | 2.40 | >= 1.8 V | 3.38 V |

- The near-miss of the reference at S2 (96 % of the need gives 1.76 V) is predicted correctly.
- The slightly negative value at S4 is physical, not a sign error. The open-circuit voltage (1.9 V) is
  below 1.8 V plus two diode drops, so the bridge never conducts and only reverse leakage flows.
- The witness reaches 2.1-3.4x the ideal full-bridge power. That is the range reported for SSHI-type
  interfaces; the bias-flip rectifier of Ramadass and Chandrakasan (JSSC 2010) reports more than 4x.

### 3.3 Pilot search (earlier version, before screen and diagnoses)

- Model calls took 110-220 s each, with 4.6k-8.7k completion tokens.
- The model named sensible structures (SSHI with clamp, SECE, synchronous bridge). However, **all four
  connected the zener clamp backwards**, pinning the output near 0.66 V; one also reversed two bridge
  diodes.
- Value tuning could not fix a wiring error, and the run stopped on stagnation after 20 min.

This motivated three changes: diode-orientation validation, the screen, and diagnoses that name
symptoms such as "the output never exceeds 0.9 V".

### 3.4 First run of the full method (2026-11-27, seed 1)

- **Spec met on all six search conditions** after 404 s and 249 simulations (51 of them screen runs),
  with 2 model calls (17.8k completion tokens). Total: 531 simulations and 11 min, including the
  held-out and Monte Carlo checks.
- **Proposals:** round 1 brought three valid structures: SSHI + bridge + zener clamp, bridge + clamp,
  and SSHI + bridge. The screen correctly rejected bridge + clamp, which has the reference's power
  ratios. With the proposed values, the clamped SSHI met only 1 of 6 conditions; the evolution strategy
  raised it to 5/6 after 2 generations and 6/6 after 4 (32 evaluations), while the model was still
  answering round 2.
- **Selected design:** SSHI (L = 10 mH, at the upper limit; t_on = 55 us, about 1.11 x pi*sqrt(L*Cp)),
  full Schottky bridge, C = 2.0 uF, 3.3 V zener clamp.
- **Held-out:** 3/4 pass. H4 (85 C, heavy load) fails only "settled" (89 mV drift vs 20 mV allowed), the
  same check the hand-made witness fails.
- **Monte Carlo (16 samples):** 100 % pass on S1-S6 and H1-H3; 25 % on H4.
- **Caveat:** the model's first proposal is the textbook structure. This specification therefore tests
  completing and sizing a known mechanism, not inventing one (see open questions).
- **Fix made afterwards:** the loop now stops as soon as sizing meets the spec, instead of waiting for
  the model's next answer and evaluating it.

### 3.5 Campaign (2026-11-27): 8 variants x 5 seeds, 40 runs

| variant | spec met (search) | + held-out | sims to success, median [min-max] | wall min | model min | MC pass |
|---|---|---|---|---|---|---|
| full | 5/5 | 1/5 | 147 [27-291] | 11.1 | 6.4 | 50 % |
| no_screen | 5/5 | 0/5 | 156 [12-558] | 11.2 | 6.4 | 0 % |
| no_diag | 5/5 | 2/5 | 27 [27-303] | 10.7 | 6.9 | 25 % |
| single | 5/5 | 2/5 | 237 [27-699] | 13.8 | 8.1 | 31 % |
| coord | 5/5 | 2/5 | 27 [27-87] | 10.7 | 7.5 | 38 % |
| no_think | 5/5 | 0/5 | 165 [87-549] | 7.4 | 1.6 | 6 % |
| audit | 5/5 | 1/5 | 27 [27-1251] | 10.3 | 6.6 | 31 % |
| random | 0/5 | 0/5 | - | 6.1 | 0 | 0 % |

(MC pass: median fraction of Monte Carlo samples passing all ten conditions.)

- **Model vs random:** 35/35 model-based runs met the search spec, 0/5 random runs did (full vs random,
  two-sided Fisher exact p = 0.008).
- **Ablations do not separate.** Smallest Fisher p over all pairs of model variants, on either success
  measure, is 0.44. Simulations to success are bimodal: in 13/35 runs the first proposal met the spec with
  the model's own values (27 simulations). The rest needed sizing (16 runs) or a value refinement (2).
- **Every selected design is the same family:** parallel SSHI + Schottky full bridge + 3.3 V zener clamp
  (29 with one inductor, 6 with an extra inductor).
- **Held-out:** 8/35 pass all ten conditions. Every failure is H4 (85 C, heavy load), always on "settled"
  and in 12 runs also on ripple. Monte Carlo median pass is 100 % on every condition except H4 (25 %).
- **Screen:** it rejected 27 of 70 structures. In the audit, 3 rejected structures were sized anyway and
  0 met the spec. All three were far below the threshold, so the audit does not test the relaxation.
- **Validation** rejected 5 of 90 proposals.
- **Cost:** a full-method run takes about 11 min wall time, of which 6.4 min is the model. It uses 2 model
  calls, 8.6k completion tokens and 315 simulations; screen runs are about 8 % of the simulations.
- **Protocol flaw found:** the random baseline stopped on "stagnation" after 5 rounds (353 simulations),
  not at the 3000-simulation budget. It is fixed (stagnation off for random); the benchmark (3.6) ran
  random at the full budget on all five specs and it met none (0/15).

### 3.6 Benchmark of five specifications (2026-11-28, `runs/bench2`, 115 runs)

Variants: **full** = neutral prompt (neutral-2: no textbook fragments, full syntax example), five seeds;
**hinted** = original prompt, five seeds; **random** = model-free, three seeds; equal budget (3000
simulations, 1 h). Search spec met / runs (also held-out), median simulations to the first success:

| spec | full | hinted | random |
|---|---|---|---|
| P1 sensor supply 1.8-3.6 V | 4/5 (1), 63 | 5/5 (1), 27 | 0/3 |
| P2 4.5-5.5 V rail | 0/5 | 2/5 (0), 1818 | 0/3 |
| P3 very weak excitation | 0/5 | 2/5 (1), 756 | 0/3 |
| P4 50-200 Hz, Cp +/-30 % | 2/5 (2), 588 | 5/5 (4), 105 | 0/3 |
| P5 ripple <= 20 mV, start <= 0.15 s | 1/5 (0), 1629 | 0/5 | 0/3 |
| **pooled** | **7/25 (3)** | **14/25 (6)** | **0/15** |

- Both model variants beat random (Fisher two-sided: full p = 0.03, hinted p = 0.0003).
- Full vs hinted: p = 0.08, not significant at 5 seeds, but in the same direction on P1-P4. The prompt
  hints carry part of the campaign's success; the campaign (3.5) used the hinted prompt.
- New structures: P2 hinted runs composed a ~5 V clamp from the 3.3 V zener and 3-4 silicon diodes; one P5
  neutral run met P5 (no hinted run did) with a two-stage RC output filter.
- H4 (85 C, heavy load) is still the common held-out failure.
- Invalid proposals: full 4/214, hinted 2/185. The first neutral prompt (neutral-1, R-C-only example) had
  75 % invalid proposals; those 25 runs are in `runs/bench2_superseded/` and are not used. The no_screen and
  no_diag variants in `runs/bench2` also used neutral-1 and are **not** valid.
- The spec check mislabelled P3 as unproven: a textbook SSHI + bridge + zener with other values meets it.

### 3.7 Benchmark v3, main wave (2026-11-30, `runs/bench3`, 300 runs)

Response to an external TCAD-style review (`docs/reviews/2026-11-29-tcad-review.md`). New: spec **P6**
(2.5-3.6 V at 60 Hz, never used while developing the prompt), stronger baselines, 10 seeds per arm and
spec, one sizing cap of 48 evaluations per structure in every arm, stratified statistics.

Arms: **full** = the method with the neutral prompt; **hinted** = the method with the original prompt
(textbook fragments); **oneshot** = one model call, no feedback, then the same screen and sizing;
**template** = no model, 12 known interface families (full bridge, doubler, parallel and series SSHI,
SECE, SSHC, each with and without a 3.3 V zener clamp), same screen and sizing; **random** = no model,
random circuits. Search spec met / 10 (also held-out), median simulations to the first success:

| spec | full | hinted | oneshot | template | random |
|---|---|---|---|---|---|
| P1 sensor supply 1.8-3.6 V | 7 (1), 147 | 10 (3), 150 | 1 (0) | 10 (0), 234 | 0 |
| P2 4.5-5.5 V rail | 3 (0), 867 | 3 (0), 1809 | 0 | 0 | 0 |
| P3 very weak excitation | 4 (3), 420 | 7 (3), 783 | 1 (0) | 0 | 0 |
| P4 50-200 Hz, Cp +/-30 % | 8 (7), 198 | 10 (8), 198 | 0 | 7 (6), 897 | 0 |
| P5 ripple <= 20 mV, start <= 0.15 s | 0 | 0 | 0 | 0 | 0 |
| P6 low-frequency supply 2.5-3.6 V | 7 (7), 39 | 10 (10), 33 | 4 (4) | 10 (10), 234 | 0 |
| **total / 60** | **29** | **40** | **6** | **27** | **0** |

Exact conditional test stratified by spec, Holm-adjusted over the six comparisons: full vs random
p < 0.0001; full vs oneshot p < 0.0001; **full vs template p = 0.80**; full vs hinted p = 0.027;
hinted vs template p = 0.0001.

- **The template library matches the model where a textbook family suffices** (P1, P4, P6) and **fails
  where none does** (P2, P3: 0/10 against 3/10 and 4/10 for full). The value of the language model is
  therefore on specifications outside the known families; the pooled comparison hides this.
- **The prompt hints help** (40/60 against 29/60, p = 0.027): the earlier P1 campaign (3.5) used the
  hinted prompt, so its 35/35 overstates what the method does without hints.
- **oneshot fails mostly on wiring, not on ideas**: 540 of its invalid proposals put the zener clamp
  backwards (`["out","0"]`), which the neutral prompt no longer explains; 22/60 oneshot runs had no valid
  proposal at all. full recovers through the validation message in the next round (3 % invalid). The
  full-vs-oneshot gap therefore measures validation feedback as much as simulation feedback; a
  "oneshot + validation repair" arm would separate them.
- **P5 is unsolved by every arm** (0/50 here and in bench2): probably infeasible with this component
  vocabulary. **P6 is textbook-solvable** (template 10/10).
- Every arm records prompt version, controller, baseline and sizing cap in `run_meta.json`; no run was
  left incomplete.

## 4. Problems found and fixed on the way

| problem | effect | fix |
|---|---|---|
| Schottky model without temperature parameters | saturation current near the piezo current at 85 C; every circuit collapsed under H4 | EG = 0.69, XTI = 2 |
| zener clamp wired backwards by the model | output pinned at 0.66 V in every proposal | rejected at validation with the correct orientation; prompt states it |
| LTspice .raw waveform files kept for every simulation | a campaign of about 10^5 simulations filled the shared /work volume; the first campaign's jobs ended in Error | .raw deleted once measured; cleanup script; free-space warning |
| neutral prompt v1 showed only R and C in its JSON example | 75 % of proposals malformed (`"value": "DSCH"` for diodes) | neutral-2 example shows every field; WARNING above 20 % invalid; prompt version in run_meta |
| results branch kept files moved aside on Panda, then (first fix) dropped run folders published from another Panda folder | stale outcomes mixed with new runs; runs/exp vanished from the branch (still in history) | mirror only inside run folders present locally |
| Claude Code cannot run on Panda | Panda blocks claude.ai and api.anthropic.com | code and results exchanged through GitHub (`panda_sync.ipynb`, `results` branch) |

## 5. Next steps

1. ~~One single search run~~: done, see 3.4.
2. ~~**Campaign**~~ (done, see 3.5; random at full budget in 3.6): 8 variants x 5 seeds at an equal budget of 3000 simulations per run. Variants are: full
   method; no screen; no diagnoses; one proposal per round; coordinate-search sizing; no model
   reasoning; a random-circuit baseline; and a screen audit.
3. **Metrics**, chosen after a literature review (section "Literature Review" of the paper):
   - success rate on search and on all conditions;
   - simulations and time to the first success;
   - invalid-proposal rate;
   - screen accuracy (audit);
   - power gain over the ideal full bridge;
   - Monte Carlo pass rate;
   - novelty of the selected structure.
4. ~~Write the results paragraphs of the paper~~: done; only the author list is still marked `\pending`.
5. ~~Benchmark of five specifications~~: done, see 3.6 (P2 4.5-5.5 V rail; P3 very weak excitation; P4
   50-200 Hz and Cp +/-30 %; P5 ripple <= 20 mV with start <= 0.15 s).
6. **H4 gap**: P4 puts the hot, heavy-load corner in the search set.
7. ~~Benchmark~~: done, see 3.6 and 3.7.
8. **Benchmark v3, remaining waves:** ablation (full, no_screen, no_diag, sync_sizing; 20 seeds; on P2, P4
   and P3 instead of the infeasible P5, pending decision) and the controller arm (full with a UVLO
   controller model on P1 and P4, after one test run checks LTspice convergence). Then the screen audit
   (30 rejected structures), H4 with a 3 s transient, and Monte Carlo with 200 samples.
9. Possibly a "oneshot + validation repair" arm, and a second language model.

## 6. Open questions for discussion

- The synchronous controller is ideal apart from timing perturbations. Should a real peak-detector
  block be modelled before submission?
- SSHI-type circuits are textbook knowledge, so success on this specification shows recombination, not
  invention. A second specification whose solution is not a known circuit (for example a 5 V output
  that needs a step-up stage) would strengthen the novelty claim.
- Target venue. A workshop or mid-tier venue (e.g. MLCAD) is within reach after the neutral-2 ablations
  and more seeds. A TCAD/ICCAD/DAC-level paper additionally needs: 10-20 seeds per spec, stronger
  baselines (GA or Bayesian optimization over topologies, a one-shot LLM without simulator feedback, the
  textbook circuit sized with the same budget), a second language model, a non-ideal controller model,
  and ideally a hardware measurement of one or two selected designs.
