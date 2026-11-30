# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed10`. Stop reason: **round_budget**. Selected design: **c0156** (sshi_fbr_pi_filter).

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
| 1 | 1 | voltage_doubler_clamp | new_topology | 13047aad6358 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 2 | fbr_sshi_clamp | new_topology | c157eb0b2087 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 2 | 1 | full_wave_doubler_clamp | new_topology | d171b36f0fd9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | sshi_fbr_clamp | new_topology | 40eae91a637a | evaluated | S2 250 % S4 962 % S6 515 % | c0001 | 0/6 | -13.62 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | sshi_fbr_correct | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 5 | 1 | sshi_half_bridge | new_topology | 6c1b59c2baf5 | evaluated | S2 247 % S4 893 % S6 475 % | c0050 | 0/6 | -7.92 | underpower / slow_start / not_settled / ripple |
| 6 | 1 | sshi_doubler_clamp | new_topology | c84d86d9a208 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 7 | 1 | sshi_hybrid_rect | new_topology | 3385482849c3 | screen_failed | S2 -8 % S4 -54 % S6 -23 % | - | - | - | underpower |
| 8 | 1 | sshi_fbr_lc_filter | modify_topology | 797ef4cba6c7 | evaluated | S2 235 % S4 859 % S6 481 % | c0099 | 0/6 | 19.14 | ripple |
| 9 | 1 | sshi_fbr_pi_filter | new_topology | 55d1b27ebd06 | evaluated | S2 235 % S4 864 % S6 482 % | c0108 | 0/6 | 20.38 | slow_start / ripple |
| 10 | 1 | sshi_fbr_double_pi | new_topology | 5c879d07024a | evaluated | S2 235 % S4 863 % S6 482 % | c0133 | 0/6 | 12.82 | slow_start / not_settled / ripple |
| 11 | 1 | sshi_doubler_pi | new_topology | 26b7cd59d05e | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | sshi_fullwave_doubler_pi | new_topology | 5eb2ceaae8dd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 277 | 11478 |
| 2 | 1 | 211 | 8725 |
| 3 | 1 | 174 | 7243 |
| 4 | 1 | 169 | 6919 |
| 5 | 1 | 180 | 7399 |
| 6 | 1 | 213 | 8618 |
| 7 | 1 | 288 | 11454 |
| 8 | 1 | 126 | 5183 |
| 9 | 1 | 119 | 4818 |
| 10 | 1 | 139 | 5619 |
| 11 | 2 | 290 | 11528 |
| 12 | 1 | 215 | 8655 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_clamp | 48 | -13.62 | 19.39 | c0036 | 0/6 |
| c0050 | sshi_half_bridge | 48 | -7.92 | 17.76 | c0080 | 0/6 |
| c0099 | sshi_fbr_lc_filter | 32 | 19.14 | 20.91 | c0169 | 0/6 |
| c0108 | sshi_fbr_pi_filter | 48 | 20.38 | 21.33 | c0156 | 0/6 |

182 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0156**: sshi_fbr_pi_filter (origin size, topology 55d1b27ebd06)

```
L1 L pzp nl 1.62e-05
S1 S nl pzn ctrl=G1
G1 SYNC ton=1.65e-06s phase=0.0539 edges=both
D1 D pzp n_raw DSCH
D2 D pzn n_raw DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C_raw C n_raw 0 5.8e-07
L_filter L n_raw out 6.73e-05
C_out C out 0 9.94e-07
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 28.2 | 0.118 | 34.4 | 108 | ok | ok | **FAIL** | ok | ok |
| S2 | 3.32 | 3.33 | 29.2 | 0.138 | 73.4 | 106 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.4 | 3.42 | 41.7 | 0.0525 | 5.25 | 224 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.36 | 3.36 | 16.8 | 0.202 | 11.3 | 62.6 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.36 | 3.37 | 28 | 0.148 | 24.1 | 85.9 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.36 | 3.38 | 28.5 | 0.128 | 34.3 | 100 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.35 | 3.36 | 20 | 0.178 | 23.9 | 73.7 | ok | ok | **FAIL** | **FAIL** | ok |
| H2 | 3.37 | 3.38 | 27.8 | 0.0985 | 51.6 | 132 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 41.5 | 0.0477 | 1.15 | 281 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.1 | 3.15 | 89.7 | 0.197 | 48.2 | 94.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0156: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.0282 | <= 0.02 | -0.41 |
| search | S2 | ripple | 0.0292 | <= 0.02 | -0.46 |
| search | S3 | ripple | 0.0417 | <= 0.02 | -1.08 |
| search | S4 | startup | 0.202 | <= 0.15 | -0.35 |
| search | S5 | ripple | 0.028 | <= 0.02 | -0.40 |
| search | S6 | ripple | 0.0285 | <= 0.02 | -0.42 |
| heldout | H1 | ripple | 0.02 | <= 0.02 | -0.00 |
| heldout | H1 | startup | 0.178 | <= 0.15 | -0.18 |
| heldout | H2 | ripple | 0.0278 | <= 0.02 | -0.39 |
| heldout | H3 | ripple | 0.0415 | <= 0.02 | -1.07 |
| heldout | H4 | ripple | 0.0897 | <= 0.02 | -3.49 |
| heldout | H4 | startup | 0.197 | <= 0.15 | -0.32 |
| heldout | H4 | settled | 0.0773 | <= 0.01 | -6.73 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3956 s |
| model calls | 14 |
| time in model calls | 2402 s |
| prompt tokens | 68457 |
| completion tokens | 97639 |
| of which reasoning tokens | not reported |
| simulations run | 1407 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20583 s |
| simulation wall time | 2828 s |
| screening simulations | 147 |
| screening wall time | 74 s |
| value sizing wall time | 2500 s |
| designs proposed / invalid / duplicate | 13 / 0 / 1 |
| structures / passed the screen | 12 / 5 |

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
