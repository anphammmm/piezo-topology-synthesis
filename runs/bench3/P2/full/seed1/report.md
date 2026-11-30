# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed1`. Stop reason: **time_budget**. Selected design: **c0162** (SSHI_Full_Bridge_Clamped).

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
| 1 | 1 | SSHI_Bridge | new_topology | d41ac6702961 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 2 | 1 | Boost_Rectifier | new_topology | baa66dc46bfc | evaluated | S2 432 % S4 711 % S6 770 % | c0001 | 0/6 | -13.71 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | Boost_Rectifier_Regulated | new_topology | d1f7229d47a1 | screen_failed | S2 -61 % S4 -287 % S6 -171 % | - | - | - | underpower |
| 4 | 1 | Symmetric_Boost_Converter | new_topology | cfbe1b901583 | screen_failed | S2 -23 % S4 -110 % S6 -86 % | - | - | - | underpower |
| 5 | 1 | Full_Bridge_Charge_Pump | new_topology | 7e393a9ad83d | screen_failed | S2 -845 % S4 -3975 % S6 -1894 % | - | - | - | underpower |
| 6 | 1 | SSHI_Full_Bridge | new_topology | 55d767380a98 | evaluated | S2 691 % S4 1917 % S6 1380 % | c0050 | 0/6 | -4.79 | overvoltage / slow_start / not_settled / ripple |
| 7 | 1 | SSHI_Half_Wave | new_topology | 34190dc06e06 | evaluated | S2 774 % S4 2337 % S6 1557 % | c0075 | 0/6 | -5.39 | overvoltage / not_settled / ripple |
| 8 | 1 | SSHI_Full_Bridge_Clamped | new_topology | 2d9a3547f864 | evaluated | S2 739 % S4 2171 % S6 1102 % | c0124 | 0/6 | -12.89 | underpower / slow_start / not_settled / ripple |
| 9 | 1 | SSHI_Full_Bridge_ZClamp | new_topology | 2d9a3547f864 | duplicate | same as c0124 | - | - | - | - |
| 10 | 1 | SSHI_Full_Bridge_Voltage_Clamp | new_topology | 2d9a3547f864 | duplicate | same as c0124 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 271 | 9879 |
| 2 | 1 | 281 | 9971 |
| 3 | 1 | 286 | 10236 |
| 4 | 1 | 405 | 14666 |
| 5 | 2 | 354 | 13250 |
| 6 | 1 | 210 | 7982 |
| 7 | 1 | 141 | 5198 |
| 8 | 1 | 296 | 11007 |
| 9 | 1 | 201 | 7821 |
| 10 | 1 | 184 | 6803 |
| 11 | 1 | 210 | 8140 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Boost_Rectifier | 48 | -13.71 | -12.10 | c0034 | 0/6 |
| c0050 | SSHI_Full_Bridge | 48 | -4.79 | 30.93 | c0084 | 1/6 |
| c0075 | SSHI_Half_Wave | 48 | -5.39 | 17.96 | c0141 | 0/6 |
| c0124 | SSHI_Full_Bridge_Clamped | 40 | -12.89 | 79.37 | c0162 | 5/6 |

189 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0162**: SSHI_Full_Bridge_Clamped (origin size, topology 2d9a3547f864)

```
S1 S pzp n_ind ctrl=G1
L1 L n_ind pzn 0.000553
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C_out C out 0 2.03e-06
G1 SYNC ton=1.3e-05s phase=0.0151 edges=both
DZ1 D n_z out DZ33
Dc1 D n_z n_c1 DSI
Dc2 D n_c1 n_c2 DSI
Dc3 D n_c2 n_c3 DSI
Dc4 D n_c3 0 DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.1 | 5.11 | 24.6 | 0.273 | 11.8 | 206 | ok | ok | ok | ok | ok |
| S2 | 5.08 | 5.09 | 24.6 | 0.283 | 25.8 | 205 | ok | ok | ok | ok | ok |
| S3 | 5.27 | 5.29 | 44.8 | 0.128 | 2.77 | 430 | ok | ok | ok | ok | ok |
| S4 | 5.01 | 5.01 | 17.2 | 0.422 | 5.33 | 134 | ok | ok | ok | **FAIL** | ok |
| S5 | 5.06 | 5.07 | 25.4 | 0.327 | 7.77 | 170 | ok | ok | ok | ok | ok |
| S6 | 4.77 | 4.78 | 22.9 | 0.282 | 10.3 | 190 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.03 | 5.04 | 19.1 | 0.372 | 7.67 | 152 | ok | ok | ok | ok | ok |
| H2 | 5.11 | 5.12 | 26.1 | 0.244 | 17.4 | 237 | ok | ok | ok | ok | ok |
| H3 | 5.73 | 5.75 | 51.9 | 0.114 | 1.49 | 557 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.45 | 4.46 | 23.8 | - | 13.2 | 174 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0162: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 75 % |
| S4 | 31 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 69 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 44 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | startup | 0.422 | <= 0.4 | -0.05 |
| heldout | H3 | vout_max | 5.75 | <= 5.5 | -0.05 |
| heldout | H3 | ripple | 0.0519 | <= 0.05 | -0.04 |
| heldout | H4 | vout_min | 4.45 | >= 4.5 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4001 s |
| model calls | 12 |
| time in model calls | 2838 s |
| prompt tokens | 56797 |
| completion tokens | 104953 |
| of which reasoning tokens | not reported |
| simulations run | 1401 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23830 s |
| simulation wall time | 3287 s |
| screening simulations | 99 |
| screening wall time | 152 s |
| value sizing wall time | 2819 s |
| designs proposed / invalid / duplicate | 10 / 0 / 2 |
| structures / passed the screen | 8 / 4 |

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
