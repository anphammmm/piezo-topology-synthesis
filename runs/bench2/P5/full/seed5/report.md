# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/full/seed5`. Stop reason: **stagnation**. Selected design: **c0022** (SSHI_Bridge_Harvester).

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
| 1 | 1 | Full Synchronous Bridge | new_topology | b8c15461bdb9 | screen_failed | S2 100 % S4 -20 % S6 155 % | - | - | - | underpower |
| 1 | 2 | SSHI-FBR | new_topology | 5dbdf815b760 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 1 | 3 | Clamped-FBR | new_topology | 433624d3651f | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 2 | 1 | Boost Harvester Corrected | new_topology | b6fd75f13a85 | screen_failed | S2 -1 % S4 -17 % S6 -4 % | - | - | - | underpower |
| 2 | 2 | Switching Doubler Corrected | new_topology | 9069a2e12946 | screen_failed | S2 -1 % S4 -16 % S6 -5 % | - | - | - | underpower |
| 3 | 1 | SSHI_Bridge_Harvester | new_topology | 40eae91a637a | evaluated | S2 254 % S4 984 % S6 522 % | c0001 | 1/6 | 34.07 | slow_start / ripple |
| 4 | 1 | SECE_Harvester | new_topology | 5b47f3b8a814 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 5 | 1 | SSHI_Filtered_Bridge | new_topology | 55d1b27ebd06 | evaluated | S2 253 % S4 981 % S6 520 % | c0050 | 0/6 | -0.93 | slow_start / not_settled / ripple |
| 6 | 1 | SSHI_Filtered_Bridge_Optimized | new_topology | 797ef4cba6c7 | evaluated | S2 252 % S4 979 % S6 520 % | c0083 | 0/6 | 20.36 | ripple |
| 7 | 1 | SSHI_Shunt_Filter_Harvester | new_topology | 27f1fb8631b6 | evaluated | S2 253 % S4 980 % S6 520 % | c0108 | 0/6 | -13.56 | underpower / slow_start / not_settled / ripple |
| 8 | 1 | SSHI_PiFilter_Bridge | new_topology | 55d1b27ebd06 | duplicate | same as c0050 | - | - | - | - |
| 9 | 1 | SSHI_PiFilter_Bridge | new_topology | 55d1b27ebd06 | duplicate | same as c0050 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 314 | 10993 |
| 2 | 2 | 256 | 9507 |
| 3 | 1 | 234 | 8735 |
| 4 | 1 | 214 | 8019 |
| 5 | 1 | 168 | 6468 |
| 6 | 1 | 170 | 6316 |
| 7 | 1 | 269 | 9893 |
| 8 | 2 | 172 | 6447 |
| 9 | 1 | 155 | 5685 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_Bridge_Harvester | 48 | 34.07 | 45.18 | c0022 | 2/6 |
| c0050 | SSHI_Filtered_Bridge | 48 | -0.93 | 23.37 | c0093 | 1/6 |
| c0083 | SSHI_Filtered_Bridge_Optimized | 48 | 20.36 | 44.07 | c0133 | 2/6 |
| c0108 | SSHI_Shunt_Filter_Harvester | 24 | -13.56 | 12.82 | c0167 | 0/6 |

173 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0022**: SSHI_Bridge_Harvester (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D 0 pzn DSCH
D3 D pzn out DSCH
D4 D 0 pzp DSCH
L1 L pzp n1 0.000594
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.3e-05s phase=0.0135 edges=both
C1 C out 0 2.05e-06
DZ D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.4 | 0.141 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 18.6 | 0.159 | 74.8 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 28.9 | 0.0633 | 5.27 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.8 | 0.232 | 11.3 | 69.9 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.3 | 0.174 | 24.2 | 94 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 18.3 | 0.143 | 34.7 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 13.5 | 0.204 | 24.1 | 81.8 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.37 | 3.38 | 20 | 0.12 | 51.8 | 141 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 29.6 | 0.0581 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 18.6 | 0.218 | 55.9 | 110 | ok | ok | ok | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0022: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 31 % |
| H1 | 0 % |
| H2 | 44 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.159 | <= 0.15 | -0.06 |
| search | S3 | ripple | 0.0289 | <= 0.02 | -0.44 |
| search | S4 | startup | 0.232 | <= 0.15 | -0.55 |
| search | S5 | startup | 0.174 | <= 0.15 | -0.16 |
| heldout | H1 | startup | 0.204 | <= 0.15 | -0.36 |
| heldout | H3 | ripple | 0.0296 | <= 0.02 | -0.48 |
| heldout | H4 | startup | 0.218 | <= 0.15 | -0.45 |
| heldout | H4 | settled | 0.0183 | <= 0.01 | -0.83 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3812 s |
| model calls | 12 |
| time in model calls | 1952 s |
| prompt tokens | 57653 |
| completion tokens | 72063 |
| of which reasoning tokens | not reported |
| simulations run | 1329 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20572 s |
| simulation wall time | 2868 s |
| screening simulations | 123 |
| screening wall time | 71 s |
| value sizing wall time | 2594 s |
| designs proposed / invalid / duplicate | 12 / 0 / 2 |
| structures / passed the screen | 10 / 4 |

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
