# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/full/seed3`. Stop reason: **stagnation**. Selected design: **c0022** (SSHI_FBR).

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
| 1 | 1 | SSHI_FBR | new_topology | 6e6749432f4c | evaluated | S2 2143 % S4 3832 % S6 2012 % | c0001 | 0/6 | -8.80 | underpower / overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | Boost_Rectifier | new_topology | a0e567316a3a | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 3 | 1 | Resonant_Boost_Flyback_Fixed | new_topology | 811bd2e425dd | screen_failed | S2 -415 % S4 -1343 % S6 -1395 % | - | - | - | underpower |
| 4 | 1 | Single_Inductor_Synchronous_Boost_Corrected | new_topology | 4bdecaaf337e | screen_failed | S2 -396 % S4 -1282 % S6 -975 % | - | - | - | underpower |
| 5 | 1 | Dual_Input_Inductive_Boost_Corrected | new_topology | 4bdecaaf337e | duplicate | same as Single_Inductor_Synchronous_Boost_Corrected | - | - | - | - |
| 6 | 1 | Boost_Rectifier_Clamped_Fixed | new_topology | 9f937667ea81 | screen_failed | S2 -191 % S4 -643 % S6 -667 % | - | - | - | underpower |
| 7 | 1 | HalfBridge_Boost_Rectifier_Corrected | new_topology | b96d5fdbb6bb | screen_failed | S2 -200 % S4 -672 % S6 -673 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 182 | 6869 |
| 2 | 1 | 220 | 8057 |
| 3 | 2 | 278 | 10110 |
| 4 | 2 | 281 | 9686 |
| 5 | 2 | 188 | 6606 |
| 6 | 2 | 246 | 9132 |
| 7 | 2 | 210 | 7709 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR | 48 | -8.80 | 22.01 | c0022 | 1/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0022**: SSHI_FBR (origin size, topology 6e6749432f4c)

```
L1 L pzp n_sw 0.01
S1 S n_sw pzn ctrl=SYNC1
SYNC1 SYNC ton=9.33e-05s phase=0.0798 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cout C out 0 9.39e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.613 | 0.614 | 3.19 | - | 0.0375 | 1.16 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.609 | 0.61 | 3.21 | - | 0.0545 | 1.18 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.59 | 2.59 | 6.17 | 0.135 | 0.304 | 10 | ok | ok | ok | ok | ok |
| S4 | 0.341 | 0.342 | 2.57 | - | 0.00529 | 0.577 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.637 | 0.64 | 5.15 | - | 0.0406 | 1.09 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.549 | 0.552 | 6.27 | - | 0.0301 | 2.01 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.477 | 0.479 | 2.89 | - | 0.0152 | 0.842 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.76 | 0.762 | 2.86 | - | 0.085 | 1.41 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 3.13 | 3.13 | 6.6 | 0.105 | 0.0979 | 14.7 | ok | ok | ok | ok | ok |
| H4 | 0.436 | 0.44 | 9.42 | - | 0.0279 | 2.09 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0022: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_min | 0.613 | >= 1.8 | -0.66 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.609 | >= 1.8 | -0.66 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.341 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.637 | >= 1.8 | -0.65 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.549 | >= 1.8 | -0.70 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.477 | >= 1.8 | -0.73 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.76 | >= 1.8 | -0.58 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 0.436 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1936 s |
| model calls | 12 |
| time in model calls | 1604 s |
| prompt tokens | 48248 |
| completion tokens | 58169 |
| of which reasoning tokens | not reported |
| simulations run | 543 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 4473 s |
| simulation wall time | 619 s |
| screening simulations | 75 |
| screening wall time | 78 s |
| value sizing wall time | 328 s |
| designs proposed / invalid / duplicate | 7 / 0 / 1 |
| structures / passed the screen | 6 / 1 |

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
