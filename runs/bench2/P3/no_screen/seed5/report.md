# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/no_screen/seed5`. Stop reason: **search_spec_met**. Selected design: **c0138** (sshi_lc_filter).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sshi_rectifier |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |
| 1 | 2 | dual_boost |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |
| 2 | 1 | sshi_rectifier_v2 |  |  | invalid | D1: type 'DSCH' is not allowed (use R, C, L, D, S, SYNC) / D2: type 'DSCH' is not allowed (use R, C, L, D, S, SYNC) / D3 | - | - | - | - |
| 2 | 2 | sshi_rectifier_v3 | new_topology | 6e6749432f4c | evaluated |  | c0001 | 0/6 | -3.85 | underpower / overvoltage / not_settled / ripple |
| 2 | 3 | sync_rectifier_boost | new_topology | 2b56df88e003 | evaluated |  | c0002 | 0/6 | 6.45 | pinned |
| 3 | 1 | sshi_fbr_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | sshi_rectifier_v4 | modify_topology | 40eae91a637a | evaluated |  | c0051 | 4/6 | 67.44 | ripple |
| 5 | 1 | sshi_doubler_fixed | new_topology | a083de3687b6 | evaluated |  | c0092 | 0/6 | 6.45 | pinned |
| 6 | 1 | sshi_filtered | modify_topology | c2996e3d6878 | evaluated |  | c0101 | 1/6 | 10.48 | underpower / slow_start / not_settled / ripple |
| 7 | 1 | sshi_lc_filter | modify_topology | 797ef4cba6c7 | evaluated |  | c0134 | 4/6 | 67.21 | not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 322 | 11794 |
| 2 | 1 | 276 | 10110 |
| 3 | 2 | 190 | 6798 |
| 4 | 2 | 196 | 7293 |
| 5 | 2 | 228 | 8278 |
| 6 | 1 | 186 | 6556 |
| 7 | 2 | 205 | 7334 |
| 8 | 1 | 211 | 7641 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_rectifier_v3 | 48 | -3.85 | 67.38 | c0021 | 4/6 |
| c0051 | sshi_rectifier_v4 | 48 | 67.44 | 79.30 | c0096 | 5/6 |
| c0101 | sshi_filtered | 32 | 10.48 | 64.50 | c0107 | 4/6 |
| c0134 | sshi_lc_filter | 8 | 67.21 | 90.59 | c0138 | 6/6 |

143 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0138**: sshi_lc_filter (origin size, topology 797ef4cba6c7)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=SYNC1
SYNC1 SYNC ton=4.94e-05s phase=-0.0304 edges=both
D1 D pzp n_rec DSCH
D2 D pzn n_rec DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_rec out 0.000463
D5 D 0 out DZ33
Cout C out 0 4.91e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.35 | 20.5 | 0.162 | 1.11 | 26.6 | ok | ok | ok | ok | ok |
| S2 | 3.33 | 3.34 | 20.6 | 0.163 | 1.64 | 26.6 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 45.1 | 0.0419 | 0.518 | 92.9 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.32 | 12.8 | 0.273 | 0.5 | 17.3 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 21.4 | 0.197 | 1.11 | 22.1 | ok | ok | ok | ok | ok |
| S6 | 3.31 | 3.32 | 19.4 | 0.223 | 1.1 | 24.8 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.34 | 16.9 | 0.203 | 0.738 | 22 | ok | ok | ok | ok | ok |
| H2 | 3.34 | 3.35 | 21.7 | 0.124 | 1.64 | 33.4 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 44.8 | 0.0368 | 0.113 | 122 | ok | ok | ok | ok | ok |
| H4 | 3.25 | 3.31 | 166 | 0.303 | 1.55 | 24.7 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0138: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 81 % |
| S2 | 94 % |
| S3 | 88 % |
| S4 | 62 % |
| S5 | 100 % |
| S6 | 81 % |
| H1 | 100 % |
| H2 | 75 % |
| H3 | 56 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.166 | <= 0.05 | -2.32 |
| heldout | H4 | settled | 0.226 | <= 0.02 | -10.28 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2650 s |
| model calls | 13 |
| time in model calls | 1816 s |
| prompt tokens | 63711 |
| completion tokens | 65804 |
| of which reasoning tokens | not reported |
| simulations run | 1026 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12427 s |
| simulation wall time | 1750 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 1007 s |
| designs proposed / invalid / duplicate | 10 / 4 / 0 |
| structures / passed the screen | 6 / 0 |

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
