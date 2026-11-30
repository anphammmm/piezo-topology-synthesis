# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed8`. Stop reason: **stagnation**. Selected design: **c0084** (P-SSHI_HalfWave).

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
| 1 | 1 | P-SSHI_FullBridge | new_topology | 40eae91a637a | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0001 | 1/6 | 7.42 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | SECE_SingleInductor | new_topology | 2c7f143a90f6 | screen_failed | S2 -380 % S4 -1228 % S6 -558 % | - | - | - | underpower |
| 1 | 3 | SECE_DualPath | new_topology | b12ad9074039 | screen_failed | S2 -381 % S4 -1233 % S6 -560 % | - | - | - | underpower |
| 2 | 1 | SECE_Boost_SingleInductor | new_topology | 4bdecaaf337e | screen_failed | S2 -396 % S4 -1282 % S6 -975 % | - | - | - | underpower |
| 3 | 1 | S-SECE_Symmetric | new_topology | 2c7f143a90f6 | duplicate | same as SECE_SingleInductor | - | - | - | - |
| 4 | 1 | SymBoost_SSHI | new_topology | fe394ea6c894 | screen_failed | S2 -379 % S4 -1226 % S6 -558 % | - | - | - | underpower |
| 5 | 1 | P-SSHI_HalfWave | new_topology | 6c1b59c2baf5 | evaluated | S2 2117 % S4 3726 % S6 2257 % | c0050 | 0/6 | 8.77 | slow_start / not_settled / ripple |
| 6 | 1 | P-SSHI_CapGround | new_topology | aa5d46c1ec9a | evaluated | S2 1274 % S4 2523 % S6 1278 % | c0099 | 0/6 | -5.53 | pinned |
| 7 | 1 | SECE_Boost | new_topology | 48f118af5f17 | screen_failed | S2 -191 % S4 -619 % S6 -284 % | - | - | - | underpower |
| 8 | 1 | SECE_Symmetric | new_topology | dde902b22efd | screen_failed | S2 -208 % S4 -673 % S6 -698 % | - | - | - | underpower |
| 9 | 1 | P-SSHI_SyncPump | new_topology | 5e58997ab0c1 | screen_failed | S2 -379 % S4 -1225 % S6 -557 % | - | - | - | underpower |
| 10 | 1 | S-SSHI_Symmetric | new_topology | d4a135139223 | screen_failed | S2 -415 % S4 -1344 % S6 -1395 % | - | - | - | underpower |
| 11 | 1 | P-SSHI_FullWave_LowDrop | new_topology | 904a85867a30 | evaluated | S2 2089 % S4 3660 % S6 1805 % | c0100 | 0/6 | 10.10 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 234 | 7803 |
| 2 | 1 | 251 | 8128 |
| 3 | 1 | 428 | 10464 |
| 4 | 1 | 213 | 7091 |
| 5 | 1 | 310 | 7414 |
| 6 | 1 | 271 | 9142 |
| 7 | 1 | 227 | 7756 |
| 8 | 1 | 160 | 6143 |
| 9 | 1 | 209 | 8211 |
| 10 | 1 | 266 | 10378 |
| 11 | 1 | 283 | 9537 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | P-SSHI_FullBridge | 48 | 7.42 | 27.40 | c0027 | 1/6 |
| c0050 | P-SSHI_HalfWave | 48 | 8.77 | 51.96 | c0084 | 3/6 |
| c0100 | P-SSHI_FullWave_LowDrop | 48 | 10.10 | 50.42 | c0138 | 3/6 |

149 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0084**: P-SSHI_HalfWave (origin size, topology 6c1b59c2baf5)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=0.000253s phase=-0.0248 edges=both
D1 D pzp out DSCH
C1 C out 0 2.44e-07
DZ1 D 0 out DZ33
R1 R pzn 0 1.57
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.44 | 2.45 | 32.2 | 0.143 | 0.595 | 15.6 | ok | ok | ok | ok | ok |
| S2 | 2.38 | 2.4 | 34.9 | 0.144 | 0.834 | 15.5 | ok | ok | ok | ok | ok |
| S3 | 3.35 | 3.51 | 213 | 0.0218 | 0.509 | 96.5 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.55 | 1.56 | 24.6 | - | 0.109 | 6.84 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.44 | 2.46 | 44.4 | 0.167 | 0.595 | 13.2 | ok | ok | ok | ok | ok |
| S6 | 1.1 | 1.12 | 45 | - | 0.122 | 6.26 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.01 | 2.02 | 27.8 | 0.264 | 0.268 | 10.8 | ok | ok | ok | ok | ok |
| H2 | 1.47 | 1.48 | 22.3 | - | 0.318 | 8.95 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 3.34 | 3.51 | 220 | 0.0198 | 0.112 | 133 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.88 | 1.92 | 73.7 | 0.295 | 0.52 | 12.6 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0084: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 88 % |
| S2 | 88 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 75 % |
| S6 | 0 % |
| H1 | 38 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.213 | <= 0.05 | -3.25 |
| search | S4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.1 | >= 1.8 | -0.39 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 1.47 | >= 1.8 | -0.18 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | ripple | 0.22 | <= 0.05 | -3.40 |
| heldout | H4 | ripple | 0.0737 | <= 0.05 | -0.47 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3509 s |
| model calls | 11 |
| time in model calls | 2852 s |
| prompt tokens | 51258 |
| completion tokens | 92067 |
| of which reasoning tokens | not reported |
| simulations run | 1209 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 8526 s |
| simulation wall time | 1178 s |
| screening simulations | 147 |
| screening wall time | 107 s |
| value sizing wall time | 854 s |
| designs proposed / invalid / duplicate | 13 / 0 / 1 |
| structures / passed the screen | 12 / 4 |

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
