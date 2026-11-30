# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed7`. Stop reason: **round_budget**. Selected design: **c0164** (SSHI_FBR_Filtered_Clamped).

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
| 1 | 1 | SSHI_FullBridge | new_topology | 6e6749432f4c | evaluated | S2 780 % S4 2337 % S6 1572 % | c0001 | 0/6 | -5.82 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | SECE_ChargePump |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 1 | 3 | SSHI_HalfBridge | new_topology | 465cda203ef8 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 2 | 1 | SSHI_LC_Filter | new_topology | d48eb8a0ad71 | evaluated | S2 780 % S4 2335 % S6 1571 % | c0034 | 0/6 | -13.89 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | SSHI_FullBridge_Clamped | modify_topology | 6924fee751cd | screen_failed | S2 -308834 % S4 -1451731 % S6 -757923 % | - | - | - | underpower |
| 4 | 1 | SSHI_HalfBridge_Clamped | new_topology | f28dbc0c4ffc | screen_failed | S2 -184884 % S4 -869284 % S6 -501381 % | - | - | - | underpower |
| 5 | 1 | SSHI_FullBridge_Clamped | modify_topology | bc0336d28458 | screen_failed | S2 -184885 % S4 -869287 % S6 -501366 % | - | - | - | underpower |
| 6 | 1 | SSHI_FBR_Clamped | new_topology | 2408d9f4905e | evaluated | S2 737 % S4 2162 % S6 1097 % | c0091 | 0/6 | 18.94 | ripple |
| 6 | 2 | SSHI_HBR_Clamped | new_topology | ed5c1f073d22 | screen_failed | S2 179 % S4 832 % S6 10 % | - | - | - | underpower |
| 7 | 1 | SSHI_LC_Clamped | new_topology | 042a4f0c29dd | screen_failed | S2 -308844 % S4 -1451763 % S6 -757946 % | - | - | - | underpower |
| 8 | 1 | SSHI_FullBridge_Clamped_DSI | modify_topology | 63733584b22a | evaluated | S2 738 % S4 2163 % S6 1116 % | c0132 | 1/6 | 11.50 | underpower / slow_start / not_settled / ripple |
| 9 | 1 | SSHI_FBR_Filtered_Clamped | new_topology | 54e5ac0e7f06 | evaluated | S2 731 % S4 2113 % S6 1076 % | c0157 | 5/6 | 79.05 | ripple |
| 10 | 1 | SSHI_FBR_PiFilter_Clamped | new_topology | 4e6ffabc284a | evaluated | S2 732 % S4 2114 % S6 1074 % | c0166 | 1/6 | 27.58 | slow_start / not_settled / ripple |
| 11 | 1 | SSHI_Doubler_Clamped | new_topology | 26daa52777c5 | evaluated | S2 819 % S4 2463 % S6 1172 % | c0175 | 0/6 | 1.13 | underpower / ripple |
| 12 | 1 | SSHI_FBR_PiFilter_Clamped | new_topology | 2b7c0e151456 | evaluated | S2 744 % S4 2246 % S6 1137 % | c0184 | 2/6 | 35.49 | underpower / slow_start / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 200 | 7799 |
| 2 | 1 | 182 | 7085 |
| 3 | 1 | 182 | 7055 |
| 4 | 1 | 171 | 6725 |
| 5 | 1 | 153 | 6291 |
| 6 | 1 | 226 | 8926 |
| 7 | 1 | 154 | 6092 |
| 8 | 1 | 188 | 7622 |
| 9 | 1 | 148 | 5943 |
| 10 | 1 | 116 | 4702 |
| 11 | 1 | 266 | 10604 |
| 12 | 1 | 207 | 8310 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FullBridge | 48 | -5.82 | 43.11 | c0049 | 2/6 |
| c0034 | SSHI_LC_Filter | 48 | -13.89 | 32.04 | c0086 | 1/6 |
| c0091 | SSHI_FBR_Clamped | 48 | 18.94 | 78.88 | c0117 | 5/6 |
| c0132 | SSHI_FullBridge_Clamped_DSI | 8 | 11.50 | 13.72 | c0152 | 1/6 |
| c0157 | SSHI_FBR_Filtered_Clamped | 40 | 79.05 | 79.10 | c0164 | 5/6 |

201 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

## Selected design

**c0164**: SSHI_FBR_Filtered_Clamped (origin size, topology 54e5ac0e7f06)

```
L1 L pzp n1 0.00324
S1 S n1 pzn ctrl=G1
G1 SYNC ton=8.53e-05s phase=0.00181 edges=both
D1 D pzp n_bridge DSCH
D2 D pzn n_bridge DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_bridge out 0.00148
C1 C out 0 2.31e-06
Dc1 D out nc1 DSI
Dc2 D nc1 nc2 DSI
Dc3 D nc2 nc3 DSI
Dc4 D nc3 nc4 DSI
DZ1 D 0 nc4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.08 | 5.09 | 23.6 | 0.323 | 11.7 | 203 | ok | ok | ok | ok | ok |
| S2 | 5.06 | 5.07 | 23.5 | 0.337 | 25.6 | 203 | ok | ok | ok | ok | ok |
| S3 | 5.26 | 5.28 | 42.8 | 0.148 | 2.77 | 428 | ok | ok | ok | ok | ok |
| S4 | 4.98 | 4.98 | 17.6 | 0.508 | 5.27 | 131 | ok | ok | ok | **FAIL** | ok |
| S5 | 5.05 | 5.06 | 24.4 | 0.385 | 7.72 | 168 | ok | ok | ok | ok | ok |
| S6 | 4.67 | 4.68 | 23.8 | 0.399 | 9.9 | 170 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.01 | 5.01 | 18.1 | 0.447 | 7.59 | 149 | ok | ok | ok | **FAIL** | ok |
| H2 | 5.07 | 5.08 | 24.5 | 0.299 | 17.1 | 225 | ok | ok | ok | ok | ok |
| H3 | 5.72 | 5.74 | 49.7 | 0.132 | 1.49 | 555 | ok | **FAIL** | ok | ok | ok |
| H4 | 4.42 | 4.43 | 22.8 | - | 13 | 171 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0164: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 75 % |
| S3 | 56 % |
| S4 | 0 % |
| S5 | 44 % |
| S6 | 38 % |
| H1 | 12 % |
| H2 | 69 % |
| H3 | 0 % |
| H4 | 6 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | startup | 0.508 | <= 0.4 | -0.27 |
| heldout | H1 | startup | 0.447 | <= 0.4 | -0.12 |
| heldout | H3 | vout_max | 5.74 | <= 5.5 | -0.04 |
| heldout | H4 | vout_min | 4.42 | >= 4.5 | -0.02 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4721 s |
| model calls | 12 |
| time in model calls | 2193 s |
| prompt tokens | 64108 |
| completion tokens | 87154 |
| of which reasoning tokens | not reported |
| simulations run | 1545 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 33154 s |
| simulation wall time | 4520 s |
| screening simulations | 171 |
| screening wall time | 107 s |
| value sizing wall time | 3323 s |
| designs proposed / invalid / duplicate | 15 / 1 / 0 |
| structures / passed the screen | 14 / 8 |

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
