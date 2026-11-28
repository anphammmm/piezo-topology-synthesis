# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/full/seed2`. Stop reason: **stagnation**. Selected design: **c0228** (SECE_Buffered_Damped).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SSHI_FBR_Clamp | new_topology | 5b7d100d6d4b | screen_failed | S2 -4 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 1 | 2 | SECE_Simplified | new_topology | ad31d87f4030 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 1 | SSHI_FBR_Clamp | new_topology | 40eae91a637a | evaluated | S2 250 % S4 962 % S6 515 % | c0001 | 1/6 | 12.24 | slow_start / not_settled / ripple |
| 3 | 1 | SECE_Shared_L | new_topology | f5cf98bad746 | evaluated | S2 1396 % S4 591 % S6 1812 % | c0042 | 1/6 | 25.03 | overvoltage / ripple |
| 4 | 1 | SSHI_Filtered | new_topology | 797ef4cba6c7 | evaluated | S2 206 % S4 743 % S6 432 % | c0091 | 0/6 | 14.35 | slow_start / not_settled / ripple |
| 4 | 2 | SECE_Diff | new_topology | 4ea7f4da040e | evaluated | S2 344 % S4 126 % S6 371 % | c0092 | 0/6 | 2.49 | sim_failed / slow_start / not_settled / ripple |
| 5 | 1 | SECE_Buffered | new_topology | d6348d6e7360 | screen_failed | S2 100 % S4 -2 % S6 157 % | - | - | - | underpower |
| 6 | 1 | SECE_Damped_Clamp | new_topology | a7a037bd858e | evaluated | S2 1240 % S4 497 % S6 1598 % | c0117 | 3/6 | 46.14 | sim_failed / overvoltage / ripple |
| 7 | 1 | SSHI_FBR_Fixed | new_topology | 729e430ba6b1 | evaluated | S2 250 % S4 962 % S6 515 % | c0150 | 0/6 | -5.24 | underpower / slow_start / not_settled / ripple |
| 8 | 1 | SECE_LC_Filter | new_topology | c7d6a7dd89f1 | evaluated | S2 1360 % S4 579 % S6 1792 % | c0175 | 1/6 | -1.59 | sim_failed / ripple |
| 9 | 1 | SECE_Buffered_Damped | new_topology | c0dfe3f04700 | evaluated | S2 1560 % S4 639 % S6 2012 % | c0184 | 4/6 | 58.48 | sim_failed / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 191 | 7767 |
| 2 | 1 | 212 | 8738 |
| 3 | 1 | 219 | 8791 |
| 4 | 1 | 248 | 9831 |
| 5 | 1 | 159 | 6327 |
| 6 | 1 | 179 | 7196 |
| 7 | 1 | 174 | 6771 |
| 8 | 1 | 152 | 5828 |
| 9 | 1 | 164 | 6415 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_Clamp | 48 | 12.24 | 30.47 | c0033 | 1/6 |
| c0042 | SECE_Shared_L | 48 | 25.03 | 66.24 | c0090 | 4/6 |
| c0091 | SSHI_Filtered | 48 | 14.35 | 19.48 | c0178 | 0/6 |
| c0117 | SECE_Damped_Clamp | 48 | 46.14 | 55.51 | c0146 | 3/6 |
| c0184 | SECE_Buffered_Damped | 48 | 58.48 | 78.56 | c0228 | 5/6 |

249 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

## Selected design

**c0228**: SECE_Buffered_Damped (origin size, topology c0dfe3f04700)

```
S1 S pzp n1 ctrl=G1
S2 S pzn 0 ctrl=G1
S3 S pzn n1 ctrl=G2
S4 S pzp 0 ctrl=G2
L1 L n1 n_filt 0.00237
C1 C n_filt 0 2.25e-06
R1 R n_filt out 44.9
Cout C out 0 2.95e-06
Z1 D 0 out DZ33
Z2 D 0 out DZ33
G1 SYNC ton=2.05e-05s phase=-0.0151 edges=pos
G2 SYNC ton=2.47e-05s phase=-0.0373 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.05 | 3.32 | 9.66 | 0.0597 | 28.2 | 32.4 | ok | ok | ok | ok | ok |
| S2 | 2.96 | 3.22 | 19.5 | 0.0596 | 58.3 | 65.2 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.54 | 154 | 0.0396 | 5.26 | 2e+03 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.86 | 2.05 | 2.7 | 0.0997 | 3.45 | 5.48 | ok | ok | ok | ok | ok |
| S5 | 3.05 | 3.32 | 9.02 | 0.0746 | 19.9 | 23.8 | ok | ok | ok | ok | ok |
| S6 | 2.52 | 2.53 | 8.13 | 0.0796 | 19.2 | 22.7 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| H2 | 3.37 | 3.46 | 33.3 | 0.0458 | 51.5 | 163 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.38 | 3.53 | 164 | 0.0349 | 1.15 | 3.45e+03 | ok | ok | **FAIL** | ok | ok |
| H4 | 3 | 3.26 | 15.1 | 0.0597 | 45 | 50.4 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0228: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 69 % |
| S2 | 38 % |
| S3 | 0 % |
| S4 | 94 % |
| S5 | 62 % |
| S6 | 75 % |
| H1 | 75 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 88 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.154 | <= 0.02 | -6.72 |
| heldout | H1 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H1 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H1 | ripple | not reached | <= 0.02 | -1.00 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | not reached | <= 0.01 | -1.00 |
| heldout | H2 | ripple | 0.0333 | <= 0.02 | -0.67 |
| heldout | H3 | ripple | 0.164 | <= 0.02 | -7.19 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3988 s |
| model calls | 9 |
| time in model calls | 1698 s |
| prompt tokens | 50570 |
| completion tokens | 67664 |
| of which reasoning tokens | not reported |
| simulations run | 1797 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 26489 s |
| simulation wall time | 3566 s |
| screening simulations | 135 |
| screening wall time | 84 s |
| value sizing wall time | 3193 s |
| designs proposed / invalid / duplicate | 11 / 0 / 0 |
| structures / passed the screen | 11 / 8 |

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
