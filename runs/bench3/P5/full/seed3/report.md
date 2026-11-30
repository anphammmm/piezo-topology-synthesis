# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed3`. Stop reason: **time_budget**. Selected design: **c0166** (sshi_clc_filter).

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
| 1 | 1 | sync_bridge_fixed | new_topology | b8c15461bdb9 | screen_failed | S2 104 % S4 2 % S6 163 % | - | - | - | underpower |
| 2 | 1 | sync_bridge_full_fixed | new_topology | b8c15461bdb9 | duplicate | same as sync_bridge_fixed | - | - | - | - |
| 3 | 1 | sshi_zener_fbr_fixed | new_topology | 40eae91a637a | evaluated | S2 254 % S4 984 % S6 522 % | c0001 | 1/6 | 34.07 | slow_start / ripple |
| 4 | 1 | sshi_lc_filter | modify_topology | 797ef4cba6c7 | evaluated | S2 253 % S4 983 % S6 522 % | c0042 | 1/6 | 34.07 | slow_start / ripple |
| 5 | 1 | sshi_double_l_filter | new_topology | 37f191e48245 | evaluated | S2 253 % S4 983 % S6 522 % | c0067 | 0/6 | 20.52 | ripple |
| 6 | 1 | sshi_clc_filter | new_topology | 55d1b27ebd06 | evaluated | S2 254 % S4 983 % S6 521 % | c0076 | 2/6 | 45.35 | slow_start / ripple |
| 7 | 1 | sshi_clc_zener_mid | modify_topology | f175c6f663a5 | evaluated | S2 254 % S4 983 % S6 521 % | c0109 | 2/6 | 45.35 | slow_start / ripple |
| 8 | 1 | sshi_half_bridge_clc | new_topology | f0058023f449 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | sshi_clc_zener_out_refined | modify_topology | 55d1b27ebd06 | duplicate | same as c0076 | - | - | - | - |
| 10 | 1 | sshi_clc_low_c1_boost | new_topology | 55d1b27ebd06 | duplicate | same as c0076 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 239 | 9785 |
| 2 | 2 | 243 | 9698 |
| 3 | 2 | 199 | 7801 |
| 4 | 1 | 218 | 8272 |
| 5 | 1 | 294 | 10900 |
| 6 | 1 | 172 | 6376 |
| 7 | 1 | 185 | 6580 |
| 8 | 1 | 231 | 8189 |
| 9 | 1 | 224 | 7987 |
| 10 | 1 | 282 | 10299 |
| 11 | 1 | 246 | 9086 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_zener_fbr_fixed | 48 | 34.07 | 45.14 | c0047 | 2/6 |
| c0042 | sshi_lc_filter | 48 | 34.07 | 34.44 | c0190 | 1/6 |
| c0076 | sshi_clc_filter | 48 | 45.35 | 45.39 | c0166 | 2/6 |
| c0109 | sshi_clc_zener_mid | 48 | 45.35 | 45.11 | c0122 | 2/6 |
| c0067 | sshi_double_l_filter | 16 | 20.52 | 30.47 | c0213 | 1/6 |

214 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0166**: sshi_clc_filter (origin size, topology 55d1b27ebd06)

```
L1 L pzp n_flip 0.00108
S1 S n_flip pzn ctrl=G1
G1 SYNC ton=1.62e-05s phase=-0.000134 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C n_rect 0 1.02e-06
L2 L n_rect out 0.01
C2 C out 0 8.78e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 19 | 0.128 | 34.5 | 119 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19.3 | 0.147 | 74.9 | 118 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 29.2 | 0.0583 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.2 | 0.212 | 11.3 | 70.4 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.8 | 0.16 | 24.2 | 94.5 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 21 | 0.133 | 34.6 | 114 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 14 | 0.188 | 24.1 | 82.3 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.39 | 19.6 | 0.11 | 51.8 | 143 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 29.7 | 0.0534 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.35 | 3.36 | 19.2 | 0.198 | 56 | 111 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0166: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 69 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 25 % |
| H1 | 0 % |
| H2 | 69 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0292 | <= 0.02 | -0.46 |
| search | S4 | startup | 0.212 | <= 0.15 | -0.41 |
| search | S5 | startup | 0.16 | <= 0.15 | -0.07 |
| search | S6 | ripple | 0.021 | <= 0.02 | -0.05 |
| heldout | H1 | startup | 0.188 | <= 0.15 | -0.25 |
| heldout | H3 | ripple | 0.0297 | <= 0.02 | -0.49 |
| heldout | H4 | startup | 0.198 | <= 0.15 | -0.32 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4032 s |
| model calls | 14 |
| time in model calls | 2534 s |
| prompt tokens | 62969 |
| completion tokens | 94973 |
| of which reasoning tokens | not reported |
| simulations run | 1539 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 24922 s |
| simulation wall time | 3349 s |
| screening simulations | 87 |
| screening wall time | 57 s |
| value sizing wall time | 3014 s |
| designs proposed / invalid / duplicate | 10 / 0 / 3 |
| structures / passed the screen | 7 / 5 |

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
