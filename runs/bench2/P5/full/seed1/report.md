# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/full/seed1`. Stop reason: **round_budget**. Selected design: **c0115** (sshi_full_bridge_zener_filtered).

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
| 1 | 1 | sync_bridge_zener | new_topology | b8c15461bdb9 | screen_failed | S2 87 % S4 -72 % S6 126 % | - | - | - | underpower |
| 1 | 2 | sshi_half_wave | new_topology | 9375e33678a0 | screen_failed | S2 -4 % S4 -29 % S6 -16 % | - | - | - | underpower |
| 1 | 3 | half_bridge_zener | new_topology | 078b4877de0c | screen_failed | S2 0 % S4 1 % S6 4 % | - | - | - | underpower |
| 2 | 1 | sshi_half_rectifier | new_topology | 0059d12d6da4 | screen_failed | S2 -4 % S4 -29 % S6 -15 % | - | - | - | underpower |
| 3 | 1 | sshi_full_bridge_zener_fixed | new_topology | c364d0f2b6ab | evaluated | S2 254 % S4 984 % S6 521 % | c0001 | 0/6 | -5.22 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | sshi_full_wave_doubler_fixed | new_topology | d0bcd336cc49 | screen_failed | S2 -3 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 5 | 1 | sync_full_bridge | new_topology | b8c15461bdb9 | duplicate | same as sync_bridge_zener | - | - | - | - |
| 6 | 1 | full_wave_doubler_zener | new_topology | d171b36f0fd9 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 7 | 1 | half_bridge_sshi_zener | new_topology | 52b082893363 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 8 | 1 | sshi_full_bridge_dual_sync | new_topology | 87838e3cdbb1 | evaluated | S2 175 % S4 467 % S6 340 % | c0050 | 0/6 | 6.03 | slow_start / not_settled / ripple |
| 9 | 1 | sshi_full_bridge_zener_filtered | new_topology | bd7c8eda1fb9 | evaluated | S2 252 % S4 975 % S6 519 % | c0083 | 1/6 | 29.25 | slow_start / not_settled |
| 10 | 1 | sshi_dual_flip_zener | new_topology | a031c84870c4 | evaluated | S2 249 % S4 951 % S6 511 % | c0124 | 0/6 | 17.16 | slow_start / not_settled / ripple |
| 11 | 1 | sshi_full_bridge_lc_filter | new_topology | a2a8ec0c1662 | evaluated | S2 250 % S4 967 % S6 515 % | c0149 | 2/6 | 45.09 | slow_start / ripple |
| 12 | 1 | sshi_heavy_filter | modify_topology | a2a8ec0c1662 | duplicate | same as c0149 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 225 | 9306 |
| 2 | 1 | 212 | 8683 |
| 3 | 2 | 240 | 9880 |
| 4 | 2 | 240 | 9588 |
| 5 | 1 | 169 | 6785 |
| 6 | 1 | 213 | 8519 |
| 7 | 1 | 232 | 9313 |
| 8 | 1 | 225 | 9087 |
| 9 | 1 | 214 | 8473 |
| 10 | 1 | 240 | 9646 |
| 11 | 1 | 129 | 5162 |
| 12 | 1 | 178 | 7051 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_full_bridge_zener_fixed | 48 | -5.22 | 34.29 | c0048 | 1/6 |
| c0050 | sshi_full_bridge_dual_sync | 48 | 6.03 | 19.25 | c0143 | 0/6 |
| c0083 | sshi_full_bridge_zener_filtered | 48 | 29.25 | 45.21 | c0115 | 2/6 |
| c0149 | sshi_full_bridge_lc_filter | 48 | 45.09 | 32.85 | c0163 | 1/6 |
| c0124 | sshi_dual_flip_zener | 48 | 17.16 | 33.90 | c0205 | 1/6 |

246 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0115**: sshi_full_bridge_zener_filtered (origin size, topology bd7c8eda1fb9)

```
D1 D pzp out_raw DSCH
D2 D pzn out_raw DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.000232
G1 SYNC ton=8.17e-06s phase=0.0228 edges=both
C1 C out_raw 0 6.78e-07
R1 R out_raw out 91
C2 C out 0 1.31e-06
DZ1 D 0 out_raw DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 19.1 | 0.138 | 34.5 | 117 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.35 | 19.7 | 0.157 | 74.6 | 116 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 29.1 | 0.0624 | 5.27 | 239 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.3 | 0.228 | 11.3 | 69.2 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 19.2 | 0.172 | 24.2 | 93.1 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19 | 0.142 | 34.6 | 113 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 14.2 | 0.202 | 24.1 | 81 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.37 | 3.38 | 20.6 | 0.118 | 51.7 | 139 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 29.7 | 0.0573 | 1.15 | 299 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 20.3 | 0.214 | 55.7 | 109 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0115: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 38 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 44 % |
| H1 | 0 % |
| H2 | 50 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.157 | <= 0.15 | -0.05 |
| search | S3 | ripple | 0.0291 | <= 0.02 | -0.46 |
| search | S4 | startup | 0.228 | <= 0.15 | -0.52 |
| search | S5 | startup | 0.172 | <= 0.15 | -0.14 |
| heldout | H1 | startup | 0.202 | <= 0.15 | -0.35 |
| heldout | H2 | ripple | 0.0206 | <= 0.02 | -0.03 |
| heldout | H3 | ripple | 0.0297 | <= 0.02 | -0.49 |
| heldout | H4 | ripple | 0.0203 | <= 0.02 | -0.02 |
| heldout | H4 | startup | 0.214 | <= 0.15 | -0.42 |
| heldout | H4 | settled | 0.0261 | <= 0.01 | -1.61 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3601 s |
| model calls | 14 |
| time in model calls | 2516 s |
| prompt tokens | 62793 |
| completion tokens | 101493 |
| of which reasoning tokens | not reported |
| simulations run | 1791 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16186 s |
| simulation wall time | 2193 s |
| screening simulations | 147 |
| screening wall time | 112 s |
| value sizing wall time | 1835 s |
| designs proposed / invalid / duplicate | 14 / 0 / 2 |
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
