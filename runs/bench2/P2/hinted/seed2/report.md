# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/hinted/seed2`. Stop reason: **search_spec_met**. Selected design: **c0301** (FBR-SSHI-PiFilter-HighClamp).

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
| 1 | 1 | FBR-SSHI | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -5.66 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | HBR-SSHI | new_topology | 782c61670436 | evaluated | S2 1229 % S4 3734 % S6 2432 % | c0002 | 0/6 | -11.24 | underpower / overvoltage / slow_start / not_settled / ripple |
| 1 | 3 | Boost-FBR | new_topology | d171ed562a0d | screen_failed | S2 9 % S4 -15 % S6 -14 % | - | - | - | underpower |
| 2 | 1 | FBR-SSHI-Half | new_topology | 38082741481a | evaluated | S2 288 % S4 122 % S6 375 % | c0035 | 0/6 | -16.14 | underpower / ripple |
| 2 | 2 | FBR-SSHI-Clamp | new_topology | 43c712aa120c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0036 | 0/6 | -16.16 | underpower / ripple |
| 2 | 3 | HBR-SSHI-Cout | new_topology | 782c61670436 | duplicate | same as c0002 | - | - | - | - |
| 3 | 1 | FBR-SSHI-Shunt | new_topology | 4294db5e5d10 | evaluated | S2 735 % S4 2136 % S6 1464 % | c0077 | 0/6 | -3.67 | overvoltage / not_settled / ripple |
| 4 | 1 | FBR-SSHI-Clamp | modify_topology | 6924fee751cd | screen_failed | S2 -308833 % S4 -1451727 % S6 -757921 % | - | - | - | underpower |
| 5 | 1 | FBR-SSHI-StringClamp | new_topology | eb4248d8b25d | screen_failed | S2 -308833 % S4 -1451727 % S6 -757921 % | - | - | - | underpower |
| 6 | 1 | FBR-SSHI-StringClamp-Correct | new_topology | 1963f5e63dc9 | screen_failed | S2 511 % S4 1093 % S6 -750 % | - | - | - | underpower |
| 7 | 1 | FBR-SSHI-HighClamp | new_topology | 2408d9f4905e | evaluated | S2 718 % S4 2056 % S6 1039 % | c0198 | 3/6 | 56.52 | ripple |
| 8 | 1 | FBR-SSHI-Lfilt-HighClamp | new_topology | 54e5ac0e7f06 | evaluated | S2 724 % S4 2074 % S6 1054 % | c0231 | 3/6 | 56.58 | ripple |
| 9 | 1 | FBR-SSHI-PiFilter-HighClamp | modify_topology | 4e6ffabc284a | evaluated | S2 724 % S4 2075 % S6 1054 % | c0256 | 5/6 | 79.39 | slow_start |
| 10 | 1 | FBR-SSHI-PiFilter-LowCrect | modify_topology | 4e6ffabc284a | duplicate | same as c0256 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 206 | 7971 |
| 2 | 1 | 204 | 7643 |
| 3 | 1 | 201 | 7320 |
| 4 | 1 | 227 | 8385 |
| 5 | 1 | 209 | 7822 |
| 6 | 1 | 214 | 8373 |
| 7 | 1 | 236 | 8878 |
| 8 | 1 | 198 | 7680 |
| 9 | 1 | 154 | 6036 |
| 10 | 1 | 224 | 8822 |
| 11 | 1 | 120 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | FBR-SSHI | 48 | -5.66 | 43.56 | c0022 | 2/6 |
| c0002 | HBR-SSHI | 48 | -11.24 | 24.32 | c0070 | 1/6 |
| c0077 | FBR-SSHI-Shunt | 48 | -3.67 | 41.04 | c0123 | 2/6 |
| c0036 | FBR-SSHI-Clamp | 48 | -16.16 | 12.70 | c0187 | 0/6 |
| c0198 | FBR-SSHI-HighClamp | 48 | 56.52 | 78.67 | c0241 | 5/6 |
| c0231 | FBR-SSHI-Lfilt-HighClamp | 8 | 56.58 | 78.91 | c0251 | 5/6 |
| c0256 | FBR-SSHI-PiFilter-HighClamp | 48 | 79.39 | 90.42 | c0301 | 6/6 |

305 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

## Selected design

**c0301**: FBR-SSHI-PiFilter-HighClamp (origin size, topology 4e6ffabc284a)

```
L1 L pzp n1 0.00744
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.34e-05s phase=0.00946 edges=both
D1 D pzp nrect DSCH
D2 D pzn nrect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Crect C nrect 0 8.88e-07
Lfilt L nrect out 0.00874
Cout C out 0 1.05e-06
Dcl1 D out cl1 DSI
Dcl2 D cl1 cl2 DSI
Dcl3 D cl2 cl3 DSI
Dcl4 D cl3 cl4 DSI
Dz1 D 0 cl4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.1 | 5.11 | 25.7 | 0.258 | 11.8 | 207 | ok | ok | ok | ok | ok |
| S2 | 5.08 | 5.09 | 25.7 | 0.268 | 25.8 | 206 | ok | ok | ok | ok | ok |
| S3 | 5.27 | 5.29 | 46.8 | 0.122 | 2.78 | 431 | ok | ok | ok | ok | ok |
| S4 | 5.01 | 5.02 | 18 | 0.398 | 5.34 | 135 | ok | ok | ok | ok | ok |
| S5 | 5.07 | 5.08 | 26.3 | 0.31 | 7.78 | 171 | ok | ok | ok | ok | ok |
| S6 | 4.76 | 4.77 | 26.9 | 0.277 | 10.3 | 189 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.04 | 5.04 | 20 | 0.352 | 7.68 | 153 | ok | ok | ok | ok | ok |
| H2 | 5.13 | 5.14 | 25.8 | 0.223 | 17.5 | 243 | ok | ok | ok | ok | ok |
| H3 | 5.73 | 5.75 | 54.2 | 0.108 | 1.49 | 560 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.45 | 4.46 | 24.8 | - | 13.2 | 174 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0301: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 56 % |
| S4 | 56 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.75 | <= 5.5 | -0.05 |
| heldout | H3 | ripple | 0.0542 | <= 0.05 | -0.08 |
| heldout | H4 | vout_min | 4.45 | >= 4.5 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3080 s |
| model calls | 11 |
| time in model calls | 2193 s |
| prompt tokens | 62518 |
| completion tokens | 78930 |
| of which reasoning tokens | not reported |
| simulations run | 2145 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19395 s |
| simulation wall time | 2636 s |
| screening simulations | 147 |
| screening wall time | 121 s |
| value sizing wall time | 2230 s |
| designs proposed / invalid / duplicate | 14 / 0 / 2 |
| structures / passed the screen | 12 / 8 |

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
