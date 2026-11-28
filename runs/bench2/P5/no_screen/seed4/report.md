# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/no_screen/seed4`. Stop reason: **stagnation**. Selected design: **c0001** (SECE_Charge_Extraction_Fixed).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SyncBridge_Clamp |  |  | invalid | D1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / SYNC1: ton None outside [1e-07, 0.00 | - | - | - | - |
| 1 | 2 | SECE_HalfBridge |  |  | invalid | D1: value='DSCH' is not a number / D_clamp: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ3 | - | - | - | - |
| 2 | 1 | SECE_with_Clamp_Fixed |  |  | invalid | S1: ctrl must name a SYNC component (got 'SYNC1') / S2: ctrl must name a SYNC component (got 'SYNC2') | - | - | - | - |
| 3 | 1 | SECE_Charge_Extraction_Fixed | new_topology | 83d35f29da4e | evaluated |  | c0001 | 0/6 | 6.45 | pinned |
| 4 | 1 | Synchronous_Full_Bridge_Fixed |  |  | invalid | Z1: value='DZ33' is not a number / S1: ctrl must name a SYNC component (got 'SYNC1') / S2: ctrl must name a SYNC compone | - | - | - | - |
| 5 | 1 | Synchronous_Bridge_Clamped |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 6 | 1 | Synchronous_Bridge_Clamped_Fixed |  |  | invalid | Z1: value='DZ33' is not a number / Z1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 7 | 1 | Synchronous_Full_Bridge_Corrected |  |  | invalid | SYNC1: value='ton=0.0005, edges=pos, phase=0' is not a number / SYNC2: value='ton=0.0005, edges=neg, phase=0' is not a n | - | - | - | - |
| 8 | 1 | Symmetric_Sync_Boost_Bridge_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Z1: value='DZ33' is not a number / D1: diode model | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 262 | 9467 |
| 2 | 2 | 234 | 8224 |
| 3 | 2 | 197 | 7310 |
| 4 | 2 | 183 | 6794 |
| 5 | 2 | 262 | 9358 |
| 6 | 2 | 219 | 7780 |
| 7 | 2 | 183 | 6501 |
| 8 | 2 | 279 | 9679 |

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0001**: SECE_Charge_Extraction_Fixed (origin llm, topology 83d35f29da4e)

```
SYNC1 SYNC ton=0.0005s phase=0 edges=pos
SYNC2 SYNC ton=0.0005s phase=0 edges=neg
S1 S pzp n1 ctrl=SYNC1
S2 S pzn n1 ctrl=SYNC2
L1 L n1 out 0.01
C1 C out 0 1e-05
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | -0.328 | -0.328 | 0.00277 | - | 0.326 | 0.371 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | -0.15 | -0.15 | 0.00204 | - | 0.15 | 0.371 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | -0.525 | -0.525 | 0.00173 | - | 0.125 | 1.49 | **FAIL** | ok | ok | **FAIL** | ok |
| S4 | -0.508 | -0.508 | 0.000954 | - | 0.258 | 0.134 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | -0.435 | -0.435 | 0.00218 | - | 0.402 | 0.371 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | -0.319 | -0.318 | 0.00221 | - | 0.307 | 0.281 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | -0.435 | -0.435 | 0.002 | - | 0.402 | 0.182 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | -0.22 | -0.22 | 0.00335 | - | 0.22 | 0.478 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | -0.635 | -0.635 | 0.00137 | - | 0.0403 | 2.14 | **FAIL** | ok | ok | **FAIL** | ok |
| H4 | -0.198 | -0.198 | 0.00229 | - | 0.196 | 0.371 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0001: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | -0.328 | >= 1.8 | -1.18 |
| search | S1 | startup | not reached | <= 0.15 | -1.00 |
| search | S2 | vout_min | -0.15 | >= 1.8 | -1.08 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_min | -0.525 | >= 1.8 | -1.29 |
| search | S3 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | vout_min | -0.508 | >= 1.8 | -1.28 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S5 | vout_min | -0.435 | >= 1.8 | -1.24 |
| search | S5 | startup | not reached | <= 0.15 | -1.00 |
| search | S6 | vout_min | -0.319 | >= 1.8 | -1.18 |
| search | S6 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | vout_min | -0.435 | >= 1.8 | -1.24 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H2 | vout_min | -0.22 | >= 1.8 | -1.12 |
| heldout | H2 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H3 | vout_min | -0.635 | >= 1.8 | -1.35 |
| heldout | H3 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H4 | vout_min | -0.198 | >= 1.8 | -1.11 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1997 s |
| model calls | 16 |
| time in model calls | 1819 s |
| prompt tokens | 52722 |
| completion tokens | 65113 |
| of which reasoning tokens | not reported |
| simulations run | 180 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1252 s |
| simulation wall time | 178 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 9 / 8 / 0 |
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
