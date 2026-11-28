# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/no_diag/seed3`. Stop reason: **stagnation**. Selected design: **c0017** (SR_Bridge).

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
| 1 | 1 | SSHI_FBR | new_topology | 2697b2d0da4a | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 1 | 2 | SR_Bridge | new_topology | 1cb560ae20d2 | evaluated | S2 216 % S4 171 % S6 121 % | c0001 | 2/6 | 36.27 | underpower / slow_start / not_settled / ripple |
| 1 | 3 | FBR_Clamp | new_topology | b443fa5ee96b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 2 | 1 | SSHI_FBR_Clamped |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | SSHI_FBR_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | FBR_SSHI_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | SECE_Extractor |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / S1: ctrl must name a SYNC component (got 'sync1') | - | - | - | - |
| 6 | 1 | SSHI_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | SSHI_FBR_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 342 | 12209 |
| 2 | 2 | 247 | 8907 |
| 3 | 2 | 246 | 9064 |
| 4 | 2 | 196 | 7206 |
| 5 | 2 | 241 | 8844 |
| 6 | 2 | 260 | 9531 |
| 7 | 2 | 276 | 9971 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SR_Bridge | 48 | 36.27 | 62.78 | c0017 | 4/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0017**: SR_Bridge (origin size, topology 1cb560ae20d2)

```
S1 S pzp out ctrl=sync1
S2 S pzn 0 ctrl=sync1
S3 S pzp 0 ctrl=sync2
S4 S pzn out ctrl=sync2
D1 D pzp out DSCH
D2 D pzn out DSCH
DZ1 D 0 out DZ33
C1 C out 0 1.37e-06
sync1 SYNC ton=4.22e-05s phase=0.0152 edges=pos
sync2 SYNC ton=0.000249s phase=-0.0917 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 35 | 0.185 | 15.1 | 23.2 | ok | ok | ok | ok | ok |
| S2 | 2.06 | 2.09 | 70.2 | 0.43 | 6.21 | 13.5 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 3.37 | 3.38 | 28.3 | 0.0626 | 2.41 | 63.1 | ok | ok | ok | ok | ok |
| S4 | 1.8 | 1.83 | 45.1 | 0.698 | 3.25 | 7.19 | ok | ok | ok | **FAIL** | **FAIL** |
| S5 | 1.86 | 1.88 | 27.3 | 0.14 | 23.2 | 30.7 | ok | ok | ok | ok | ok |
| S6 | 1.88 | 1.9 | 45.1 | 0.299 | 17.6 | 38.4 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.04 | 37 | 0.3 | 8.74 | 14.5 | ok | ok | ok | ok | ok |
| H2 | 2.71 | 2.73 | 37.4 | 0.0968 | 33.5 | 49.4 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.4 | 49.7 | 0.0497 | 1.13 | 137 | ok | ok | ok | ok | ok |
| H4 | 1.77 | 1.79 | 44.9 | - | 6.66 | 14.6 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0017: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 0 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 100 % |
| S6 | 62 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 38 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0702 | <= 0.05 | -0.40 |
| search | S2 | startup | 0.43 | <= 0.4 | -0.08 |
| search | S2 | settled | 0.0459 | <= 0.02 | -1.29 |
| search | S4 | startup | 0.698 | <= 0.4 | -0.75 |
| search | S4 | settled | 0.0282 | <= 0.02 | -0.41 |
| heldout | H4 | vout_min | 1.77 | >= 1.8 | -0.02 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2026 s |
| model calls | 14 |
| time in model calls | 1808 s |
| prompt tokens | 52666 |
| completion tokens | 65732 |
| of which reasoning tokens | not reported |
| simulations run | 507 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3624 s |
| simulation wall time | 499 s |
| screening simulations | 39 |
| screening wall time | 22 s |
| value sizing wall time | 297 s |
| designs proposed / invalid / duplicate | 9 / 6 / 0 |
| structures / passed the screen | 3 / 1 |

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
