# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/hinted/seed4`. Stop reason: **stagnation**. Selected design: **c0059** (sshi_pi_filter).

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
| 1 | 1 | sshi_fbr | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -13.62 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | sync_bridge | new_topology | b8c15461bdb9 | screen_failed | S2 96 % S4 -36 % S6 145 % | - | - | - | underpower |
| 1 | 3 | sce_boost | new_topology | 17b031ae1b3d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 1 | voltage_doubler | new_topology | d171b36f0fd9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 2 | 2 | sece_boost | new_topology | 17b031ae1b3d | duplicate | same as sce_boost | - | - | - | - |
| 3 | 1 | sym_sece | new_topology | b12ad9074039 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 4 | 1 | sym_sece_back | new_topology | d3a117f8c974 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 5 | 1 | sshi_lc_filter | new_topology | 797ef4cba6c7 | evaluated | S2 249 % S4 950 % S6 509 % | c0050 | 0/6 | 19.73 | ripple |
| 6 | 1 | sshi_pi_filter | new_topology | 55d1b27ebd06 | evaluated | S2 249 % S4 950 % S6 509 % | c0059 | 1/6 | 33.07 | slow_start / ripple |
| 7 | 1 | sshi_se_pi | new_topology | f2b312cccb81 | screen_failed | S2 -1 % S4 -17 % S6 -4 % | - | - | - | underpower |
| 8 | 1 | sshi_double_pi | new_topology | 5c879d07024a | evaluated | S2 249 % S4 950 % S6 509 % | c0116 | 0/6 | 21.83 | slow_start / ripple |
| 9 | 1 | sshi_lclc_filter | new_topology | 97036d946b55 | evaluated | S2 249 % S4 950 % S6 509 % | c0133 | 1/6 | 33.07 | slow_start / ripple |
| 10 | 1 | sshi_triple_lc | new_topology | b4a8b3e8facc | evaluated | S2 249 % S4 950 % S6 509 % | c0150 | 0/6 | 22.13 | slow_start / ripple |
| 11 | 1 | sshi_clclc_filter | new_topology | 5c879d07024a | duplicate | same as c0116 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 245 | 9810 |
| 2 | 1 | 226 | 8861 |
| 3 | 1 | 211 | 8128 |
| 4 | 1 | 274 | 10652 |
| 5 | 1 | 153 | 5877 |
| 6 | 1 | 140 | 5246 |
| 7 | 1 | 214 | 8040 |
| 8 | 1 | 169 | 6442 |
| 9 | 1 | 190 | 7040 |
| 10 | 1 | 154 | 5729 |
| 11 | 1 | 246 | 9436 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr | 48 | -13.62 | 19.25 | c0037 | 0/6 |
| c0050 | sshi_lc_filter | 48 | 19.73 | 30.46 | c0109 | 1/6 |
| c0059 | sshi_pi_filter | 48 | 33.07 | 22.66 | c0107 | 0/6 |
| c0133 | sshi_lclc_filter | 48 | 33.07 | 32.87 | c0175 | 1/6 |

199 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0059**: sshi_pi_filter (origin llm, topology 55d1b27ebd06)

```
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.97e-05s phase=0 edges=both
C_pre C n_rect 0 1e-06
L2 L n_rect out 0.01
C_out C out 0 1e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 19.8 | 0.137 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 20.2 | 0.157 | 74.7 | 117 | ok | ok | **FAIL** | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 30.3 | 0.0623 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.8 | 0.227 | 11.3 | 69.9 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 19.6 | 0.171 | 24.2 | 94.1 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 21.2 | 0.143 | 34.6 | 114 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 14.7 | 0.202 | 24.1 | 81.8 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 20.2 | 0.115 | 51.8 | 142 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 31 | 0.0571 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 20.5 | 0.213 | 55.8 | 110 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0059: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 25 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 38 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0202 | <= 0.02 | -0.01 |
| search | S2 | startup | 0.157 | <= 0.15 | -0.05 |
| search | S3 | ripple | 0.0303 | <= 0.02 | -0.52 |
| search | S4 | startup | 0.227 | <= 0.15 | -0.52 |
| search | S5 | startup | 0.171 | <= 0.15 | -0.14 |
| search | S6 | ripple | 0.0212 | <= 0.02 | -0.06 |
| heldout | H1 | startup | 0.202 | <= 0.15 | -0.34 |
| heldout | H2 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H3 | ripple | 0.031 | <= 0.02 | -0.55 |
| heldout | H4 | ripple | 0.0205 | <= 0.02 | -0.03 |
| heldout | H4 | startup | 0.213 | <= 0.15 | -0.42 |
| heldout | H4 | settled | 0.0232 | <= 0.01 | -1.32 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3488 s |
| model calls | 11 |
| time in model calls | 2222 s |
| prompt tokens | 54416 |
| completion tokens | 85261 |
| of which reasoning tokens | not reported |
| simulations run | 1509 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19543 s |
| simulation wall time | 2662 s |
| screening simulations | 147 |
| screening wall time | 74 s |
| value sizing wall time | 2347 s |
| designs proposed / invalid / duplicate | 14 / 0 / 2 |
| structures / passed the screen | 12 / 6 |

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
