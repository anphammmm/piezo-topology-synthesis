# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/full/seed8`. Stop reason: **round_budget**. Selected design: **c0140** (SSHI-Filtered-Bridge).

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
| 1 | 1 | Single-Inductor-Dual-Switch-Boost | new_topology | e9195f51c03d | screen_failed | S2 -380 % S4 -1229 % S6 -559 % | - | - | - | underpower |
| 2 | 1 | Dual-Boost-Grounded-Reference | new_topology | ae7543e6b3c0 | evaluated | S2 1025 % S4 720 % S6 375 % | c0001 | 1/6 | 3.12 | underpower / ripple |
| 3 | 1 | Differential-Symmetric-Boost-Fixed | new_topology | fe394ea6c894 | screen_failed | S2 -373 % S4 -1215 % S6 -553 % | - | - | - | underpower |
| 4 | 1 | Dual-Boost-Grounded-Symmetric | new_topology | 91debbbb1096 | screen_failed | S2 -383 % S4 -1239 % S6 -565 % | - | - | - | underpower |
| 5 | 1 | Symmetric-Dual-Boost-Balanced-Corrected | new_topology | 91debbbb1096 | duplicate | same as Dual-Boost-Grounded-Symmetric | - | - | - | - |
| 6 | 1 | SSHI-Full-Bridge-Corrected | new_topology | c157eb0b2087 | screen_failed | S2 -227 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 7 | 1 | Dual-Boost-Improved | new_topology | 91debbbb1096 | duplicate | same as Dual-Boost-Grounded-Symmetric | - | - | - | - |
| 8 | 1 | Symmetric-Boost-Balanced | new_topology | 13727d32b0e0 | screen_failed | S2 -418 % S4 -1351 % S6 -1334 % | - | - | - | underpower |
| 9 | 1 | Dual-Boost-Opposite | new_topology | 91debbbb1096 | duplicate | same as Dual-Boost-Grounded-Symmetric | - | - | - | - |
| 10 | 1 | SSHI-Bridge-Rectifier-Corrected | new_topology | 40eae91a637a | evaluated | S2 2364 % S4 4542 % S6 2382 % | c0050 | 3/6 | 49.19 | slow_start / not_settled / ripple |
| 11 | 1 | Symmetric-S-SSHI-Half-Bridge | new_topology | 13b5064f09a5 | evaluated | S2 2108 % S4 3733 % S6 2352 % | c0099 | 0/6 | 8.56 | slow_start / not_settled / ripple |
| 12 | 1 | SSHI-Filtered-Bridge | new_topology | 797ef4cba6c7 | evaluated | S2 2351 % S4 4505 % S6 2388 % | c0140 | 5/6 | 79.35 | ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 250 | 9483 |
| 2 | 1 | 219 | 8436 |
| 3 | 2 | 208 | 8343 |
| 4 | 1 | 231 | 8631 |
| 5 | 2 | 262 | 10232 |
| 6 | 2 | 207 | 8539 |
| 7 | 1 | 219 | 7408 |
| 8 | 1 | 293 | 9977 |
| 9 | 1 | 220 | 7278 |
| 10 | 2 | 350 | 11948 |
| 11 | 1 | 264 | 9265 |
| 12 | 1 | 200 | 6438 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Dual-Boost-Grounded-Reference | 48 | 3.12 | 22.42 | c0047 | 1/6 |
| c0050 | SSHI-Bridge-Rectifier-Corrected | 48 | 49.19 | 79.21 | c0092 | 5/6 |
| c0099 | Symmetric-S-SSHI-Half-Bridge | 40 | 8.56 | 35.03 | c0114 | 2/6 |
| c0140 | SSHI-Filtered-Bridge | 16 | 79.35 | 79.00 | c0150 | 5/6 |

157 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0140**: SSHI-Filtered-Bridge (origin llm, topology 797ef4cba6c7)

```
L1 L pzp n1 0.0006
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.22e-05s phase=-0.01 edges=both
D1 D pzp n_filt DSCH
D2 D pzn n_filt DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_filt out 0.001
Cout C out 0 1.83e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.36 | 40.2 | 0.0618 | 1.12 | 27.4 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.36 | 40.7 | 0.0621 | 1.64 | 27.4 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 58.6 | 0.0168 | 0.518 | 94.6 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.33 | 3.34 | 30.2 | 0.0985 | 0.503 | 18 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.35 | 41.8 | 0.0739 | 1.11 | 22.7 | ok | ok | ok | ok | ok |
| S6 | 3.33 | 3.35 | 47.3 | 0.0797 | 1.11 | 26 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.35 | 35.8 | 0.0763 | 0.741 | 22.7 | ok | ok | ok | ok | ok |
| H2 | 3.34 | 3.36 | 43.8 | 0.0479 | 1.64 | 34.3 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.39 | 55.3 | 0.0138 | 0.113 | 124 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.32 | 3.34 | 47.7 | 0.108 | 1.62 | 25.9 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0140: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 0 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 75 % |
| H1 | 100 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 56 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0586 | <= 0.05 | -0.17 |
| heldout | H3 | ripple | 0.0553 | <= 0.05 | -0.11 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4289 s |
| model calls | 17 |
| time in model calls | 2924 s |
| prompt tokens | 69287 |
| completion tokens | 105978 |
| of which reasoning tokens | not reported |
| simulations run | 1221 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19363 s |
| simulation wall time | 2684 s |
| screening simulations | 111 |
| screening wall time | 149 s |
| value sizing wall time | 2079 s |
| designs proposed / invalid / duplicate | 12 / 0 / 3 |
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
