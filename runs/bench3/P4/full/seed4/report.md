# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/full/seed4`. Stop reason: **search_spec_met**. Selected design: **c0181** (synch_lc_bridge).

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
| 1 | 1 | synch_bridge | new_topology | b8c15461bdb9 | evaluated | S2 194 % S4 137 % S6 131 % | c0001 | 4/6 | 66.29 | slow_start / not_settled / ripple |
| 1 | 2 | fbr_zener | new_topology | ba973e766678 | evaluated | S2 223 % S4 161 % S6 61 % | c0002 | 1/6 | 22.10 | underpower / slow_start / not_settled / ripple |
| 1 | 3 | synch_half_bridge | new_topology | ab07b9ffc8a9 | evaluated | S2 164 % S4 200 % S6 108 % | c0003 | 1/6 | 12.23 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | synch_lc_bridge | new_topology | f5cf98bad746 | evaluated | S2 2988 % S4 1809 % S6 1861 % | c0028 | 1/6 | 20.11 | sim_failed / overvoltage / ripple |
| 3 | 1 | sece_inductor | new_topology | 98c037715e4c | evaluated | S2 462 % S4 453 % S6 287 % | c0061 | 0/6 | 12.44 | slow_start / not_settled / ripple |
| 4 | 1 | pi_filtered_bridge | new_topology | d6348d6e7360 | evaluated | S2 210 % S4 164 % S6 135 % | c0086 | 2/6 | 36.33 | slow_start / not_settled / ripple |
| 5 | 1 | damped_lc_synch_bridge | new_topology | 8f79a5e4f334 | evaluated | S2 2135 % S4 1336 % S6 1319 % | c0127 | 1/6 | 13.06 | sim_failed / overvoltage / ripple |
| 6 | 1 | filtered_synch_bridge | new_topology | d6348d6e7360 | duplicate | same as c0086 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 197 | 7890 |
| 2 | 2 | 137 | 5213 |
| 3 | 1 | 163 | 6292 |
| 4 | 1 | 118 | 4353 |
| 5 | 1 | 226 | 8426 |
| 6 | 1 | 175 | 6529 |
| 7 | 1 | 167 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | synch_bridge | 48 | 66.29 | 68.04 | c0029 | 4/6 |
| c0002 | fbr_zener | 48 | 22.10 | 64.35 | c0093 | 4/6 |
| c0086 | pi_filtered_bridge | 48 | 36.33 | 48.91 | c0124 | 3/6 |
| c0028 | synch_lc_bridge | 32 | 20.11 | 90.61 | c0181 | 6/6 |

184 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0181**: synch_lc_bridge (origin size, topology f5cf98bad746)

```
S1 S pzp n1 ctrl=G1
S4 S pzn 0 ctrl=G1
S2 S pzn n1 ctrl=G2
S3 S pzp 0 ctrl=G2
L1 L n1 out 0.00128
C1 C out 0 4.4e-06
D1 D 0 out DZ33
G1 SYNC ton=1.86e-05s phase=-0.101 edges=pos
G2 SYNC ton=1.48e-05s phase=-0.0716 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.65 | 2.97 | 10.8 | 0.0593 | 21.3 | 24.8 | ok | ok | ok | ok | ok |
| S2 | 2.64 | 2.92 | 13.3 | 0.119 | 10.3 | 13.8 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.45 | 39.8 | 0.032 | 2.46 | 228 | ok | ok | ok | ok | ok |
| S4 | 2.02 | 2.02 | 7.27 | 0.219 | 4.08 | 6.46 | ok | ok | ok | ok | ok |
| S5 | 2.01 | 2.02 | 8.61 | 0.0497 | 27 | 30.4 | ok | ok | ok | ok | ok |
| S6 | 2.61 | 2.91 | 16.8 | 0.0593 | 34 | 38.4 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| H2 | 3.3 | 3.44 | 14.4 | 0.036 | 49.4 | 58 | ok | ok | ok | ok | ok |
| H3 | 3.4 | 3.51 | 97.3 | 0.0296 | 1.16 | 691 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.17 | 2.2 | 11.3 | 0.132 | 9.99 | 12.9 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0181: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 88 % |
| S2 | 81 % |
| S3 | 56 % |
| S4 | 69 % |
| S5 | 88 % |
| S6 | 69 % |
| H1 | 94 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 69 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H1 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H1 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H1 | ripple | not reached | <= 0.05 | -1.00 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | not reached | <= 0.02 | -1.00 |
| heldout | H3 | ripple | 0.0973 | <= 0.05 | -0.95 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1590 s |
| model calls | 8 |
| time in model calls | 1182 s |
| prompt tokens | 47167 |
| completion tokens | 38703 |
| of which reasoning tokens | not reported |
| simulations run | 1359 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 10001 s |
| simulation wall time | 1372 s |
| screening simulations | 87 |
| screening wall time | 58 s |
| value sizing wall time | 1092 s |
| designs proposed / invalid / duplicate | 8 / 0 / 1 |
| structures / passed the screen | 7 / 7 |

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
