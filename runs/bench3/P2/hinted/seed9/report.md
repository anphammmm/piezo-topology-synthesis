# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed9`. Stop reason: **stagnation**. Selected design: **c0117** (sshi_rect_shunt).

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
| 1 | 1 | dual_sece_boost | new_topology | 32724c3839fd | screen_failed |  | - | - | - | sim_failed |
| 2 | 1 | sshi_rect | new_topology | f62104c5fd6f | evaluated | S2 794 % S4 2404 % S6 1608 % | c0001 | 0/6 | -5.97 | overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | sshi_lc_shunt | new_topology | 6a4a23db506b | evaluated | S2 627 % S4 1617 % S6 1244 % | c0034 | 0/6 | -7.55 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | sshi_zener_clamp | new_topology | 6f25437323ed | screen_failed | S2 -151 % S4 -1887 % S6 -492 % | - | - | - | underpower |
| 5 | 1 | sshi_zener_piezo | new_topology | 39f2c20c6374 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 6 | 1 | sshi_zener_shunt | modify_topology | dc26a2e37433 | evaluated | S2 672 % S4 1978 % S6 1345 % | c0075 | 0/6 | -8.29 | underpower / overvoltage / slow_start / not_settled / ripple |
| 7 | 1 | sshi_rect_shunt | new_topology | 55d767380a98 | evaluated | S2 608 % S4 1676 % S6 1204 % | c0084 | 0/6 | -3.67 | overvoltage / not_settled / ripple |
| 8 | 1 | sshi_zener_shunt | new_topology | dc26a2e37433 | duplicate | same as c0075 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 282 | 11497 |
| 2 | 1 | 210 | 8310 |
| 3 | 1 | 159 | 6248 |
| 4 | 1 | 201 | 7946 |
| 5 | 1 | 175 | 7011 |
| 6 | 1 | 163 | 6418 |
| 7 | 1 | 167 | 6541 |
| 8 | 1 | 141 | 5539 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_rect | 48 | -5.97 | 43.38 | c0030 | 2/6 |
| c0034 | sshi_lc_shunt | 48 | -7.55 | 12.05 | c0071 | 0/6 |
| c0084 | sshi_rect_shunt | 48 | -3.67 | 52.18 | c0117 | 3/6 |

149 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0117**: sshi_rect_shunt (origin size, topology 55d767380a98)

```
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.00204
G1 SYNC ton=3.53e-05s phase=0.137 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 6.4e-07
R_shunt R out 0 3.28e+06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.58 | 4.59 | 25.8 | 0.385 | 9.54 | 50.2 | ok | ok | ok | ok | ok |
| S2 | 4.23 | 4.24 | 34.8 | - | 17.9 | 52.5 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 9.97 | 9.99 | 36.1 | 0.0632 | 9.94 | 190 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.08 | 3.09 | 14.5 | - | 2.02 | 21.9 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 4.77 | 4.78 | 34.1 | 0.349 | 6.89 | 44 | ok | ok | ok | ok | ok |
| S6 | 4.91 | 4.93 | 38.8 | 0.289 | 11 | 74.5 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.45 | 3.46 | 17.5 | - | 3.61 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 4.37 | 4.38 | 23.6 | - | 12.7 | 41.4 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 11.6 | 11.6 | 38.3 | 0.0533 | 6.14 | 256 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.39 | 3.42 | 59.8 | - | 7.67 | 54.5 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0117: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 25 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 44 % |
| S6 | 44 % |
| H1 | 0 % |
| H2 | 62 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | vout_min | 4.23 | >= 4.5 | -0.06 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 9.99 | <= 5.5 | -0.82 |
| search | S4 | vout_min | 3.08 | >= 4.5 | -0.31 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.45 | >= 4.5 | -0.23 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 4.37 | >= 4.5 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 11.6 | <= 5.5 | -1.12 |
| heldout | H4 | vout_min | 3.39 | >= 4.5 | -0.25 |
| heldout | H4 | ripple | 0.0598 | <= 0.05 | -0.20 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3024 s |
| model calls | 8 |
| time in model calls | 1497 s |
| prompt tokens | 37294 |
| completion tokens | 59510 |
| of which reasoning tokens | not reported |
| simulations run | 1149 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18190 s |
| simulation wall time | 2531 s |
| screening simulations | 87 |
| screening wall time | 51 s |
| value sizing wall time | 2272 s |
| designs proposed / invalid / duplicate | 8 / 0 / 1 |
| structures / passed the screen | 7 / 4 |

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
