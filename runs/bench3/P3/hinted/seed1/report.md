# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed1`. Stop reason: **stagnation**. Selected design: **c0087** (Parallel-SSHI-FBR).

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
| 1 | 1 | Parallel-SSHI-FBR | new_topology | 6e6749432f4c | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0001 | 0/6 | -8.80 | underpower / overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | Parallel-SSHI-FBR-Zener | new_topology | 40eae91a637a | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0002 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 1 | 3 | Parallel-SSHI-HalfBridge |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | Symmetric-Inductive-Boost | new_topology | 98728178c67c | screen_failed | S2 -189 % S4 -612 % S6 -280 % | - | - | - | underpower |
| 3 | 1 | SSHI-Voltage-Doubler | new_topology | d9f0da4f010f | screen_failed | S2 -208 % S4 -672 % S6 2200 % | - | - | - | underpower |
| 4 | 1 | Symmetric-Inductive-Boost | new_topology | 98728178c67c | duplicate | same as Symmetric-Inductive-Boost | - | - | - | - |
| 5 | 1 | SSHI-Doubler | new_topology | 3abc8cb3e0af | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 6 | 1 | SSHI-Symmetric-Doubler | new_topology | 3abc8cb3e0af | duplicate | same as SSHI-Doubler | - | - | - | - |
| 7 | 1 | SSHI-FullWave-Doubler | new_topology | a083de3687b6 | screen_failed | S2 -192 % S4 -621 % S6 -279 % | - | - | - | underpower |
| 8 | 1 | Symmetric-SSHI-FBR-Zener | new_topology | cde0b8dafcf6 | evaluated | S2 1953 % S4 3218 % S6 1733 % | c0099 | 1/6 | 18.93 | slow_start / not_settled / ripple |
| 9 | 1 | Symmetric-SSHI-FBR-Zener-v2 | new_topology | cde0b8dafcf6 | duplicate | same as c0099 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 200 | 7816 |
| 2 | 1 | 185 | 6917 |
| 3 | 1 | 229 | 8570 |
| 4 | 1 | 220 | 8308 |
| 5 | 1 | 220 | 8192 |
| 6 | 1 | 195 | 7238 |
| 7 | 1 | 234 | 9091 |
| 8 | 1 | 189 | 7090 |
| 9 | 1 | 209 | 8031 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | Parallel-SSHI-FBR-Zener | 48 | 7.25 | 22.35 | c0040 | 1/6 |
| c0001 | Parallel-SSHI-FBR | 48 | -8.80 | 31.51 | c0087 | 1/6 |
| c0099 | Symmetric-SSHI-FBR-Zener | 48 | 18.93 | 22.95 | c0136 | 1/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0087**: Parallel-SSHI-FBR (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=6.77e-05s phase=-0.0503 edges=both
C1 C out 0 3.58e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.84 | 1.85 | 11.5 | 0.434 | 0.339 | 11.1 | ok | ok | ok | **FAIL** | ok |
| S2 | 1.81 | 1.82 | 12 | 0.524 | 0.483 | 11 | ok | ok | ok | **FAIL** | ok |
| S3 | 7.2 | 7.21 | 23.2 | 0.0371 | 2.36 | 129 | ok | **FAIL** | ok | ok | ok |
| S4 | 1.12 | 1.13 | 8.86 | - | 0.0572 | 4.82 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 1.86 | 1.87 | 18.4 | 0.462 | 0.347 | 9.39 | ok | ok | ok | **FAIL** | ok |
| S6 | 2.1 | 2.11 | 33 | 0.304 | 0.439 | 14.2 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.49 | 1.49 | 10.1 | - | 0.147 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 1.53 | 1.54 | 7.94 | - | 0.345 | 9.63 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 9.07 | 9.08 | 23.9 | 0.0319 | 0.822 | 203 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.05 | 1.06 | 30 | - | 0.161 | 7.12 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0087: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 19 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 6 % |
| S6 | 19 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | startup | 0.434 | <= 0.4 | -0.09 |
| search | S2 | startup | 0.524 | <= 0.4 | -0.31 |
| search | S3 | vout_max | 7.21 | <= 3.6 | -1.00 |
| search | S4 | vout_min | 1.12 | >= 1.8 | -0.38 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | startup | 0.462 | <= 0.4 | -0.15 |
| heldout | H1 | vout_min | 1.49 | >= 1.8 | -0.17 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 1.53 | >= 1.8 | -0.15 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 9.08 | <= 3.6 | -1.52 |
| heldout | H3 | settled | 0.0255 | <= 0.02 | -0.27 |
| heldout | H4 | vout_min | 1.05 | >= 1.8 | -0.42 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2432 s |
| model calls | 9 |
| time in model calls | 1881 s |
| prompt tokens | 42103 |
| completion tokens | 71253 |
| of which reasoning tokens | not reported |
| simulations run | 1143 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 10362 s |
| simulation wall time | 1394 s |
| screening simulations | 87 |
| screening wall time | 61 s |
| value sizing wall time | 1112 s |
| designs proposed / invalid / duplicate | 11 / 1 / 3 |
| structures / passed the screen | 7 / 3 |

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
