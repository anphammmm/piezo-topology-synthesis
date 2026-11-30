# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed7`. Stop reason: **stagnation**. Selected design: **c0036** (P-SSHI_LC_Filter).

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
| 1 | 1 | P-SSHI_Bridge_Zener | new_topology | 40eae91a637a | evaluated | S2 254 % S4 984 % S6 522 % | c0001 | 1/6 | 12.59 | slow_start / not_settled / ripple |
| 2 | 1 | P-SSHI_LC_Filter | new_topology | 797ef4cba6c7 | evaluated | S2 253 % S4 983 % S6 522 % | c0034 | 0/6 | 20.44 | ripple |
| 3 | 1 | P-SSHI_PiFilter | new_topology | 55d1b27ebd06 | evaluated | S2 254 % S4 983 % S6 521 % | c0043 | 0/6 | -8.48 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | P-SSHI_VoltageDoubler | new_topology | a083de3687b6 | screen_failed | S2 -3 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 5 | 1 | S-SSHI_LC_Filter | new_topology | b46dfe2754dc | evaluated | S2 175 % S4 465 % S6 339 % | c0068 | 0/6 | 15.66 | slow_start / not_settled / ripple |
| 6 | 1 | S-SSHI_Floating_LC | new_topology | 7bad8c95f018 | evaluated | S2 249 % S4 955 % S6 513 % | c0077 | 0/6 | 20.41 | ripple |
| 6 | 2 | P-SSHI_ZenerMid_LC | new_topology | fc3d5b761bf7 | evaluated | S2 253 % S4 983 % S6 522 % | c0078 | 0/6 | 20.48 | ripple |
| 6 | 3 | P-SSHI_HalfBridge_LC | new_topology | 16cada6fa8db | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 1 | P-SSHI_PiFilter_v2 | new_topology | 55d1b27ebd06 | duplicate | same as c0043 | - | - | - | - |
| 8 | 1 | P-SSHI_PiFilter | new_topology | 55d1b27ebd06 | duplicate | same as c0043 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 221 | 8333 |
| 2 | 1 | 144 | 5406 |
| 3 | 1 | 184 | 7201 |
| 4 | 2 | 258 | 9806 |
| 5 | 1 | 296 | 11558 |
| 6 | 1 | 210 | 8270 |
| 7 | 1 | 154 | 5984 |
| 8 | 1 | 102 | 3972 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | P-SSHI_Bridge_Zener | 32 | 12.59 | 19.79 | c0026 | 0/6 |
| c0034 | P-SSHI_LC_Filter | 48 | 20.44 | 23.69 | c0036 | 1/6 |
| c0078 | P-SSHI_ZenerMid_LC | 48 | 20.48 | 22.23 | c0122 | 0/6 |
| c0077 | S-SSHI_Floating_LC | 32 | 20.41 | 20.89 | c0146 | 0/6 |

167 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0036**: P-SSHI_LC_Filter (origin size, topology 797ef4cba6c7)

```
L1 L pzp n1 0.000985
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.57e-05s phase=-0.0139 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_rect out 0.00233
C1 C out 0 3.42e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 10.9 | 0.232 | 34.5 | 118 | ok | ok | ok | **FAIL** | ok |
| S2 | 3.35 | 3.36 | 37 | 0.263 | 74.7 | 117 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 3.41 | 3.41 | 19 | 0.106 | 5.27 | 241 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.37 | 193 | 0.381 | 11 | 69.3 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 3.37 | 3.38 | 10.8 | 0.289 | 24.2 | 94.2 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 11.6 | 0.238 | 34.6 | 114 | ok | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 21.6 | 0.337 | 24.1 | 82 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 3.38 | 3.38 | 11.3 | 0.197 | 51.8 | 142 | ok | ok | ok | **FAIL** | ok |
| H3 | 3.39 | 3.4 | 20.9 | 0.0968 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.9 | 3 | 210 | 0.358 | 42 | 96.2 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0036: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 44 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 19 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | startup | 0.232 | <= 0.15 | -0.54 |
| search | S2 | ripple | 0.037 | <= 0.02 | -0.85 |
| search | S2 | startup | 0.263 | <= 0.15 | -0.75 |
| search | S2 | settled | 0.131 | <= 0.01 | -12.08 |
| search | S4 | ripple | 0.193 | <= 0.02 | -8.64 |
| search | S4 | startup | 0.381 | <= 0.15 | -1.54 |
| search | S4 | settled | 0.347 | <= 0.01 | -33.68 |
| search | S5 | startup | 0.289 | <= 0.15 | -0.92 |
| search | S6 | startup | 0.238 | <= 0.15 | -0.59 |
| heldout | H1 | ripple | 0.0216 | <= 0.02 | -0.08 |
| heldout | H1 | startup | 0.337 | <= 0.15 | -1.25 |
| heldout | H1 | settled | 0.189 | <= 0.01 | -17.86 |
| heldout | H2 | startup | 0.197 | <= 0.15 | -0.31 |
| heldout | H3 | ripple | 0.0209 | <= 0.02 | -0.04 |
| heldout | H4 | ripple | 0.21 | <= 0.02 | -9.49 |
| heldout | H4 | startup | 0.358 | <= 0.15 | -1.38 |
| heldout | H4 | settled | 0.22 | <= 0.01 | -20.98 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4091 s |
| model calls | 9 |
| time in model calls | 1569 s |
| prompt tokens | 51382 |
| completion tokens | 60530 |
| of which reasoning tokens | not reported |
| simulations run | 1269 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 27658 s |
| simulation wall time | 3850 s |
| screening simulations | 99 |
| screening wall time | 76 s |
| value sizing wall time | 3395 s |
| designs proposed / invalid / duplicate | 10 / 0 / 2 |
| structures / passed the screen | 8 / 6 |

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
