# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed6`. Stop reason: **search_spec_met**. Selected design: **c0069** (buffered_psshi).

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
| 1 | 1 | psshi | new_topology | c364d0f2b6ab | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0001 | 1/6 | 22.36 | slow_start / not_settled / ripple |
| 1 | 2 | sece | new_topology | 2c7f143a90f6 | screen_failed | S2 -380 % S4 -1228 % S6 -558 % | - | - | - | underpower |
| 2 | 1 | dual_boost | new_topology | 4bdecaaf337e | screen_failed | S2 -396 % S4 -1282 % S6 -975 % | - | - | - | underpower |
| 3 | 1 | sce_boost | new_topology | 2c7f143a90f6 | duplicate | same as sece | - | - | - | - |
| 4 | 1 | dual_sece | new_topology | b12ad9074039 | screen_failed | S2 -381 % S4 -1233 % S6 -560 % | - | - | - | underpower |
| 5 | 1 | dual_pump_bridge | new_topology | 2fc25c9acbc1 | screen_failed | S2 -419 % S4 -1356 % S6 -1400 % | - | - | - | underpower |
| 6 | 1 | buffered_psshi | new_topology | f836b6159309 | evaluated | S2 1947 % S4 3416 % S6 1741 % | c0050 | 1/6 | 13.36 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 233 | 7001 |
| 2 | 1 | 243 | 9030 |
| 3 | 1 | 154 | 5772 |
| 4 | 1 | 287 | 8407 |
| 5 | 1 | 252 | 8182 |
| 6 | 1 | 219 | 8031 |
| 7 | 1 | 152 | 5873 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | psshi | 48 | 22.36 | 78.76 | c0021 | 5/6 |
| c0050 | buffered_psshi | 24 | 13.36 | 90.60 | c0069 | 6/6 |

75 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0069**: buffered_psshi (origin size, topology f836b6159309)

```
D1 D pzp n_store DSCH
D2 D pzn n_store DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.00623
G1 SYNC ton=4.09e-05s phase=0.00703 edges=both
C1 C n_store 0 1.96e-07
R1 R n_store out 263
C2 C out 0 1.86e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.35 | 24.2 | 0.123 | 1.11 | 27.1 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.35 | 24.3 | 0.124 | 1.64 | 27 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 47.1 | 0.0324 | 0.518 | 94.4 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.33 | 15.6 | 0.204 | 0.501 | 17.6 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 25.3 | 0.152 | 1.11 | 22.5 | ok | ok | ok | ok | ok |
| S6 | 3.33 | 3.34 | 24.4 | 0.158 | 1.11 | 25.8 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.34 | 20.2 | 0.153 | 0.739 | 22.3 | ok | ok | ok | ok | ok |
| H2 | 3.34 | 3.35 | 25.6 | 0.0983 | 1.64 | 33.4 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 45.6 | 0.0279 | 0.114 | 124 | ok | ok | ok | ok | ok |
| H4 | 3.31 | 3.32 | 25.7 | 0.223 | 1.61 | 25.5 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0069: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **62 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 88 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 94 % |
| H4 | 62 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1931 s |
| model calls | 7 |
| time in model calls | 1540 s |
| prompt tokens | 25349 |
| completion tokens | 52296 |
| of which reasoning tokens | not reported |
| simulations run | 693 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 6219 s |
| simulation wall time | 842 s |
| screening simulations | 75 |
| screening wall time | 41 s |
| value sizing wall time | 552 s |
| designs proposed / invalid / duplicate | 7 / 0 / 1 |
| structures / passed the screen | 6 / 2 |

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
