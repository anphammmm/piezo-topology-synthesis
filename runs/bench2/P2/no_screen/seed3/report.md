# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/no_screen/seed3`. Stop reason: **stagnation**. Selected design: **c0001** (ChargePump).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 4.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 5.5 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 4.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 100 | 25 | 2.2e+03 | 27 |
| S2 | search | heavy load | 60 | 100 | 25 | 1e+03 | 27 |
| S3 | search | strong excitation, light load | 120 | 100 | 25 | 1e+04 | 27 |
| S4 | search | weak excitation | 40 | 100 | 25 | 4.7e+03 | 27 |
| S5 | search | low frequency | 50 | 80 | 25 | 3.3e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 100 | 30 | 2.2e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 45 | 100 | 25 | 3.3e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 120 | 21.2 | 1.5e+03 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 100 | 25 | 2.2e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 100 | 25 | 1.5e+03 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Parallel-SSHI |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | SECE |  |  | invalid | D1: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 1 | 3 | ChargePump | new_topology | 5b03b324314e | evaluated |  | c0001 | 0/6 | 6.45 | pinned |
| 2 | 1 | SSHI-FBR-corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | SSHI-FBR-fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | SSHI-Greinacher-Corrected |  |  | invalid | SYNC1: value='ton=0.0005,phase=0,edges=both' is not a number / D1: value='DSCH' is not a number / D2: value='DSCH' is no | - | - | - | - |
| 5 | 1 | SSHI-FBR-Shunt |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | SSHI-FBR |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 222 | 8483 |
| 2 | 2 | 202 | 7417 |
| 3 | 2 | 291 | 10243 |
| 4 | 2 | 295 | 10410 |
| 5 | 2 | 256 | 9066 |
| 6 | 2 | 291 | 10537 |

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0001**: ChargePump (origin llm, topology 5b03b324314e)

```
S1 S pzp n1 ctrl=SYNC1
C1 C n1 out 1e-07
C2 C out pzn 1e-07
Cout C out 0 2.2e-06
SYNC1 SYNC ton=0.001s phase=0 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | -1.1 | -1.1 | 0.0197 | - | 0.55 | 79.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | -0.5 | -0.5 | 0.0167 | - | 0.25 | 79.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | -5 | -5 | 0.0443 | - | 2.5 | 319 | **FAIL** | ok | ok | **FAIL** | ok |
| S4 | -2.35 | -2.35 | 0.0143 | - | 1.18 | 35.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | -1.65 | -1.65 | 0.0236 | - | 0.825 | 74.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | -1.1 | -1.1 | 0.0184 | - | 0.55 | 62.2 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | -1.65 | -1.65 | 0.0156 | - | 0.825 | 44.8 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | -0.75 | -0.75 | 0.0179 | - | 0.375 | 102 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | -11 | -11 | 0.0525 | - | 5.5 | 434 | **FAIL** | ok | ok | **FAIL** | ok |
| H4 | -0.75 | -0.75 | 0.0185 | - | 0.375 | 79.6 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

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
| search | S1 | vout_min | -1.1 | >= 4.5 | -1.24 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | -0.5 | >= 4.5 | -1.11 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_min | -5 | >= 4.5 | -2.11 |
| search | S3 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | -2.35 | >= 4.5 | -1.52 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | -1.65 | >= 4.5 | -1.37 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | -1.1 | >= 4.5 | -1.24 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | -1.65 | >= 4.5 | -1.37 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | -0.75 | >= 4.5 | -1.17 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_min | -11 | >= 4.5 | -3.44 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | -0.75 | >= 4.5 | -1.17 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1706 s |
| model calls | 11 |
| time in model calls | 1557 s |
| prompt tokens | 38112 |
| completion tokens | 56156 |
| of which reasoning tokens | not reported |
| simulations run | 180 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1063 s |
| simulation wall time | 148 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 8 / 7 / 0 |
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
