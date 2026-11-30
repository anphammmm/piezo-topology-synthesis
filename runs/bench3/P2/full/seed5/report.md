# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed5`. Stop reason: **round_budget**. Selected design: **c0158** (SSHI_FBR_DoubleLC_Clamped).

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
| 1 | 1 | SSHI_FBR | new_topology | d41ac6702961 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 1 | 2 | Delon_Doubler | new_topology | f38e4a5c5b70 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 1 | 3 | Sync_Pump |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | SSHI_FBR_Clamp | new_topology | 72da6c6f83fb | screen_failed | S2 -38 % S4 -176 % S6 -152 % | - | - | - | underpower |
| 3 | 1 | SSHI_FBR_Corrected | new_topology | 6e6749432f4c | evaluated | S2 794 % S4 2404 % S6 1608 % | c0001 | 0/6 | -5.97 | overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | SSHI_FBR_Regulated | new_topology | da0edc41bbc6 | screen_failed | S2 -5056 % S4 -24090 % S6 -11615 % | - | - | - | underpower |
| 5 | 1 | SSHI_Delon_Doubler | new_topology | b32491ea0a40 | screen_failed | S2 -56 % S4 -262 % S6 -122 % | - | - | - | underpower |
| 6 | 1 | SSHI_FBR_PrecisionClamp | new_topology | e0d736e2b46f | evaluated | S2 435 % S4 715 % S6 745 % | c0050 | 0/6 | -1.41 | overvoltage / not_settled / ripple |
| 7 | 1 | SSHI_FBR_Clamped | new_topology | 2408d9f4905e | evaluated | S2 597 % S4 1723 % S6 795 % | c0075 | 1/6 | 33.90 | ripple |
| 8 | 1 | SSHI_FBR_LC_Filter | modify_topology | 54e5ac0e7f06 | evaluated | S2 596 % S4 1719 % S6 798 % | c0100 | 1/6 | 33.90 | ripple |
| 9 | 1 | SSHI_FBR_LC_Clamped | new_topology | 54e5ac0e7f06 | duplicate | same as c0100 | - | - | - | - |
| 10 | 1 | SSHI_FBR_PiFilter_Clamped | new_topology | 4e6ffabc284a | evaluated | S2 740 % S4 2173 % S6 1103 % | c0133 | 5/6 | 79.12 | slow_start |
| 11 | 1 | SSHI_FBR_DoubleLC_Clamped | new_topology | 92359196f892 | evaluated | S2 739 % S4 2170 % S6 1097 % | c0158 | 5/6 | 79.40 | slow_start |
| 12 | 1 | SSHI_FBR_DoubleLC_LowerClamp | modify_topology | 6c395f669c29 | screen_failed | S2 533 % S4 1206 % S6 -683 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 289 | 10073 |
| 2 | 1 | 281 | 10842 |
| 3 | 1 | 331 | 10544 |
| 4 | 1 | 288 | 10892 |
| 5 | 1 | 289 | 8719 |
| 6 | 1 | 314 | 10315 |
| 7 | 1 | 169 | 6187 |
| 8 | 1 | 210 | 8028 |
| 9 | 1 | 158 | 5688 |
| 10 | 1 | 220 | 8146 |
| 11 | 1 | 178 | 6270 |
| 12 | 1 | 199 | 7725 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_Corrected | 48 | -5.97 | 52.22 | c0021 | 3/6 |
| c0050 | SSHI_FBR_PrecisionClamp | 24 | -1.41 | 17.98 | c0066 | 1/6 |
| c0075 | SSHI_FBR_Clamped | 48 | 33.90 | 79.03 | c0110 | 5/6 |
| c0100 | SSHI_FBR_LC_Filter | 8 | 33.90 | 78.48 | c0128 | 5/6 |
| c0133 | SSHI_FBR_PiFilter_Clamped | 24 | 79.12 | 79.30 | c0148 | 5/6 |
| c0158 | SSHI_FBR_DoubleLC_Clamped | 16 | 79.40 | 78.96 | c0170 | 5/6 |

175 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0158**: SSHI_FBR_DoubleLC_Clamped (origin llm, topology 92359196f892)

```
L1 L pzp n1 0.0007
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.3e-05s phase=0.03 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Lfilt1 L n_rect n_mid 0.001
Cmid C n_mid 0 1e-06
Lfilt2 L n_mid out 0.001
Cout C out 0 1e-06
Dc1 D out nc1 DSI
Dc2 D nc1 nc2 DSI
Dc3 D nc2 nc3 DSI
Dc4 D nc3 nc4 DSI
Dz1 D 0 nc4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.11 | 5.12 | 23.5 | 0.267 | 11.8 | 205 | ok | ok | ok | ok | ok |
| S2 | 5.09 | 5.1 | 23.5 | 0.277 | 25.9 | 204 | ok | ok | ok | ok | ok |
| S3 | 5.27 | 5.29 | 44.4 | 0.127 | 2.78 | 425 | ok | ok | ok | ok | ok |
| S4 | 5.02 | 5.02 | 16.3 | 0.407 | 5.36 | 133 | ok | ok | ok | **FAIL** | ok |
| S5 | 5.07 | 5.08 | 24.4 | 0.321 | 7.79 | 169 | ok | ok | ok | ok | ok |
| S6 | 4.76 | 4.77 | 25.2 | 0.287 | 10.3 | 186 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.04 | 5.05 | 18.1 | 0.362 | 7.7 | 151 | ok | ok | ok | ok | ok |
| H2 | 5.13 | 5.14 | 23.5 | 0.231 | 17.6 | 240 | ok | ok | ok | ok | ok |
| H3 | 5.73 | 5.75 | 51.6 | 0.113 | 1.49 | 551 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.45 | 4.47 | 23 | - | 13.2 | 172 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0158: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 94 % |
| S2 | 94 % |
| S3 | 75 % |
| S4 | 38 % |
| S5 | 94 % |
| S6 | 100 % |
| H1 | 81 % |
| H2 | 88 % |
| H3 | 0 % |
| H4 | 19 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | startup | 0.407 | <= 0.4 | -0.02 |
| heldout | H3 | vout_max | 5.75 | <= 5.5 | -0.05 |
| heldout | H3 | ripple | 0.0516 | <= 0.05 | -0.03 |
| heldout | H4 | vout_min | 4.45 | >= 4.5 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4612 s |
| model calls | 12 |
| time in model calls | 2927 s |
| prompt tokens | 56880 |
| completion tokens | 103429 |
| of which reasoning tokens | not reported |
| simulations run | 1365 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23527 s |
| simulation wall time | 3163 s |
| screening simulations | 147 |
| screening wall time | 111 s |
| value sizing wall time | 2285 s |
| designs proposed / invalid / duplicate | 14 / 1 / 1 |
| structures / passed the screen | 12 / 6 |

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
