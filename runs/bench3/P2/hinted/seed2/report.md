# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed2`. Stop reason: **time_budget**. Selected design: **c0092** (boost_with_bleeder).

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
| 1 | 1 | bridge_boost | new_topology | 3839085513b1 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 1 | 2 | symmetric_sece | new_topology | 080e1a5f57b1 | screen_failed | S2 -23 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 2 | 1 | bridge_boost_fixed | new_topology | baa66dc46bfc | evaluated | S2 449 % S4 791 % S6 816 % | c0001 | 0/6 | -8.02 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | sshi_rectifier | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0010 | 0/6 | -13.91 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | half_bridge_boost |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 4 | 2 | boost_with_silicon | new_topology | 28daad81590c | evaluated | S2 368 % S4 418 % S6 579 % | c0019 | 0/6 | -8.11 | underpower / overvoltage / slow_start / not_settled / ripple |
| 5 | 1 | zener_clamped_boost | new_topology | 08813c56d62c | screen_failed | S2 -11 % S4 -51 % S6 -59 % | - | - | - | underpower |
| 6 | 1 | boost_with_bleeder | modify_topology | 1bcf7e70b02a | evaluated | S2 391 % S4 518 % S6 686 % | c0044 | 0/6 | -8.07 | underpower / overvoltage / slow_start / not_settled / ripple |
| 7 | 1 | bridge_boost_clamped | modify_topology | 1bcf7e70b02a | duplicate | same as c0044 | - | - | - | - |
| 8 | 1 | dual_boost_asymmetric | new_topology | a814429d60b6 | screen_failed | S2 -23 % S4 -108 % S6 -51 % | - | - | - | underpower |
| 9 | 1 | sync_rect_boost_bleeder | new_topology | dc6a1c86ca59 | screen_failed |  | - | - | - | sim_failed |
| 10 | 1 | bridge_boost_dual_zener | modify_topology | 53f15fa0a123 | screen_failed | S2 -187 % S4 -1678 % S6 -696 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 240 | 9226 |
| 2 | 1 | 214 | 8074 |
| 3 | 1 | 168 | 6199 |
| 4 | 1 | 245 | 9341 |
| 5 | 1 | 227 | 8277 |
| 6 | 1 | 212 | 7253 |
| 7 | 1 | 275 | 9589 |
| 8 | 1 | 245 | 9002 |
| 9 | 1 | 261 | 9770 |
| 10 | 1 | 247 | 9024 |
| 11 | 1 | 258 | 9614 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | bridge_boost_fixed | 48 | -8.02 | 41.54 | c0052 | 2/6 |
| c0044 | boost_with_bleeder | 48 | -8.07 | 43.16 | c0092 | 2/6 |
| c0019 | boost_with_silicon | 8 | -8.11 | -2.21 | c0107 | 0/6 |

109 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0092**: boost_with_bleeder (origin size, topology 1bcf7e70b02a)

```
D1 D pzp n1 DSCH
D2 D pzn n1 DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L n1 n2 0.00138
S1 S n2 0 ctrl=G1
D5 D n2 out DSCH
C1 C out 0 5.16e-07
G1 SYNC ton=0.000115s phase=0.0827 edges=both
DZ1 D out n3 DZ33
R1 R n3 0 2.82e+06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.68 | 5.7 | 35.4 | 0.144 | 14.7 | 108 | ok | **FAIL** | ok | ok | ok |
| S2 | 5.19 | 5.21 | 48.5 | 0.169 | 27 | 107 | ok | ok | ok | ok | ok |
| S3 | 12.4 | 12.4 | 49.8 | 0.0439 | 15.4 | 428 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.85 | 3.86 | 18.6 | - | 3.15 | 48.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.91 | 5.93 | 43.1 | 0.167 | 10.6 | 94 | ok | **FAIL** | ok | ok | ok |
| S6 | 4.77 | 4.78 | 33.6 | 0.22 | 10.3 | 88.8 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.3 | 4.31 | 23 | - | 5.6 | 61.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 6.32 | 6.34 | 39.4 | 0.108 | 26.7 | 143 | ok | **FAIL** | ok | ok | ok |
| H3 | 14.4 | 14.5 | 52.7 | 0.0383 | 9.48 | 583 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.45 | 4.48 | 58.1 | - | 13.2 | 94.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0092: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 38 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 100 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 6 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 5.7 | <= 5.5 | -0.04 |
| search | S3 | vout_max | 12.4 | <= 5.5 | -1.26 |
| search | S4 | vout_min | 3.85 | >= 4.5 | -0.15 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 5.93 | <= 5.5 | -0.08 |
| heldout | H1 | vout_min | 4.3 | >= 4.5 | -0.05 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 6.34 | <= 5.5 | -0.15 |
| heldout | H3 | vout_max | 14.5 | <= 5.5 | -1.63 |
| heldout | H3 | ripple | 0.0527 | <= 0.05 | -0.05 |
| heldout | H4 | vout_min | 4.45 | >= 4.5 | -0.01 |
| heldout | H4 | ripple | 0.0581 | <= 0.05 | -0.16 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4537 s |
| model calls | 11 |
| time in model calls | 2591 s |
| prompt tokens | 61972 |
| completion tokens | 95369 |
| of which reasoning tokens | not reported |
| simulations run | 945 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 29703 s |
| simulation wall time | 4083 s |
| screening simulations | 123 |
| screening wall time | 120 s |
| value sizing wall time | 3066 s |
| designs proposed / invalid / duplicate | 12 / 1 / 1 |
| structures / passed the screen | 10 / 4 |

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
