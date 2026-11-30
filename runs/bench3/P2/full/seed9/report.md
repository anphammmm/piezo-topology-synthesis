# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed9`. Stop reason: **search_spec_met**. Selected design: **c0076** (Parallel-SSHI-Clamp).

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
| 1 | 1 | Parallel-SSHI | new_topology | f62104c5fd6f | evaluated | S2 794 % S4 2404 % S6 1608 % | c0001 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 1 | 2 | SECE | new_topology | 339fd85119df | screen_failed | S2 -23 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 1 | 3 | Sync-Pump |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | Rect-Boost | new_topology | 628e12e84941 | screen_failed | S2 218 % S4 -57 % S6 155 % | - | - | - | underpower |
| 3 | 1 | Dual-Boost-SSHI | new_topology | a814429d60b6 | screen_failed | S2 -23 % S4 -107 % S6 -51 % | - | - | - | underpower |
| 4 | 1 | Double-Boost-Sync | new_topology | b736943b0d49 | screen_failed | S2 -24 % S4 -115 % S6 -123 % | - | - | - | underpower |
| 5 | 1 | Symmetric-Boost-Clamp | new_topology | bc87825b8fcd | screen_failed | S2 -534392 % S4 -2511643 % S6 -1200693 % | - | - | - | underpower |
| 6 | 1 | Dual-Boost-SECE-Clamp | new_topology | f745b49404df | screen_failed | S2 -534392 % S4 -2511642 % S6 -1200688 % | - | - | - | underpower |
| 7 | 1 | Parallel-SSHI-Clamp | modify_topology | 2d9a3547f864 | evaluated | S2 755 % S4 2220 % S6 1134 % | c0050 | 5/6 | 78.76 | ripple |
| 8 | 1 | Parallel-SSHI-LC-Clamp | modify_topology | a166006fac76 | evaluated | S2 754 % S4 2217 % S6 1137 % | c0075 | 5/6 | 78.75 | ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 174 | 6913 |
| 2 | 1 | 198 | 7934 |
| 3 | 1 | 177 | 7296 |
| 4 | 1 | 231 | 9237 |
| 5 | 1 | 205 | 8239 |
| 6 | 1 | 254 | 10278 |
| 7 | 1 | 181 | 7430 |
| 8 | 1 | 130 | 5310 |
| 9 | 1 | 58 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Parallel-SSHI | 48 | -1.65 | 13.61 | c0044 | 0/6 |
| c0050 | Parallel-SSHI-Clamp | 32 | 78.76 | 90.44 | c0076 | 6/6 |

84 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0076**: Parallel-SSHI-Clamp (origin size, topology 2d9a3547f864)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.00109
G1 SYNC ton=1.66e-05s phase=-0.0159 edges=both
Cout C out 0 1.84e-06
Z1 D n_c1 out DZ33
D_c1 D n_c1 n_c2 DSI
D_c2 D n_c2 n_c3 DSI
D_c3 D n_c3 n_c4 DSI
D_c4 D n_c4 0 DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.11 | 5.12 | 24.7 | 0.243 | 11.9 | 208 | ok | ok | ok | ok | ok |
| S2 | 5.09 | 5.1 | 24.7 | 0.252 | 25.9 | 207 | ok | ok | ok | ok | ok |
| S3 | 5.27 | 5.29 | 46.3 | 0.116 | 2.78 | 431 | ok | ok | ok | ok | ok |
| S4 | 5.02 | 5.03 | 17.3 | 0.371 | 5.36 | 136 | ok | ok | ok | ok | ok |
| S5 | 5.07 | 5.08 | 25.6 | 0.291 | 7.8 | 172 | ok | ok | ok | ok | ok |
| S6 | 4.77 | 4.78 | 26.4 | 0.258 | 10.3 | 190 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.05 | 5.05 | 19.2 | 0.328 | 7.71 | 154 | ok | ok | ok | ok | ok |
| H2 | 5.13 | 5.14 | 25 | 0.21 | 17.6 | 244 | ok | ok | ok | ok | ok |
| H3 | 5.73 | 5.76 | 53.5 | 0.103 | 1.49 | 560 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.46 | 4.47 | 24.2 | - | 13.3 | 175 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0076: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 56 % |
| S4 | 81 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 25 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.76 | <= 5.5 | -0.05 |
| heldout | H3 | ripple | 0.0535 | <= 0.05 | -0.07 |
| heldout | H4 | vout_min | 4.46 | >= 4.5 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2050 s |
| model calls | 9 |
| time in model calls | 1609 s |
| prompt tokens | 31379 |
| completion tokens | 62637 |
| of which reasoning tokens | not reported |
| simulations run | 783 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 6031 s |
| simulation wall time | 871 s |
| screening simulations | 111 |
| screening wall time | 143 s |
| value sizing wall time | 493 s |
| designs proposed / invalid / duplicate | 10 / 1 / 0 |
| structures / passed the screen | 9 / 3 |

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
