# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/no_screen/seed1`. Stop reason: **time_budget**. Selected design: **c0035** (Boost_Converter_SSHI).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SSHI_Boost | new_topology | 17b031ae1b3d | evaluated |  | c0001 | 0/6 | 6.45 | pinned |
| 1 | 2 | Charge_Pump_Boost |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | CW_Multiplier_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | Parallel_SSHI_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | SSHI_Pump_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dz1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |
| 5 | 1 | Boost_Converter_SSHI | new_topology | ebbd5dfb2a87 | evaluated |  | c0002 | 1/6 | 11.99 | underpower / ripple |
| 6 | 1 | Parallel_SSHI_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | Symmetric_Dual_Boost_SSHI |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dz1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |
| 8 | 1 | Parallel_SSHI_Corrected |  |  | invalid | S1: value='sync1' is not a number / D1: value='DSCH' is not a number / Dz1: value='DZ33' is not a number / S1: ctrl must | - | - | - | - |
| 9 | 1 | Dual_Boost_SSHI |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dz1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |
| 10 | 1 | Dual_Boost_Symmetric |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dz1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 320 | 11690 |
| 2 | 2 | 291 | 10545 |
| 3 | 2 | 241 | 8565 |
| 4 | 2 | 222 | 7879 |
| 5 | 1 | 244 | 8771 |
| 6 | 2 | 227 | 8025 |
| 7 | 2 | 162 | 5784 |
| 8 | 2 | 284 | 9958 |
| 9 | 2 | 252 | 8747 |
| 10 | 2 | 201 | 6967 |
| 11 | 1 | 320 | 11130 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | Boost_Converter_SSHI | 48 | 11.99 | 20.98 | c0035 | 1/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0035**: Boost_Converter_SSHI (origin size, topology ebbd5dfb2a87)

```
L1 L pzp n1 0.00114
S1 S n1 pzn ctrl=sync1
D1 D n1 out DSCH
Cout C out 0 5.51e-07
R1 R pzn 0 13.3
Dz1 D 0 out DZ33
sync1 SYNC ton=0.001s phase=0.0365 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.908 | 0.92 | 25.1 | - | 0.0825 | 3.91 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.894 | 0.905 | 24.8 | - | 0.117 | 3.9 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 3.31 | 3.32 | 31.5 | 0.144 | 0.497 | 43.5 | ok | ok | ok | ok | ok |
| S4 | 0.525 | 0.534 | 18.5 | - | 0.0125 | 1.71 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.935 | 0.953 | 37.6 | - | 0.0875 | 3.72 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S6 | 0.65 | 0.662 | 24.9 | - | 0.0423 | 2.94 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.72 | 0.73 | 22 | - | 0.0345 | 2.7 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 1.03 | 1.05 | 24.6 | - | 0.157 | 4.99 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H3 | 3.32 | 3.36 | 55.2 | 0.113 | 0.11 | 65.4 | ok | ok | **FAIL** | ok | ok |
| H4 | 0.618 | 0.636 | 37.4 | - | 0.0563 | 3.31 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0035: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 62 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 12 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_min | 0.908 | >= 1.8 | -0.50 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.894 | >= 1.8 | -0.50 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.525 | >= 1.8 | -0.71 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.935 | >= 1.8 | -0.48 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0315 | <= 0.02 | -0.57 |
| search | S6 | vout_min | 0.65 | >= 1.8 | -0.64 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.72 | >= 1.8 | -0.60 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 1.03 | >= 1.8 | -0.43 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0203 | <= 0.02 | -0.01 |
| heldout | H3 | ripple | 0.0552 | <= 0.05 | -0.10 |
| heldout | H4 | vout_min | 0.618 | >= 1.8 | -0.66 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4752 s |
| model calls | 20 |
| time in model calls | 2765 s |
| prompt tokens | 79853 |
| completion tokens | 98061 |
| of which reasoning tokens | not reported |
| simulations run | 474 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 24676 s |
| simulation wall time | 3284 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 2095 s |
| designs proposed / invalid / duplicate | 11 / 9 / 0 |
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
