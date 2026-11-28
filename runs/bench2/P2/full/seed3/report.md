# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/full/seed3`. Stop reason: **stagnation**. Selected design: **c0049** (Parallel_SSHI).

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
| 1 | 1 | SSHI_FullBridge | new_topology | fb1820b9f608 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 2 | 1 | SSHI_Corrected | new_topology | fb1820b9f608 | duplicate | same as SSHI_FullBridge | - | - | - | - |
| 3 | 1 | SSHI_Standard | new_topology | fb1820b9f608 | duplicate | same as SSHI_FullBridge | - | - | - | - |
| 4 | 1 | Boost_Rectifier | new_topology | d171ed562a0d | evaluated | S2 76 % S4 117 % S6 123 % | c0001 | 0/6 | -13.36 | underpower / overvoltage / slow_start / not_settled / ripple |
| 5 | 1 | Parallel_SSHI | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0010 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 6 | 1 | Parallel_SSHI_Clamped | modify_topology | 43c712aa120c | evaluated | S2 764 % S4 2260 % S6 1528 % | c0051 | 0/6 | -13.91 | underpower / overvoltage / slow_start / not_settled / ripple |
| 7 | 1 | Parallel_SSHI_Bleeder | new_topology | 3c485fc71491 | evaluated | S2 695 % S4 2003 % S6 1390 % | c0068 | 0/6 | -1.67 | overvoltage / not_settled / ripple |
| 8 | 1 | Single_Inductor_SECE | new_topology | 2c10dd79b66d | screen_failed | S2 -23 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 9 | 1 | Symmetric_SSHI_Biased | new_topology | 7a92427ca58e | evaluated | S2 263 % S4 800 % S6 397 % | c0085 | 0/6 | -15.98 | pinned |
| 10 | 1 | Parallel_SSHI_FineClamp | modify_topology | 40029b160087 | screen_failed | S2 489 % S4 1058 % S6 -784 % | - | - | - | underpower |
| 11 | 1 | Parallel_SSHI_Bleeder_Tuned | new_topology | 3c485fc71491 | duplicate | same as c0068 | - | - | - | - |
| 11 | 2 | Parallel_SSHI_ZClamp | new_topology | 2646447fcf1c | screen_failed | S2 -534301 % S4 -2511358 % S6 -1200495 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 149 | 6218 |
| 2 | 1 | 176 | 7081 |
| 3 | 1 | 138 | 5245 |
| 4 | 1 | 224 | 8629 |
| 5 | 1 | 211 | 8297 |
| 6 | 1 | 216 | 8619 |
| 7 | 1 | 166 | 6483 |
| 8 | 1 | 161 | 6300 |
| 9 | 1 | 206 | 7952 |
| 10 | 1 | 155 | 6074 |
| 11 | 1 | 261 | 10449 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Boost_Rectifier | 48 | -13.36 | 8.60 | c0078 | 0/6 |
| c0010 | Parallel_SSHI | 48 | -1.65 | 54.18 | c0049 | 3/6 |
| c0068 | Parallel_SSHI_Bleeder | 48 | -1.67 | 39.80 | c0117 | 2/6 |
| c0051 | Parallel_SSHI_Clamped | 16 | -13.91 | -10.04 | c0164 | 0/6 |

166 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0049**: Parallel_SSHI (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp sw 0.00331
S1 S sw pzn ctrl=G1
G1 SYNC ton=4.62e-05s phase=0.0551 edges=both
Cout C out 0 4e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.11 | 5.12 | 27.8 | 0.129 | 11.9 | 76.9 | ok | ok | ok | ok | ok |
| S2 | 4.72 | 4.75 | 47.5 | 0.165 | 22.3 | 79.4 | ok | ok | ok | ok | ok |
| S3 | 11.1 | 11.1 | 18.1 | 0.0335 | 12.3 | 295 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.44 | 3.45 | 12.6 | - | 2.52 | 33.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.39 | 5.4 | 27 | 0.137 | 8.79 | 66.7 | ok | ok | ok | ok | ok |
| S6 | 5.8 | 5.82 | 41.6 | 0.108 | 15.3 | 126 | ok | **FAIL** | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.85 | 3.86 | 16.7 | - | 4.5 | 42.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 4.68 | 4.69 | 29.5 | 0.15 | 14.6 | 54.9 | ok | ok | ok | ok | ok |
| H3 | 12.9 | 12.9 | 12 | 0.0286 | 7.59 | 398 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.95 | 3.99 | 89.4 | - | 10.4 | 80.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0049: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 69 % |
| S2 | 31 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 81 % |
| S6 | 44 % |
| H1 | 12 % |
| H2 | 69 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 11.1 | <= 5.5 | -1.02 |
| search | S4 | vout_min | 3.44 | >= 4.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_max | 5.82 | <= 5.5 | -0.06 |
| heldout | H1 | vout_min | 3.85 | >= 4.5 | -0.14 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 12.9 | <= 5.5 | -1.35 |
| heldout | H4 | vout_min | 3.95 | >= 4.5 | -0.12 |
| heldout | H4 | ripple | 0.0894 | <= 0.05 | -0.79 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3815 s |
| model calls | 11 |
| time in model calls | 2064 s |
| prompt tokens | 53313 |
| completion tokens | 81347 |
| of which reasoning tokens | not reported |
| simulations run | 1275 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22976 s |
| simulation wall time | 3127 s |
| screening simulations | 111 |
| screening wall time | 81 s |
| value sizing wall time | 2753 s |
| designs proposed / invalid / duplicate | 12 / 0 / 3 |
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
