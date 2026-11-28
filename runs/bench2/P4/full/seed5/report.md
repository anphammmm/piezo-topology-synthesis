# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/full/seed5`. Stop reason: **stagnation**. Selected design: **c0282** (sync_bridge_LC_clamp_bleed).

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
| 1 | 1 | sync_bridge_clamp_fixed | new_topology | b8c15461bdb9 | evaluated | S2 217 % S4 171 % S6 134 % | c0001 | 1/6 | 21.15 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | sshi_harvester | new_topology | 5dbdf815b760 | screen_failed | S2 -23 % S4 -33 % S6 -101 % | - | - | - | underpower |
| 3 | 1 | sshi_fbr | new_topology | c157eb0b2087 | screen_failed | S2 -23 % S4 -33 % S6 -101 % | - | - | - | underpower |
| 4 | 1 | sshi_proper_bridge | new_topology | c157eb0b2087 | duplicate | same as sshi_fbr | - | - | - | - |
| 5 | 1 | sync_bridge_LC | new_topology | f5cf98bad746 | evaluated | S2 2988 % S4 1809 % S6 1861 % | c0050 | 1/6 | 20.11 | sim_failed / overvoltage / ripple |
| 6 | 1 | sync_bridge_LC_clamped | new_topology | 213f1d3a995f | screen_failed |  | - | - | - | sim_failed |
| 7 | 1 | sync_bridge_LC_bleeder | new_topology | 276117342ca9 | evaluated | S2 3177 % S4 1808 % S6 2006 % | c0099 | 2/6 | 43.25 | overvoltage / ripple |
| 8 | 1 | sync_bridge_pi_filter | new_topology | d6348d6e7360 | evaluated | S2 215 % S4 170 % S6 138 % | c0124 | 2/6 | 39.43 | slow_start / not_settled / ripple |
| 9 | 1 | sync_bridge_LC_with_bleeder | modify_topology | 276117342ca9 | duplicate | same as c0099 | - | - | - | - |
| 10 | 1 | sync_bridge_LC_multi_zener | new_topology | 8bc266c69d14 | evaluated | S2 3375 % S4 1989 % S6 2109 % | c0197 | 1/6 | 25.42 | sim_failed / overvoltage / ripple |
| 11 | 1 | sync_bridge_LC_clamp_bleed | new_topology | 96acc9d9bee9 | evaluated | S2 3212 % S4 1858 % S6 2016 % | c0230 | 2/6 | 44.48 | overvoltage / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 181 | 6522 |
| 2 | 1 | 182 | 6468 |
| 3 | 1 | 227 | 7927 |
| 4 | 1 | 187 | 6961 |
| 5 | 1 | 116 | 4188 |
| 6 | 1 | 116 | 4152 |
| 7 | 2 | 218 | 7886 |
| 8 | 2 | 136 | 4751 |
| 9 | 1 | 180 | 6637 |
| 10 | 1 | 214 | 7974 |
| 11 | 1 | 180 | 6614 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sync_bridge_clamp_fixed | 48 | 21.15 | 67.05 | c0042 | 4/6 |
| c0050 | sync_bridge_LC | 48 | 20.11 | 77.40 | c0062 | 5/6 |
| c0099 | sync_bridge_LC_bleeder | 48 | 43.25 | 56.81 | c0111 | 3/6 |
| c0124 | sync_bridge_pi_filter | 48 | 39.43 | 39.50 | c0162 | 2/6 |
| c0197 | sync_bridge_LC_multi_zener | 48 | 25.42 | 68.01 | c0215 | 4/6 |
| c0230 | sync_bridge_LC_clamp_bleed | 48 | 44.48 | 77.58 | c0282 | 5/6 |

295 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0282**: sync_bridge_LC_clamp_bleed (origin size, topology 96acc9d9bee9)

```
S1 S pzp n_rect ctrl=G1
S2 S pzn n_rect ctrl=G2
S3 S pzp 0 ctrl=G2
S4 S pzn 0 ctrl=G1
G1 SYNC ton=1.25e-05s phase=0.0761 edges=pos
G2 SYNC ton=1.23e-05s phase=-0.0556 edges=neg
L1 L n_rect out 0.000911
C1 C out 0 3e-06
Z1 D 0 out DZ33
Z2 D 0 out DZ33
Z3 D 0 out DZ33
R_bleed R out 0 5.18e+06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.78 | 2.95 | 21 | 0.0495 | 23.4 | 29.3 | ok | ok | ok | ok | ok |
| S2 | 2.76 | 2.9 | 23.7 | 0.0989 | 11.2 | 16.5 | ok | ok | ok | ok | ok |
| S3 | 3.39 | 3.69 | 197 | 0.0197 | 2.44 | 1.01e+03 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.09 | 2.1 | 16 | 0.232 | 4.37 | 8.08 | ok | ok | ok | ok | ok |
| S5 | 2.08 | 2.09 | 16.1 | 0.0529 | 28.9 | 34.3 | ok | ok | ok | ok | ok |
| S6 | 2.72 | 2.89 | 31.8 | 0.0495 | 36.9 | 44.2 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.45 | 2.47 | 18.8 | 0.0877 | 12.8 | 17.4 | ok | ok | ok | ok | ok |
| H2 | 3.36 | 3.59 | 76.2 | 0.0263 | 51.3 | 202 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.37 | 3.72 | 308 | 0.0179 | 1.14 | 2.54e+03 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.24 | 2.25 | 21.7 | 0.132 | 10.6 | 15.2 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0282: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 88 % |
| S3 | 0 % |
| S4 | 81 % |
| S5 | 88 % |
| S6 | 94 % |
| H1 | 81 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 100 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 3.69 | <= 3.6 | -0.03 |
| search | S3 | ripple | 0.197 | <= 0.05 | -2.94 |
| heldout | H2 | ripple | 0.0762 | <= 0.05 | -0.52 |
| heldout | H3 | vout_max | 3.72 | <= 3.6 | -0.03 |
| heldout | H3 | ripple | 0.308 | <= 0.05 | -5.15 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2674 s |
| model calls | 14 |
| time in model calls | 1937 s |
| prompt tokens | 67052 |
| completion tokens | 70080 |
| of which reasoning tokens | not reported |
| simulations run | 2049 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14102 s |
| simulation wall time | 1902 s |
| screening simulations | 111 |
| screening wall time | 62 s |
| value sizing wall time | 1644 s |
| designs proposed / invalid / duplicate | 11 / 0 / 2 |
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
