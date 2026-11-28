# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P1/full/seed1`. Stop reason: **round_budget**. Selected design: **c0091** (FullWave_SECE_Symmetric).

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
| 1 | 1 | sshi_half_bridge | new_topology | ea2bea07d459 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 1 | 2 | sync_bridge | new_topology | b8c15461bdb9 | screen_failed | S2 87 % S4 -72 % S6 126 % | - | - | - | underpower |
| 1 | 3 | half_bridge_rect | new_topology | 949a74fd990f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 2 | 1 | sshi_full_bridge_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 1 | FBR-Z |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | VD-Z |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Z1: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 1 | 3 | SSHI-FBR-Z |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 2 | 1 | SyncBridge_Z_Val |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 / Z1: nodes ["out", "0"] put the anode | - | - | - | - |
| 2 | 2 | SyncBridge_Z_Mod |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 3 | SyncBridge_NoZ | new_topology | 5bb6b9e84ceb | screen_failed | S2 87 % S4 -72 % S6 126 % | - | - | - | underpower |
| 3 | 1 | SSHI_Z_Clamp_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | SSHI_ZClamp_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | FullWave_SECE_Symmetric | new_topology | ebf8ab966517 | evaluated | S2 1121 % S4 500 % S6 1502 % | c0001 | 1/6 | 25.22 | sim_failed / overvoltage |
| 6 | 1 | FullWave_SECE_Clamped | modify_topology | f5cf98bad746 | evaluated | S2 1121 % S4 500 % S6 1502 % | c0026 | 5/6 | 77.40 | overvoltage / ripple |
| 7 | 1 | FullWave_SECE_ZenerResistor |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 / SYNC1: ton None outside [1e-07, 0.00 | - | - | - | - |
| 7 | 2 | FullWave_SECE_ZenerParallel |  |  | invalid | Z1: value='DZ33' is not a number / Z2: value='DZ33' is not a number / Z3: value='DZ33' is not a number / Z1: diode model | - | - | - | - |
| 8 | 1 | FullWave_SECE_Damped |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 9 | 1 | FullWave_SECE_InputClamped |  |  | invalid | Z1: value='DZ33' is not a number / Z2: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 / Z | - | - | - | - |
| 10 | 1 | InputClamped_SECE |  |  | invalid | Z1: value='DZ33' is not a number / Z2: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 / Z | - | - | - | - |
| 11 | 1 | FullWave_SECE_ZD_Clamp |  |  | invalid | Z1: value='DZ33' is not a number / D1: value='DSCH' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 12 | 1 | Passive_Bleed |  |  | invalid | SYNC1: ton None outside [1e-07, 0.001] s / SYNC2: ton None outside [1e-07, 0.001] s | - | - | - | - |
| 12 | 2 | Dampened_Clamp |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 / SYNC1: ton None outside [1e-07, 0.00 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 4 | 628 | 22923 |
| 2 | 3 | 454 | 16082 |
| 3 | 2 | 245 | 8733 |
| 4 | 2 | 228 | 8042 |
| 5 | 1 | 340 | 12118 |
| 6 | 2 | 137 | 4909 |
| 7 | 2 | 261 | 9698 |
| 8 | 2 | 222 | 8084 |
| 9 | 2 | 193 | 6876 |
| 10 | 2 | 222 | 7839 |
| 11 | 2 | 238 | 8875 |
| 12 | 2 | 263 | 9689 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | FullWave_SECE_Symmetric | 48 | 25.22 | 78.88 | c0091 | 5/6 |
| c0026 | FullWave_SECE_Clamped | 48 | 77.40 | 77.52 | c0058 | 5/6 |

100 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0091**: FullWave_SECE_Symmetric (origin size, topology ebf8ab966517)

```
S1 S pzp n1 ctrl=SYNC1
S4 S pzn 0 ctrl=SYNC1
S2 S pzn n1 ctrl=SYNC2
S3 S pzp 0 ctrl=SYNC2
L1 L n1 out 7.41e-05
Cout C out 0 2.41e-06
SYNC1 SYNC ton=2.88e-06s phase=0.0189 edges=pos
SYNC2 SYNC ton=3.25e-06s phase=0.00743 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.86 | 2.87 | 20.6 | 0.0752 | 24.8 | 30.9 | ok | ok | ok | ok | ok |
| S2 | 2.59 | 2.61 | 38.9 | 0.0752 | 44.9 | 58.3 | ok | ok | ok | ok | ok |
| S3 | 6.22 | 6.22 | 8.32 | 0.0501 | 17.6 | 25.4 | ok | **FAIL** | ok | ok | ok |
| S4 | 1.81 | 1.81 | 6.03 | 0.34 | 3.28 | 5.45 | ok | ok | ok | ok | ok |
| S5 | 2.88 | 2.89 | 19.2 | 0.094 | 17.7 | 22.9 | ok | ok | ok | ok | ok |
| S6 | 2.33 | 2.34 | 17.4 | 0.125 | 16.5 | 21.5 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.05 | 2.05 | 11.4 | 0.15 | 8.92 | 12 | ok | ok | ok | ok | ok |
| H2 | 3.38 | 3.4 | 29 | 0.0417 | 52 | 61.4 | ok | ok | ok | ok | ok |
| H3 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| H4 | 2.71 | 2.73 | 31 | 0.0752 | 36.7 | 46.4 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0091: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 0 % |
| S4 | 44 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 94 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 6.22 | <= 3.6 | -0.73 |
| heldout | H3 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H3 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H3 | ripple | not reached | <= 0.05 | -1.00 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | not reached | <= 0.02 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3127 s |
| model calls | 22 |
| time in model calls | 2917 s |
| prompt tokens | 88592 |
| completion tokens | 105867 |
| of which reasoning tokens | not reported |
| simulations run | 792 |
| cache hits (not re-simulated) | 9 |
| simulator time (sum over parallel runs) | 5241 s |
| simulation wall time | 711 s |
| screening simulations | 36 |
| screening wall time | 18 s |
| value sizing wall time | 528 s |
| designs proposed / invalid / duplicate | 18 / 15 / 0 |
| structures / passed the screen | 3 / 2 |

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
