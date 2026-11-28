# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P1/no_screen/seed1`. Stop reason: **stagnation**. Selected design: **c0042** (Synchronous_Bridge_Zener).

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
| 1 | 1 | FBR_Zener_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | SSHI_FBR_Zener_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 3 | SyncRect_Zener_Corrected |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 2 | 1 | Voltage_Doubler_Clamped | new_topology | 547a32c2a3ab | evaluated |  | c0001 | 0/6 | 6.55 | pinned |
| 3 | 1 | Corrected_Voltage_Doubler |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Z1: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 3 | 2 | Synchronous_Bridge_Fixed |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 4 | 1 | Synchronous_Bridge_Zener | new_topology | b8c15461bdb9 | evaluated |  | c0002 | 0/6 | 15.81 | underpower / slow_start / not_settled / ripple |
| 4 | 2 | FBR_Zener_Fixed | new_topology | dcbb1a972955 | evaluated |  | c0003 | 0/6 | 6.45 | pinned |
| 5 | 1 | Synchronous_Doubler_Fixed |  |  | invalid | sync1: value='ton=0.0005, phase=0, edges=pos' is not a number / sync2: value='ton=0.0005, phase=0.1, edges=pos' is not a | - | - | - | - |
| 6 | 1 | Synchronous_Bridge_LargeC |  |  | invalid | sync_pos: value='ton=0.000289, phase=-0.05, edges=pos' is not a number / sync_neg: value='ton=0.000283, phase=-0.0548, e | - | - | - | - |
| 6 | 2 | Greinacher_Doubler_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Z1: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 7 | 1 | Synchronous_Doubler_Zener_Fixed |  |  | invalid | D1: value='DSCH' is not a number / Z1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / Z | - | - | - | - |
| 8 | 1 | Filtered_Synchronous_Bridge_Fixed |  |  | invalid | S1: value='sync_pos' is not a number / S2: value='sync_pos' is not a number / S3: value='sync_neg' is not a number / S4: | - | - | - | - |
| 9 | 1 | Synchronous_Symmetric_Doubler_Fixed |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 10 | 1 | Synchronous_Doubler_Clamped_Fixed |  |  | invalid | sync_pos: value='ton=0.0005, phase=0, edges=pos' is not a number / sync_neg: value='ton=0.0005, phase=0, edges=neg' is n | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 270 | 9633 |
| 2 | 1 | 223 | 8071 |
| 3 | 2 | 378 | 13492 |
| 4 | 1 | 207 | 7378 |
| 5 | 2 | 352 | 12231 |
| 6 | 2 | 334 | 11796 |
| 7 | 2 | 284 | 9977 |
| 8 | 2 | 350 | 12432 |
| 9 | 2 | 208 | 7498 |
| 10 | 2 | 258 | 9463 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | Synchronous_Bridge_Zener | 48 | 15.81 | 54.40 | c0042 | 3/6 |

52 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0042**: Synchronous_Bridge_Zener (origin size, topology b8c15461bdb9)

```
sync_pos SYNC ton=0.000289s phase=-0.05 edges=pos
sync_neg SYNC ton=0.000283s phase=-0.0548 edges=neg
S1 S pzp out ctrl=sync_pos
S2 S pzn 0 ctrl=sync_pos
S3 S pzn out ctrl=sync_neg
S4 S pzp 0 ctrl=sync_neg
Cout C out 0 1.24e-06
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.32 | 2.34 | 31.9 | 0.154 | 16.4 | 24.6 | ok | ok | ok | ok | ok |
| S2 | 1.81 | 1.84 | 50.5 | 0.299 | 21.9 | 39.7 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.37 | 3.45 | 109 | 0.0545 | 5.16 | 174 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.62 | 1.62 | 12.6 | - | 2.62 | 4.9 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.35 | 2.37 | 34.3 | 0.199 | 11.8 | 18.6 | ok | ok | ok | ok | ok |
| S6 | 2.02 | 2.03 | 27.6 | 0.194 | 12.3 | 18.1 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.72 | 1.73 | 19.4 | - | 6.33 | 10 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.49 | 2.51 | 39.5 | 0.116 | 28.2 | 44.1 | ok | ok | ok | ok | ok |
| H3 | 3.36 | 3.49 | 157 | 0.0445 | 1.13 | 300 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.02 | 2.04 | 42.9 | 0.189 | 20.3 | 33.7 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0042: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 38 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 0 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 75 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0505 | <= 0.05 | -0.01 |
| search | S3 | ripple | 0.109 | <= 0.05 | -1.19 |
| search | S4 | vout_min | 1.62 | >= 1.8 | -0.10 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 1.72 | >= 1.8 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | ripple | 0.157 | <= 0.05 | -2.14 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3052 s |
| model calls | 18 |
| time in model calls | 2863 s |
| prompt tokens | 82789 |
| completion tokens | 101971 |
| of which reasoning tokens | not reported |
| simulations run | 480 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3347 s |
| simulation wall time | 461 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 273 s |
| designs proposed / invalid / duplicate | 15 / 12 / 0 |
| structures / passed the screen | 3 / 0 |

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
