# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/no_screen/seed3`. Stop reason: **search_spec_met**. Selected design: **c0077** (SECE_LC_Filter).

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
| 1 | 1 | SSHI_FBR |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | SSHI_FBR_Zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 3 | SECE_Zener |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 /  | - | - | - | - |
| 2 | 1 | HalfBridge_Zener | new_topology | 99c59c63a155 | evaluated |  | c0001 | 0/6 | 6.68 | pinned |
| 2 | 2 | FullBridge_Zener | new_topology | 433624d3651f | evaluated |  | c0002 | 0/6 | 6.45 | pinned |
| 2 | 3 | SECE_Zener | new_topology | 6fce5bfcb2aa | evaluated |  | c0003 | 0/6 | -5.70 | pinned |
| 3 | 1 | Voltage_Doubler | new_topology | 7c13f8fbdecf | evaluated |  | c0004 | 0/6 | 6.47 | pinned |
| 3 | 2 | Synch_Bridge | new_topology | b8c15461bdb9 | evaluated |  | c0005 | 0/6 | 5.50 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | SECE_Full_Corrected | new_topology | 38ecca28f2a6 | evaluated |  | c0054 | 5/6 | 77.55 | overvoltage / ripple |
| 5 | 1 | SECE_LC_Filter | modify_topology | 925d9184f600 | evaluated |  | c0071 | 5/6 | 77.58 | overvoltage / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 238 | 9279 |
| 2 | 1 | 274 | 10129 |
| 3 | 2 | 296 | 10453 |
| 4 | 2 | 243 | 8502 |
| 5 | 2 | 178 | 6329 |
| 6 | 1 | 68 | - |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0005 | Synch_Bridge | 48 | 5.50 | 59.60 | c0043 | 4/6 |
| c0054 | SECE_Full_Corrected | 16 | 77.55 | 77.49 | c0068 | 5/6 |
| c0071 | SECE_LC_Filter | 8 | 77.58 | 90.62 | c0077 | 6/6 |

80 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0077**: SECE_LC_Filter (origin size, topology 925d9184f600)

```
S1 S pzp n1 ctrl=SYNC1
S2 S pzn n1 ctrl=SYNC2
S3 S pzp 0 ctrl=SYNC2
S4 S pzn 0 ctrl=SYNC1
L1 L n1 n2 0.00729
D1 D n2 n3 DSCH
L2 L n3 out 0.01
C1 C out 0 5.51e-06
DZ1 D 0 out DZ33
SYNC1 SYNC ton=9.74e-05s phase=-0.108 edges=pos
SYNC2 SYNC ton=0.000191s phase=-0.0437 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.46 | 2.53 | 8.57 | 0.0796 | 18.4 | 24 | ok | ok | ok | ok | ok |
| S2 | 2.44 | 2.49 | 10.5 | 0.168 | 8.76 | 12.8 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.47 | 28.8 | 0.0348 | 2.46 | 234 | ok | ok | ok | ok | ok |
| S4 | 1.86 | 1.89 | 6.57 | 0.228 | 3.45 | 6.17 | ok | ok | ok | ok | ok |
| S5 | 1.88 | 1.93 | 6.73 | 0.0498 | 23.6 | 29.7 | ok | ok | ok | ok | ok |
| S6 | 2.49 | 2.56 | 13.6 | 0.074 | 30.9 | 37.8 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.18 | 2.23 | 7.75 | 0.119 | 10.1 | 13.9 | ok | ok | ok | ok | ok |
| H2 | 3.14 | 3.24 | 10.3 | 0.0464 | 44.9 | 54.1 | ok | ok | ok | ok | ok |
| H3 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| H4 | 2.06 | 2.1 | 9.17 | 0.157 | 9.03 | 12.7 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0077: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 94 % |
| S2 | 94 % |
| S3 | 62 % |
| S4 | 69 % |
| S5 | 81 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 88 % |
| H3 | 0 % |
| H4 | 100 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H3 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H3 | ripple | not reached | <= 0.05 | -1.00 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | not reached | <= 0.02 | -1.00 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1646 s |
| model calls | 10 |
| time in model calls | 1296 s |
| prompt tokens | 50602 |
| completion tokens | 44692 |
| of which reasoning tokens | not reported |
| simulations run | 648 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 5541 s |
| simulation wall time | 791 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 476 s |
| designs proposed / invalid / duplicate | 10 / 3 / 0 |
| structures / passed the screen | 7 / 0 |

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
