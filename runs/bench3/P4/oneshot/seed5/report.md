# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/oneshot/seed5`. Stop reason: **round_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 1 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 1 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 1 | SSHI_FBR_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 2 | SSHI_HalfBridge_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 3 | SyncRect_L_Clamp |  |  | invalid | D5: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 190 | 7595 |
| 2 | 2 | 0 | - |
| 3 | 2 | 0 | - |
| 4 | 2 | 0 | - |
| 5 | 2 | 0 | - |
| 6 | 2 | 0 | - |
| 7 | 2 | 0 | - |
| 8 | 2 | 0 | - |
| 9 | 2 | 0 | - |
| 10 | 2 | 0 | - |
| 11 | 2 | 0 | - |
| 12 | 2 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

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
| H2 | 100 % |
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

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 360 s |
| model calls | 24 |
| time in model calls | 190 s |
| prompt tokens | 2443 |
| completion tokens | 7595 |
| of which reasoning tokens | not reported |
| simulations run | 173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1256 s |
| simulation wall time | 170 s |
| screening simulations | 3 |
| screening wall time | 4 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 36 / 36 / 0 |
| structures / passed the screen | 0 / 0 |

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
