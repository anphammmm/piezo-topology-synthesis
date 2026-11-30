# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed5`. Stop reason: **time_budget**. Selected design: **c0100** (sshi_fbr_zener).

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
| 1 | 1 | sshi_fbr | new_topology | 3c485fc71491 | evaluated | S2 664 % S4 1790 % S6 1307 % | c0001 | 0/6 | -4.52 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | s_boost | new_topology | 311ed835dc86 | screen_failed | S2 -123 % S4 -577 % S6 -271 % | - | - | - | underpower |
| 1 | 3 | sece | new_topology | 2fd5b9c94850 | screen_failed | S2 -123 % S4 -577 % S6 -270 % | - | - | - | underpower |
| 2 | 1 | bilateral_boost | new_topology | b79453f500c6 | evaluated | S2 752 % S4 2206 % S6 1537 % | c0042 | 0/6 | -14.03 | pinned |
| 3 | 1 | bilateral_boost_refined | new_topology | ee7f6eb78d16 | screen_failed | S2 -31 % S4 -147 % S6 -69 % | - | - | - | underpower |
| 4 | 1 | bilateral_boost_rect | new_topology | 7f5f6d36d673 | evaluated | S2 490 % S4 979 % S6 901 % | c0051 | 0/6 | -5.77 | overvoltage / slow_start / not_settled / ripple |
| 5 | 1 | bilateral_boost_rect_refined | modify_topology | 1d13583fddbd | evaluated | S2 390 % S4 509 % S6 681 % | c0060 | 0/6 | -7.98 | underpower / overvoltage / slow_start / not_settled / ripple |
| 6 | 1 | sshi_fbr_zener | modify_topology | fdb0699ec21f | evaluated | S2 746 % S4 2177 % S6 1488 % | c0069 | 0/6 | -1.67 | overvoltage / not_settled / ripple |
| 6 | 2 | sshi_doubler_zener | new_topology | 1bc5e36cba84 | screen_failed | S2 -19 % S4 -90 % S6 36 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 255 | 8689 |
| 2 | 1 | 258 | 8248 |
| 3 | 1 | 316 | 7423 |
| 4 | 1 | 349 | 8581 |
| 5 | 1 | 279 | 7701 |
| 6 | 1 | 333 | 11017 |
| 7 | 1 | 415 | 11474 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr | 48 | -4.52 | 52.24 | c0019 | 3/6 |
| c0051 | bilateral_boost_rect | 24 | -5.77 | -8.35 | c0068 | 0/6 |
| c0069 | sshi_fbr_zener | 48 | -1.67 | 54.23 | c0100 | 3/6 |

126 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0100**: sshi_fbr_zener (origin size, topology fdb0699ec21f)

```
L1 L pzp n1 0.00658
S1 S n1 pzn ctrl=G1
G1 SYNC ton=0.000555s phase=0.00735 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 5.67e-07
DZ1 D out nz DZ33
Rz R nz 0 7.12e+06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.48 | 5.5 | 27.3 | 0.159 | 13.7 | 103 | ok | ok | ok | ok | ok |
| S2 | 5.04 | 5.06 | 40.4 | 0.189 | 25.4 | 103 | ok | ok | ok | ok | ok |
| S3 | 11.9 | 11.9 | 30.5 | 0.0478 | 14.2 | 409 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.71 | 3.71 | 14.3 | - | 2.92 | 45.8 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.81 | 5.83 | 34 | 0.173 | 10.2 | 91.9 | ok | **FAIL** | ok | ok | ok |
| S6 | 5.26 | 5.27 | 34.3 | 0.174 | 12.6 | 115 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.14 | 4.15 | 17.8 | - | 5.2 | 58 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 8.25 | 8.27 | 50.5 | 0.0946 | 45.4 | 241 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H3 | 13.9 | 14 | 29.6 | 0.0421 | 8.84 | 556 | ok | **FAIL** | ok | ok | ok |
| H4 | 4.2 | 4.23 | 68 | - | 11.7 | 98.1 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0100: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 44 % |
| S2 | 62 % |
| S3 | 0 % |
| S4 | 12 % |
| S5 | 0 % |
| S6 | 31 % |
| H1 | 12 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 11.9 | <= 5.5 | -1.17 |
| search | S4 | vout_min | 3.71 | >= 4.5 | -0.18 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 5.83 | <= 5.5 | -0.06 |
| heldout | H1 | vout_min | 4.14 | >= 4.5 | -0.08 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 8.27 | <= 5.5 | -0.50 |
| heldout | H2 | ripple | 0.0505 | <= 0.05 | -0.01 |
| heldout | H2 | settled | 0.0202 | <= 0.02 | -0.01 |
| heldout | H3 | vout_max | 14 | <= 5.5 | -1.54 |
| heldout | H4 | vout_min | 4.2 | >= 4.5 | -0.07 |
| heldout | H4 | ripple | 0.068 | <= 0.05 | -0.36 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3843 s |
| model calls | 7 |
| time in model calls | 2205 s |
| prompt tokens | 38122 |
| completion tokens | 63133 |
| of which reasoning tokens | not reported |
| simulations run | 1035 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21316 s |
| simulation wall time | 2975 s |
| screening simulations | 111 |
| screening wall time | 153 s |
| value sizing wall time | 2383 s |
| designs proposed / invalid / duplicate | 9 / 0 / 0 |
| structures / passed the screen | 9 / 5 |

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
