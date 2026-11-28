# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/no_screen/seed5`. Stop reason: **stagnation**. Selected design: **c0021** (sync_full_bridge_zener).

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
| 1 | 1 | sync_bridge_zener |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 1 | 2 | fbr_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 3 | sync_half_zener_fixed |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 2 | 1 | sync_full_bridge_zener | new_topology | b8c15461bdb9 | evaluated |  | c0001 | 0/6 | 0.03 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | fbr_lc |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 2 | sync_lc |  |  | invalid | SYNC1: value='ton=0.0005,phase=0,edges=pos' is not a number / SYNC2: value='ton=0.0005,phase=0,edges=neg' is not a numbe | - | - | - | - |
| 3 | 3 | sece_boost |  |  | invalid | SYNC1: value='ton=0.0005,phase=0,edges=pos' is not a number / SYNC2: value='ton=0.0005,phase=0,edges=neg' is not a numbe | - | - | - | - |
| 4 | 1 | sync_boost_dual | new_topology | 17f756c5ecc5 | evaluated |  | c0050 | 0/6 | 6.45 | pinned |
| 5 | 1 | parallel_sshi_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | dual_sync_boost_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Z1: value='DZ33' is not a number / S1: ctrl must n | - | - | - | - |
| 7 | 1 | filtered_sync_bridge |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 8 | 1 | sync_bridge_high_cap_fixed |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 240 | 8439 |
| 2 | 1 | 222 | 7868 |
| 3 | 2 | 286 | 10016 |
| 4 | 1 | 245 | 8859 |
| 5 | 2 | 270 | 9859 |
| 6 | 2 | 247 | 9129 |
| 7 | 2 | 183 | 6551 |
| 8 | 2 | 236 | 8376 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sync_full_bridge_zener | 48 | 0.03 | 16.27 | c0021 | 0/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0021**: sync_full_bridge_zener (origin size, topology b8c15461bdb9)

```
S1 S pzp out ctrl=SYNC1
S2 S pzn 0 ctrl=SYNC1
S3 S pzp 0 ctrl=SYNC2
S4 S pzn out ctrl=SYNC2
SYNC1 SYNC ton=0.000516s phase=-0.0751 edges=pos
SYNC2 SYNC ton=0.001s phase=-0.0845 edges=neg
Cout C out 0 5.57e-07
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.32 | 2.35 | 64.7 | 0.0692 | 16.4 | 23 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.81 | 1.85 | 106 | 0.124 | 21.8 | 37 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.35 | 3.54 | 224 | 0.0242 | 5.11 | 165 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.62 | 1.63 | 21.1 | - | 2.63 | 4.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S5 | 2.36 | 2.39 | 62 | 0.0864 | 11.9 | 17.3 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.01 | 2.04 | 57.1 | 0.0844 | 12.3 | 17 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.73 | 1.74 | 37.6 | - | 6.34 | 9.41 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| H2 | 2.46 | 2.5 | 83.5 | 0.0535 | 27.6 | 40.8 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.34 | 3.63 | 317 | 0.0242 | 1.12 | 284 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.01 | 2.05 | 89.3 | 0.0842 | 20.3 | 31.4 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0021: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.0647 | <= 0.02 | -2.23 |
| search | S2 | ripple | 0.106 | <= 0.02 | -4.28 |
| search | S3 | ripple | 0.224 | <= 0.02 | -10.20 |
| search | S4 | vout_min | 1.62 | >= 1.8 | -0.10 |
| search | S4 | ripple | 0.0211 | <= 0.02 | -0.06 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S5 | ripple | 0.062 | <= 0.02 | -2.10 |
| search | S6 | ripple | 0.0571 | <= 0.02 | -1.85 |
| heldout | H1 | vout_min | 1.73 | >= 1.8 | -0.04 |
| heldout | H1 | ripple | 0.0376 | <= 0.02 | -0.88 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H2 | ripple | 0.0835 | <= 0.02 | -3.17 |
| heldout | H3 | vout_max | 3.63 | <= 3.6 | -0.01 |
| heldout | H3 | ripple | 0.317 | <= 0.02 | -14.83 |
| heldout | H4 | ripple | 0.0893 | <= 0.02 | -3.46 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2101 s |
| model calls | 14 |
| time in model calls | 1928 s |
| prompt tokens | 58585 |
| completion tokens | 69097 |
| of which reasoning tokens | not reported |
| simulations run | 474 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3041 s |
| simulation wall time | 410 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 249 s |
| designs proposed / invalid / duplicate | 12 / 10 / 0 |
| structures / passed the screen | 2 / 0 |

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
