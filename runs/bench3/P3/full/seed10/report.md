# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/full/seed10`. Stop reason: **search_spec_met**. Selected design: **c0194** (sshi_fbr_filter).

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
| 1 | 1 | inductive_boost |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 1 | 2 | sshi_rectifier | new_topology | 0e580eb5d67e | evaluated | S2 2112 % S4 3737 % S6 1982 % | c0001 | 0/6 | -12.44 | underpower / overvoltage / not_settled / ripple |
| 1 | 3 | sync_boost_double |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | sync_inductive_boost | new_topology | acab999b04d2 | screen_failed | S2 -208 % S4 -673 % S6 -649 % | - | - | - | underpower |
| 3 | 1 | sshi_boost_optimized | new_topology | 1c6f17a4a661 | screen_failed | S2 -227 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 4 | 1 | sshi_fbr | new_topology | f62104c5fd6f | evaluated | S2 2364 % S4 4542 % S6 2383 % | c0050 | 0/6 | -0.47 | overvoltage / slow_start / not_settled / ripple |
| 5 | 1 | sshi_fbr_clamp | new_topology | c364d0f2b6ab | evaluated | S2 2364 % S4 4542 % S6 2381 % | c0083 | 3/6 | 49.19 | slow_start / not_settled / ripple |
| 6 | 1 | sshi_fbr_filter | new_topology | bd7c8eda1fb9 | evaluated | S2 2349 % S4 4507 % S6 2355 % | c0116 | 1/6 | 21.49 | slow_start / not_settled / ripple |
| 7 | 1 | sshi_lc_filter | new_topology | a2a8ec0c1662 | evaluated | S2 2276 % S4 4350 % S6 2249 % | c0141 | 1/6 | 16.28 | slow_start / not_settled / ripple |
| 8 | 1 | sshi_fbr_pi_filter | new_topology | a2a8ec0c1662 | duplicate | same as c0141 | - | - | - | - |
| 9 | 1 | sshi_fbr_lc_filter | new_topology | a2a8ec0c1662 | duplicate | same as c0141 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 266 | 10335 |
| 2 | 1 | 202 | 7966 |
| 3 | 1 | 254 | 10148 |
| 4 | 1 | 217 | 8542 |
| 5 | 1 | 166 | 6467 |
| 6 | 1 | 193 | 7583 |
| 7 | 1 | 109 | 4370 |
| 8 | 1 | 122 | 4835 |
| 9 | 1 | 138 | 5385 |
| 10 | 1 | 52 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_rectifier | 48 | -12.44 | 21.58 | c0047 | 1/6 |
| c0050 | sshi_fbr | 48 | -0.47 | 50.60 | c0070 | 3/6 |
| c0083 | sshi_fbr_clamp | 48 | 49.19 | 79.42 | c0138 | 5/6 |
| c0116 | sshi_fbr_filter | 48 | 21.49 | 90.62 | c0194 | 6/6 |

198 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0194**: sshi_fbr_filter (origin size, topology bd7c8eda1fb9)

```
G1 SYNC ton=1.8e-05s phase=0.0686 edges=both
S1 S pzp n_flip ctrl=G1
L1 L n_flip pzn 0.00116
D1 D pzp n_rec DSCH
D2 D 0 pzn DSCH
D3 D pzn n_rec DSCH
D4 D 0 pzp DSCH
D5 D 0 n_rec DZ33
C1 C n_rec 0 3.32e-07
R_filter R n_rec out 1.42e+05
Cout C out 0 1.13e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.22 | 3.22 | 1.25 | 0.176 | 1.04 | 24.6 | ok | ok | ok | ok | ok |
| S2 | 3.2 | 3.2 | 1.26 | 0.178 | 1.5 | 24.5 | ok | ok | ok | ok | ok |
| S3 | 3.28 | 3.28 | 2.55 | 0.0547 | 0.489 | 85.3 | ok | ok | ok | ok | ok |
| S4 | 3.23 | 3.23 | 0.811 | 0.282 | 0.474 | 16.1 | ok | ok | ok | ok | ok |
| S5 | 3.21 | 3.22 | 1.63 | 0.213 | 1.03 | 20.4 | ok | ok | ok | ok | ok |
| S6 | 3.21 | 3.21 | 1.26 | 0.224 | 1.03 | 23.5 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.23 | 3.23 | 1.04 | 0.215 | 0.695 | 20.3 | ok | ok | ok | ok | ok |
| H2 | 3.2 | 3.2 | 1.08 | 0.146 | 1.51 | 30 | ok | ok | ok | ok | ok |
| H3 | 3.29 | 3.29 | 2.48 | 0.049 | 0.108 | 112 | ok | ok | ok | ok | ok |
| H4 | 3.15 | 3.17 | 70.7 | 0.341 | 1.46 | 23.1 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0194: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **25 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 81 % |
| S5 | 100 % |
| S6 | 94 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 25 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.0707 | <= 0.05 | -0.41 |
| heldout | H4 | settled | 0.198 | <= 0.02 | -8.91 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2187 s |
| model calls | 10 |
| time in model calls | 1718 s |
| prompt tokens | 45683 |
| completion tokens | 65631 |
| of which reasoning tokens | not reported |
| simulations run | 1443 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 11436 s |
| simulation wall time | 1564 s |
| screening simulations | 87 |
| screening wall time | 72 s |
| value sizing wall time | 1259 s |
| designs proposed / invalid / duplicate | 11 / 2 / 2 |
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
