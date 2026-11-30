# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/hinted/seed9`. Stop reason: **search_spec_met**. Selected design: **c0096** (Filtered-Parallel-SSHI).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Parallel-SSHI | new_topology | 40eae91a637a | evaluated | S2 250 % S4 962 % S6 515 % | c0001 | 1/6 | 7.42 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | SECE | new_topology | 2c7f143a90f6 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 1 | 3 | FBR-Zener | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 2 | 1 | Half-Bridge-SSHI | new_topology | 4c300286dc28 | evaluated | S2 185 % S4 484 % S6 341 % | c0050 | 0/6 | -13.32 | underpower / slow_start / not_settled / ripple |
| 2 | 2 | Full-Bridge-Filter | new_topology | 03d9868853a5 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 3 | 1 | Filtered-Parallel-SSHI | new_topology | 797ef4cba6c7 | evaluated | S2 177 % S4 610 % S6 383 % | c0075 | 5/6 | 79.35 | ripple |
| 4 | 1 | Pi-Filtered-Parallel-SSHI | new_topology | 55d1b27ebd06 | evaluated | S2 205 % S4 687 % S6 305 % | c0084 | 4/6 | 68.23 | ripple |
| 5 | 1 | Dual-Inductor-Filtered-Parallel-SSHI | new_topology | 97036d946b55 | evaluated | S2 191 % S4 672 % S6 393 % | c0093 | 5/6 | 77.62 | not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 167 | 6568 |
| 2 | 1 | 300 | 9214 |
| 3 | 1 | 157 | 5866 |
| 4 | 1 | 146 | 5479 |
| 5 | 1 | 271 | 8173 |
| 6 | 1 | 238 | 8719 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Parallel-SSHI | 48 | 7.42 | 79.29 | c0038 | 5/6 |
| c0050 | Half-Bridge-SSHI | 24 | -13.32 | 31.17 | c0071 | 1/6 |
| c0075 | Filtered-Parallel-SSHI | 24 | 79.35 | 90.53 | c0096 | 6/6 |

102 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0096**: Filtered-Parallel-SSHI (origin size, topology 797ef4cba6c7)

```
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L n_rect out 0.00178
C1 C out 0 8.9e-07
L2 L pzp n1 0.00018
S1 S n1 pzn ctrl=G1
G1 SYNC ton=6.44e-06s phase=0.0244 edges=both
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.39 | 38.6 | 0.0624 | 34.5 | 117 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 42.6 | 0.0719 | 74.6 | 116 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 46.1 | 0.028 | 5.26 | 239 | ok | ok | ok | ok | ok |
| S4 | 3.37 | 3.38 | 25.5 | 0.103 | 11.3 | 69.3 | ok | ok | ok | ok | ok |
| S5 | 3.37 | 3.38 | 38.1 | 0.0779 | 24.1 | 93.2 | ok | ok | ok | ok | ok |
| S6 | 3.38 | 3.39 | 42.9 | 0.0644 | 34.5 | 112 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.38 | 29.6 | 0.0917 | 24.1 | 81.1 | ok | ok | ok | ok | ok |
| H2 | 3.37 | 3.39 | 39.8 | 0.0524 | 51.8 | 141 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 43.7 | 0.0265 | 1.15 | 299 | ok | ok | ok | ok | ok |
| H4 | 3.34 | 3.36 | 42.5 | 0.0974 | 55.8 | 109 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0096: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **62 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 88 % |
| S3 | 69 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 94 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 69 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2277 s |
| model calls | 6 |
| time in model calls | 1280 s |
| prompt tokens | 29494 |
| completion tokens | 44019 |
| of which reasoning tokens | not reported |
| simulations run | 879 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15441 s |
| simulation wall time | 2109 s |
| screening simulations | 99 |
| screening wall time | 79 s |
| value sizing wall time | 1388 s |
| designs proposed / invalid / duplicate | 8 / 0 / 0 |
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
