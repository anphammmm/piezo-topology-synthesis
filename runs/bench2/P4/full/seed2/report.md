# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/full/seed2`. Stop reason: **stagnation**. Selected design: **c0029** (SSHI_FBR).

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
| 1 | 1 | Synchronous_Full_Bridge | new_topology | b8c15461bdb9 | evaluated | S2 216 % S4 170 % S6 124 % | c0001 | 0/6 | -14.12 | underpower / ripple |
| 1 | 2 | SSHI_FBR | new_topology | 40eae91a637a | evaluated | S2 562 % S4 791 % S6 245 % | c0002 | 1/6 | 8.44 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | SSHI_FBR_Optimized | new_topology | 40eae91a637a | duplicate | same as c0002 | - | - | - | - |
| 2 | 2 | SFB_Pulsed | new_topology | b8c15461bdb9 | duplicate | same as c0001 | - | - | - | - |
| 3 | 1 | Rectified_Boost_Corrected | new_topology | b96d5fdbb6bb | evaluated | S2 398 % S4 469 % S6 173 % | c0083 | 3/6 | 46.69 | slow_start / not_settled / ripple |
| 4 | 1 | Sync_SSHI_FBR | new_topology | a8b9213046b9 | screen_failed | S2 -18 % S4 -54 % S6 -5 % | - | - | - | underpower |
| 5 | 1 | Dual_Boost_Harvester | new_topology | 91debbbb1096 | screen_failed | S2 -38 % S4 -56 % S6 -11 % | - | - | - | underpower |
| 6 | 1 | Dual_SECE | new_topology | 2c7f143a90f6 | screen_failed | S2 -38 % S4 -56 % S6 -11 % | - | - | - | underpower |
| 7 | 1 | SSHI_Half_Bridge | new_topology | 40eae91a637a | duplicate | same as c0002 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 264 | 10701 |
| 2 | 1 | 301 | 11713 |
| 3 | 2 | 207 | 8444 |
| 4 | 2 | 215 | 8479 |
| 5 | 1 | 219 | 8863 |
| 6 | 1 | 154 | 6272 |
| 7 | 2 | 258 | 10364 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | SSHI_FBR | 48 | 8.44 | 76.15 | c0029 | 5/6 |
| c0001 | Synchronous_Full_Bridge | 48 | -14.12 | 6.45 | c0146 | 0/6 |
| c0083 | Rectified_Boost_Corrected | 48 | 46.69 | 32.92 | c0108 | 2/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0029**: SSHI_FBR (origin size, topology 40eae91a637a)

```
L1 L pzp n1 0.000419
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.81e-06s phase=0.161 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 6.91e-07
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.37 | 2.39 | 36.5 | 0.0889 | 17.1 | 23.2 | ok | ok | ok | ok | ok |
| S2 | 2.36 | 2.37 | 42.5 | 0.179 | 8.16 | 11.9 | ok | ok | ok | ok | ok |
| S3 | 3.37 | 3.39 | 36.9 | 0.0297 | 2.42 | 74.3 | ok | ok | ok | ok | ok |
| S4 | 2 | 2.01 | 27.4 | 0.248 | 3.99 | 6.98 | ok | ok | ok | ok | ok |
| S5 | 1.82 | 1.83 | 30.4 | 0.0973 | 22.1 | 30.8 | ok | ok | ok | ok | ok |
| S6 | 1.52 | 1.55 | 60.5 | - | 11.6 | 27.7 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.17 | 2.19 | 33.3 | 0.133 | 10.1 | 14.5 | ok | ok | ok | ok | ok |
| H2 | 2.87 | 2.89 | 41.7 | 0.0493 | 37.5 | 47.8 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.39 | 45.1 | 0.0267 | 1.13 | 112 | ok | ok | ok | ok | ok |
| H4 | 1.69 | 1.71 | 49.6 | - | 6.08 | 13.6 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0029: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 94 % |
| S6 | 0 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 94 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S6 | vout_min | 1.52 | >= 1.8 | -0.15 |
| search | S6 | ripple | 0.0605 | <= 0.05 | -0.21 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 1.69 | >= 1.8 | -0.06 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3552 s |
| model calls | 11 |
| time in model calls | 1619 s |
| prompt tokens | 57080 |
| completion tokens | 64836 |
| of which reasoning tokens | not reported |
| simulations run | 1131 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23424 s |
| simulation wall time | 3228 s |
| screening simulations | 75 |
| screening wall time | 57 s |
| value sizing wall time | 2862 s |
| designs proposed / invalid / duplicate | 9 / 0 / 3 |
| structures / passed the screen | 6 / 3 |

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
