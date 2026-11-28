# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/hinted/seed4`. Stop reason: **round_budget**. Selected design: **c0124** (Single-Ended-SSHI).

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
| 1 | 1 | Parallel-SSHI | new_topology | 40eae91a637a | evaluated | S2 2364 % S4 4542 % S6 2383 % | c0001 | 0/6 | -10.69 | underpower / ripple |
| 2 | 1 | Dual-Boost-Symmetric | new_topology | 38ecca28f2a6 | screen_failed | S2 -380 % S4 -1232 % S6 -562 % | - | - | - | underpower |
| 3 | 1 | Dual-Boost-Symmetric | new_topology | 91debbbb1096 | screen_failed | S2 -383 % S4 -1239 % S6 -567 % | - | - | - | underpower |
| 4 | 1 | Symmetric-Dual-SSHI | new_topology | cde0b8dafcf6 | evaluated | S2 2174 % S4 3927 % S6 2103 % | c0050 | 0/6 | -9.54 | underpower / ripple |
| 5 | 1 | Dual-Inductive-Boost | new_topology | 91debbbb1096 | duplicate | same as Dual-Boost-Symmetric | - | - | - | - |
| 6 | 1 | Dual-Inductive-Boost | new_topology | fe394ea6c894 | screen_failed | S2 -370 % S4 -1209 % S6 -551 % | - | - | - | underpower |
| 7 | 1 | Single-Ended-SSHI | new_topology | d7bec90a44ee | evaluated | S2 2106 % S4 3696 % S6 2240 % | c0099 | 0/6 | 8.75 | slow_start / not_settled / ripple |
| 8 | 1 | Boost-SSHI | new_topology | b6fd75f13a85 | screen_failed | S2 -165 % S4 -588 % S6 -617 % | - | - | - | underpower |
| 9 | 1 | Dual-Ended-SSHI | new_topology | a33b6a6d7676 | screen_failed | S2 365 % S4 -1113 % S6 -983 % | - | - | - | underpower |
| 10 | 1 | Symmetric-Double-Inverter | new_topology | d2d526bdb0cb | screen_failed | S2 -132 % S4 -1344 % S6 -1384 % | - | - | - | underpower |
| 11 | 1 | Dual-Collection-SSHI | new_topology | f10e3e02fb47 | screen_failed | S2 -193 % S4 -622 % S6 -293 % | - | - | - | underpower |
| 12 | 1 | Dual-Boost-SSHI | new_topology | f4e057994bfe | screen_failed | S2 -168 % S4 -620 % S6 -292 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 188 | 7628 |
| 2 | 1 | 223 | 8765 |
| 3 | 1 | 190 | 7533 |
| 4 | 1 | 315 | 12133 |
| 5 | 1 | 163 | 6238 |
| 6 | 1 | 160 | 6043 |
| 7 | 1 | 160 | 6195 |
| 8 | 1 | 204 | 7620 |
| 9 | 1 | 229 | 8621 |
| 10 | 1 | 186 | 7196 |
| 11 | 1 | 220 | 8289 |
| 12 | 1 | 192 | 7378 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Parallel-SSHI | 48 | -10.69 | 4.60 | c0039 | 0/6 |
| c0050 | Symmetric-Dual-SSHI | 48 | -9.54 | 4.82 | c0083 | 0/6 |
| c0099 | Single-Ended-SSHI | 48 | 8.75 | 63.44 | c0124 | 4/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0124**: Single-Ended-SSHI (origin size, topology d7bec90a44ee)

```
R1 R pzn 0 1.11
L1 L pzp n1 0.01
S1 S n1 0 ctrl=G1
G1 SYNC ton=5.48e-05s phase=0.0645 edges=both
D1 D pzp out DSCH
C1 C out 0 5.98e-07
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.32 | 3.34 | 32.2 | 0.231 | 1.1 | 24.1 | ok | ok | ok | ok | ok |
| S2 | 3.32 | 3.34 | 32.3 | 0.231 | 1.62 | 24.1 | ok | ok | ok | ok | ok |
| S3 | 3.36 | 3.46 | 141 | 0.0526 | 0.514 | 99.6 | ok | ok | **FAIL** | ok | ok |
| S4 | 2.7 | 2.8 | 215 | 0.412 | 0.331 | 12.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 3.32 | 3.33 | 34.3 | 0.277 | 1.1 | 20.1 | ok | ok | ok | ok | ok |
| S6 | 3.32 | 3.34 | 34.6 | 0.272 | 1.1 | 23.6 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.31 | 3.33 | 31.3 | 0.293 | 0.731 | 19.6 | ok | ok | ok | ok | **FAIL** |
| H2 | 3.32 | 3.33 | 27.8 | 0.177 | 1.62 | 28.8 | ok | ok | ok | ok | ok |
| H3 | 3.35 | 3.48 | 170 | 0.0429 | 0.112 | 135 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.18 | 3.28 | 232 | 0.312 | 1.48 | 22.3 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0124: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 94 % |
| S2 | 88 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 50 % |
| S6 | 62 % |
| H1 | 19 % |
| H2 | 81 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.141 | <= 0.05 | -1.82 |
| search | S4 | ripple | 0.215 | <= 0.05 | -3.30 |
| search | S4 | startup | 0.412 | <= 0.4 | -0.03 |
| search | S4 | settled | 0.223 | <= 0.02 | -10.14 |
| heldout | H1 | settled | 0.118 | <= 0.02 | -4.91 |
| heldout | H3 | ripple | 0.17 | <= 0.05 | -2.41 |
| heldout | H4 | ripple | 0.232 | <= 0.05 | -3.64 |
| heldout | H4 | settled | 0.232 | <= 0.02 | -10.58 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2774 s |
| model calls | 12 |
| time in model calls | 2429 s |
| prompt tokens | 55800 |
| completion tokens | 93639 |
| of which reasoning tokens | not reported |
| simulations run | 1191 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 8363 s |
| simulation wall time | 1134 s |
| screening simulations | 135 |
| screening wall time | 82 s |
| value sizing wall time | 868 s |
| designs proposed / invalid / duplicate | 12 / 0 / 1 |
| structures / passed the screen | 11 / 3 |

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
