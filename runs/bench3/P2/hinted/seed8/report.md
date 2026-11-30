# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed8`. Stop reason: **search_spec_met**. Selected design: **c0270** (SSHI_FullBridge_Filtered).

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
| 1 | 1 | SSHI_FullBridge | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 2 | 1 | Greinacher_Doubler | new_topology | e1eb45ea5f76 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 2 | 2 | HalfWave_SSHI | new_topology | 89e634e6fa47 | evaluated | S2 791 % S4 2275 % S6 1478 % | c0042 | 0/6 | -16.97 | pinned |
| 2 | 3 | SSHI_HalfEdge | new_topology | 38082741481a | evaluated | S2 288 % S4 122 % S6 375 % | c0043 | 0/6 | -12.57 | pinned |
| 3 | 1 | SSHI_Doubler_Clamp | new_topology | 9d0c4cd2ff5f | evaluated | S2 763 % S4 1645 % S6 1393 % | c0052 | 0/6 | -7.71 | overvoltage / slow_start / not_settled / ripple |
| 3 | 2 | SSHI_FullBridge_ZClamp | modify_topology | 43c712aa120c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0053 | 0/6 | 20.61 | overvoltage / ripple |
| 4 | 1 | SSHI_FullBridge_ShuntReg | modify_topology | 12f671abd661 | evaluated | S2 677 % S4 1852 % S6 1333 % | c0094 | 0/6 | -5.00 | overvoltage / not_settled / ripple |
| 5 | 1 | SSHI_FullBridge_SoftClamp | new_topology | 3017053e2e49 | evaluated | S2 764 % S4 2260 % S6 1527 % | c0135 | 0/6 | -5.27 | overvoltage / not_settled / ripple |
| 5 | 2 | SSHI_Greinacher | new_topology | e5587ffc45f0 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 6 | 1 | SSHI_FullBridge_MultiDiodeClamp | new_topology | 1963f5e63dc9 | screen_failed | S2 517 % S4 1113 % S6 -736 % | - | - | - | underpower |
| 7 | 1 | SSHI_FullBridge_4_8V_Clamp | new_topology | 36bcf380de69 | evaluated | S2 763 % S4 2260 % S6 1526 % | c0192 | 0/6 | -13.91 | underpower / overvoltage / slow_start / not_settled / ripple |
| 8 | 1 | SSHI_FullBridge_DSI_Clamp | new_topology | 2408d9f4905e | evaluated | S2 724 % S4 2076 % S6 1054 % | c0217 | 5/6 | 79.24 | ripple |
| 9 | 1 | SSHI_FullBridge_Filtered | new_topology | 44f4060889e1 | evaluated | S2 674 % S4 1870 % S6 872 % | c0250 | 5/6 | 79.19 | slow_start |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 133 | 5609 |
| 2 | 1 | 212 | 8673 |
| 3 | 1 | 251 | 9863 |
| 4 | 1 | 206 | 8128 |
| 5 | 1 | 209 | 8267 |
| 6 | 1 | 174 | 6936 |
| 7 | 1 | 131 | 5268 |
| 8 | 1 | 107 | 4286 |
| 9 | 1 | 199 | 8013 |
| 10 | 1 | 155 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FullBridge | 48 | -1.65 | 39.05 | c0003 | 2/6 |
| c0053 | SSHI_FullBridge_ZClamp | 48 | 20.61 | 41.41 | c0101 | 2/6 |
| c0094 | SSHI_FullBridge_ShuntReg | 48 | -5.00 | 24.90 | c0141 | 1/6 |
| c0135 | SSHI_FullBridge_SoftClamp | 48 | -5.27 | 9.67 | c0185 | 0/6 |
| c0052 | SSHI_Doubler_Clamp | 16 | -7.71 | 12.06 | c0208 | 0/6 |
| c0217 | SSHI_FullBridge_DSI_Clamp | 48 | 79.24 | 79.38 | c0261 | 5/6 |
| c0250 | SSHI_FullBridge_Filtered | 8 | 79.19 | 90.51 | c0270 | 6/6 |

275 designs evaluated on the search conditions, 10 distinct structures (excluding the reference).

## Selected design

**c0270**: SSHI_FullBridge_Filtered (origin size, topology 44f4060889e1)

```
D1 D pzp n_store DSCH
D2 D pzn n_store DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.00382
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.2e-05s phase=0.0679 edges=both
C_store C n_store 0 1.11e-07
D_filter D n_store out DSCH
C_out C out 0 5.65e-07
DC1 D n_store nc1 DSI
DC2 D nc1 nc2 DSI
DC3 D nc2 nc3 DSI
DC4 D nc3 nc4 DSI
DZ1 D 0 nc4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.97 | 4.98 | 15.4 | 0.118 | 11.2 | 171 | ok | ok | ok | ok | ok |
| S2 | 4.91 | 4.93 | 28.2 | 0.124 | 24.2 | 170 | ok | ok | ok | ok | ok |
| S3 | 5.23 | 5.23 | 6.11 | 0.052 | 2.74 | 373 | ok | ok | ok | ok | ok |
| S4 | 4.83 | 4.83 | 8.29 | 0.203 | 4.96 | 106 | ok | ok | ok | ok | ok |
| S5 | 4.95 | 4.96 | 14.2 | 0.141 | 7.44 | 142 | ok | ok | ok | ok | ok |
| S6 | 4.62 | 4.63 | 18.3 | 0.149 | 9.69 | 142 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.87 | 4.88 | 10.8 | 0.173 | 7.19 | 122 | ok | ok | ok | ok | ok |
| H2 | 5.02 | 5.03 | 16.9 | 0.0941 | 16.8 | 212 | ok | ok | ok | ok | ok |
| H3 | 5.6 | 5.6 | 4.3 | 0.0468 | 1.42 | 486 | ok | **FAIL** | ok | ok | ok |
| H4 | 4.36 | 4.37 | 36.6 | - | 12.7 | 144 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0270: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 81 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 12 % |
| H4 | 6 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.6 | <= 5.5 | -0.02 |
| heldout | H4 | vout_min | 4.36 | >= 4.5 | -0.03 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2373 s |
| model calls | 10 |
| time in model calls | 1779 s |
| prompt tokens | 57114 |
| completion tokens | 65043 |
| of which reasoning tokens | not reported |
| simulations run | 1977 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14970 s |
| simulation wall time | 2038 s |
| screening simulations | 159 |
| screening wall time | 77 s |
| value sizing wall time | 1685 s |
| designs proposed / invalid / duplicate | 13 / 0 / 0 |
| structures / passed the screen | 13 / 10 |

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
