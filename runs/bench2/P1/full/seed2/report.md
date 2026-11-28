# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P1/full/seed2`. Stop reason: **stagnation**. Selected design: **c0048** (ssh_full_bridge_zener).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | greinacher_doubler |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Z1: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 1 | 2 | sshi_fbr |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 3 | fbr_zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 2 | 1 | sshi_zener_fixed | new_topology | 807f6db821bf | screen_failed | S2 -4 % S4 -29 % S6 -16 % | - | - | - | underpower |
| 3 | 1 | sshi_bridge_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | sshi_bridge_zener_v2 |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | ssh_full_bridge_zener | new_topology | 3bc74616a622 | evaluated | S2 174 % S4 456 % S6 333 % | c0001 | 1/6 | 19.35 | slow_start / not_settled / ripple |
| 6 | 1 | resonant_ssh_full_bridge_zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | resonant_sshi_full_bridge |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 1 | ssh_full_bridge_lc_filter |  |  | invalid | S1: value='SYNC1' is not a number / D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSC | - | - | - | - |
| 9 | 1 | ssh_bridge_lc_filter_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 10 | 1 | ssh_bridge_lc_filter |  |  | invalid | S1: value='SYNC1' is not a number / D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSC | - | - | - | - |
| 10 | 2 | ssh_resonant_flip |  |  | invalid | S1: value='SYNC1' is not a number / D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSC | - | - | - | - |
| 11 | 1 | ssh_bridge_lc_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 12 | 1 | ssh_bridge_lc_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 335 | 12417 |
| 2 | 2 | 330 | 11808 |
| 3 | 2 | 191 | 6911 |
| 4 | 2 | 258 | 9150 |
| 5 | 1 | 249 | 8973 |
| 6 | 2 | 202 | 7429 |
| 7 | 2 | 174 | 6319 |
| 8 | 2 | 221 | 8016 |
| 9 | 2 | 186 | 6517 |
| 10 | 2 | 271 | 9632 |
| 11 | 2 | 215 | 7601 |
| 12 | 2 | 110 | 3931 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ssh_full_bridge_zener | 48 | 19.35 | 68.22 | c0048 | 4/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0048**: ssh_full_bridge_zener (origin size, topology 3bc74616a622)

```
SYNC1 SYNC ton=0.000198s phase=0.00777 edges=both
S1 S pzp pzn ctrl=SYNC1
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzn DSCH
D4 D 0 pzp DSCH
C1 C out 0 8.5e-07
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.32 | 3.34 | 43.9 | 0.0735 | 33.5 | 82.3 | ok | ok | ok | ok | ok |
| S2 | 2.54 | 2.56 | 51.4 | 0.093 | 42.9 | 70.4 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.39 | 3.42 | 63.3 | 0.0286 | 5.22 | 204 | ok | ok | **FAIL** | ok | ok |
| S4 | 2.83 | 2.85 | 25 | 0.148 | 8.03 | 34.8 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.35 | 43.6 | 0.0914 | 23.5 | 65.9 | ok | ok | ok | ok | ok |
| S6 | 3.18 | 3.19 | 41.3 | 0.0792 | 30.6 | 72.6 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.83 | 2.84 | 29.1 | 0.124 | 17 | 44.8 | ok | ok | ok | ok | ok |
| H2 | 3.33 | 3.35 | 48.8 | 0.0608 | 50.4 | 105 | ok | ok | ok | ok | ok |
| H3 | 3.38 | 3.4 | 59.2 | 0.0271 | 1.14 | 261 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.23 | 2.25 | 54.1 | 0.139 | 24.9 | 60.8 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0048: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 88 % |
| S2 | 50 % |
| S3 | 0 % |
| S4 | 56 % |
| S5 | 88 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 62 % |
| H3 | 0 % |
| H4 | 44 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| search | S3 | ripple | 0.0633 | <= 0.05 | -0.27 |
| heldout | H3 | ripple | 0.0592 | <= 0.05 | -0.18 |
| heldout | H4 | ripple | 0.0541 | <= 0.05 | -0.08 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2970 s |
| model calls | 23 |
| time in model calls | 2743 s |
| prompt tokens | 80446 |
| completion tokens | 98704 |
| of which reasoning tokens | not reported |
| simulations run | 495 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3672 s |
| simulation wall time | 506 s |
| screening simulations | 27 |
| screening wall time | 16 s |
| value sizing wall time | 297 s |
| designs proposed / invalid / duplicate | 15 / 13 / 0 |
| structures / passed the screen | 2 / 1 |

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
