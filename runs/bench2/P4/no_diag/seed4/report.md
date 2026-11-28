# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/no_diag/seed4`. Stop reason: **search_spec_met**. Selected design: **c0072** (SSHI_FullBridge_Corrected).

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
| 1 | 1 | FBR_Zener_Fixed | new_topology | 433624d3651f | screen_failed | S2 -4 % S4 -6 % S6 -95 % | - | - | - | underpower |
| 1 | 2 | Dual_Boost_Fixed | new_topology | 42bbd2d86bfe | screen_failed | S2 -19 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 1 | 3 | Doubler_Fixed | new_topology | d171b36f0fd9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 2 | 1 | FBR_Zener_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 2 | 2 | Synchronous_Rectifier |  |  | invalid | DZ1: value='DZ33' is not a number / DZ1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 3 | 1 | Synchronous_Bridge_Zener_Corrected | new_topology | b8c15461bdb9 | evaluated | S2 203 % S4 150 % S6 100 % | c0001 | 2/6 | 32.87 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | SSHI_FullBridge_Corrected | new_topology | c364d0f2b6ab | evaluated | S2 551 % S4 770 % S6 239 % | c0034 | 3/6 | 55.15 | not_settled |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 267 | 9665 |
| 2 | 2 | 343 | 12380 |
| 3 | 2 | 216 | 7731 |
| 4 | 2 | 195 | 7186 |
| 5 | 1 | 202 | 7411 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Synchronous_Bridge_Zener_Corrected | 32 | 32.87 | 54.90 | c0014 | 3/6 |
| c0034 | SSHI_FullBridge_Corrected | 40 | 55.15 | 90.59 | c0072 | 6/6 |

75 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0072**: SSHI_FullBridge_Corrected (origin size, topology c364d0f2b6ab)

```
S1 S pzp n1 ctrl=sync1
L1 L n1 pzn 0.00428
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 1.33e-06
DZ1 D 0 out DZ33
sync1 SYNC ton=2.82e-05s phase=-0.00275 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.39 | 29.7 | 0.0928 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.37 | 29.7 | 0.192 | 16.5 | 57.9 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 24 | 0.0413 | 2.47 | 242 | ok | ok | ok | ok | ok |
| S4 | 3.35 | 3.36 | 32.4 | 0.197 | 11.2 | 55.5 | ok | ok | ok | ok | ok |
| S5 | 3.38 | 3.39 | 33.4 | 0.0492 | 76.1 | 228 | ok | ok | ok | ok | ok |
| S6 | 3.33 | 3.35 | 30.6 | 0.144 | 55.5 | 109 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.38 | 31.5 | 0.129 | 24.1 | 86.6 | ok | ok | ok | ok | ok |
| H2 | 3.39 | 3.4 | 26.2 | 0.0592 | 52.1 | 179 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 25.5 | 0.0382 | 1.15 | 303 | ok | ok | ok | ok | ok |
| H4 | 3.34 | 3.36 | 33.5 | 0.198 | 23.8 | 64.9 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0072: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **94 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 94 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1484 s |
| model calls | 9 |
| time in model calls | 1222 s |
| prompt tokens | 33179 |
| completion tokens | 44373 |
| of which reasoning tokens | not reported |
| simulations run | 681 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 4668 s |
| simulation wall time | 638 s |
| screening simulations | 63 |
| screening wall time | 36 s |
| value sizing wall time | 408 s |
| designs proposed / invalid / duplicate | 7 / 2 / 0 |
| structures / passed the screen | 5 / 2 |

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
