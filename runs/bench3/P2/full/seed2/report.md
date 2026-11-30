# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed2`. Stop reason: **stagnation**. Selected design: **c0027** (greinacher_doubler).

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
| 1 | 1 | pssh_shunt | new_topology | 1333cdaff613 | screen_failed | S2 -59 % S4 -279 % S6 -130 % | - | - | - | underpower |
| 1 | 2 | pssh_std | new_topology | 857ca809b264 | screen_failed | S2 -9 % S4 -46 % S6 -22 % | - | - | - | underpower |
| 1 | 3 | sece | new_topology | 19d305f6f811 | screen_failed | S2 -23 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 2 | 1 | greinacher_doubler | new_topology | 88602d2ebc9b | evaluated | S2 84 % S4 51 % S6 90 % | c0001 | 0/6 | -13.70 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | sync_boost | new_topology | 86b103721f88 | evaluated | S2 769 % S4 2328 % S6 1575 % | c0042 | 0/6 | -23.47 | sim_failed / pinned |
| 4 | 1 | sync_boost_refined | new_topology | 3eb5e736271e | screen_failed | S2 -9 % S4 -50 % S6 -52 % | - | - | - | underpower |
| 5 | 1 | sync_boost_v2 | new_topology | c604cf968944 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | sync_charge_pump | new_topology | a657fc7f7b8a | screen_failed | S2 15 % S4 -57 % S6 -44 % | - | - | - | underpower |
| 6 | 1 | sync_boost_clamp | new_topology | 3767e096347a | evaluated | S2 590 % S4 1538 % S6 1165 % | c0051 | 0/6 | -5.55 | sim_failed / overvoltage / not_settled / ripple |
| 7 | 1 | sece_boost | new_topology | 96a6f6982c48 | evaluated | S2 769 % S4 2329 % S6 1575 % | c0060 | 0/6 | -14.77 | underpower / ripple |
| 8 | 1 | sync_greinacher | new_topology | 1ac643634ed4 | screen_failed | S2 112 % S4 12 % S6 151 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 346 | 13499 |
| 2 | 1 | 252 | 9597 |
| 3 | 1 | 204 | 8246 |
| 4 | 1 | 274 | 10657 |
| 5 | 1 | 221 | 8786 |
| 6 | 1 | 205 | 8346 |
| 7 | 1 | 165 | 6679 |
| 8 | 1 | 166 | 6486 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | greinacher_doubler | 48 | -13.70 | 12.21 | c0027 | 0/6 |
| c0051 | sync_boost_clamp | 32 | -5.55 | 2.52 | c0083 | 0/6 |

85 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0027**: greinacher_doubler (origin size, topology 88602d2ebc9b)

```
R1 R pzn 0 3.88
C1 C pzp n_mid 5.62e-08
D1 D 0 n_mid DSCH
D2 D n_mid out DSCH
C2 C out 0 1.87e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.81 | 5.87 | 122 | 0.125 | 15.4 | 17.2 | ok | **FAIL** | **FAIL** | ok | ok |
| S2 | 4.63 | 4.73 | 197 | 0.214 | 21.5 | 23.8 | ok | ok | **FAIL** | ok | ok |
| S3 | 14.1 | 14.2 | 85.7 | 0.0421 | 19.9 | 24.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 4.32 | 4.34 | 48 | - | 3.97 | 4.83 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 6.27 | 6.33 | 120 | 0.142 | 11.9 | 13.7 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 4.75 | 4.81 | 129 | 0.224 | 10.3 | 14.9 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.66 | 4.69 | 69.2 | 0.305 | 6.57 | 7.68 | ok | ok | **FAIL** | ok | ok |
| H2 | 6.19 | 6.26 | 153 | 0.095 | 25.5 | 28.1 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 16.9 | 16.9 | 59 | 0.0327 | 12.9 | 18.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 3.67 | 3.79 | 266 | - | 8.98 | 25.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0027: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 5.87 | <= 5.5 | -0.07 |
| search | S1 | ripple | 0.122 | <= 0.05 | -1.45 |
| search | S2 | ripple | 0.197 | <= 0.05 | -2.94 |
| search | S3 | vout_max | 14.2 | <= 5.5 | -1.58 |
| search | S3 | ripple | 0.0857 | <= 0.05 | -0.71 |
| search | S3 | settled | 0.0228 | <= 0.02 | -0.14 |
| search | S4 | vout_min | 4.32 | >= 4.5 | -0.04 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 6.33 | <= 5.5 | -0.15 |
| search | S5 | ripple | 0.12 | <= 0.05 | -1.39 |
| search | S6 | ripple | 0.129 | <= 0.05 | -1.57 |
| heldout | H1 | ripple | 0.0692 | <= 0.05 | -0.38 |
| heldout | H2 | vout_max | 6.26 | <= 5.5 | -0.14 |
| heldout | H2 | ripple | 0.153 | <= 0.05 | -2.07 |
| heldout | H3 | vout_max | 16.9 | <= 5.5 | -2.07 |
| heldout | H3 | ripple | 0.059 | <= 0.05 | -0.18 |
| heldout | H3 | settled | 0.0317 | <= 0.02 | -0.59 |
| heldout | H4 | vout_min | 3.67 | >= 4.5 | -0.18 |
| heldout | H4 | ripple | 0.266 | <= 0.05 | -4.32 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4250 s |
| model calls | 9 |
| time in model calls | 1834 s |
| prompt tokens | 42697 |
| completion tokens | 72296 |
| of which reasoning tokens | not reported |
| simulations run | 813 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21551 s |
| simulation wall time | 2998 s |
| screening simulations | 135 |
| screening wall time | 240 s |
| value sizing wall time | 2246 s |
| designs proposed / invalid / duplicate | 11 / 0 / 0 |
| structures / passed the screen | 11 / 4 |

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
