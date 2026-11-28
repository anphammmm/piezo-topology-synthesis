# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/no_screen/seed1`. Stop reason: **stagnation**. Selected design: **c0004** (Piezo_Doubler).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 4.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 5.5 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 4.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 100 | 25 | 2.2e+03 | 27 |
| S2 | search | heavy load | 60 | 100 | 25 | 1e+03 | 27 |
| S3 | search | strong excitation, light load | 120 | 100 | 25 | 1e+04 | 27 |
| S4 | search | weak excitation | 40 | 100 | 25 | 4.7e+03 | 27 |
| S5 | search | low frequency | 50 | 80 | 25 | 3.3e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 100 | 30 | 2.2e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 45 | 100 | 25 | 3.3e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 120 | 21.2 | 1.5e+03 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 100 | 25 | 2.2e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 100 | 25 | 1.5e+03 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SSHI_FB |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | SyncBoost |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / SYNC1: value={'ton': 0.0001, 'edges': 'both', 'pha | - | - | - | - |
| 1 | 3 | Boost_Dual |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / SYNC1: value={'ton': 0.0001, 'edges': 'pos', 'phas | - | - | - | - |
| 2 | 1 | Bridge_Boost | new_topology | 18b5cb21c8d2 | evaluated |  | c0001 | 0/6 | 6.45 | pinned |
| 2 | 2 | SSHI_FullBridge | new_topology | fb1820b9f608 | evaluated |  | c0002 | 0/6 | 6.45 | pinned |
| 3 | 1 | Full_Wave_Boost | new_topology | c70091121f69 | evaluated |  | c0003 | 0/6 | 6.45 | pinned |
| 3 | 2 | Piezo_Doubler | new_topology | 6496daeb9558 | evaluated |  | c0004 | 0/6 | 6.45 | pinned |
| 3 | 3 | Half_Wave_Boost | new_topology | 1b961dc25a82 | evaluated |  | c0005 | 0/6 | 0.38 | sim_failed / pinned |
| 4 | 1 | Charge_Pump_Doubler |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 4 | 2 | Synchronous_Boost_Corrected |  |  | invalid | S1: value='SYNC1' is not a number / D1: value='DSCH' is not a number / S1: ctrl must name a SYNC component (got None) /  | - | - | - | - |
| 4 | 3 | Full_Bridge_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | Dual_Inductive_Boost_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 6 | 1 | Full_Wave_Boost_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 7 | 1 | SSHI_FullBridge_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 308 | 11109 |
| 2 | 1 | 295 | 10578 |
| 3 | 2 | 386 | 13591 |
| 4 | 2 | 284 | 10152 |
| 5 | 2 | 176 | 6471 |
| 6 | 2 | 347 | 12557 |
| 7 | 2 | 260 | 9071 |

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

6 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0004**: Piezo_Doubler (origin llm, topology 6496daeb9558)

```
D1 D pzp n1 DSCH
C1 C n1 pzn 1e-07
D2 D n1 out DSCH
C2 C out 0 2.2e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.00172 | 0.00183 | 0.225 | - | 1.35e-06 | 0.767 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.00158 | 0.00167 | 0.189 | - | 2.49e-06 | 0.767 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 0.00369 | 0.00395 | 0.511 | - | 1.37e-06 | 2.7 | **FAIL** | ok | ok | **FAIL** | ok |
| S4 | 0.00118 | 0.00126 | 0.161 | - | 2.98e-07 | 0.381 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.00184 | 0.00196 | 0.247 | - | 1.02e-06 | 0.824 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.00145 | 0.00155 | 0.188 | - | 9.59e-07 | 2.68 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.00132 | 0.0014 | 0.176 | - | 5.25e-07 | 0.466 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.00186 | 0.00198 | 0.237 | - | 2.3e-06 | 1.01 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 0.00424 | 0.00454 | 0.592 | - | 8.19e-07 | 3.15 | **FAIL** | ok | ok | **FAIL** | ok |
| H4 | 0.00138 | 0.00147 | 0.174 | - | 1.28e-06 | 13.5 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0004: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.00172 | >= 4.5 | -1.00 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.00158 | >= 4.5 | -1.00 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_min | 0.00369 | >= 4.5 | -1.00 |
| search | S3 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.00118 | >= 4.5 | -1.00 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.00184 | >= 4.5 | -1.00 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.00145 | >= 4.5 | -1.00 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.00132 | >= 4.5 | -1.00 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.00186 | >= 4.5 | -1.00 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_min | 0.00424 | >= 4.5 | -1.00 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 0.00138 | >= 4.5 | -1.00 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2314 s |
| model calls | 13 |
| time in model calls | 2057 s |
| prompt tokens | 73431 |
| completion tokens | 73529 |
| of which reasoning tokens | not reported |
| simulations run | 204 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1563 s |
| simulation wall time | 257 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 14 / 9 / 0 |
| structures / passed the screen | 5 / 0 |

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
