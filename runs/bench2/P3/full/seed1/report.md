# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/full/seed1`. Stop reason: **stagnation**. Selected design: **c0021** (sshi_fbr_fixed).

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
| 1 | 1 | dual_sync_boost | new_topology | 55d134c8d0be | screen_failed | S2 -380 % S4 -1229 % S6 -558 % | - | - | - | underpower |
| 2 | 1 | sshi_rectifier |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / Dclamp: value='DZ33' is not a number / SYNC1: valu | - | - | - | - |
| 1 | 1 | sshi_fbr_fixed | new_topology | 6e6749432f4c | evaluated | S2 2143 % S4 3832 % S6 2012 % | c0001 | 0/6 | -8.80 | underpower / overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | sshi_fbr_clamped |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | sshi_fbr_clamped |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | sshi_fbr_clamped_stable |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | sshi_fbr_zener_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | sshi_fbr_clamped |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | sshi_half_bridge_clamped_v2 |  |  | invalid | D1: value='DSCH' is not a number / Dz1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 /  | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 4 | 533 | 18877 |
| 2 | 4 | 484 | 17106 |
| 3 | 2 | 248 | 8812 |
| 4 | 2 | 189 | 6648 |
| 5 | 2 | 161 | 5839 |
| 6 | 2 | 261 | 9220 |
| 7 | 2 | 237 | 8815 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_fixed | 48 | -8.80 | 52.50 | c0021 | 3/6 |

51 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0021**: sshi_fbr_fixed (origin size, topology 6e6749432f4c)

```
L1 L pzp n1 0.00863
S1 S n1 pzn ctrl=SYNC1
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cout C out 0 8.22e-08
SYNC1 SYNC ton=0.000152s phase=-0.0374 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.02 | 2.04 | 36.8 | 0.0742 | 0.407 | 12.6 | ok | ok | ok | ok | ok |
| S2 | 1.98 | 2 | 40.5 | 0.0746 | 0.578 | 12.4 | ok | ok | ok | ok | ok |
| S3 | 7.82 | 7.85 | 50.8 | 0.00876 | 2.78 | 146 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.24 | 1.26 | 28.3 | - | 0.0701 | 5.47 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.05 | 2.07 | 45.4 | 0.0864 | 0.419 | 10.7 | ok | ok | ok | ok | ok |
| S6 | 2.38 | 2.43 | 83.1 | 0.0687 | 0.568 | 16.7 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.64 | 1.65 | 31.8 | - | 0.178 | 8.67 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 1.23 | 1.25 | 31.2 | - | 0.223 | 6.74 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 9.87 | 9.89 | 33.3 | 0.00796 | 0.975 | 231 | ok | **FAIL** | ok | ok | ok |
| H4 | 1.14 | 1.19 | 114 | - | 0.191 | 8 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0021: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 50 % |
| S3 | 0 % |
| S4 | 25 % |
| S5 | 38 % |
| S6 | 0 % |
| H1 | 44 % |
| H2 | 25 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 7.85 | <= 3.6 | -1.18 |
| search | S3 | ripple | 0.0508 | <= 0.05 | -0.02 |
| search | S4 | vout_min | 1.24 | >= 1.8 | -0.31 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | ripple | 0.0831 | <= 0.05 | -0.66 |
| heldout | H1 | vout_min | 1.64 | >= 1.8 | -0.09 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 1.23 | >= 1.8 | -0.32 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 9.89 | <= 3.6 | -1.75 |
| heldout | H4 | vout_min | 1.14 | >= 1.8 | -0.37 |
| heldout | H4 | ripple | 0.114 | <= 0.05 | -1.27 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1782 s |
| model calls | 14 |
| time in model calls | 1589 s |
| prompt tokens | 52841 |
| completion tokens | 57102 |
| of which reasoning tokens | not reported |
| simulations run | 474 |
| cache hits (not re-simulated) | 9 |
| simulator time (sum over parallel runs) | 3465 s |
| simulation wall time | 463 s |
| screening simulations | 12 |
| screening wall time | 5 s |
| value sizing wall time | 282 s |
| designs proposed / invalid / duplicate | 7 / 6 / 0 |
| structures / passed the screen | 1 / 1 |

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
