# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/hinted/seed3`. Stop reason: **search_spec_met**. Selected design: **c0141** (sshi_fbr_lc_filter).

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
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sshi_fbr_zener | new_topology | 40eae91a637a | evaluated | S2 562 % S4 791 % S6 245 % | c0001 | 2/6 | 31.90 | slow_start / not_settled / ripple |
| 1 | 2 | boost_conv |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 1 | 3 | fbr_zener | new_topology | ba973e766678 | evaluated | S2 223 % S4 161 % S6 61 % | c0002 | 2/6 | 37.89 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | half_bridge_sshi | new_topology | 1d3b70da2658 | evaluated | S2 673 % S4 936 % S6 343 % | c0051 | 0/6 | 22.61 | ripple |
| 3 | 1 | sshi_half_rect | new_topology | e47cc4f2ca41 | evaluated | S2 673 % S4 936 % S6 318 % | c0100 | 3/6 | 45.87 | slow_start / not_settled / ripple |
| 4 | 1 | sshi_fbr_lc_filter | new_topology | 797ef4cba6c7 | evaluated | S2 554 % S4 784 % S6 241 % | c0141 | 6/6 | 90.55 | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 188 | 6612 |
| 2 | 1 | 232 | 8261 |
| 3 | 1 | 275 | 9886 |
| 4 | 1 | 212 | 7529 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | fbr_zener | 48 | 37.89 | 64.34 | c0034 | 4/6 |
| c0001 | sshi_fbr_zener | 48 | 31.90 | 68.10 | c0083 | 4/6 |
| c0100 | sshi_half_rect | 40 | 45.87 | 78.19 | c0125 | 5/6 |

142 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0141**: sshi_fbr_lc_filter (origin llm, topology 797ef4cba6c7)

```
L1 L pzp n1 0.0001
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.97e-06s phase=0 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_rect out 0.01
C2 C out 0 1e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.39 | 35.3 | 0.0686 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.37 | 35.3 | 0.143 | 16.6 | 58.3 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 35 | 0.0317 | 2.46 | 238 | ok | ok | ok | ok | ok |
| S4 | 3.36 | 3.37 | 37.7 | 0.143 | 11.3 | 57.8 | ok | ok | ok | ok | ok |
| S5 | 3.39 | 3.4 | 39.6 | 0.0358 | 76.5 | 238 | ok | ok | ok | ok | ok |
| S6 | 3.34 | 3.36 | 37.8 | 0.107 | 55.8 | 110 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.38 | 36 | 0.0926 | 24.1 | 88.1 | ok | ok | ok | ok | ok |
| H2 | 3.38 | 3.4 | 37.2 | 0.0454 | 52 | 178 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 35.9 | 0.0291 | 1.15 | 298 | ok | ok | ok | ok | ok |
| H4 | 3.35 | 3.37 | 39.4 | 0.145 | 23.9 | 66.7 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0141: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **100 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 100 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1564 s |
| model calls | 4 |
| time in model calls | 908 s |
| prompt tokens | 20293 |
| completion tokens | 32288 |
| of which reasoning tokens | not reported |
| simulations run | 1083 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 10230 s |
| simulation wall time | 1376 s |
| screening simulations | 63 |
| screening wall time | 38 s |
| value sizing wall time | 814 s |
| designs proposed / invalid / duplicate | 6 / 1 / 0 |
| structures / passed the screen | 5 / 5 |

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
