# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/full/seed1`. Stop reason: **stagnation**. Selected design: **c0027** (SSHI_Bridge).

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
| 1 | 1 | SSHI_Bridge | new_topology | f62104c5fd6f | evaluated | S2 725 % S4 2081 % S6 1455 % | c0001 | 0/6 | -5.23 | overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | SSHI_Pos_DSI | modify_topology | 8a3fb99a578a | screen_failed | S2 235 % S4 -40 % S6 328 % | - | - | - | underpower |
| 2 | 2 | Greinacher_Doubler | new_topology | 9a5b503d29c7 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 3 | 1 | SSHI_Bridge_Clamped | modify_topology | e233532533c2 | screen_failed | S2 517 % S4 1112 % S6 -721 % | - | - | - | underpower |
| 4 | 1 | SSHI_Bridge_ZenerShunt | new_topology | dc26a2e37433 | evaluated | S2 737 % S4 2134 % S6 1484 % | c0050 | 0/6 | -3.67 | overvoltage / not_settled / ripple |
| 5 | 1 | SSHI_Bridge_SwitchedShunt | new_topology | fe75d123731a | evaluated | S2 671 % S4 1827 % S6 1340 % | c0083 | 0/6 | -7.46 | underpower / overvoltage / slow_start / not_settled / ripple |
| 6 | 1 | SSHI_Bridge_DoubleZener | new_topology | 264ff183a2a0 | evaluated | S2 763 % S4 2259 % S6 1543 % | c0116 | 0/6 | 11.95 | overvoltage / ripple |
| 7 | 1 | SSHI_Bridge_SwitchedZenerShunt | new_topology | 9b71c1247415 | evaluated | S2 752 % S4 2205 % S6 1515 % | c0157 | 0/6 | -1.65 | overvoltage / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 209 | 7553 |
| 2 | 1 | 216 | 7682 |
| 3 | 1 | 142 | 4909 |
| 4 | 1 | 242 | 8922 |
| 5 | 1 | 186 | 6722 |
| 6 | 1 | 192 | 7073 |
| 7 | 1 | 236 | 8163 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_Bridge | 48 | -5.23 | 43.44 | c0027 | 2/6 |
| c0050 | SSHI_Bridge_ZenerShunt | 48 | -3.67 | 43.21 | c0089 | 2/6 |
| c0083 | SSHI_Bridge_SwitchedShunt | 48 | -7.46 | 30.10 | c0136 | 1/6 |
| c0116 | SSHI_Bridge_DoubleZener | 48 | 11.95 | 37.76 | c0167 | 2/6 |
| c0157 | SSHI_Bridge_SwitchedZenerShunt | 48 | -1.65 | 39.05 | c0244 | 2/6 |

246 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0027**: SSHI_Bridge (origin size, topology f62104c5fd6f)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n_l ctrl=G1
L1 L n_l pzn 6.31e-05
G1 SYNC ton=2.04e-06s phase=-0.0151 edges=both
C1 C out 0 4.1e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 7.04 | 7.06 | 38.1 | 0.0848 | 22.5 | 163 | ok | **FAIL** | ok | ok | ok |
| S2 | 6.35 | 6.38 | 62.4 | 0.0936 | 40.4 | 158 | ok | **FAIL** | **FAIL** | ok | ok |
| S3 | 15.5 | 15.5 | 26.8 | 0.0323 | 24.1 | 663 | ok | **FAIL** | ok | ok | ok |
| S4 | 4.82 | 4.82 | 17.4 | 0.234 | 4.93 | 73.3 | ok | ok | ok | ok | ok |
| S5 | 7.43 | 7.45 | 40.8 | 0.0988 | 16.7 | 142 | ok | **FAIL** | ok | ok | ok |
| S6 | 5.07 | 5.09 | 41.4 | 0.134 | 11.7 | 105 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.36 | 5.37 | 23.1 | 0.159 | 8.71 | 92.5 | ok | ok | ok | ok | ok |
| H2 | 8.95 | 8.97 | 52.9 | 0.0647 | 53.4 | 273 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 18.3 | 18.3 | 19.7 | 0.0277 | 15.1 | 907 | ok | **FAIL** | ok | ok | ok |
| H4 | 5.34 | 5.38 | 96.9 | 0.144 | 19 | 144 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0027: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 62 % |
| S5 | 0 % |
| S6 | 81 % |
| H1 | 62 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 7.06 | <= 5.5 | -0.28 |
| search | S2 | vout_max | 6.38 | <= 5.5 | -0.16 |
| search | S2 | ripple | 0.0624 | <= 0.05 | -0.25 |
| search | S3 | vout_max | 15.5 | <= 5.5 | -1.82 |
| search | S5 | vout_max | 7.45 | <= 5.5 | -0.35 |
| heldout | H2 | vout_max | 8.97 | <= 5.5 | -0.63 |
| heldout | H2 | ripple | 0.0529 | <= 0.05 | -0.06 |
| heldout | H3 | vout_max | 18.3 | <= 5.5 | -2.32 |
| heldout | H4 | ripple | 0.0969 | <= 0.05 | -0.94 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2394 s |
| model calls | 7 |
| time in model calls | 1423 s |
| prompt tokens | 33343 |
| completion tokens | 51024 |
| of which reasoning tokens | not reported |
| simulations run | 1743 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13681 s |
| simulation wall time | 1846 s |
| screening simulations | 99 |
| screening wall time | 46 s |
| value sizing wall time | 1580 s |
| designs proposed / invalid / duplicate | 8 / 0 / 0 |
| structures / passed the screen | 8 / 5 |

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
