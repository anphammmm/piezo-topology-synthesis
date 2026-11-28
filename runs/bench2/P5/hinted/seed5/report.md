# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/hinted/seed5`. Stop reason: **stagnation**. Selected design: **c0086** (Synchronous-Charge-Extraction).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Parallel-SSHI-Bridge | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -5.25 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | Voltage-Doubler-Clamp | new_topology | 454ed7cb719c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | Dual-Boost-SSHI | new_topology | 07a9206b41f3 | screen_failed | S2 -8 % S4 -55 % S6 -18 % | - | - | - | underpower |
| 4 | 1 | Symmetric-Series-SSHI | new_topology | 7bc1c88e12e0 | screen_failed | S2 13 % S4 -13 % S6 -15 % | - | - | - | underpower |
| 5 | 1 | Sync-Rectifier-PhaseShift | new_topology | b8c15461bdb9 | screen_failed | S2 69 % S4 -143 % S6 87 % | - | - | - | underpower |
| 6 | 1 | Synchronous-Charge-Extraction | new_topology | f5cf98bad746 | evaluated | S2 1709 % S4 678 % S6 2156 % | c0050 | 2/6 | 19.07 | sim_failed / ripple |
| 7 | 1 | Symmetric-Boost-Extraction | new_topology | 91debbbb1096 | screen_failed | S2 -8 % S4 -56 % S6 -19 % | - | - | - | underpower |
| 8 | 1 | SSHI-LC-Filter | new_topology | 797ef4cba6c7 | evaluated | S2 253 % S4 983 % S6 522 % | c0099 | 1/6 | 34.07 | slow_start / ripple |
| 9 | 1 | SSHI-PiFilter | new_topology | 55d1b27ebd06 | evaluated | S2 254 % S4 983 % S6 521 % | c0108 | 1/6 | 28.03 | slow_start / not_settled |
| 10 | 1 | SSHI-LC-Filtered-Clamp | new_topology | fc3d5b761bf7 | evaluated | S2 253 % S4 983 % S6 522 % | c0125 | 1/6 | 34.09 | slow_start / ripple |
| 11 | 1 | Half-Sync-SSHI | new_topology | f659654b5cd9 | evaluated | S2 225 % S4 558 % S6 305 % | c0142 | 0/6 | 15.59 | slow_start / not_settled / ripple |
| 12 | 1 | SSHI-Hybrid-Rectifier | modify_topology | a83829c0e491 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 138 | 5220 |
| 2 | 1 | 238 | 9119 |
| 3 | 1 | 254 | 9786 |
| 4 | 1 | 256 | 9637 |
| 5 | 1 | 242 | 9442 |
| 6 | 1 | 178 | 6953 |
| 7 | 1 | 224 | 8792 |
| 8 | 1 | 194 | 7721 |
| 9 | 1 | 181 | 7103 |
| 10 | 1 | 206 | 8072 |
| 11 | 1 | 212 | 8314 |
| 12 | 1 | 207 | 8320 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Parallel-SSHI-Bridge | 48 | -5.25 | 23.32 | c0038 | 1/6 |
| c0050 | Synchronous-Charge-Extraction | 48 | 19.07 | 52.89 | c0086 | 3/6 |
| c0099 | SSHI-LC-Filter | 24 | 34.07 | 21.74 | c0112 | 0/6 |
| c0125 | SSHI-LC-Filtered-Clamp | 48 | 34.09 | 45.03 | c0161 | 2/6 |

175 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0086**: Synchronous-Charge-Extraction (origin size, topology f5cf98bad746)

```
S1 S pzp n1 ctrl=G1
S2 S pzn n1 ctrl=G2
S3 S pzn 0 ctrl=G1
S4 S pzp 0 ctrl=G2
L1 L n1 out 0.00138
G1 SYNC ton=1.63e-05s phase=0.0265 edges=pos
G2 SYNC ton=2.37e-05s phase=0.0722 edges=neg
Cout C out 0 3.55e-06
Dz D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.82 | 2.83 | 16.3 | 0.0707 | 24.1 | 28.9 | ok | ok | ok | ok | ok |
| S2 | 2.66 | 2.67 | 31.8 | 0.0707 | 47.1 | 56.4 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.4 | 3.64 | 223 | 0.0407 | 5.26 | 853 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.74 | 1.75 | 4.71 | - | 3.04 | 5.04 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.83 | 2.84 | 15 | 0.0884 | 17.1 | 21.4 | ok | ok | ok | ok | ok |
| S6 | 2.4 | 2.47 | 12.7 | 0.0607 | 17.4 | 20.8 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| H2 | 3.09 | 3.11 | 26.2 | 0.0839 | 43.5 | 53.6 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.38 | 3.7 | 303 | 0.0353 | 1.15 | 1.5e+03 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0086: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 88 % |
| S6 | 88 % |
| H1 | 56 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0318 | <= 0.02 | -0.59 |
| search | S3 | vout_max | 3.64 | <= 3.6 | -0.01 |
| search | S3 | ripple | 0.223 | <= 0.02 | -10.16 |
| search | S4 | vout_min | 1.74 | >= 1.8 | -0.03 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H1 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H1 | ripple | not reached | <= 0.02 | -1.00 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | not reached | <= 0.01 | -1.00 |
| heldout | H2 | ripple | 0.0262 | <= 0.02 | -0.31 |
| heldout | H3 | vout_max | 3.7 | <= 3.6 | -0.03 |
| heldout | H3 | ripple | 0.303 | <= 0.02 | -14.13 |
| heldout | H4 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H4 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H4 | ripple | not reached | <= 0.02 | -1.00 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H4 | settled | not reached | <= 0.01 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3776 s |
| model calls | 12 |
| time in model calls | 2529 s |
| prompt tokens | 57658 |
| completion tokens | 98479 |
| of which reasoning tokens | not reported |
| simulations run | 1365 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18078 s |
| simulation wall time | 2562 s |
| screening simulations | 147 |
| screening wall time | 126 s |
| value sizing wall time | 2170 s |
| designs proposed / invalid / duplicate | 12 / 0 / 0 |
| structures / passed the screen | 12 / 6 |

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
