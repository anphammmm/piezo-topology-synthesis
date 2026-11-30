# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed10`. Stop reason: **stagnation**. Selected design: **c0045** (sshi_full_bridge).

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
| 1 | 1 | sshi_full_bridge | new_topology | 40eae91a637a | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0001 | 0/6 | -10.63 | underpower / ripple |
| 2 | 1 | boost_rectifier | new_topology | 17b031ae1b3d | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 3 | 1 | hb_sshi | new_topology | f3091caf51f9 | screen_failed | S2 -185 % S4 -604 % S6 -275 % | - | - | - | underpower |
| 4 | 1 | boost_rectifier_large | new_topology | 9f937667ea81 | screen_failed | S2 -201 % S4 -656 % S6 -685 % | - | - | - | underpower |
| 5 | 1 | sshi_doubler | new_topology | 110825d98d0b | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 6 | 1 | sece_dual_boost | new_topology | 98728178c67c | screen_failed | S2 -189 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 7 | 1 | boost_sync_dual | new_topology | 791fc7352fc9 | screen_failed | S2 -381 % S4 -1233 % S6 -560 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 158 | 6387 |
| 2 | 1 | 313 | 12250 |
| 3 | 1 | 203 | 8195 |
| 4 | 1 | 259 | 10544 |
| 5 | 1 | 251 | 10230 |
| 6 | 1 | 250 | 9553 |
| 7 | 1 | 244 | 9221 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_full_bridge | 48 | -10.63 | 10.24 | c0045 | 1/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0045**: sshi_full_bridge (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 6.06e-05
S1 S n1 pzn ctrl=G1
G1 SYNC ton=5.94e-05s phase=0.0953 edges=both
C1 C out 0 1.92e-06
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.974 | 1 | 53.1 | - | 0.0948 | 4.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 0.968 | 0.993 | 52.3 | - | 0.138 | 4.66 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 3.35 | 3.35 | 11.1 | 0.215 | 0.509 | 49.7 | ok | ok | ok | ok | ok |
| S4 | 0.571 | 0.588 | 33.7 | - | 0.0148 | 2.05 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 0.909 | 0.94 | 61.8 | - | 0.0826 | 3.92 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 0.637 | 0.647 | 20.4 | - | 0.0406 | 2.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.773 | 0.795 | 43.6 | - | 0.0399 | 3.23 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 1.13 | 1.15 | 48.5 | - | 0.187 | 5.72 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H3 | 3.35 | 3.36 | 17.1 | 0.183 | 0.112 | 71.1 | ok | ok | ok | ok | ok |
| H4 | 0.585 | 0.6 | 31.9 | - | 0.0503 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0045: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 75 % |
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
| search | S1 | vout_min | 0.974 | >= 1.8 | -0.46 |
| search | S1 | ripple | 0.0531 | <= 0.05 | -0.06 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0592 | <= 0.02 | -1.96 |
| search | S2 | vout_min | 0.968 | >= 1.8 | -0.46 |
| search | S2 | ripple | 0.0523 | <= 0.05 | -0.05 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0583 | <= 0.02 | -1.91 |
| search | S4 | vout_min | 0.571 | >= 1.8 | -0.68 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0374 | <= 0.02 | -0.87 |
| search | S5 | vout_min | 0.909 | >= 1.8 | -0.50 |
| search | S5 | ripple | 0.0618 | <= 0.05 | -0.24 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0671 | <= 0.02 | -2.36 |
| search | S6 | vout_min | 0.637 | >= 1.8 | -0.65 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.0213 | <= 0.02 | -0.07 |
| heldout | H1 | vout_min | 0.773 | >= 1.8 | -0.57 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0485 | <= 0.02 | -1.43 |
| heldout | H2 | vout_min | 1.13 | >= 1.8 | -0.37 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0552 | <= 0.02 | -1.76 |
| heldout | H4 | vout_min | 0.585 | >= 1.8 | -0.68 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0316 | <= 0.02 | -0.58 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1958 s |
| model calls | 7 |
| time in model calls | 1678 s |
| prompt tokens | 24944 |
| completion tokens | 66380 |
| of which reasoning tokens | not reported |
| simulations run | 555 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 4308 s |
| simulation wall time | 593 s |
| screening simulations | 87 |
| screening wall time | 71 s |
| value sizing wall time | 320 s |
| designs proposed / invalid / duplicate | 7 / 0 / 0 |
| structures / passed the screen | 7 / 1 |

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
