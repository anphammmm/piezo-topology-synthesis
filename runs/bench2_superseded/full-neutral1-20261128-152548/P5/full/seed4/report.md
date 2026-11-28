# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/full/seed4`. Stop reason: **stagnation**. Selected design: **c0027** (sshi_bridge_zener_fixed).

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
| 1 | 1 | sshi_bridge_zener | new_topology | c157eb0b2087 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | sshi_bridge_zener_fixed | new_topology | c157eb0b2087 | duplicate | same as sshi_bridge_zener | - | - | - | - |
| 4 | 1 | sshi_bridge_zener_fixed | new_topology | c364d0f2b6ab | evaluated | S2 251 % S4 967 % S6 515 % | c0001 | 0/6 | -5.24 | underpower / slow_start / not_settled / ripple |
| 5 | 1 | sshi_bridge_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 2 | sshi_doubler |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | sshi_bridge_filtered |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | sshi_bridge_lc_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 1 | sshi_bridge_lc_filter_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 9 | 1 | sshi_bridge_lc_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 10 | 1 | sshi_bridge_lc_filter_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 266 | 9346 |
| 2 | 2 | 301 | 10662 |
| 3 | 2 | 184 | 6560 |
| 4 | 2 | 216 | 7761 |
| 5 | 2 | 353 | 12461 |
| 6 | 2 | 290 | 10301 |
| 7 | 2 | 190 | 7038 |
| 8 | 2 | 219 | 7790 |
| 9 | 2 | 208 | 7671 |
| 10 | 2 | 255 | 9165 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_bridge_zener_fixed | 48 | -5.24 | 21.04 | c0027 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0027**: sshi_bridge_zener_fixed (origin size, topology c364d0f2b6ab)

```
S1 S pzp n_sw ctrl=SYNC1
L1 L n_sw pzn 0.00076
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
DZ1 D 0 out DZ33
C1 C out 0 1.47e-06
SYNC1 SYNC ton=4.18e-05s phase=0.0736 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 30 | 0.117 | 34.4 | 103 | ok | ok | **FAIL** | ok | ok |
| S2 | 3.32 | 3.33 | 31.2 | 0.137 | 73.5 | 102 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.4 | 3.42 | 44.3 | 0.0519 | 5.25 | 212 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.36 | 3.37 | 18 | 0.193 | 11.3 | 60.6 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.36 | 3.38 | 29.7 | 0.143 | 24.1 | 82.2 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.36 | 3.37 | 30 | 0.128 | 34.2 | 92.9 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.36 | 21.3 | 0.172 | 24 | 71 | ok | ok | **FAIL** | **FAIL** | ok |
| H2 | 3.36 | 3.37 | 31 | 0.102 | 51.3 | 117 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 44 | 0.0472 | 1.15 | 266 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.1 | 3.15 | 93.9 | 0.198 | 48.2 | 89.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0027: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.03 | <= 0.02 | -0.50 |
| search | S2 | ripple | 0.0312 | <= 0.02 | -0.56 |
| search | S3 | ripple | 0.0443 | <= 0.02 | -1.22 |
| search | S4 | startup | 0.193 | <= 0.15 | -0.29 |
| search | S5 | ripple | 0.0297 | <= 0.02 | -0.49 |
| search | S6 | ripple | 0.03 | <= 0.02 | -0.50 |
| heldout | H1 | ripple | 0.0213 | <= 0.02 | -0.07 |
| heldout | H1 | startup | 0.172 | <= 0.15 | -0.15 |
| heldout | H2 | ripple | 0.031 | <= 0.02 | -0.55 |
| heldout | H3 | ripple | 0.044 | <= 0.02 | -1.20 |
| heldout | H4 | ripple | 0.0939 | <= 0.02 | -3.70 |
| heldout | H4 | startup | 0.198 | <= 0.15 | -0.32 |
| heldout | H4 | settled | 0.0797 | <= 0.01 | -6.97 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2682 s |
| model calls | 20 |
| time in model calls | 2483 s |
| prompt tokens | 72820 |
| completion tokens | 88755 |
| of which reasoning tokens | not reported |
| simulations run | 495 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3616 s |
| simulation wall time | 494 s |
| screening simulations | 27 |
| screening wall time | 16 s |
| value sizing wall time | 295 s |
| designs proposed / invalid / duplicate | 11 / 8 / 1 |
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
