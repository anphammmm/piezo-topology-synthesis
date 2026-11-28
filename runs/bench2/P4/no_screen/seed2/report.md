# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/no_screen/seed2`. Stop reason: **stagnation**. Selected design: **c0039** (sshi_zener_fixed).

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
| 1 | 1 | greinacher_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 1 | 2 | fbr_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 3 | sshi_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 2 | 1 | fbr_zener_fixed | new_topology | ba973e766678 | evaluated |  | c0001 | 1/6 | 22.10 | underpower / slow_start / not_settled / ripple |
| 2 | 2 | greinacher_zener_fixed | new_topology | 555f0a7eac44 | evaluated |  | c0002 | 0/6 | 6.66 | pinned |
| 2 | 3 | sshi_zener_fixed | new_topology | c364d0f2b6ab | evaluated |  | c0003 | 2/6 | 36.76 | slow_start / not_settled / ripple |
| 3 | 1 | sece_inductor | new_topology | 310acd23f2f3 | evaluated |  | c0060 | 0/6 | 6.45 | pinned |
| 3 | 2 | sshi_greinacher | new_topology | 4e85377c5c30 | evaluated |  | c0061 | 0/6 | 6.45 | pinned |
| 3 | 3 | sshi_bridge_refined | modify_topology | c364d0f2b6ab | duplicate | same as c0003 | - | - | - | - |
| 4 | 1 | sshi_fbr_rc_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 2 | sshi_half_bridge_zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dz: value='DZ33' is not a number / SYNC1: value='t | - | - | - | - |
| 5 | 1 | half_bridge_sshi |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dz: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 5 | 2 | sshi_sync_rect |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dz: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 6 | 1 | sece_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 7 | 1 | sshi_lc_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 2 | sshi_doubler |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 1 | sshi_lc_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 294 | 10616 |
| 2 | 2 | 284 | 10085 |
| 3 | 2 | 398 | 13907 |
| 4 | 2 | 252 | 8815 |
| 5 | 2 | 331 | 11721 |
| 6 | 2 | 276 | 9598 |
| 7 | 2 | 282 | 10225 |
| 8 | 2 | 220 | 8008 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0003 | sshi_zener_fixed | 48 | 36.76 | 76.97 | c0039 | 5/6 |
| c0001 | fbr_zener_fixed | 48 | 22.10 | 64.35 | c0088 | 4/6 |

102 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0039**: sshi_zener_fixed (origin size, topology c364d0f2b6ab)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n1 ctrl=SYNC1
L1 L n1 pzn 0.00101
SYNC1 SYNC ton=0.000199s phase=0.0344 edges=both
C1 C out 0 1.18e-06
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.32 | 3.33 | 30.7 | 0.104 | 33.4 | 77.6 | ok | ok | ok | ok | ok |
| S2 | 3.28 | 3.31 | 77.3 | 0.215 | 15.9 | 38.9 | ok | ok | **FAIL** | ok | **FAIL** |
| S3 | 3.4 | 3.41 | 34 | 0.0415 | 2.45 | 207 | ok | ok | ok | ok | ok |
| S4 | 3.34 | 3.35 | 34.3 | 0.195 | 11.1 | 48.5 | ok | ok | ok | ok | ok |
| S5 | 3.36 | 3.37 | 34.3 | 0.0515 | 75.1 | 190 | ok | ok | ok | ok | ok |
| S6 | 2.16 | 2.18 | 41.7 | 0.208 | 23.3 | 56.6 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.73 | 2.75 | 36.2 | 0.165 | 15.9 | 35.6 | ok | ok | ok | ok | ok |
| H2 | 3.28 | 3.29 | 27.6 | 0.0723 | 48.9 | 87.9 | ok | ok | ok | ok | ok |
| H3 | 3.38 | 3.4 | 36.6 | 0.0383 | 1.15 | 262 | ok | ok | ok | ok | ok |
| H4 | 2.68 | 2.71 | 75.6 | 0.231 | 15.3 | 40.6 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0039: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 50 % |
| S3 | 100 % |
| S4 | 50 % |
| S5 | 100 % |
| S6 | 75 % |
| H1 | 56 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 12 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0773 | <= 0.05 | -0.55 |
| search | S2 | settled | 0.0978 | <= 0.02 | -3.89 |
| heldout | H4 | ripple | 0.0756 | <= 0.05 | -0.51 |
| heldout | H4 | settled | 0.0541 | <= 0.02 | -1.71 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2647 s |
| model calls | 16 |
| time in model calls | 2338 s |
| prompt tokens | 91423 |
| completion tokens | 82975 |
| of which reasoning tokens | not reported |
| simulations run | 780 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 6308 s |
| simulation wall time | 866 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 622 s |
| designs proposed / invalid / duplicate | 17 / 11 / 1 |
| structures / passed the screen | 5 / 0 |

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
