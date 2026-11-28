# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/full/seed1`. Stop reason: **stagnation**. Selected design: **c0039** (SSHI-Flip-Bridge-Corrected).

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
| 1 | 1 | Bridge-Boost-Corrected | new_topology | 2d1ced48e53c | screen_failed | S2 -193 % S4 -624 % S6 -284 % | - | - | - | underpower |
| 2 | 1 | Dual-Phase-Boost-Corrected | new_topology | 42bbd2d86bfe | screen_failed | S2 -189 % S4 -618 % S6 -285 % | - | - | - | underpower |
| 3 | 1 | SSHI-Flip-Bridge-Corrected | new_topology | 40eae91a637a | evaluated | S2 2364 % S4 4542 % S6 2383 % | c0001 | 1/6 | 7.58 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | Dual-SSHI-Boost-Corrected | new_topology | fe394ea6c894 | screen_failed | S2 -378 % S4 -1224 % S6 -554 % | - | - | - | underpower |
| 5 | 1 | Symmetric-Boost-PZN-Ref | new_topology | 481cc58cb21f | screen_failed | S2 -370 % S4 -1208 % S6 -550 % | - | - | - | underpower |
| 6 | 1 | Dual-Branch-Ground-Boost | new_topology | 91debbbb1096 | screen_failed | S2 -383 % S4 -1239 % S6 -568 % | - | - | - | underpower |
| 7 | 1 | Symmetric-SECE-Boost | new_topology | 91debbbb1096 | duplicate | same as Dual-Branch-Ground-Boost | - | - | - | - |
| 8 | 1 | Symmetric-SECE-Boost-Corrected | new_topology | c9aeee5b3eaf | screen_failed | S2 -415 % S4 -1343 % S6 -1395 % | - | - | - | underpower |
| 9 | 1 | Direct-Symmetric-SECE | new_topology | 91debbbb1096 | duplicate | same as Dual-Branch-Ground-Boost | - | - | - | - |
| 10 | 1 | Symmetric-Inductive-Boost-Corrected | new_topology | 9f9ab857a50a | screen_failed | S2 -255 % S4 -1006 % S6 -651 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 295 | 10997 |
| 2 | 2 | 219 | 8090 |
| 3 | 2 | 251 | 9865 |
| 4 | 2 | 234 | 8495 |
| 5 | 1 | 308 | 11040 |
| 6 | 1 | 195 | 6787 |
| 7 | 1 | 226 | 8378 |
| 8 | 2 | 225 | 8159 |
| 9 | 1 | 210 | 7581 |
| 10 | 2 | 266 | 9394 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI-Flip-Bridge-Corrected | 48 | 7.58 | 21.95 | c0039 | 1/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0039**: SSHI-Flip-Bridge-Corrected (origin size, topology 40eae91a637a)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.17e-05s phase=0.105 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cout C out 0 3.22e-07
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.604 | 0.607 | 6.26 | - | 0.0365 | 0.971 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.601 | 0.604 | 6.51 | - | 0.053 | 0.987 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.55 | 2.56 | 8.49 | 0.0486 | 0.296 | 7.74 | ok | ok | ok | ok | ok |
| S4 | 0.337 | 0.34 | 5.21 | - | 0.00517 | 0.497 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.628 | 0.632 | 7.86 | - | 0.0395 | 0.915 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.466 | 16.5 | - | 0.0211 | 1.33 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.471 | 0.474 | 5.71 | - | 0.0148 | 0.713 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.804 | 0.806 | 5.95 | - | 0.095 | 1.55 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 3.09 | 3.09 | 6.62 | 0.0382 | 0.0953 | 11.1 | ok | ok | ok | ok | ok |
| H4 | 0.429 | 0.44 | 25.9 | - | 0.027 | 1.99 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0039: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.604 | >= 1.8 | -0.66 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.601 | >= 1.8 | -0.67 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | vout_min | 0.337 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.628 | >= 1.8 | -0.65 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.459 | >= 1.8 | -0.75 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.471 | >= 1.8 | -0.74 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.804 | >= 1.8 | -0.55 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | vout_min | 0.429 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2786 s |
| model calls | 16 |
| time in model calls | 2429 s |
| prompt tokens | 59855 |
| completion tokens | 88786 |
| of which reasoning tokens | not reported |
| simulations run | 567 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 4653 s |
| simulation wall time | 645 s |
| screening simulations | 99 |
| screening wall time | 110 s |
| value sizing wall time | 325 s |
| designs proposed / invalid / duplicate | 10 / 0 / 2 |
| structures / passed the screen | 8 / 1 |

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
