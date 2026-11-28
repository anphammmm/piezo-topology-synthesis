# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/hinted/seed2`. Stop reason: **stagnation**. Selected design: **c0079** (Full-SECE).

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
| 1 | 1 | Parallel-SSHI | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -5.25 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | Bridge-Doubler-Clamp | new_topology | 17f550100be6 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 3 | 1 | SECE-Dual-Path | new_topology | b12ad9074039 | screen_failed | S4 -56 % S6 -18 % | - | - | - | underpower |
| 4 | 1 | Greinacher-Doubler-Clamp | new_topology | 3050ce3cd8e7 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | Full-Wave-Doubler-Clamp | new_topology | d171b36f0fd9 | screen_failed | S2 -0 % S4 -0 % S6 2 % | - | - | - | underpower |
| 6 | 1 | Dual-Boost-Converter | new_topology | 5ed0c34a3ad2 | evaluated | S2 160 % S4 368 % S6 286 % | c0050 | 0/6 | -14.51 | sim_failed / underpower / slow_start / not_settled / ripple |
| 7 | 1 | Full-SECE | new_topology | 0adbe8e48e6d | evaluated | S2 1571 % S4 642 % S6 1957 % | c0059 | 1/6 | 11.95 | sim_failed / overvoltage / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 136 | 5243 |
| 2 | 1 | 251 | 9541 |
| 3 | 1 | 188 | 7026 |
| 4 | 1 | 300 | 11190 |
| 5 | 1 | 214 | 8036 |
| 6 | 1 | 178 | 6736 |
| 7 | 1 | 259 | 9838 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Parallel-SSHI | 48 | -5.25 | 20.89 | c0041 | 1/6 |
| c0050 | Dual-Boost-Converter | 32 | -14.51 | -12.36 | c0118 | 0/6 |
| c0059 | Full-SECE | 48 | 11.95 | 53.03 | c0079 | 3/6 |

132 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0079**: Full-SECE (origin size, topology 0adbe8e48e6d)

```
L1 L pzp n1 0.00216
S1 S n1 out ctrl=G1
S2 S pzn 0 ctrl=G1
L2 L pzn n2 0.00454
S3 S n2 out ctrl=G2
S4 S pzp 0 ctrl=G2
Cout C out 0 4.69e-06
DZ D 0 out DZ33
G1 SYNC ton=2.75e-05s phase=-0.0758 edges=pos
G2 SYNC ton=2.99e-05s phase=0.12 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.47 | 2.53 | 13.4 | 0.0743 | 18.5 | 22.1 | ok | ok | ok | ok | ok |
| S2 | 2.37 | 2.44 | 26.5 | 0.0743 | 37.6 | 43.5 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.41 | 3.63 | 183 | 0.0443 | 5.28 | 750 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.51 | 1.55 | 3.93 | - | 2.29 | 3.97 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.48 | 2.53 | 12.3 | 0.102 | 13.1 | 16.4 | ok | ok | ok | ok | ok |
| S6 | 2.07 | 2.19 | 10.9 | 0.0812 | 13 | 15.8 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.74 | 1.79 | 7.4 | - | 6.47 | 8.6 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.79 | 2.81 | 19.7 | 0.0786 | 35.5 | 41.8 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.68 | 255 | 0.0412 | 1.15 | 1.44e+03 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0079: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 94 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 94 % |
| S6 | 62 % |
| H1 | 25 % |
| H2 | 56 % |
| H3 | 0 % |
| H4 | 19 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0265 | <= 0.02 | -0.32 |
| search | S3 | vout_max | 3.63 | <= 3.6 | -0.01 |
| search | S3 | ripple | 0.183 | <= 0.02 | -8.15 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | vout_min | 1.74 | >= 1.8 | -0.03 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H3 | vout_max | 3.68 | <= 3.6 | -0.02 |
| heldout | H3 | ripple | 0.255 | <= 0.02 | -11.74 |
| heldout | H4 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H4 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H4 | ripple | not reached | <= 0.02 | -1.00 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H4 | settled | not reached | <= 0.01 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3891 s |
| model calls | 7 |
| time in model calls | 1527 s |
| prompt tokens | 26471 |
| completion tokens | 57610 |
| of which reasoning tokens | not reported |
| simulations run | 1047 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21801 s |
| simulation wall time | 2936 s |
| screening simulations | 87 |
| screening wall time | 75 s |
| value sizing wall time | 2563 s |
| designs proposed / invalid / duplicate | 7 / 0 / 0 |
| structures / passed the screen | 7 / 3 |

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
