# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed8`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | heavy load | 50 | 100 | 25 | 150 | 27 |
| S3 | search | strong excitation, light load | 100 | 100 | 25 | 2.2e+03 | 27 |
| S4 | search | weak excitation | 30 | 100 | 25 | 1e+03 | 27 |
| S5 | search | low frequency | 40 | 80 | 25 | 470 | 27 |
| S6 | search | Cp +20 %, hot | 50 | 100 | 30 | 330 | 60 |
| H1 | held-out | weak excitation, mid load | 35 | 100 | 25 | 470 | 27 |
| H2 | held-out | high frequency, Cp −15 % | 60 | 120 | 21.2 | 220 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 120 | 100 | 25 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 50 | 100 | 25 | 200 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | uct-001 | new_topology | 15006812feee | screen_failed | S2 -10 % S4 -53 % S6 -21 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ee5167cbf907 | screen_failed | S2 -0 % S4 -3 % S6 4 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 6c9b139c88fc | screen_failed | S2 83 % S4 -33 % S6 50 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 2097576bbca8 | screen_failed |  | - | - | - | sim_failed |
| 2 | 2 | uct-005 | new_topology | 0843d6de7dc1 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fe3508a58381 | screen_failed |  | - | - | - | sim_failed |
| 3 | 1 | uct-007 | new_topology | c73c390d3392 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 66fb0ffb9b22 | screen_failed | S2 -40048 % S4 -266985 % S6 -90875 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 17e00e18ed82 | screen_failed | S2 -418 % S4 -2790 % S6 -934 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 2a0c2ab17d89 | screen_failed |  | - | - | - | sim_failed |
| 4 | 2 | uct-011 | new_topology | 1929b364ad93 | screen_failed | S2 -166 % S4 -1109 % S6 -366 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 07567243c217 | screen_failed | S2 -615 % S4 -4099 % S6 -1349 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | ff9a23afdd7d | screen_failed | S2 -73854 % S4 -492362 % S6 -170276 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ef82de3f62c9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 847dab1519aa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | ac801e4ea5f0 | screen_failed | S2 -146682 % S4 -977878 % S6 -322700 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fac3b3fa9801 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 5a4ff12f1e5b | screen_failed | S2 -2049 % S4 -13660 % S6 -4862 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 571ef6ce375b | screen_failed | S2 -98740 % S4 -658264 % S6 -217227 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 6b75e75bb537 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | e992310ae594 | screen_failed | S2 -7 % S4 -49 % S6 -16 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | e489ca119d52 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 80cec639e431 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 9b46c8a3e116 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 64208d37f36c | screen_failed | S2 -5 % S4 -36 % S6 -16 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 5edbc0756393 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | e1b9f5e94c13 | evaluated | S2 165 % S4 418 % S6 320 % | c0001 | 0/6 | -7.14 | sim_failed / slow_start / not_settled / ripple |
| 10 | 1 | uct-028 | new_topology | 1104e1091825 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | f29446bf7314 | screen_failed | S2 -129143 % S4 -860955 % S6 -284115 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 9aece2c6877b | screen_failed | S2 -112 % S4 -552 % S6 -156 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | fd82d50a7ea1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | ee09b17e61d6 | screen_failed | S2 -8 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | c5be70e1a4a3 | screen_failed | S2 -151 % S4 -1004 % S6 -331 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | c7616287f37f | screen_failed | S2 -4 % S4 -32 % S6 -10 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | d60b3831501f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 422f4cd260be | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 8c0ab65427bf | screen_failed | S2 -2 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 37ab4a26b471 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 60e32a8f38f7 | screen_failed | S2 -87377 % S4 -582517 % S6 -200696 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 3122fd0df7ba | screen_failed | S2 -110 % S4 -733 % S6 -249 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 8356740ab555 | screen_failed | S2 -11535 % S4 -76903 % S6 -25378 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 6c64f8be4c8a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-027 | 48 | -7.14 | -9.04 | c0040 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3795 s |
| model calls | 15 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 971 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 28443 s |
| simulation wall time | 3795 s |
| screening simulations | 507 |
| screening wall time | 370 s |
| value sizing wall time | 3123 s |
| designs proposed / invalid / duplicate | 42 / 0 / 0 |
| structures / passed the screen | 42 / 1 |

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
