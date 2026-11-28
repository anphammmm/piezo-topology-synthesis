# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/no_screen/seed2`. Stop reason: **stagnation**. Selected design: **c0002** (sshi_classic).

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
| 1 | 1 | ssh_fbr |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | ssh_half |  |  | invalid | D1: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 1 | 3 | ssh_clamp |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 2 | 1 | sync_boost_dual | new_topology | 2c10dd79b66d | evaluated |  | c0001 | 0/6 | 6.45 | pinned |
| 2 | 2 | sshi_classic | new_topology | 8ac9d6a6d5e1 | evaluated |  | c0002 | 0/6 | 6.45 | pinned |
| 2 | 3 | sync_boost_single |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 3 | 1 | sshi_fixed |  |  | invalid | D1: value='DSCH' is not a number / S1: ctrl must name a SYNC component (got 'SYNC1') / D1: diode model must be one of DS | - | - | - | - |
| 4 | 1 | symmetric_boost_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 5 | 1 | double_ended_boost |  |  | invalid | D1: value='DSCH' is not a number / SYNC1: ton None outside [1e-07, 0.001] s / SYNC2: ton None outside [1e-07, 0.001] s / | - | - | - | - |
| 5 | 2 | half_wave_boost |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / SYNC1: ton None outside [1e-07, 0.001] s / D1: dio | - | - | - | - |
| 5 | 3 | sshi_mirror |  |  | invalid | D1: value='DSCH' is not a number / SYNC1: ton None outside [1e-07, 0.001] s / D1: diode model must be one of DSCH, DSI,  | - | - | - | - |
| 6 | 1 | boost_rectifier_fixed |  |  | invalid | D1: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 7 | 1 | sync_dual_boost_fixed |  |  | invalid | D1: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 298 | 10314 |
| 2 | 1 | 203 | 7242 |
| 3 | 2 | 276 | 9784 |
| 4 | 2 | 319 | 11087 |
| 5 | 2 | 280 | 10087 |
| 6 | 2 | 200 | 7206 |
| 7 | 2 | 198 | 7311 |

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

3 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0002**: sshi_classic (origin llm, topology 8ac9d6a6d5e1)

```
SYNC1 SYNC ton=0.0001s phase=0 edges=both
S1 S pzp n1 ctrl=SYNC1
L1 L n1 pzn 0.001
D1 D pzp out DSCH
C1 C out 0 2.2e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | -1.09 | -1.09 | 0.0145 | - | 0.543 | 61.9 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | -0.499 | -0.499 | 0.0124 | - | 0.249 | 61.9 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | -4.86 | -4.86 | 0.0386 | - | 2.36 | 247 | **FAIL** | ok | ok | **FAIL** | ok |
| S4 | -2.32 | -2.32 | 0.0145 | - | 1.14 | 27.5 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | -1.63 | -1.63 | 0.0198 | - | 0.809 | 53.8 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | -1.09 | -1.09 | 0.0124 | - | 0.543 | 45.7 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | -1.63 | -1.63 | 0.0135 | - | 0.809 | 34.8 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | -0.747 | -0.747 | 0.0557 | - | 0.372 | 638 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | -10.3 | -10.3 | 0.0601 | - | 4.86 | 337 | **FAIL** | ok | ok | **FAIL** | ok |
| H4 | -0.747 | -0.747 | 0.0134 | - | 0.372 | 61.6 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0002: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | -1.09 | >= 4.5 | -1.24 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | -0.499 | >= 4.5 | -1.11 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_min | -4.86 | >= 4.5 | -2.08 |
| search | S3 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | -2.32 | >= 4.5 | -1.52 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | -1.63 | >= 4.5 | -1.36 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | -1.09 | >= 4.5 | -1.24 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | -1.63 | >= 4.5 | -1.36 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | -0.747 | >= 4.5 | -1.17 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_min | -10.3 | >= 4.5 | -3.30 |
| heldout | H3 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | -0.747 | >= 4.5 | -1.17 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1963 s |
| model calls | 13 |
| time in model calls | 1775 s |
| prompt tokens | 53356 |
| completion tokens | 63031 |
| of which reasoning tokens | not reported |
| simulations run | 186 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1324 s |
| simulation wall time | 187 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 13 / 11 / 0 |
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
