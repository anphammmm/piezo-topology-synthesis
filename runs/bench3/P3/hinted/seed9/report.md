# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed9`. Stop reason: **model_done**. Selected design: **c0315** (SSHI_FBR_RC_ZenerMid).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SSHI_FBR | new_topology | 40eae91a637a | evaluated | S2 2143 % S4 3832 % S6 2012 % | c0001 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | SSHI_HalfBridge | new_topology | 0059d12d6da4 | screen_failed | S2 -188 % S4 -612 % S6 -279 % | - | - | - | underpower |
| 1 | 3 | Inductive_Boost | new_topology | 17b031ae1b3d | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 2 | 1 | Bridge_Boost | new_topology | b96d5fdbb6bb | screen_failed | S2 -95 % S4 -655 % S6 -574 % | - | - | - | underpower |
| 3 | 1 | SSHI_FBR_LC_Filter | new_topology | 797ef4cba6c7 | evaluated | S2 2141 % S4 3825 % S6 2039 % | c0050 | 1/6 | 22.31 | slow_start / not_settled / ripple |
| 4 | 1 | HalfWave_Sync_SSHI | new_topology | 0737914685c5 | screen_failed | S2 -378 % S4 -1223 % S6 -555 % | - | - | - | underpower |
| 5 | 1 | SSHI_FBR_PiFilter | modify_topology | 55d1b27ebd06 | evaluated | S2 2142 % S4 3828 % S6 2039 % | c0091 | 1/6 | 7.88 | underpower / slow_start / not_settled / ripple |
| 6 | 1 | SSHI_FBR_RC_Filter | new_topology | 1247f489d52e | evaluated | S2 2140 % S4 3824 % S6 2035 % | c0124 | 1/6 | 7.88 | underpower / slow_start / not_settled / ripple |
| 7 | 1 | Symmetric_Boost_LC | new_topology | b0aa8cc8da11 | screen_failed | S2 -384 % S4 -1241 % S6 -567 % | - | - | - | underpower |
| 8 | 1 | Symmetric_SSHI_FBR_LC | new_topology | 7bad8c95f018 | evaluated | S2 1951 % S4 3213 % S6 1732 % | c0181 | 1/6 | 7.15 | underpower / slow_start / not_settled / ripple |
| 9 | 1 | SSHI_FBR_PiFilter_LC | new_topology | 55d1b27ebd06 | duplicate | same as c0091 | - | - | - | - |
| 10 | 1 | SSHI_FBR_HighR_Filter | modify_topology | 1247f489d52e | duplicate | same as c0124 | - | - | - | - |
| 11 | 1 | SSHI_FBR_RC_Simple | modify_topology | c2996e3d6878 | evaluated | S2 2059 % S4 3820 % S6 2191 % | c0246 | 5/6 | 79.22 | ripple |
| 11 | 2 | SSHI_FBR_RC_ZenerMid | modify_topology | 541a9e4053cd | evaluated | S2 2059 % S4 3821 % S6 2191 % | c0247 | 5/6 | 78.56 | not_settled |
| 12 | 1 | SSHI_FBR_RC_Balanced | modify_topology | c2996e3d6878 | duplicate | same as c0246 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 240 | 9468 |
| 2 | 1 | 226 | 8819 |
| 3 | 1 | 216 | 8373 |
| 4 | 1 | 292 | 10886 |
| 5 | 1 | 146 | 5659 |
| 6 | 1 | 223 | 8742 |
| 7 | 1 | 185 | 7395 |
| 8 | 1 | 159 | 6406 |
| 9 | 1 | 193 | 7565 |
| 10 | 1 | 231 | 9071 |
| 11 | 1 | 254 | 9959 |
| 12 | 1 | 166 | 6552 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR | 48 | 7.25 | 22.99 | c0033 | 1/6 |
| c0050 | SSHI_FBR_LC_Filter | 48 | 22.31 | 62.61 | c0096 | 4/6 |
| c0091 | SSHI_FBR_PiFilter | 48 | 7.88 | 22.92 | c0146 | 1/6 |
| c0124 | SSHI_FBR_RC_Filter | 48 | 7.88 | 78.69 | c0173 | 5/6 |
| c0181 | Symmetric_SSHI_FBR_LC | 48 | 7.15 | 21.61 | c0239 | 1/6 |
| c0246 | SSHI_FBR_RC_Simple | 48 | 79.22 | 79.51 | c0288 | 5/6 |
| c0247 | SSHI_FBR_RC_ZenerMid | 24 | 78.56 | 90.60 | c0315 | 6/6 |

320 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0315**: SSHI_FBR_RC_ZenerMid (origin size, topology 541a9e4053cd)

```
L1 L pzp n1 0.0021
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.11e-05s phase=0.0425 edges=both
D1 D pzp mid DSCH
D2 D pzn mid DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cpre C mid 0 2.78e-07
DZ1 D 0 mid DZ33
Rfilt R mid out 757
Cout C out 0 1.28e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.35 | 22.3 | 0.134 | 1.11 | 26.1 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.35 | 22.4 | 0.137 | 1.64 | 26.1 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 47 | 0.0361 | 0.518 | 90.7 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.33 | 14.1 | 0.223 | 0.501 | 17 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 23.4 | 0.166 | 1.11 | 21.7 | ok | ok | ok | ok | ok |
| S6 | 3.3 | 3.31 | 19.4 | 0.194 | 1.09 | 23.7 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.34 | 18.5 | 0.168 | 0.739 | 21.5 | ok | ok | ok | ok | ok |
| H2 | 3.35 | 3.36 | 22.8 | 0.102 | 1.65 | 33.1 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 46.1 | 0.0316 | 0.113 | 119 | ok | ok | ok | ok | ok |
| H4 | 3.31 | 3.32 | 23.4 | 0.253 | 1.61 | 24.6 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0315: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **38 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 81 % |
| S4 | 94 % |
| S5 | 100 % |
| S6 | 44 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 88 % |
| H4 | 44 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3479 s |
| model calls | 12 |
| time in model calls | 2532 s |
| prompt tokens | 66540 |
| completion tokens | 98895 |
| of which reasoning tokens | not reported |
| simulations run | 2235 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22245 s |
| simulation wall time | 3048 s |
| screening simulations | 147 |
| screening wall time | 82 s |
| value sizing wall time | 2721 s |
| designs proposed / invalid / duplicate | 15 / 0 / 3 |
| structures / passed the screen | 12 / 7 |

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
