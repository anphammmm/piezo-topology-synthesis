# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed6`. Stop reason: **stagnation**. Selected design: **c0050** (Dual_SSHI_FBR).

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
| 1 | 1 | FBR_Zener_Clamp | new_topology | 433624d3651f | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 1 | 2 | SECE_Basic | new_topology | 2c7f143a90f6 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 1 | 3 | SSHI_Simplified | new_topology | c157eb0b2087 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 2 | 1 | Half_Sync_Bridge | new_topology | 46ef5f42975f | screen_failed | S2 96 % S4 -49 % S6 147 % | - | - | - | underpower |
| 3 | 1 | SECE_Boosted_Corrected | new_topology | 2c7f143a90f6 | duplicate | same as SECE_Basic | - | - | - | - |
| 4 | 1 | Parallel_SSHI_FBR_Fixed | new_topology | c364d0f2b6ab | evaluated | S2 254 % S4 984 % S6 521 % | c0001 | 1/6 | 12.59 | slow_start / not_settled / ripple |
| 5 | 1 | Sync_Full_Wave_Rectifier | new_topology | f163a05e185e | screen_failed | S2 79 % S4 -10 % S6 109 % | - | - | - | underpower |
| 6 | 1 | Dual_SSHI_FBR | new_topology | a031c84870c4 | evaluated | S2 249 % S4 951 % S6 511 % | c0050 | 2/6 | 45.17 | slow_start / ripple |
| 7 | 1 | SSHI_CP_Hybrid_Fixed | new_topology | bff2e26222d1 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 8 | 1 | Dual_Synchronous_Boost | new_topology | b12ad9074039 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 9 | 1 | Dual_SSHI_FBR_Filtered | modify_topology | ef57f68d3a8a | evaluated | S2 249 % S4 950 % S6 512 % | c0099 | 2/6 | 45.16 | slow_start / ripple |
| 10 | 1 | Dual_SSHI_PiFilter | new_topology | 4acdd08812d9 | evaluated | S2 249 % S4 951 % S6 511 % | c0108 | 0/6 | 17.16 | slow_start / not_settled / ripple |
| 11 | 1 | Filtered_Parallel_SSHI | new_topology | 7a87dc7c5d58 | evaluated | S2 253 % S4 982 % S6 522 % | c0117 | 0/6 | 22.77 | slow_start / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 251 | 8472 |
| 2 | 1 | 261 | 10654 |
| 3 | 2 | 196 | 7924 |
| 4 | 2 | 220 | 6833 |
| 5 | 1 | 171 | 6935 |
| 6 | 1 | 214 | 8750 |
| 7 | 2 | 232 | 8288 |
| 8 | 1 | 178 | 7234 |
| 9 | 1 | 204 | 8163 |
| 10 | 1 | 180 | 6997 |
| 11 | 1 | 205 | 7144 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Parallel_SSHI_FBR_Fixed | 48 | 12.59 | 23.16 | c0028 | 0/6 |
| c0050 | Dual_SSHI_FBR | 48 | 45.17 | 23.05 | c0094 | 0/6 |
| c0099 | Dual_SSHI_FBR_Filtered | 40 | 45.16 | 20.03 | c0121 | 0/6 |

142 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0050**: Dual_SSHI_FBR (origin llm, topology a031c84870c4)

```
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.0003
S2 S pzn n2 ctrl=G2
L2 L n2 pzp 0.0003
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
G1 SYNC ton=8.6e-06s phase=0 edges=pos
G2 SYNC ton=8.6e-06s phase=0 edges=neg
Cout C out 0 2e-06
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.2 | 0.141 | 34.5 | 119 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 18.5 | 0.159 | 74.8 | 118 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 28.4 | 0.063 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.7 | 0.233 | 11.3 | 70.3 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.2 | 0.177 | 24.2 | 94.4 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.7 | 0.144 | 34.6 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 13.4 | 0.207 | 24.1 | 82.3 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 18.8 | 0.119 | 51.8 | 143 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 29.1 | 0.0577 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 18.6 | 0.217 | 55.9 | 111 | ok | ok | ok | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0050: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 19 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 44 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.159 | <= 0.15 | -0.06 |
| search | S3 | ripple | 0.0284 | <= 0.02 | -0.42 |
| search | S4 | startup | 0.233 | <= 0.15 | -0.56 |
| search | S5 | startup | 0.177 | <= 0.15 | -0.18 |
| heldout | H1 | startup | 0.207 | <= 0.15 | -0.38 |
| heldout | H3 | ripple | 0.0291 | <= 0.02 | -0.46 |
| heldout | H4 | startup | 0.217 | <= 0.15 | -0.45 |
| heldout | H4 | settled | 0.0163 | <= 0.01 | -0.63 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3915 s |
| model calls | 15 |
| time in model calls | 2313 s |
| prompt tokens | 63770 |
| completion tokens | 87394 |
| of which reasoning tokens | not reported |
| simulations run | 1167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18961 s |
| simulation wall time | 2574 s |
| screening simulations | 147 |
| screening wall time | 88 s |
| value sizing wall time | 2254 s |
| designs proposed / invalid / duplicate | 13 / 0 / 1 |
| structures / passed the screen | 12 / 5 |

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
