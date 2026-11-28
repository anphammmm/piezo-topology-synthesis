# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/full/seed5`. Stop reason: **stagnation**. Selected design: **c0032** (SSHI_Bridge).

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
| 1 | 1 | SSHI_Bridge | new_topology | f62104c5fd6f | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -5.66 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | Boost_Bridge | new_topology | 33e1450e68b7 | screen_failed | S2 -20174 % S4 -96056 % S6 -44632 % | - | - | - | underpower |
| 2 | 1 | SSHI_ZenerClamp | new_topology | 5a250b489b2e | screen_failed | S2 -534294 % S4 -2511337 % S6 -1200481 % | - | - | - | underpower |
| 3 | 1 | SSHI_Bridge_Clamped | modify_topology | e233532533c2 | screen_failed | S2 519 % S4 1131 % S6 -727 % | - | - | - | underpower |
| 4 | 1 | Double_Boost_SSHI | new_topology | 899f0cbe262a | screen_failed | S2 -11 % S4 -51 % S6 -25 % | - | - | - | underpower |
| 5 | 1 | SECE_ZenerClamp | new_topology | 5f09a80b6a60 | screen_failed | S2 -98 % S4 -460 % S6 -219 % | - | - | - | underpower |
| 6 | 1 | SSHI_Clamped | modify_topology | 39f2c20c6374 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 7 | 1 | SSHI_Bridge_ZClamp | new_topology | 5a250b489b2e | duplicate | same as SSHI_ZenerClamp | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 164 | 6673 |
| 2 | 1 | 202 | 8213 |
| 3 | 1 | 235 | 9636 |
| 4 | 1 | 213 | 8707 |
| 5 | 1 | 223 | 9135 |
| 6 | 1 | 195 | 7990 |
| 7 | 1 | 303 | 12279 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_Bridge | 48 | -5.66 | 52.11 | c0032 | 3/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0032**: SSHI_Bridge (origin size, topology f62104c5fd6f)

```
G1 SYNC ton=1.62e-05s phase=0.026 edges=both
S1 S pzp n_sw ctrl=G1
L1 L n_sw pzn 0.00718
D1 D pzp out DSCH
D2 D 0 pzn DSCH
D3 D pzn out DSCH
D4 D 0 pzp DSCH
Cout C out 0 5.2e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.89 | 4.9 | 21.1 | 0.184 | 10.9 | 70.8 | ok | ok | ok | ok | ok |
| S2 | 4.55 | 4.56 | 35.8 | 0.29 | 20.7 | 74 | ok | ok | ok | ok | ok |
| S3 | 10.6 | 10.6 | 14.2 | 0.0433 | 11.2 | 269 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.28 | 3.29 | 9.91 | - | 2.29 | 30.8 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.15 | 5.16 | 21.7 | 0.193 | 8.03 | 61.2 | ok | ok | ok | ok | ok |
| S6 | 3.79 | 3.81 | 26.5 | - | 6.54 | 50.2 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.68 | 3.69 | 12.9 | - | 4.1 | 39.3 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.86 | 5.88 | 27.4 | 0.108 | 22.9 | 115 | ok | **FAIL** | ok | ok | ok |
| H3 | 12.3 | 12.3 | 9.89 | 0.0378 | 6.92 | 362 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.83 | 3.86 | 69 | - | 9.76 | 77.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0032: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 75 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 100 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 10.6 | <= 5.5 | -0.93 |
| search | S4 | vout_min | 3.28 | >= 4.5 | -0.27 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 3.79 | >= 4.5 | -0.16 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.68 | >= 4.5 | -0.18 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.88 | <= 5.5 | -0.07 |
| heldout | H3 | vout_max | 12.3 | <= 5.5 | -1.24 |
| heldout | H4 | vout_min | 3.83 | >= 4.5 | -0.15 |
| heldout | H4 | ripple | 0.069 | <= 0.05 | -0.38 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1814 s |
| model calls | 7 |
| time in model calls | 1535 s |
| prompt tokens | 25707 |
| completion tokens | 62633 |
| of which reasoning tokens | not reported |
| simulations run | 555 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3795 s |
| simulation wall time | 530 s |
| screening simulations | 87 |
| screening wall time | 50 s |
| value sizing wall time | 302 s |
| designs proposed / invalid / duplicate | 8 / 0 / 1 |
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
