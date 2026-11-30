# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/full/seed8`. Stop reason: **time_budget**. Selected design: **c0102** (Hybrid_Sync_FBR).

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
| 1 | 1 | SSHI_Zener_Clamp | new_topology | 5dbdf815b760 | screen_failed | S2 -23 % S4 -33 % S6 -101 % | - | - | - | underpower |
| 2 | 1 | HalfBridge_SSHI | new_topology | 9375e33678a0 | screen_failed | S2 -20 % S4 -28 % S6 -25 % | - | - | - | underpower |
| 3 | 1 | FBR_SSHI_Zener | new_topology | 5dbdf815b760 | duplicate | same as SSHI_Zener_Clamp | - | - | - | - |
| 4 | 1 | SSHI_FBR_Clamp_Fixed | new_topology | 40eae91a637a | evaluated | S2 551 % S4 770 % S6 239 % | c0001 | 0/6 | -11.45 | underpower / slow_start / not_settled / ripple |
| 5 | 1 | SSHI_FBR_Refined_v2 | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 6 | 1 | FBR_Zener_Optimized | new_topology | ba973e766678 | evaluated | S2 223 % S4 161 % S6 61 % | c0050 | 4/6 | 64.35 | underpower |
| 7 | 1 | Parallel_SSHI_FBR_Corrected | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 8 | 1 | SSHI_Reduced_Clamp | new_topology | ea2bea07d459 | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 9 | 1 | SSHI_FBR_Corrected | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 10 | 1 | Hybrid_Sync_FBR | new_topology | 4ed7293c3236 | evaluated | S2 184 % S4 112 % S6 123 % | c0099 | 4/6 | 63.24 | underpower / not_settled / ripple |
| 11 | 1 | SSHI_Inductor_Corrected | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 241 | 8218 |
| 2 | 1 | 280 | 10478 |
| 3 | 1 | 277 | 6869 |
| 4 | 2 | 240 | 8524 |
| 5 | 2 | 200 | 7515 |
| 6 | 1 | 257 | 9486 |
| 7 | 2 | 329 | 7645 |
| 8 | 1 | 391 | 8036 |
| 9 | 1 | 325 | 5460 |
| 10 | 1 | 615 | 8144 |
| 11 | 2 | 216 | 8084 |
| 12 | 1 | 216 | 8503 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_Clamp_Fixed | 48 | -11.45 | -4.61 | c0042 | 0/6 |
| c0050 | FBR_Zener_Optimized | 48 | 64.35 | 64.35 | c0078 | 4/6 |
| c0099 | Hybrid_Sync_FBR | 48 | 63.24 | 77.41 | c0102 | 5/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0102**: Hybrid_Sync_FBR (origin size, topology 4ed7293c3236)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
S3 S 0 pzp ctrl=G2
S4 S 0 pzn ctrl=G1
G1 SYNC ton=0.001s phase=-0.107 edges=pos
G2 SYNC ton=0.000792s phase=-0.116 edges=neg
D_clamp D 0 out DZ33
Cout C out 0 9.15e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.21 | 2.23 | 36.2 | 0.129 | 14.8 | 20.4 | ok | ok | ok | ok | ok |
| S2 | 1.95 | 1.97 | 47.9 | 0.368 | 5.59 | 10.2 | ok | ok | ok | ok | ok |
| S3 | 3.36 | 3.38 | 29.1 | 0.04 | 2.41 | 56.2 | ok | ok | ok | ok | ok |
| S4 | 1.66 | 1.68 | 30.9 | - | 2.76 | 5.47 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 1.81 | 1.82 | 27.6 | 0.125 | 21.9 | 27.3 | ok | ok | ok | ok | ok |
| S6 | 1.92 | 1.94 | 49.9 | 0.179 | 18.5 | 34.6 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.95 | 1.96 | 34.1 | 0.232 | 8.07 | 12.2 | ok | ok | ok | ok | ok |
| H2 | 2.73 | 2.74 | 39 | 0.063 | 33.8 | 44.1 | ok | ok | ok | ok | ok |
| H3 | 3.36 | 3.39 | 47.3 | 0.0344 | 1.13 | 116 | ok | ok | ok | ok | ok |
| H4 | 1.74 | 1.76 | 40.8 | - | 6.43 | 12.5 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0102: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 62 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 100 % |
| S6 | 44 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 62 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | vout_min | 1.66 | >= 1.8 | -0.08 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 1.74 | >= 1.8 | -0.03 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3904 s |
| model calls | 17 |
| time in model calls | 3587 s |
| prompt tokens | 70607 |
| completion tokens | 96962 |
| of which reasoning tokens | not reported |
| simulations run | 1131 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 9862 s |
| simulation wall time | 1328 s |
| screening simulations | 75 |
| screening wall time | 46 s |
| value sizing wall time | 1064 s |
| designs proposed / invalid / duplicate | 11 / 0 / 5 |
| structures / passed the screen | 6 / 3 |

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
