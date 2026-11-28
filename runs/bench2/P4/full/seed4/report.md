# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/full/seed4`. Stop reason: **stagnation**. Selected design: **c0037** (sshi_zener_clamp).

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
| 1 | 1 | sshi_fbr_zener |  |  | invalid | sync1: ton None outside [1e-07, 0.001] s | - | - | - | - |
| 1 | 2 | zener_fbr_boosted | new_topology | 433624d3651f | screen_failed | S2 -4 % S4 -6 % S6 -95 % | - | - | - | underpower |
| 1 | 3 | sync_boost_zener |  |  | invalid | sync1: ton None outside [1e-07, 0.001] s | - | - | - | - |
| 2 | 1 | sshi_fbr_zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | sshi_fbr_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | sshi_zener_clamp | new_topology | c364d0f2b6ab | evaluated | S2 551 % S4 770 % S6 239 % | c0001 | 2/6 | 31.83 | slow_start / not_settled / ripple |
| 5 | 1 | dual_boost_ssh_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |
| 6 | 1 | dual_path_sece |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | sece_single_inductor |  |  | invalid | SYNC1: value='ton=5e-05,phase=0,edges=both' is not a number / D1: value='DSCH' is not a number / DZ1: value='DZ33' is no | - | - | - | - |
| 8 | 1 | sece_dual_peak_fixed |  |  | invalid | S1: value='SYNC1' is not a number / S2: value='SYNC2' is not a number / D1: value='DSCH' is not a number / DZ1: value='D | - | - | - | - |
| 9 | 1 | sece_single_inductor_fixed |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 /  | - | - | - | - |
| 10 | 1 | sshi_lc_filter_clamp |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 294 | 10347 |
| 2 | 2 | 226 | 8147 |
| 3 | 2 | 249 | 9033 |
| 4 | 1 | 243 | 9017 |
| 5 | 2 | 367 | 13085 |
| 6 | 2 | 278 | 9880 |
| 7 | 2 | 280 | 9869 |
| 8 | 2 | 274 | 9971 |
| 9 | 2 | 260 | 9149 |
| 10 | 2 | 249 | 8792 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_zener_clamp | 48 | 31.83 | 64.50 | c0037 | 4/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0037**: sshi_zener_clamp (origin size, topology c364d0f2b6ab)

```
SYNC1 SYNC ton=4.24e-05s phase=-0.0725 edges=both
S1 S pzp n_l ctrl=SYNC1
L1 L n_l pzn 0.01
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
DZ1 D 0 out DZ33
C1 C out 0 1.75e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 27.5 | 0.138 | 34.3 | 106 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 27.5 | 0.285 | 16.5 | 51.9 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.41 | 23.9 | 0.0592 | 2.46 | 220 | ok | ok | ok | ok | ok |
| S4 | 3.34 | 3.36 | 29.9 | 0.298 | 11.2 | 49 | ok | ok | ok | ok | **FAIL** |
| S5 | 3.37 | 3.38 | 28.2 | 0.0745 | 75.6 | 204 | ok | ok | ok | ok | ok |
| S6 | 2.95 | 3 | 109 | 0.238 | 43.4 | 87.9 | ok | ok | **FAIL** | ok | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 28.1 | 0.191 | 24 | 77.4 | ok | ok | ok | ok | ok |
| H2 | 3.38 | 3.39 | 25.8 | 0.088 | 52 | 163 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 26.4 | 0.0543 | 1.15 | 275 | ok | ok | ok | ok | ok |
| H4 | 3 | 3.1 | 202 | 0.315 | 19.2 | 52.5 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0037: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 44 % |
| S3 | 100 % |
| S4 | 19 % |
| S5 | 100 % |
| S6 | 0 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | settled | 0.118 | <= 0.02 | -4.90 |
| search | S6 | ripple | 0.109 | <= 0.05 | -1.17 |
| search | S6 | settled | 0.0981 | <= 0.02 | -3.90 |
| heldout | H4 | ripple | 0.202 | <= 0.05 | -3.04 |
| heldout | H4 | settled | 0.198 | <= 0.02 | -8.90 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2945 s |
| model calls | 19 |
| time in model calls | 2721 s |
| prompt tokens | 67225 |
| completion tokens | 97290 |
| of which reasoning tokens | not reported |
| simulations run | 495 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3809 s |
| simulation wall time | 512 s |
| screening simulations | 27 |
| screening wall time | 14 s |
| value sizing wall time | 288 s |
| designs proposed / invalid / duplicate | 12 / 10 / 0 |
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
