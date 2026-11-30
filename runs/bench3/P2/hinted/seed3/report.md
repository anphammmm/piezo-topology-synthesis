# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed3`. Stop reason: **stagnation**. Selected design: **c0124** (SSHI-FBR-ZClamp).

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
| 1 | 1 | SSHI-FBR | new_topology | f62104c5fd6f | evaluated | S2 790 % S4 2383 % S6 1597 % | c0001 | 0/6 | -5.92 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | SECE-Boost |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 1 | 3 | SSHI-SynRect | new_topology | 2353f48bfa99 | screen_failed | S2 -23 % S4 -107 % S6 -50 % | - | - | - | underpower |
| 2 | 1 | SSHI-PiezoClamp | new_topology | 39f2c20c6374 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 2 | 2 | Greinacher-Doubler | new_topology | 62c8d07ce1b3 | screen_failed | S2 13 % S4 38 % S6 10 % | - | - | - | underpower |
| 2 | 3 | SECE-Boost-Fixed | new_topology | 37118974e431 | screen_failed | S2 -5 % S4 -48 % S6 -9 % | - | - | - | underpower |
| 3 | 1 | SSHI-FBR-Clamp | new_topology | 94aeba838989 | screen_failed | S2 548 % S4 1255 % S6 -657 % | - | - | - | underpower |
| 4 | 1 | SSHI-FBR-ZClamp-5.2 | new_topology | fbbe275b7195 | screen_failed | S2 -2026 % S4 -10756 % S6 -21888 % | - | - | - | underpower |
| 5 | 1 | SSHI-Doubler-Clamp | new_topology | 3b8a33e44a16 | screen_failed | S2 -249873 % S4 -1174405 % S6 -678193 % | - | - | - | underpower |
| 6 | 1 | SSHI-FullDoubler-Clamp | new_topology | 02391faafee3 | screen_failed | S2 -534390 % S4 -2511635 % S6 -1200684 % | - | - | - | underpower |
| 7 | 1 | SSHI-FBR-Bleed | new_topology | 55d767380a98 | evaluated | S2 691 % S4 1917 % S6 1380 % | c0050 | 0/6 | -4.90 | overvoltage / not_settled / ripple |
| 8 | 1 | SSHI-FBR-ZClamp | new_topology | 264ff183a2a0 | evaluated | S2 539 % S4 1599 % S6 1060 % | c0091 | 0/6 | -9.97 | underpower / overvoltage / slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 263 | 9951 |
| 2 | 1 | 210 | 8467 |
| 3 | 1 | 132 | 5287 |
| 4 | 1 | 247 | 9736 |
| 5 | 1 | 251 | 9850 |
| 6 | 1 | 166 | 6188 |
| 7 | 1 | 287 | 10717 |
| 8 | 1 | 251 | 8810 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI-FBR | 48 | -5.92 | 36.22 | c0035 | 2/6 |
| c0050 | SSHI-FBR-Bleed | 48 | -4.90 | 25.82 | c0090 | 1/6 |
| c0091 | SSHI-FBR-ZClamp | 48 | -9.97 | 37.68 | c0124 | 2/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0124**: SSHI-FBR-ZClamp (origin size, topology 264ff183a2a0)

```
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.0028
G1 SYNC ton=1.18e-05s phase=0.142 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
D5 D n2 out DZ33
D6 D 0 n2 DZ33
Cout C out 0 3.88e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.79 | 4.8 | 27.5 | 0.175 | 10.4 | 45.8 | ok | ok | ok | ok | ok |
| S2 | 4.4 | 4.42 | 46.5 | - | 19.3 | 49 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 6.74 | 6.81 | 130 | 0.0382 | 4.55 | 210 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 3.23 | 3.23 | 12.7 | - | 2.22 | 19.7 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.04 | 5.05 | 27.2 | 0.18 | 7.7 | 39.5 | ok | ok | ok | ok | ok |
| S6 | 3.69 | 3.71 | 34.7 | - | 6.19 | 33.2 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.61 | 3.62 | 16.7 | - | 3.95 | 25.3 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.72 | 5.74 | 35.7 | 0.103 | 21.8 | 74.8 | ok | **FAIL** | ok | ok | ok |
| H3 | 6.73 | 6.8 | 134 | 0.033 | 2.06 | 279 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 3.53 | 3.56 | 90.6 | - | 8.29 | 52.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0124: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 81 % |
| S2 | 6 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 100 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 38 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | vout_min | 4.4 | >= 4.5 | -0.02 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 6.81 | <= 5.5 | -0.24 |
| search | S3 | ripple | 0.13 | <= 0.05 | -1.61 |
| search | S4 | vout_min | 3.23 | >= 4.5 | -0.28 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 3.69 | >= 4.5 | -0.18 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.61 | >= 4.5 | -0.20 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.74 | <= 5.5 | -0.04 |
| heldout | H3 | vout_max | 6.8 | <= 5.5 | -0.24 |
| heldout | H3 | ripple | 0.134 | <= 0.05 | -1.67 |
| heldout | H4 | vout_min | 3.53 | >= 4.5 | -0.22 |
| heldout | H4 | ripple | 0.0906 | <= 0.05 | -0.81 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2525 s |
| model calls | 8 |
| time in model calls | 1806 s |
| prompt tokens | 32050 |
| completion tokens | 69006 |
| of which reasoning tokens | not reported |
| simulations run | 1191 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 9569 s |
| simulation wall time | 1288 s |
| screening simulations | 135 |
| screening wall time | 77 s |
| value sizing wall time | 978 s |
| designs proposed / invalid / duplicate | 12 / 1 / 0 |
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
