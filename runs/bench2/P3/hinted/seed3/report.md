# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/hinted/seed3`. Stop reason: **search_spec_met**. Selected design: **c0101** (LCLC_Filtered_SSHI).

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
| 1 | 1 | SSHI_Bridge | new_topology | 40eae91a637a | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0001 | 1/6 | 22.36 | slow_start / not_settled / ripple |
| 2 | 1 | SyncBoost_Half |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 2 | SSHC_Bridge | new_topology | 1a1f2e2d3b6b | screen_failed | S2 -226 % S4 -732 % S6 -1117 % | - | - | - | underpower |
| 3 | 1 | Filtered_SSHI | new_topology | 0438e296171c | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 4 | 1 | LC_Filtered_SSHI | new_topology | 797ef4cba6c7 | evaluated | S2 1632 % S4 2622 % S6 1628 % | c0050 | 5/6 | 79.21 | ripple |
| 5 | 1 | Pi_Filtered_SSHI | new_topology | 55d1b27ebd06 | evaluated | S2 1795 % S4 3089 % S6 1551 % | c0067 | 1/6 | 6.83 | underpower / slow_start / not_settled / ripple |
| 6 | 1 | DoubleL_Filtered_SSHI | new_topology | 6c0f86768618 | evaluated | S2 2043 % S4 3539 % S6 2164 % | c0084 | 5/6 | 79.25 | ripple |
| 7 | 1 | LCLC_Filtered_SSHI | new_topology | 97036d946b55 | evaluated | S2 2117 % S4 3775 % S6 2009 % | c0101 | 6/6 | 90.60 | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 201 | 7752 |
| 2 | 1 | 243 | 9120 |
| 3 | 1 | 229 | 8855 |
| 4 | 1 | 170 | 6327 |
| 5 | 1 | 160 | 6376 |
| 6 | 1 | 177 | 7094 |
| 7 | 1 | 246 | 9516 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_Bridge | 48 | 22.36 | 79.21 | c0022 | 5/6 |
| c0050 | LC_Filtered_SSHI | 48 | 79.21 | 79.44 | c0091 | 5/6 |

102 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0101**: LCLC_Filtered_SSHI (origin llm, topology 97036d946b55)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=5e-05s phase=0.02 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_rect n_filt 0.01
C2 C n_filt 0 2e-07
L3 L n_filt out 0.01
C1 C out 0 2e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.35 | 23.3 | 0.132 | 1.11 | 26.6 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.35 | 23.4 | 0.133 | 1.64 | 26.6 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 48.4 | 0.0335 | 0.518 | 93.2 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.32 | 14.2 | 0.222 | 0.5 | 17.3 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 24.3 | 0.16 | 1.11 | 22.1 | ok | ok | ok | ok | ok |
| S6 | 3.31 | 3.32 | 22 | 0.178 | 1.1 | 24.9 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.34 | 19.1 | 0.164 | 0.739 | 22 | ok | ok | ok | ok | ok |
| H2 | 3.34 | 3.35 | 24.8 | 0.102 | 1.64 | 33.3 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.39 | 47.1 | 0.0292 | 0.113 | 122 | ok | ok | ok | ok | ok |
| H4 | 3.3 | 3.31 | 24.5 | 0.243 | 1.61 | 25.1 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0101: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **19 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 75 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 88 % |
| H4 | 38 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2122 s |
| model calls | 7 |
| time in model calls | 1425 s |
| prompt tokens | 29431 |
| completion tokens | 55040 |
| of which reasoning tokens | not reported |
| simulations run | 867 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 11566 s |
| simulation wall time | 1577 s |
| screening simulations | 87 |
| screening wall time | 46 s |
| value sizing wall time | 1129 s |
| designs proposed / invalid / duplicate | 8 / 1 / 0 |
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
