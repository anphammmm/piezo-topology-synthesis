# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/full/seed3`. Stop reason: **time_budget**. Selected design: **c0085** (sshi_full_bridge).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | synchronous_boost_corrected | new_topology | f80bab3aa0c1 | evaluated | S2 1816 % S4 2806 % S6 1886 % | c0001 | 0/6 | -15.24 | sim_failed / underpower / ripple |
| 2 | 1 | simple_sync_boost_with_return_cap_fixed | new_topology | 83de18e1bf6f | screen_failed | S2 -396 % S4 -1282 % S6 -975 % | - | - | - | underpower |
| 3 | 1 | sshi_full_bridge | new_topology | c364d0f2b6ab | evaluated | S2 2222 % S4 4085 % S6 2195 % | c0018 | 1/6 | 7.37 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | dual_inductive_boost | new_topology | 42bbd2d86bfe | screen_failed | S2 -189 % S4 -618 % S6 -285 % | - | - | - | underpower |
| 5 | 1 | bridge_boost | new_topology | d333d16602e6 | screen_failed | S2 -185 % S4 -674 % S6 -681 % | - | - | - | underpower |
| 6 | 1 | diff_boost_simple | new_topology | 4bdecaaf337e | screen_failed | S2 -396 % S4 -1282 % S6 -975 % | - | - | - | underpower |
| 7 | 1 | enhanced_sshi_boost | new_topology | c364d0f2b6ab | duplicate | same as c0018 | - | - | - | - |
| 8 | 1 | filter_sshi_bridge | new_topology | 7a87dc7c5d58 | evaluated | S2 2210 % S4 4046 % S6 2219 % | c0091 | 1/6 | 7.36 | underpower / slow_start / not_settled / ripple |
| 9 | 1 | dual_sshi_bridge | new_topology | a031c84870c4 | evaluated | S2 1647 % S4 2232 % S6 1352 % | c0116 | 1/6 | 4.09 | underpower / ripple |
| 10 | 1 | dual_sece_transfer | new_topology | b12ad9074039 | screen_failed | S2 -381 % S4 -1233 % S6 -560 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 241 | 8966 |
| 2 | 2 | 296 | 11259 |
| 3 | 1 | 224 | 8841 |
| 4 | 1 | 144 | 5651 |
| 5 | 1 | 281 | 11136 |
| 6 | 1 | 266 | 10587 |
| 7 | 1 | 243 | 9720 |
| 8 | 1 | 240 | 9026 |
| 9 | 1 | 235 | 9062 |
| 10 | 1 | 257 | 9836 |
| 11 | 1 | 266 | 9676 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | synchronous_boost_corrected | 48 | -15.24 | 21.60 | c0023 | 1/6 |
| c0018 | sshi_full_bridge | 48 | 7.37 | 49.36 | c0085 | 3/6 |
| c0091 | filter_sshi_bridge | 32 | 7.36 | 49.27 | c0124 | 3/6 |

133 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0085**: sshi_full_bridge (origin size, topology c364d0f2b6ab)

```
D1 D pzp out DSCH
D2 D 0 pzn DSCH
D3 D pzn out DSCH
D4 D 0 pzp DSCH
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 2.11e-05
G1 SYNC ton=2.38e-06s phase=-0.052 edges=both
Cout C out 0 6.11e-07
Dz1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.32 | 3.33 | 15.3 | 0.233 | 1.1 | 24.4 | ok | ok | ok | ok | ok |
| S2 | 3.32 | 3.33 | 15.3 | 0.233 | 1.62 | 24.4 | ok | ok | ok | ok | ok |
| S3 | 3.37 | 3.39 | 45.1 | 0.0537 | 0.517 | 88.2 | ok | ok | ok | ok | ok |
| S4 | 2.5 | 2.58 | 163 | 0.429 | 0.283 | 12.3 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 3.32 | 3.32 | 16.5 | 0.284 | 1.1 | 20.3 | ok | ok | ok | ok | **FAIL** |
| S6 | 2.87 | 2.95 | 158 | 0.319 | 0.822 | 20.4 | ok | ok | **FAIL** | ok | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.22 | 3.3 | 178 | 0.299 | 0.692 | 19.4 | ok | ok | **FAIL** | ok | **FAIL** |
| H2 | 3.32 | 3.33 | 15.2 | 0.186 | 1.62 | 29.8 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 46 | 0.0475 | 0.113 | 116 | ok | ok | ok | ok | ok |
| H4 | 2.15 | 2.21 | 138 | 0.523 | 0.678 | 15.7 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0085: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 81 % |
| S2 | 62 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 38 % |
| S6 | 0 % |
| H1 | 6 % |
| H2 | 94 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | ripple | 0.163 | <= 0.05 | -2.27 |
| search | S4 | startup | 0.429 | <= 0.4 | -0.07 |
| search | S4 | settled | 0.176 | <= 0.02 | -7.80 |
| search | S5 | settled | 0.0636 | <= 0.02 | -2.18 |
| search | S6 | ripple | 0.158 | <= 0.05 | -2.17 |
| search | S6 | settled | 0.166 | <= 0.02 | -7.29 |
| heldout | H1 | ripple | 0.178 | <= 0.05 | -2.56 |
| heldout | H1 | settled | 0.217 | <= 0.02 | -9.85 |
| heldout | H4 | ripple | 0.138 | <= 0.05 | -1.76 |
| heldout | H4 | startup | 0.523 | <= 0.4 | -0.31 |
| heldout | H4 | settled | 0.136 | <= 0.02 | -5.80 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3889 s |
| model calls | 13 |
| time in model calls | 2691 s |
| prompt tokens | 63810 |
| completion tokens | 103760 |
| of which reasoning tokens | not reported |
| simulations run | 1077 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 26223 s |
| simulation wall time | 3585 s |
| screening simulations | 111 |
| screening wall time | 127 s |
| value sizing wall time | 3141 s |
| designs proposed / invalid / duplicate | 10 / 0 / 1 |
| structures / passed the screen | 9 / 4 |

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
