# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/hinted/seed10`. Stop reason: **search_spec_met**. Selected design: **c0161** (Full_Bridge_SSHI_Filtered).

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
| 1 | 1 | SSHI_Bridge | new_topology | 40eae91a637a | evaluated | S2 551 % S4 770 % S6 239 % | c0001 | 0/6 | -11.45 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | Active_Bridge | new_topology | b8c15461bdb9 | evaluated | S2 220 % S4 176 % S6 141 % | c0002 | 0/6 | -14.13 | underpower / ripple |
| 1 | 3 | Boost_Inductor | new_topology | 00214d0abd2f | screen_failed | S2 -243 % S4 -358 % S6 -132 % | - | - | - | underpower |
| 2 | 1 | SSHI_Full_Bridge | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 2 | 2 | Half_Bridge_SSHI | new_topology | 18bc7b42d3b3 | evaluated | S2 1034 % S4 1400 % S6 532 % | c0051 | 1/6 | 16.51 | underpower / not_settled / ripple |
| 3 | 1 | Dual_Boost_SSHI | new_topology | fe394ea6c894 | screen_failed | S2 -36 % S4 -53 % S6 -11 % | - | - | - | underpower |
| 4 | 1 | Half_Bridge_SSHI_Filtered | new_topology | 234791fc90f0 | evaluated | S2 1280 % S4 1504 % S6 636 % | c0140 | 0/6 | 9.71 | sim_failed / not_settled / ripple |
| 4 | 2 | Full_Bridge_SSHI_Filtered | new_topology | 797ef4cba6c7 | evaluated | S2 561 % S4 793 % S6 245 % | c0141 | 5/6 | 78.83 | not_settled |
| 4 | 3 | Full_Bridge_SSHI_Basic | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 5 | 1 | Symmetric_SSHI_Filtered | new_topology | 193edbe668fe | evaluated | S2 479 % S4 585 % S6 204 % | c0150 | 3/6 | 48.43 | not_settled / ripple |
| 6 | 1 | Symmetric_SSHI_PiFiltered | new_topology | 120966943500 | evaluated | S2 538 % S4 724 % S6 237 % | c0159 | 3/6 | 46.05 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 169 | 6808 |
| 2 | 1 | 241 | 9269 |
| 3 | 1 | 180 | 6970 |
| 4 | 1 | 264 | 8363 |
| 5 | 1 | 210 | 7994 |
| 6 | 1 | 256 | 9674 |
| 7 | 1 | 148 | 5742 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_Bridge | 48 | -11.45 | 50.21 | c0035 | 3/6 |
| c0051 | Half_Bridge_SSHI | 48 | 16.51 | 63.17 | c0084 | 4/6 |
| c0002 | Active_Bridge | 40 | -14.13 | 34.63 | c0120 | 2/6 |
| c0141 | Full_Bridge_SSHI_Filtered | 24 | 78.83 | 90.60 | c0161 | 6/6 |

168 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0161**: Full_Bridge_SSHI_Filtered (origin size, topology 797ef4cba6c7)

```
L1 L pzp n1 0.000901
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.47e-05s phase=-0.0326 edges=both
D1 D pzp n_filt DSCH
D2 D pzn n_filt DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_filt out 0.000666
Cout C out 0 1.8e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 20.9 | 0.124 | 34.5 | 116 | ok | ok | ok | ok | ok |
| S2 | 3.36 | 3.37 | 20.9 | 0.256 | 16.6 | 57.3 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.41 | 22.3 | 0.0572 | 2.46 | 235 | ok | ok | ok | ok | ok |
| S4 | 3.36 | 3.37 | 23.5 | 0.256 | 11.3 | 56.8 | ok | ok | ok | ok | ok |
| S5 | 3.39 | 3.4 | 24 | 0.0638 | 76.5 | 234 | ok | ok | ok | ok | ok |
| S6 | 3.34 | 3.35 | 21.2 | 0.194 | 55.9 | 108 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.38 | 21.8 | 0.169 | 24.1 | 86.6 | ok | ok | ok | ok | ok |
| H2 | 3.39 | 3.39 | 21.8 | 0.082 | 52.1 | 176 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 24.6 | 0.053 | 1.15 | 295 | ok | ok | ok | ok | ok |
| H4 | 3.35 | 3.36 | 23.1 | 0.263 | 23.9 | 65.5 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0161: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 88 % |
| S2 | 75 % |
| S3 | 44 % |
| S4 | 88 % |
| S5 | 69 % |
| S6 | 50 % |
| H1 | 100 % |
| H2 | 69 % |
| H3 | 38 % |
| H4 | 31 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2875 s |
| model calls | 7 |
| time in model calls | 1467 s |
| prompt tokens | 41061 |
| completion tokens | 54820 |
| of which reasoning tokens | not reported |
| simulations run | 1287 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18818 s |
| simulation wall time | 2706 s |
| screening simulations | 111 |
| screening wall time | 93 s |
| value sizing wall time | 1544 s |
| designs proposed / invalid / duplicate | 11 / 0 / 2 |
| structures / passed the screen | 9 / 7 |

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
