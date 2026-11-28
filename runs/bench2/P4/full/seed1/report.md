# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/full/seed1`. Stop reason: **stagnation**. Selected design: **c0049** (sync_full_bridge_clamp).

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
| 1 | 1 | sync_full_bridge_clamp | new_topology | b8c15461bdb9 | evaluated | S2 199 % S4 145 % S6 116 % | c0001 | 1/6 | 30.66 | underpower / ripple |
| 1 | 2 | fbr_clamp | new_topology | 433624d3651f | screen_failed | S2 -4 % S4 -6 % S6 -95 % | - | - | - | underpower |
| 1 | 3 | boost_clamp |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | sshi_fbr_clamp | new_topology | 5dbdf815b760 | screen_failed | S2 -23 % S4 -33 % S6 -101 % | - | - | - | underpower |
| 3 | 1 | sync_bridge_lc_filter | new_topology | bc1eff5d1238 | evaluated | S2 902 % S4 1095 % S6 494 % | c0050 | 0/6 | -21.30 | sim_failed / ripple |
| 4 | 1 | sync_bridge_lc_filter_stable | new_topology | 7924031f48c1 | evaluated | S2 844 % S4 1038 % S6 460 % | c0059 | 2/6 | 44.31 | ripple |
| 5 | 1 | sync_bridge_lc_damped | new_topology | d6348d6e7360 | evaluated | S2 434 % S4 334 % S6 269 % | c0068 | 1/6 | 32.96 | ripple |
| 6 | 1 | sync_bridge_lc_clamp | new_topology | 213f1d3a995f | screen_failed |  | - | - | - | sim_failed |
| 7 | 1 | sync_bridge_lc_damped_rect | new_topology | 27d5474b0e81 | evaluated | S2 197 % S4 146 % S6 81 % | c0085 | 0/6 | 17.38 | underpower / not_settled / ripple |
| 8 | 1 | sync_pi_filter_clamp | new_topology | d6348d6e7360 | duplicate | same as c0068 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 182 | 7305 |
| 2 | 1 | 152 | 6056 |
| 3 | 1 | 170 | 6847 |
| 4 | 1 | 235 | 9198 |
| 5 | 1 | 146 | 5825 |
| 6 | 1 | 157 | 6331 |
| 7 | 1 | 154 | 6101 |
| 8 | 1 | 166 | 6537 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sync_full_bridge_clamp | 48 | 30.66 | 68.01 | c0049 | 4/6 |
| c0050 | sync_bridge_lc_filter | 8 | -21.30 | -1.83 | c0057 | 1/6 |
| c0059 | sync_bridge_lc_filter_stable | 40 | 44.31 | 38.77 | c0079 | 3/6 |

102 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0049**: sync_full_bridge_clamp (origin size, topology b8c15461bdb9)

```
G1 SYNC ton=0.00015s phase=-0.0118 edges=pos
G2 SYNC ton=0.000208s phase=0.00418 edges=neg
S1 S pzp out ctrl=G1
S2 S pzn 0 ctrl=G1
S3 S pzn out ctrl=G2
S4 S pzp 0 ctrl=G2
C1 C out 0 8.97e-07
D1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.33 | 2.35 | 46.2 | 0.11 | 16.5 | 25.9 | ok | ok | ok | ok | ok |
| S2 | 2.26 | 2.29 | 59.3 | 0.24 | 7.51 | 14.3 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.36 | 3.39 | 44.4 | 0.0424 | 2.41 | 67.4 | ok | ok | ok | ok | ok |
| S4 | 1.96 | 1.98 | 38.3 | 0.32 | 3.85 | 7.49 | ok | ok | ok | ok | ok |
| S5 | 1.86 | 1.88 | 40.7 | 0.09 | 23 | 32.9 | ok | ok | ok | ok | ok |
| S6 | 2.02 | 2.05 | 63.6 | 0.135 | 20.4 | 35.5 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.14 | 2.17 | 42.9 | 0.167 | 9.78 | 16 | ok | ok | ok | ok | ok |
| H2 | 2.77 | 2.79 | 52.5 | 0.06 | 34.8 | 54.3 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.36 | 3.42 | 78.7 | 0.035 | 1.13 | 148 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.91 | 1.94 | 49.4 | 0.275 | 7.78 | 13.6 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0049: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 69 % |
| S2 | 0 % |
| S3 | 75 % |
| S4 | 100 % |
| S5 | 88 % |
| S6 | 0 % |
| H1 | 75 % |
| H2 | 38 % |
| H3 | 0 % |
| H4 | 50 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0593 | <= 0.05 | -0.19 |
| search | S6 | ripple | 0.0636 | <= 0.05 | -0.27 |
| heldout | H2 | ripple | 0.0525 | <= 0.05 | -0.05 |
| heldout | H3 | ripple | 0.0787 | <= 0.05 | -0.57 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4186 s |
| model calls | 8 |
| time in model calls | 1362 s |
| prompt tokens | 38879 |
| completion tokens | 54200 |
| of which reasoning tokens | not reported |
| simulations run | 879 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 28785 s |
| simulation wall time | 3953 s |
| screening simulations | 99 |
| screening wall time | 176 s |
| value sizing wall time | 3381 s |
| designs proposed / invalid / duplicate | 10 / 1 / 1 |
| structures / passed the screen | 8 / 5 |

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
