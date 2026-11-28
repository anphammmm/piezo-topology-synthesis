# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/no_screen/seed1`. Stop reason: **stagnation**. Selected design: **c0042** (sync_bridge_zener).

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
| 1 | 1 | fbr_zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | sync_pulsed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 1 | 3 | sync_inductor |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 2 | 1 | full_sync_bridge_fixed |  |  | invalid | D1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 3 | 1 | sync_bridge_zener | new_topology | b8c15461bdb9 | evaluated |  | c0001 | 3/6 | 48.32 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | sync_bridge_lc |  |  | invalid | D1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 5 | 1 | sshi_rectifier_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | sync_bridge_lc_filter_fixed |  |  | invalid | S1: value='SYNC1' is not a number / S2: value='SYNC2' is not a number / S3: value='SYNC1' is not a number / S4: value='S | - | - | - | - |
| 7 | 1 | sync_bridge_lc_filter |  |  | invalid | D1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 8 | 1 | sync_bridge_lc |  |  | invalid | D1: value='DZ33' is not a number / S1: ctrl must name a SYNC component (got 'SYNC1') / S3: ctrl must name a SYNC compone | - | - | - | - |
| 9 | 1 | sync_bridge_lc_filter_fixed |  |  | invalid | D1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 10 | 1 | sync_bridge_lc_zener |  |  | invalid | D1: value='DZ33' is not a number / S1: ctrl must name a SYNC component (got 'SYNC1') / S2: ctrl must name a SYNC compone | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 298 | 10744 |
| 2 | 2 | 235 | 8683 |
| 3 | 1 | 266 | 9742 |
| 4 | 2 | 207 | 7542 |
| 5 | 2 | 247 | 8822 |
| 6 | 2 | 129 | 4572 |
| 7 | 2 | 160 | 5660 |
| 8 | 2 | 169 | 5963 |
| 9 | 2 | 140 | 5149 |
| 10 | 2 | 162 | 5651 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sync_bridge_zener | 48 | 48.32 | 68.05 | c0042 | 4/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0042**: sync_bridge_zener (origin size, topology b8c15461bdb9)

```
SYNC1 SYNC ton=0.000148s phase=-0.0294 edges=pos
SYNC2 SYNC ton=0.000307s phase=0.00904 edges=neg
S1 S pzp out ctrl=SYNC1
S3 S pzn 0 ctrl=SYNC1
S2 S pzn out ctrl=SYNC2
S4 S pzp 0 ctrl=SYNC2
D1 D 0 out DZ33
C1 C out 0 9.69e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.3 | 2.33 | 43.7 | 0.12 | 16.1 | 25.5 | ok | ok | ok | ok | ok |
| S2 | 2.24 | 2.26 | 60.4 | 0.269 | 7.35 | 14.2 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.36 | 3.39 | 41.7 | 0.0474 | 2.4 | 60.6 | ok | ok | ok | ok | ok |
| S4 | 1.94 | 1.96 | 38.6 | 0.349 | 3.77 | 7.44 | ok | ok | ok | ok | ok |
| S5 | 1.81 | 1.84 | 41.1 | 0.12 | 21.9 | 32.1 | ok | ok | ok | ok | ok |
| S6 | 2 | 2.03 | 60 | 0.15 | 19.9 | 34.9 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.12 | 2.14 | 40.9 | 0.187 | 9.6 | 15.8 | ok | ok | ok | ok | ok |
| H2 | 2.72 | 2.75 | 50.5 | 0.0698 | 33.6 | 53.2 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.36 | 3.42 | 73.6 | 0.04 | 1.13 | 137 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.89 | 1.92 | 47.7 | 0.308 | 7.64 | 13.5 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0042: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 0 % |
| S3 | 88 % |
| S4 | 81 % |
| S5 | 62 % |
| S6 | 0 % |
| H1 | 94 % |
| H2 | 38 % |
| H3 | 0 % |
| H4 | 62 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0604 | <= 0.05 | -0.21 |
| search | S6 | ripple | 0.06 | <= 0.05 | -0.20 |
| heldout | H2 | ripple | 0.0505 | <= 0.05 | -0.01 |
| heldout | H3 | ripple | 0.0736 | <= 0.05 | -0.47 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2202 s |
| model calls | 19 |
| time in model calls | 2012 s |
| prompt tokens | 62476 |
| completion tokens | 72528 |
| of which reasoning tokens | not reported |
| simulations run | 468 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3024 s |
| simulation wall time | 417 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 255 s |
| designs proposed / invalid / duplicate | 12 / 11 / 0 |
| structures / passed the screen | 1 / 0 |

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
