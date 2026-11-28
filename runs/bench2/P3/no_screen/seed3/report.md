# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/no_screen/seed3`. Stop reason: **stagnation**. Selected design: **c0035** (sshi_bridge).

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
| 1 | 1 | sshi_parallel |  |  | invalid | SYNC1: value='both' is not a number / D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='D | - | - | - | - |
| 1 | 2 | charge_pump_sync |  |  | invalid | SYNC1: value='both' is not a number / D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='D | - | - | - | - |
| 2 | 1 | sshi_bridge | new_topology | 40eae91a637a | evaluated |  | c0001 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | sece_dual_fixed |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / SYNC1: ton None outside [1e-07, 0.001] s / SYNC2: | - | - | - | - |
| 4 | 1 | sshi_boost_dual_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / S1: ctrl must  | - | - | - | - |
| 5 | 1 | sshi_lfilter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | sshi_lfilter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | sshi_greinacher |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 1 | sshi_bridge_res |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 2 | sshi_doubler |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |
| 9 | 1 | sshi_half_bridge_grounded |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 /  | - | - | - | - |
| 9 | 2 | sshi_doubler_pump |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode mode | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 361 | 12757 |
| 2 | 1 | 215 | 7617 |
| 3 | 2 | 212 | 7382 |
| 4 | 2 | 264 | 9463 |
| 5 | 2 | 259 | 9175 |
| 6 | 2 | 232 | 8067 |
| 7 | 2 | 208 | 7366 |
| 8 | 2 | 238 | 8624 |
| 9 | 2 | 343 | 12675 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_bridge | 48 | 7.25 | 66.94 | c0035 | 4/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0035**: sshi_bridge (origin size, topology 40eae91a637a)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=SYNC1
SYNC1 SYNC ton=6.05e-05s phase=-0.0797 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cout C out 0 1.05e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.24 | 3.26 | 38.2 | 0.0587 | 1.05 | 20.5 | ok | ok | ok | ok | ok |
| S2 | 3.2 | 3.22 | 40.3 | 0.059 | 1.5 | 20.3 | ok | ok | ok | ok | ok |
| S3 | 3.35 | 3.39 | 102 | 0.0124 | 0.51 | 80.5 | ok | ok | **FAIL** | ok | ok |
| S4 | 2.09 | 2.1 | 24.8 | 0.149 | 0.198 | 9.1 | ok | ok | ok | ok | ok |
| S5 | 3.24 | 3.26 | 46.4 | 0.0729 | 1.05 | 17.1 | ok | ok | ok | ok | ok |
| S6 | 3.26 | 3.31 | 79.2 | 0.073 | 1.06 | 21.8 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.71 | 2.73 | 28.9 | 0.0835 | 0.491 | 14.4 | ok | ok | ok | ok | ok |
| H2 | 2.53 | 2.54 | 31.5 | 0.0535 | 0.938 | 18.3 | ok | ok | ok | ok | ok |
| H3 | 3.35 | 3.39 | 92.4 | 0.0115 | 0.112 | 106 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.65 | 1.7 | 98.7 | - | 0.4 | 11.1 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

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
| S1 | 75 % |
| S2 | 75 % |
| S3 | 0 % |
| S4 | 62 % |
| S5 | 75 % |
| S6 | 0 % |
| H1 | 94 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.102 | <= 0.05 | -1.05 |
| search | S6 | ripple | 0.0792 | <= 0.05 | -0.58 |
| heldout | H3 | ripple | 0.0924 | <= 0.05 | -0.85 |
| heldout | H4 | vout_min | 1.65 | >= 1.8 | -0.08 |
| heldout | H4 | ripple | 0.0987 | <= 0.05 | -0.97 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2506 s |
| model calls | 17 |
| time in model calls | 2332 s |
| prompt tokens | 60394 |
| completion tokens | 83126 |
| of which reasoning tokens | not reported |
| simulations run | 468 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3529 s |
| simulation wall time | 472 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 298 s |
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
