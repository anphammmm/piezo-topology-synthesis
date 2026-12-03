# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed8`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | uct-001 | new_topology | 15006812feee | screen_failed | S2 -32 % S4 -45 % S6 -13 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ee5167cbf907 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 6c9b139c88fc | screen_failed | S2 166 % S4 -12 % S6 125 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 2097576bbca8 | screen_failed |  | - | - | - | sim_failed |
| 2 | 2 | uct-005 | new_topology | 0843d6de7dc1 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fe3508a58381 | screen_failed | S6 -6 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | c73c390d3392 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 66fb0ffb9b22 | screen_failed | S2 -181550 % S4 -266985 % S6 -56379 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 17e00e18ed82 | screen_failed | S2 -960 % S4 -1411 % S6 -605 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 2a0c2ab17d89 | screen_failed |  | - | - | - | sim_failed |
| 4 | 2 | uct-011 | new_topology | 1929b364ad93 | screen_failed | S2 -386 % S4 -568 % S6 -222 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 07567243c217 | screen_failed | S2 -1719 % S4 -2521 % S6 -822 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | ff9a23afdd7d | screen_failed | S2 -334812 % S4 -492362 % S6 -106808 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ef82de3f62c9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 847dab1519aa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | ac801e4ea5f0 | screen_failed | S2 -664957 % S4 -977878 % S6 -195576 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fac3b3fa9801 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 5a4ff12f1e5b | screen_failed | S2 -8218 % S4 -12084 % S6 -3108 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 571ef6ce375b | screen_failed | S2 -447598 % S4 -658232 % S6 -131653 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 6b75e75bb537 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | e992310ae594 | screen_failed | S2 -27 % S4 -39 % S6 -10 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | e489ca119d52 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 80cec639e431 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 9b46c8a3e116 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 64208d37f36c | screen_failed | S2 -23 % S4 -34 % S6 -15 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 5edbc0756393 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | e1b9f5e94c13 | evaluated | S2 365 % S4 425 % S6 227 % | c0001 | 0/6 | 1.40 | sim_failed / slow_start / not_settled / ripple |
| 10 | 1 | uct-028 | new_topology | 1104e1091825 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | f29446bf7314 | screen_failed | S2 -585449 % S4 -860955 % S6 -172191 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 2d92bfdef603 | screen_failed | S2 -42 % S4 -61 % S6 -66 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 962bcaff9155 | screen_failed | S2 -24 % S4 -36 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | abd17ff9d5aa | screen_failed | S2 -19 % S4 -28 % S6 3 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | f49ae442a1f2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 12272e9cbbc6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 1643afa070f0 | screen_failed | S2 -406432 % S4 -597704 % S6 -129562 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 11b18b6c5f6b | screen_failed | S2 -216 % S4 -278 % S6 -124 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 3da30ec39efc | screen_failed | S2 1 % S4 1 % S6 5 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 5f7d1bff3fd3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 3ddecc5a932e | screen_failed | S2 -20 % S4 -29 % S6 -7 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 4c286a2b2c9a | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | dd3401e62105 | screen_failed | S2 -114145 % S4 -167877 % S6 -48218 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 511804602b9a | screen_failed | S2 -12092 % S4 -17770 % S6 -3835 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 37231da780c7 | screen_failed | S2 -198 % S4 -256 % S6 -121 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 58b2a9de5abb | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 74e7b131169e | screen_failed | S2 -13 % S4 -21 % S6 -2 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | edf87b823ba9 | screen_failed | S2 -114231 % S4 -167986 % S6 -48257 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | ce1ff2946e85 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | ee58ed974da8 | screen_failed | S2 -2 % S4 -2 % S6 2 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 6a72c31cbd67 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 447c870bd02d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | d13e25e982d5 | evaluated | S2 103 % S4 101 % S6 62 % | c0050 | 0/6 | 0.67 | underpower / overvoltage / ripple |
| 18 | 1 | uct-052 | new_topology | 9797d33f027a | screen_failed | S2 -536654 % S4 -789197 % S6 -157842 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | f09f77ce1f58 | screen_failed | S2 -61 % S4 -90 % S6 -30 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 72668dc96354 | screen_failed | S2 -8512 % S4 -12518 % S6 -2751 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |
| 5 | 1 | 0 | - |
| 6 | 1 | 0 | - |
| 7 | 1 | 0 | - |
| 8 | 1 | 0 | - |
| 9 | 1 | 0 | - |
| 10 | 1 | 0 | - |
| 11 | 1 | 0 | - |
| 12 | 1 | 0 | - |
| 13 | 1 | 0 | - |
| 14 | 1 | 0 | - |
| 15 | 1 | 0 | - |
| 16 | 1 | 0 | - |
| 17 | 1 | 0 | - |
| 18 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-027 | 48 | 1.40 | -1.61 | c0016 | 0/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0000**: FBR reference (4x Schottky, 2.2 uF) (origin reference, topology 3b1b75bd21b9)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 2.2e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 38 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3765 s |
| model calls | 18 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1121 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 26326 s |
| simulation wall time | 3764 s |
| screening simulations | 651 |
| screening wall time | 489 s |
| value sizing wall time | 2976 s |
| designs proposed / invalid / duplicate | 54 / 0 / 0 |
| structures / passed the screen | 54 / 2 |

Value sizing runs while the model is thinking, so model and simulation times overlap.

## Files

| file | contents |
|---|---|
| selected/circuit.json, selected/<cond>.net | selected design and its exact netlist for every condition |
| proposals.csv | every design the model proposed and what happened to it (screen powers) |
| candidates.csv | every design evaluated (one row per design and condition set) |
| robust.json, reference_screen.json | Monte Carlo result; the reference's screen powers |
| measurements.csv | every measurement, per design and condition |
| checks.csv | every pass/fail decision with margin |
| candidates/<id>/circuit.json | each design's circuit |
| llm/iter-NN-a.json | prompts, replies and model reasoning (NN = round) |
| events.jsonl | timeline of the run |
| sims/<hash>/ | LTspice netlists, logs and waveforms |
| timing.json, outcome.json, spec.json, config.json | timing, result, spec and settings |
