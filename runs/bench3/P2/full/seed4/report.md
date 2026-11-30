# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed4`. Stop reason: **time_budget**. Selected design: **c0092** (Sync_Boost_LC_Filter).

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
| 1 | 1 | SSHI_Bridge | new_topology | 3c485fc71491 | screen_failed | S2 263 % S4 -90 % S6 427 % | - | - | - | underpower |
| 2 | 1 | Sync_Boost_Inductive | new_topology | 96a6f6982c48 | evaluated | S2 717 % S4 2125 % S6 1449 % | c0001 | 0/6 | -5.18 | overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | Sync_Boost_Bleed | new_topology | 9bc6c3378295 | evaluated | S2 116 % S4 381 % S6 199 % | c0010 | 0/6 | -16.93 | pinned |
| 3 | 2 | Sync_Boost_Half_Bleed | new_topology | 09a0301f1ac7 | screen_failed | S2 -112 % S4 -527 % S6 -281 % | - | - | - | underpower |
| 4 | 1 | Sync_Boost_Zener_Clamp | new_topology | 79d29864942e | evaluated | S2 588 % S4 1521 % S6 1168 % | c0019 | 0/6 | -4.23 | overvoltage / slow_start / not_settled / ripple |
| 5 | 1 | Boost_RC_Filter | new_topology | 758751025840 | screen_failed | S2 -416 % S4 -2806 % S6 -1232 % | - | - | - | underpower |
| 5 | 2 | Sync_Doubler_Zener | new_topology | 5222238f9fa5 | screen_failed | S2 -407 % S4 -1931 % S6 -908 % | - | - | - | underpower |
| 6 | 1 | Sync_Boost_Zener_Optimized | modify_topology | 79d29864942e | duplicate | same as c0019 | - | - | - | - |
| 7 | 1 | Sync_Boost_LC_Filter | new_topology | 5f6e1179c924 | evaluated | S2 290 % S4 175 % S6 369 % | c0044 | 0/6 | 16.14 | overvoltage / slow_start / ripple |
| 8 | 1 | Sync_Boost_Pi_Filter | new_topology | ba129d842b7a | screen_failed | S2 -474 % S4 -3485 % S6 -1139 % | - | - | - | underpower |
| 9 | 1 | Sync_Boost_Pi_Filter_Fixed | new_topology | e80c3f634e30 | screen_failed | S2 -1106 % S4 -5214 % S6 -2506 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 207 | 8250 |
| 2 | 1 | 250 | 9977 |
| 3 | 1 | 157 | 6360 |
| 4 | 1 | 170 | 6876 |
| 5 | 1 | 201 | 7669 |
| 6 | 1 | 234 | 8597 |
| 7 | 1 | 174 | 6828 |
| 8 | 1 | 137 | 5066 |
| 9 | 1 | 174 | 6457 |
| 10 | 1 | 197 | 7399 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Sync_Boost_Inductive | 16 | -5.18 | -4.39 | c0007 | 0/6 |
| c0019 | Sync_Boost_Zener_Clamp | 32 | -4.23 | 10.01 | c0043 | 0/6 |
| c0044 | Sync_Boost_LC_Filter | 48 | 16.14 | 16.96 | c0092 | 0/6 |

101 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0092**: Sync_Boost_LC_Filter (origin size, topology 5f6e1179c924)

```
L1 L pzp n1 0.00501
S1 S n1 pzn ctrl=G1
D1 D n1 out_pre DSCH
L2 L out_pre out 0.00421
Cout C out 0 9.2e-07
R_clamp R out n2 6.79e+04
D_zener D 0 n2 DZ33
G1 SYNC ton=3.07e-05s phase=-0.0357 edges=both
Rgnd R pzn 0 3.13e+03
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.22 | 5.29 | 166 | 0.172 | 12.4 | 260 | ok | ok | **FAIL** | ok | ok |
| S2 | 5.05 | 5.11 | 167 | 0.182 | 25.5 | 254 | ok | ok | **FAIL** | ok | ok |
| S3 | 7.55 | 7.67 | 348 | 0.0735 | 5.7 | 829 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 4.57 | 4.61 | 106 | 0.324 | 4.45 | 141 | ok | ok | **FAIL** | ok | ok |
| S5 | 4.96 | 5.02 | 175 | 0.215 | 7.44 | 210 | ok | ok | **FAIL** | ok | ok |
| S6 | 4.86 | 4.92 | 142 | 0.204 | 10.8 | 223 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.73 | 4.77 | 121 | 0.262 | 6.77 | 168 | ok | ok | **FAIL** | ok | ok |
| H2 | 5.68 | 5.75 | 176 | 0.133 | 21.5 | 341 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 7.8 | 7.94 | 412 | 0.0634 | 2.77 | 1.05e+03 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.93 | 5 | 169 | 0.202 | 16.2 | 237 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0092: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.166 | <= 0.05 | -2.33 |
| search | S2 | ripple | 0.167 | <= 0.05 | -2.34 |
| search | S3 | vout_max | 7.67 | <= 5.5 | -0.39 |
| search | S3 | ripple | 0.348 | <= 0.05 | -5.97 |
| search | S4 | ripple | 0.106 | <= 0.05 | -1.11 |
| search | S5 | ripple | 0.175 | <= 0.05 | -2.50 |
| search | S6 | ripple | 0.142 | <= 0.05 | -1.83 |
| heldout | H1 | ripple | 0.121 | <= 0.05 | -1.42 |
| heldout | H2 | vout_max | 5.75 | <= 5.5 | -0.04 |
| heldout | H2 | ripple | 0.176 | <= 0.05 | -2.53 |
| heldout | H3 | vout_max | 7.94 | <= 5.5 | -0.44 |
| heldout | H3 | ripple | 0.412 | <= 0.05 | -7.24 |
| heldout | H4 | ripple | 0.169 | <= 0.05 | -2.37 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3868 s |
| model calls | 10 |
| time in model calls | 1902 s |
| prompt tokens | 53303 |
| completion tokens | 73479 |
| of which reasoning tokens | not reported |
| simulations run | 897 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 25214 s |
| simulation wall time | 3410 s |
| screening simulations | 123 |
| screening wall time | 111 s |
| value sizing wall time | 2842 s |
| designs proposed / invalid / duplicate | 11 / 0 / 1 |
| structures / passed the screen | 10 / 4 |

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
