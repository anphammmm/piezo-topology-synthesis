# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed7`. Stop reason: **stagnation**. Selected design: **c0320** (sshi_full_bridge_zener_shunt).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 4.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 5.5 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 4.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 100 | 25 | 2.2e+03 | 27 |
| S2 | search | heavy load | 60 | 100 | 25 | 1e+03 | 27 |
| S3 | search | strong excitation, light load | 120 | 100 | 25 | 1e+04 | 27 |
| S4 | search | weak excitation | 40 | 100 | 25 | 4.7e+03 | 27 |
| S5 | search | low frequency | 50 | 80 | 25 | 3.3e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 100 | 30 | 2.2e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 45 | 100 | 25 | 3.3e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 120 | 21.2 | 1.5e+03 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 100 | 25 | 2.2e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 100 | 25 | 1.5e+03 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | boost_converter | new_topology | 3eb5e736271e | evaluated | S2 609 % S4 1824 % S6 1232 % | c0001 | 0/6 | -18.14 | sim_failed / pinned |
| 1 | 2 | voltage_doubler | new_topology | aa89e7c62247 | screen_failed | S2 -1 % S4 -5 % S6 5 % | - | - | - | underpower |
| 1 | 3 | boost_with_input_filter | new_topology | 17a170e6ffb7 | screen_failed | S2 9 % S4 -13 % S6 -14 % | - | - | - | underpower |
| 2 | 1 | half_bridge_boost | new_topology | 0fc4dc0711e4 | screen_failed | S2 -7 % S4 -56 % S6 -46 % | - | - | - | underpower |
| 3 | 1 | sshi_full_bridge | new_topology | f62104c5fd6f | evaluated | S2 794 % S4 2404 % S6 1608 % | c0002 | 0/6 | -5.97 | overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | sshi_full_bridge_pos_edge | modify_topology | f6056dc40adb | evaluated | S2 298 % S4 128 % S6 390 % | c0035 | 0/6 | -13.59 | underpower / slow_start / not_settled / ripple |
| 5 | 1 | sshi_half_bridge | new_topology | 34190dc06e06 | evaluated | S2 774 % S4 2337 % S6 1557 % | c0068 | 0/6 | -6.05 | overvoltage / slow_start / not_settled / ripple |
| 6 | 1 | sshi_full_bridge_shunt | new_topology | 55d767380a98 | evaluated | S2 749 % S4 2190 % S6 1508 % | c0101 | 0/6 | -1.66 | overvoltage / not_settled / ripple |
| 6 | 2 | sshi_dual_inductor_shunt | new_topology | b3e6b1133c1b | evaluated | S2 738 % S4 2137 % S6 1484 % | c0102 | 0/6 | -1.66 | overvoltage / not_settled / ripple |
| 7 | 1 | sshi_full_bridge_zener_clamp | new_topology | 5b7e639d70c1 | screen_failed | S2 357 % S4 393 % S6 -3898 % | - | - | - | underpower |
| 8 | 1 | sshi_full_bridge_zener_regulator | new_topology | 48e3cc1fd47c | evaluated | S2 764 % S4 2294 % S6 1540 % | c0199 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 9 | 1 | sshi_dual_inductor_switched_shunt | new_topology | f926cc3cb477 | evaluated | S2 757 % S4 2229 % S6 1526 % | c0240 | 0/6 | -14.04 | pinned |
| 10 | 1 | sshi_full_bridge_zener_shunt | new_topology | dc26a2e37433 | evaluated | S2 781 % S4 2341 % S6 1578 % | c0281 | 0/6 | -1.65 | overvoltage / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 242 | 9172 |
| 2 | 1 | 257 | 9910 |
| 3 | 1 | 155 | 5685 |
| 4 | 1 | 150 | 5780 |
| 5 | 1 | 164 | 6461 |
| 6 | 1 | 184 | 7173 |
| 7 | 1 | 219 | 8452 |
| 8 | 1 | 326 | 12152 |
| 9 | 1 | 219 | 8555 |
| 10 | 1 | 199 | 7791 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | sshi_full_bridge | 48 | -5.97 | 51.88 | c0038 | 3/6 |
| c0035 | sshi_full_bridge_pos_edge | 48 | -13.59 | 12.51 | c0086 | 0/6 |
| c0101 | sshi_full_bridge_shunt | 48 | -1.66 | 28.50 | c0127 | 1/6 |
| c0102 | sshi_dual_inductor_shunt | 48 | -1.66 | 26.12 | c0154 | 1/6 |
| c0199 | sshi_full_bridge_zener_regulator | 48 | -1.65 | 39.04 | c0234 | 2/6 |
| c0068 | sshi_half_bridge | 48 | -6.05 | 11.47 | c0288 | 0/6 |
| c0281 | sshi_full_bridge_zener_shunt | 48 | -1.65 | 52.08 | c0320 | 3/6 |

346 designs evaluated on the search conditions, 9 distinct structures (excluding the reference).

## Selected design

**c0320**: sshi_full_bridge_zener_shunt (origin size, topology dc26a2e37433)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n_sw ctrl=G1
L1 L n_sw pzn 0.000985
G1 SYNC ton=6.7e-06s phase=0.111 edges=both
Cout C out 0 4.08e-07
R_clamp R out n_z 6.57e+07
DZ_clamp D 0 n_z DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.95 | 4.96 | 26.9 | 0.154 | 11.1 | 59.3 | ok | ok | ok | ok | ok |
| S2 | 4.56 | 4.59 | 45.6 | 0.235 | 20.8 | 62.2 | ok | ok | ok | ok | ok |
| S3 | 10.8 | 10.8 | 19 | 0.0379 | 11.6 | 224 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.34 | 3.35 | 12.2 | - | 2.37 | 25.7 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.21 | 5.22 | 26.5 | 0.161 | 8.23 | 51.2 | ok | ok | ok | ok | ok |
| S6 | 3.81 | 3.83 | 33.5 | - | 6.61 | 42.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.74 | 3.74 | 16.2 | - | 4.23 | 32.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.94 | 5.96 | 35.2 | 0.0947 | 23.5 | 96.6 | ok | **FAIL** | ok | ok | ok |
| H3 | 12.6 | 12.6 | 14 | 0.0327 | 7.18 | 302 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.75 | 3.79 | 87.1 | - | 9.36 | 64.8 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0320: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 94 % |
| S2 | 56 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 94 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 10.8 | <= 5.5 | -0.96 |
| search | S4 | vout_min | 3.34 | >= 4.5 | -0.26 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 3.81 | >= 4.5 | -0.15 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.74 | >= 4.5 | -0.17 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.96 | <= 5.5 | -0.08 |
| heldout | H3 | vout_max | 12.6 | <= 5.5 | -1.29 |
| heldout | H4 | vout_min | 3.75 | >= 4.5 | -0.17 |
| heldout | H4 | ripple | 0.0871 | <= 0.05 | -0.74 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3275 s |
| model calls | 10 |
| time in model calls | 2114 s |
| prompt tokens | 59263 |
| completion tokens | 81131 |
| of which reasoning tokens | not reported |
| simulations run | 2403 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18836 s |
| simulation wall time | 2619 s |
| screening simulations | 159 |
| screening wall time | 168 s |
| value sizing wall time | 2096 s |
| designs proposed / invalid / duplicate | 13 / 0 / 0 |
| structures / passed the screen | 13 / 9 |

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
