# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/full/seed5`. Stop reason: **search_spec_met**. Selected design: **c0017** (sshi_bridge_fixed).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sync_bridge | new_topology | b8c15461bdb9 | screen_failed | S2 100 % S4 -20 % S6 155 % | - | - | - | underpower |
| 1 | 2 | hybrid_bridge | new_topology | 2978d51fbad1 | screen_failed | S2 -19697 % S4 -131318 % S6 -44623 % | - | - | - | underpower |
| 1 | 3 | zener_fbr | new_topology | 433624d3651f | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_zener | new_topology | 5dbdf815b760 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 3 | 1 | sshi_bridge_fixed | new_topology | c364d0f2b6ab | evaluated | S2 250 % S4 962 % S6 515 % | c0001 | 1/6 | 21.70 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 265 | 9920 |
| 2 | 1 | 201 | 7542 |
| 3 | 1 | 235 | 8543 |
| 4 | 1 | 115 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_bridge_fixed | 16 | 21.70 | 90.54 | c0017 | 6/6 |

18 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0017**: sshi_bridge_fixed (origin size, topology c364d0f2b6ab)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 7.73e-05
G1 SYNC ton=2.86e-06s phase=0.0831 edges=both
C1 C out 0 1.41e-06
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.35 | 3.36 | 30.6 | 0.123 | 34 | 89.5 | ok | ok | ok | ok | ok |
| S2 | 2.87 | 2.89 | 45.5 | 0.148 | 55.1 | 79.3 | ok | ok | ok | ok | ok |
| S3 | 3.39 | 3.41 | 48.1 | 0.0517 | 5.24 | 196 | ok | ok | ok | ok | ok |
| S4 | 3.33 | 3.34 | 14.3 | 0.218 | 11.1 | 48.5 | ok | ok | ok | ok | ok |
| S5 | 3.35 | 3.36 | 30.4 | 0.153 | 23.9 | 71.4 | ok | ok | ok | ok | ok |
| S6 | 3.32 | 3.33 | 27 | 0.134 | 33.4 | 76.9 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.32 | 3.33 | 19 | 0.189 | 23.5 | 58.5 | ok | ok | ok | ok | ok |
| H2 | 3.36 | 3.37 | 32.3 | 0.099 | 51.3 | 115 | ok | ok | ok | ok | ok |
| H3 | 3.38 | 3.4 | 47.7 | 0.0469 | 1.14 | 247 | ok | ok | ok | ok | ok |
| H4 | 2.47 | 2.5 | 54.8 | 0.228 | 30.6 | 65.4 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0017: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 56 % |
| S3 | 81 % |
| S4 | 69 % |
| S5 | 100 % |
| S6 | 94 % |
| H1 | 62 % |
| H2 | 100 % |
| H3 | 88 % |
| H4 | 6 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.0548 | <= 0.05 | -0.10 |
| heldout | H4 | settled | 0.0304 | <= 0.02 | -0.52 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1070 s |
| model calls | 5 |
| time in model calls | 816 s |
| prompt tokens | 12844 |
| completion tokens | 26005 |
| of which reasoning tokens | not reported |
| simulations run | 339 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 2676 s |
| simulation wall time | 368 s |
| screening simulations | 63 |
| screening wall time | 35 s |
| value sizing wall time | 115 s |
| designs proposed / invalid / duplicate | 5 / 0 / 0 |
| structures / passed the screen | 5 / 1 |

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
