# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed3`. Stop reason: **stagnation**. Selected design: **c0082** (SSHI_FBR_Bleed).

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
| 1 | 1 | SSHI_with_Rs | new_topology | f75394751786 | screen_failed | S2 -13 % S4 -63 % S6 -99 % | - | - | - | underpower |
| 1 | 2 | SECE_with_Rs | new_topology | 70a70a7f8163 | screen_failed | S2 -23 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 1 | 3 | Boost_with_Rs |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | SSHI_FBR | new_topology | 6e6749432f4c | evaluated | S2 794 % S4 2404 % S6 1608 % | c0001 | 0/6 | -5.97 | overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | SSHI_FBR_Clamped_Bleeder | modify_topology | 6f6801134748 | screen_failed | S2 -113 % S4 -533 % S6 -318 % | - | - | - | underpower |
| 4 | 1 | SSHI_FBR_Zener_Clamp | new_topology | 1642d3420120 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 5 | 1 | SSHI_FBR_Bleed | new_topology | 3c485fc71491 | evaluated | S2 736 % S4 2133 % S6 1479 % | c0050 | 0/6 | -1.66 | overvoltage / not_settled / ripple |
| 6 | 1 | SSHI_FBR_Shunt | new_topology | 7749cd3f42a5 | evaluated | S2 770 % S4 2289 % S6 1552 % | c0091 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 7 | 1 | SECE_with_Bleed | new_topology | 6479143c6bed | screen_failed | S2 -71 % S4 -333 % S6 -156 % | - | - | - | underpower |
| 8 | 1 | Symmetric_SSHI_Zener_Clamp | new_topology | 9bbeb00abcd8 | evaluated | S2 741 % S4 2154 % S6 1485 % | c0148 | 0/6 | -4.18 | overvoltage / not_settled / ripple |
| 9 | 1 | SSHI_FBR_ZenerBleed | new_topology | 4294db5e5d10 | evaluated | S2 752 % S4 2207 % S6 1510 % | c0181 | 0/6 | -2.87 | overvoltage / not_settled / ripple |
| 9 | 2 | Symmetric_SSHI_ZenerBleed | new_topology | 9bbeb00abcd8 | duplicate | same as c0148 | - | - | - | - |
| 10 | 1 | SSHI_FBR_DoubleZener | new_topology | 3a9cdf0d091e | evaluated | S2 779 % S4 2331 % S6 1568 % | c0214 | 0/6 | -2.73 | overvoltage / not_settled / ripple |
| 11 | 1 | SSHI_FBR_ZenerShunt | new_topology | 4294db5e5d10 | duplicate | same as c0181 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 315 | 11812 |
| 2 | 1 | 244 | 9079 |
| 3 | 1 | 164 | 6079 |
| 4 | 1 | 274 | 10192 |
| 5 | 1 | 228 | 8150 |
| 6 | 1 | 264 | 9380 |
| 7 | 2 | 221 | 7960 |
| 8 | 1 | 256 | 9511 |
| 9 | 1 | 207 | 7806 |
| 10 | 1 | 228 | 8457 |
| 11 | 1 | 171 | 6492 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR | 48 | -5.97 | 52.03 | c0036 | 3/6 |
| c0050 | SSHI_FBR_Bleed | 48 | -1.66 | 52.19 | c0082 | 3/6 |
| c0091 | SSHI_FBR_Shunt | 48 | -1.65 | 50.71 | c0128 | 3/6 |
| c0148 | Symmetric_SSHI_Zener_Clamp | 48 | -4.18 | 38.96 | c0191 | 2/6 |
| c0181 | SSHI_FBR_ZenerBleed | 48 | -2.87 | 27.93 | c0228 | 1/6 |
| c0214 | SSHI_FBR_DoubleZener | 48 | -2.73 | 37.97 | c0277 | 2/6 |

295 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0082**: SSHI_FBR_Bleed (origin size, topology 3c485fc71491)

```
L1 L pzp n_mid 0.00712
S1 S n_mid pzn ctrl=G1
G1 SYNC ton=6.97e-05s phase=0.0078 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cout C out 0 7.88e-07
Rbleed R out 0 2.23e+06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.59 | 4.6 | 25.5 | 0.395 | 9.56 | 74.3 | ok | ok | ok | ok | ok |
| S2 | 4.28 | 4.3 | 32.3 | - | 18.4 | 76.3 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 9.91 | 9.92 | 39.3 | 0.0676 | 9.81 | 287 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.06 | 3.07 | 15.1 | - | 2 | 32.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 4.75 | 4.76 | 35.1 | 0.368 | 6.83 | 64.9 | ok | ok | ok | ok | ok |
| S6 | 5.04 | 5.05 | 35.9 | 0.254 | 11.5 | 115 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.44 | 3.45 | 17.8 | - | 3.59 | 41.5 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 4.36 | 4.37 | 22.3 | - | 12.7 | 57.3 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 11.5 | 11.6 | 42.7 | 0.0575 | 6.05 | 388 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.6 | 3.62 | 52.2 | - | 8.63 | 77.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0082: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 19 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 25 % |
| S6 | 44 % |
| H1 | 0 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | vout_min | 4.28 | >= 4.5 | -0.05 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 9.92 | <= 5.5 | -0.80 |
| search | S4 | vout_min | 3.06 | >= 4.5 | -0.32 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.44 | >= 4.5 | -0.24 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 4.36 | >= 4.5 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 11.6 | <= 5.5 | -1.10 |
| heldout | H4 | vout_min | 3.6 | >= 4.5 | -0.20 |
| heldout | H4 | ripple | 0.0522 | <= 0.05 | -0.04 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3440 s |
| model calls | 12 |
| time in model calls | 2571 s |
| prompt tokens | 63190 |
| completion tokens | 94918 |
| of which reasoning tokens | not reported |
| simulations run | 2073 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17620 s |
| simulation wall time | 2372 s |
| screening simulations | 135 |
| screening wall time | 76 s |
| value sizing wall time | 2050 s |
| designs proposed / invalid / duplicate | 14 / 1 / 2 |
| structures / passed the screen | 11 / 6 |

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
