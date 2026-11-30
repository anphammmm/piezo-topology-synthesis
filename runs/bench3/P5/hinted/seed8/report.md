# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed8`. Stop reason: **stagnation**. Selected design: **c0075** (SSHI_FBR_LC).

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
| 1 | 1 | SSHI_FBR | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -13.62 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | FULL_SYNC_RECT | new_topology | b8c15461bdb9 | screen_failed | S2 94 % S4 -43 % S6 142 % | - | - | - | underpower |
| 2 | 1 | SSHI_HalfBridge | new_topology | 1d3b70da2658 | evaluated | S2 266 % S4 979 % S6 507 % | c0042 | 0/6 | 13.54 | slow_start / ripple |
| 2 | 2 | FBR_Zener | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 3 | 1 | SSHI_FBR_LC | new_topology | 797ef4cba6c7 | evaluated | S2 246 % S4 941 % S6 504 % | c0075 | 0/6 | 22.76 | slow_start / ripple |
| 4 | 1 | SSHI_HB_LC | new_topology | 388285cdbf4c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 1 | SSHI_FBR_CLC | new_topology | e80e9c94c963 | evaluated | S2 237 % S4 933 % S6 482 % | c0092 | 0/6 | -6.06 | underpower / slow_start / not_settled / ripple |
| 6 | 1 | SSHI_HB_LC | new_topology | ab6c14f04c60 | evaluated | S2 261 % S4 962 % S6 500 % | c0101 | 0/6 | 18.44 | ripple |
| 7 | 1 | SSHI_FBR_PI_LC | new_topology | 55d1b27ebd06 | evaluated | S2 246 % S4 941 % S6 504 % | c0110 | 0/6 | 20.32 | ripple |
| 8 | 1 | SSHI_FBR_C_L_C | new_topology | 55d1b27ebd06 | duplicate | same as c0110 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 228 | 8984 |
| 2 | 1 | 229 | 8999 |
| 3 | 1 | 146 | 5806 |
| 4 | 1 | 185 | 7357 |
| 5 | 1 | 209 | 8313 |
| 6 | 1 | 159 | 6230 |
| 7 | 1 | 128 | 5077 |
| 8 | 1 | 184 | 7374 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR | 48 | -13.62 | 19.56 | c0030 | 0/6 |
| c0042 | SSHI_HalfBridge | 24 | 13.54 | 17.79 | c0071 | 0/6 |
| c0075 | SSHI_FBR_LC | 48 | 22.76 | 22.73 | c0109 | 0/6 |
| c0110 | SSHI_FBR_PI_LC | 48 | 20.32 | 22.69 | c0146 | 0/6 |

175 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0075**: SSHI_FBR_LC (origin llm, topology 797ef4cba6c7)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.97e-05s phase=0.02 edges=both
D1 D pzp n_bridge DSCH
D2 D pzn n_bridge DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_bridge out 0.0001
C1 C out 0 2.2e-06
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 18.2 | 0.152 | 34.5 | 117 | ok | ok | ok | **FAIL** | ok |
| S2 | 3.35 | 3.35 | 18.4 | 0.173 | 74.7 | 116 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 29 | 0.0684 | 5.27 | 239 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.6 | 0.252 | 11.3 | 69.1 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.1 | 0.19 | 24.2 | 93.1 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.2 | 0.158 | 34.6 | 112 | ok | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 13.3 | 0.223 | 24.1 | 80.9 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 18.4 | 0.128 | 51.8 | 140 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 30 | 0.0629 | 1.15 | 299 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.32 | 3.35 | 66.8 | 0.238 | 55.3 | 108 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0075: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 44 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | startup | 0.152 | <= 0.15 | -0.02 |
| search | S2 | startup | 0.173 | <= 0.15 | -0.16 |
| search | S3 | ripple | 0.029 | <= 0.02 | -0.45 |
| search | S4 | startup | 0.252 | <= 0.15 | -0.68 |
| search | S5 | startup | 0.19 | <= 0.15 | -0.27 |
| search | S6 | startup | 0.158 | <= 0.15 | -0.05 |
| heldout | H1 | startup | 0.223 | <= 0.15 | -0.49 |
| heldout | H3 | ripple | 0.03 | <= 0.02 | -0.50 |
| heldout | H4 | ripple | 0.0668 | <= 0.02 | -2.34 |
| heldout | H4 | startup | 0.238 | <= 0.15 | -0.58 |
| heldout | H4 | settled | 0.125 | <= 0.01 | -11.49 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3442 s |
| model calls | 8 |
| time in model calls | 1467 s |
| prompt tokens | 43303 |
| completion tokens | 58140 |
| of which reasoning tokens | not reported |
| simulations run | 1329 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23607 s |
| simulation wall time | 3213 s |
| screening simulations | 111 |
| screening wall time | 62 s |
| value sizing wall time | 2457 s |
| designs proposed / invalid / duplicate | 10 / 0 / 1 |
| structures / passed the screen | 9 / 6 |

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
