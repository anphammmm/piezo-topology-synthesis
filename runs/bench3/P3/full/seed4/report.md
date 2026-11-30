# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/full/seed4`. Stop reason: **round_budget**. Selected design: **c0217** (SSHI_Boost_DualZener_Snubbed).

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
| 1 | 1 | SECE | new_topology | 2c10dd79b66d | screen_failed | S2 -380 % S4 -1228 % S6 -558 % | - | - | - | underpower |
| 1 | 2 | SSHI | new_topology | d41ac6702961 | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 1 | 3 | SECE_Cap | new_topology | 01629cb2b173 | screen_failed | S2 -380 % S4 -1228 % S6 -558 % | - | - | - | underpower |
| 2 | 1 | SSHI_Boost | new_topology | 6e6749432f4c | evaluated | S2 2364 % S4 4542 % S6 2383 % | c0001 | 0/6 | -8.47 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | Symmetric_SSHI_Boost_Fixed | new_topology | 91debbbb1096 | screen_failed | S2 -383 % S4 -1239 % S6 -565 % | - | - | - | underpower |
| 4 | 1 | Dual_Inductive_Boost | new_topology | 91debbbb1096 | duplicate | same as Symmetric_SSHI_Boost_Fixed | - | - | - | - |
| 5 | 1 | SSHI_Boost_Zener_Fixed | new_topology | 40eae91a637a | evaluated | S2 2279 % S4 4270 % S6 2248 % | c0050 | 3/6 | 47.13 | slow_start / not_settled / ripple |
| 6 | 1 | SSHI_Boost_Zener_Clean | modify_topology | f3091caf51f9 | screen_failed | S2 -184 % S4 -603 % S6 -275 % | - | - | - | underpower |
| 6 | 2 | SSHI_Boost_Doubler | new_topology | 4f67a49ee209 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 7 | 1 | SSHI_Boost_LC_Filter_Fixed | new_topology | 797ef4cba6c7 | evaluated | S2 2103 % S4 3791 % S6 1976 % | c0099 | 1/6 | 21.89 | slow_start / not_settled / ripple |
| 8 | 1 | SSHI_Boost_Zener_Pure_Fixed | modify_topology | f3091caf51f9 | duplicate | same as SSHI_Boost_Zener_Clean | - | - | - | - |
| 9 | 1 | SSHI_Boost_DualZener | new_topology | 729e430ba6b1 | evaluated | S2 2103 % S4 3789 % S6 1973 % | c0116 | 5/6 | 79.52 | ripple |
| 9 | 2 | SSHI_Boost_RC_Filter | new_topology | 1247f489d52e | evaluated | S2 2083 % S4 3748 % S6 1942 % | c0117 | 1/6 | 7.60 | underpower / slow_start / not_settled / ripple |
| 10 | 1 | SSHI_Boost_RC_Filtered_LowR | new_topology | 2fa17f3bd1e4 | evaluated | S2 2101 % S4 3785 % S6 2025 % | c0142 | 1/6 | 7.70 | underpower / slow_start / not_settled / ripple |
| 11 | 1 | SSHI_Boost_PiFilter | new_topology | 3861a162797d | evaluated | S2 2101 % S4 3785 % S6 2025 % | c0167 | 1/6 | 7.70 | underpower / slow_start / not_settled / ripple |
| 12 | 1 | SSHI_Boost_DualZener_Snubbed | new_topology | 782531028edd | evaluated | S2 1954 % S4 3309 % S6 1768 % | c0176 | 5/6 | 79.48 | ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 203 | 7633 |
| 2 | 1 | 196 | 6994 |
| 3 | 2 | 207 | 7288 |
| 4 | 1 | 262 | 9377 |
| 5 | 2 | 319 | 12107 |
| 6 | 2 | 251 | 9338 |
| 7 | 2 | 190 | 7072 |
| 8 | 2 | 215 | 8022 |
| 9 | 1 | 171 | 6825 |
| 10 | 1 | 171 | 6816 |
| 11 | 1 | 144 | 5694 |
| 12 | 1 | 228 | 8571 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_Boost | 48 | -8.47 | 65.55 | c0033 | 4/6 |
| c0050 | SSHI_Boost_Zener_Fixed | 48 | 47.13 | 79.47 | c0070 | 5/6 |
| c0099 | SSHI_Boost_LC_Filter_Fixed | 24 | 21.89 | 79.32 | c0174 | 5/6 |
| c0116 | SSHI_Boost_DualZener | 48 | 79.52 | 79.41 | c0144 | 5/6 |
| c0176 | SSHI_Boost_DualZener_Snubbed | 48 | 79.48 | 79.52 | c0217 | 5/6 |

225 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

## Selected design

**c0217**: SSHI_Boost_DualZener_Snubbed (origin size, topology 782531028edd)

```
L1 L pzp n1 0.00269
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.4e-05s phase=0.0227 edges=both
C_snub C n1 pzn 8.52e-10
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
DZ1 D 0 out DZ33
DZ2 D 0 out DZ33
Cout C out 0 3.19e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.32 | 3.33 | 28.1 | 0.108 | 1.1 | 26.4 | ok | ok | ok | ok | ok |
| S2 | 3.32 | 3.33 | 28.2 | 0.108 | 1.62 | 26.4 | ok | ok | ok | ok | ok |
| S3 | 3.36 | 3.38 | 53.4 | 0.0277 | 0.512 | 92.5 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.3 | 3.3 | 17 | 0.183 | 0.494 | 17.1 | ok | ok | ok | ok | ok |
| S5 | 3.31 | 3.32 | 29.3 | 0.131 | 1.1 | 21.9 | ok | ok | ok | ok | ok |
| S6 | 3.27 | 3.28 | 23.7 | 0.158 | 1.07 | 23.8 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.31 | 3.32 | 23 | 0.134 | 0.73 | 21.7 | ok | ok | ok | ok | ok |
| H2 | 3.33 | 3.34 | 29.3 | 0.0811 | 1.63 | 33.6 | ok | ok | ok | ok | ok |
| H3 | 3.35 | 3.37 | 51.1 | 0.0236 | 0.112 | 122 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.28 | 3.29 | 30.1 | 0.203 | 1.58 | 24.8 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0217: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **12 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 12 % |
| S4 | 94 % |
| S5 | 100 % |
| S6 | 62 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 38 % |
| H4 | 50 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0534 | <= 0.05 | -0.07 |
| heldout | H3 | ripple | 0.0511 | <= 0.05 | -0.02 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4152 s |
| model calls | 17 |
| time in model calls | 2557 s |
| prompt tokens | 86064 |
| completion tokens | 95737 |
| of which reasoning tokens | not reported |
| simulations run | 1689 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 24046 s |
| simulation wall time | 3197 s |
| screening simulations | 171 |
| screening wall time | 112 s |
| value sizing wall time | 2465 s |
| designs proposed / invalid / duplicate | 16 / 0 / 2 |
| structures / passed the screen | 14 / 8 |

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
