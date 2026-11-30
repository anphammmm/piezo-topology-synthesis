# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/full/seed3`. Stop reason: **stagnation**. Selected design: **c0041** (SSHI_FBR_Zener).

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
| 1 | 1 | SSHI_FBR_Zener | new_topology | c364d0f2b6ab | evaluated | S2 562 % S4 791 % S6 245 % | c0001 | 0/6 | -10.42 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | FBR_Zener_NoSSHI | new_topology | ba973e766678 | evaluated | S2 223 % S4 161 % S6 61 % | c0002 | 0/6 | -7.59 | underpower / ripple |
| 1 | 3 | SSHI_HalfBridge_Zener | new_topology | 3be50bad8e3c | evaluated | S2 635 % S4 773 % S6 328 % | c0003 | 0/6 | -11.84 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | SSHI_HalfBridge_Corrected_V2 | new_topology | 3be50bad8e3c | duplicate | same as c0003 | - | - | - | - |
| 3 | 1 | FBR_SECE_Zener | new_topology | 2359dcd13113 | screen_failed | S2 195 % S4 124 % S6 50 % | - | - | - | underpower |
| 4 | 1 | SSHI_HalfBridge_CapTie_Fixed | new_topology | b176ce256db9 | evaluated | S2 826 % S4 1129 % S6 435 % | c0100 | 2/6 | 30.40 | underpower / ripple |
| 5 | 1 | Hybrid_SSHI_SynRect | new_topology | 44254c48f670 | screen_failed | S2 -38 % S4 -56 % S6 -11 % | - | - | - | underpower |
| 6 | 1 | Symmetric_SSHI | new_topology | 15bde90dfa21 | evaluated | S2 602 % S4 734 % S6 272 % | c0149 | 0/6 | 6.29 | underpower / slow_start / not_settled / ripple |
| 7 | 1 | SSHI_HalfBridge_HighCap_Bleeder | new_topology | 3fb57d612d2f | evaluated | S2 457 % S4 521 % S6 271 % | c0198 | 0/6 | -9.52 | underpower / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 301 | 11402 |
| 2 | 2 | 256 | 9479 |
| 3 | 1 | 240 | 9189 |
| 4 | 2 | 232 | 8705 |
| 5 | 1 | 292 | 10797 |
| 6 | 1 | 252 | 8673 |
| 7 | 1 | 275 | 9621 |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_Zener | 48 | -10.42 | 63.20 | c0041 | 4/6 |
| c0003 | SSHI_HalfBridge_Zener | 48 | -11.84 | 46.75 | c0090 | 3/6 |
| c0100 | SSHI_HalfBridge_CapTie_Fixed | 48 | 30.40 | 62.45 | c0109 | 4/6 |
| c0149 | Symmetric_SSHI | 48 | 6.29 | 34.80 | c0183 | 2/6 |
| c0198 | SSHI_HalfBridge_HighCap_Bleeder | 48 | -9.52 | 45.31 | c0208 | 3/6 |

247 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0041**: SSHI_FBR_Zener (origin size, topology c364d0f2b6ab)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cout C out 0 7.64e-07
Dz D 0 out DZ33
S1 S pzp n_ind ctrl=G1
L1 L n_ind pzn 0.000818
G1 SYNC ton=3.28e-07s phase=-0.0261 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.22 | 2.23 | 31.4 | 0.099 | 14.9 | 19 | ok | ok | ok | ok | ok |
| S2 | 2.21 | 2.22 | 36.1 | 0.199 | 7.17 | 9.97 | ok | ok | ok | ok | ok |
| S3 | 3.36 | 3.38 | 27.3 | 0.0317 | 2.4 | 49 | ok | ok | ok | ok | ok |
| S4 | 1.87 | 1.88 | 23.4 | 0.329 | 3.49 | 5.52 | ok | ok | ok | ok | ok |
| S5 | 1.71 | 1.72 | 26.2 | - | 19.5 | 25.3 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.52 | 1.54 | 54.9 | - | 11.5 | 27.7 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 28.7 | 0.159 | 8.81 | 11.8 | ok | ok | ok | ok | ok |
| H2 | 2.66 | 2.68 | 35.9 | 0.0526 | 32.3 | 39 | ok | ok | ok | ok | ok |
| H3 | 3.36 | 3.38 | 39.2 | 0.0287 | 1.13 | 90.8 | ok | ok | ok | ok | ok |
| H4 | 1.63 | 1.65 | 44.5 | - | 5.68 | 12.8 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0041: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S5 | vout_min | 1.71 | >= 1.8 | -0.05 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.52 | >= 1.8 | -0.16 |
| search | S6 | ripple | 0.0549 | <= 0.05 | -0.10 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2585 s |
| model calls | 10 |
| time in model calls | 1849 s |
| prompt tokens | 60446 |
| completion tokens | 67866 |
| of which reasoning tokens | not reported |
| simulations run | 1749 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14022 s |
| simulation wall time | 1888 s |
| screening simulations | 99 |
| screening wall time | 56 s |
| value sizing wall time | 1576 s |
| designs proposed / invalid / duplicate | 9 / 0 / 1 |
| structures / passed the screen | 8 / 6 |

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
