# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/hinted/seed4`. Stop reason: **stagnation**. Selected design: **c0031** (SSHI_FBR).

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
| 1 | 1 | SECE_Boost | new_topology | cebd88e62181 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 2 | 1 | SSHI_FBR | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 3 | 1 | SSHI_Regulated | new_topology | fdb0699ec21f | screen_failed | S2 195 % S4 -412 % S6 257 % | - | - | - | underpower |
| 4 | 1 | SyncRect | new_topology | fd3c4e005d27 | screen_failed | S2 -22 % S4 -105 % S6 -49 % | - | - | - | underpower |
| 5 | 1 | SSHI_FBR_Shunt | new_topology | 1b57b359d939 | evaluated | S2 750 % S4 2197 % S6 1498 % | c0050 | 0/6 | -1.66 | overvoltage / not_settled / ripple |
| 6 | 1 | SSHI_FBR_Rshunt | new_topology | 3c485fc71491 | evaluated | S2 560 % S4 1310 % S6 1081 % | c0091 | 0/6 | -4.80 | overvoltage / not_settled / ripple |
| 6 | 2 | SSHI_FBR_Zshunt | new_topology | 4294db5e5d10 | evaluated | S2 643 % S4 1700 % S6 1264 % | c0092 | 0/6 | 5.23 | overvoltage / not_settled / ripple |
| 7 | 1 | DualBoost_SSHI | new_topology | 834df658f185 | screen_failed | S2 -63 % S4 -298 % S6 -139 % | - | - | - | underpower |
| 8 | 1 | SSHI_FBR_TightClamp | new_topology | 4294db5e5d10 | duplicate | same as c0092 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 287 | 10958 |
| 2 | 1 | 161 | 6261 |
| 3 | 1 | 210 | 7920 |
| 4 | 1 | 238 | 8908 |
| 5 | 1 | 253 | 9751 |
| 6 | 1 | 193 | 7419 |
| 7 | 1 | 212 | 8090 |
| 8 | 1 | 236 | 9255 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR | 48 | -1.65 | 51.45 | c0031 | 3/6 |
| c0050 | SSHI_FBR_Shunt | 48 | -1.66 | 50.88 | c0082 | 3/6 |
| c0092 | SSHI_FBR_Zshunt | 48 | 5.23 | 34.22 | c0115 | 2/6 |
| c0091 | SSHI_FBR_Rshunt | 48 | -4.80 | 14.18 | c0179 | 0/6 |

197 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0031**: SSHI_FBR (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 6.14e-07
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=0.001s phase=0.0127 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.45 | 5.46 | 24.4 | 0.189 | 13.5 | 99 | ok | ok | ok | ok | ok |
| S2 | 4.98 | 5 | 35.5 | 0.229 | 24.8 | 98.1 | ok | ok | ok | ok | ok |
| S3 | 11.9 | 12 | 27.9 | 0.0549 | 14.3 | 395 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 3.69 | 3.7 | 13.3 | - | 2.9 | 44 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.99 | 6.01 | 37.7 | 0.192 | 10.9 | 93.4 | ok | **FAIL** | ok | ok | **FAIL** |
| S6 | 4.61 | 4.62 | 26.7 | 0.345 | 9.65 | 86.9 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.12 | 4.13 | 16.2 | - | 5.15 | 55.7 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.83 | 5.84 | 27.1 | 0.154 | 22.7 | 122 | ok | **FAIL** | ok | ok | ok |
| H3 | 14 | 14 | 27.4 | 0.0482 | 8.88 | 537 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 4.05 | 4.07 | 62.3 | - | 10.9 | 90.8 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0031: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 69 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 81 % |
| H1 | 12 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 12 | <= 5.5 | -1.18 |
| search | S3 | settled | 0.0258 | <= 0.02 | -0.29 |
| search | S4 | vout_min | 3.69 | >= 4.5 | -0.18 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 6.01 | <= 5.5 | -0.09 |
| search | S5 | settled | 0.0281 | <= 0.02 | -0.40 |
| heldout | H1 | vout_min | 4.12 | >= 4.5 | -0.08 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.84 | <= 5.5 | -0.06 |
| heldout | H3 | vout_max | 14 | <= 5.5 | -1.54 |
| heldout | H3 | settled | 0.0322 | <= 0.02 | -0.61 |
| heldout | H4 | vout_min | 4.05 | >= 4.5 | -0.10 |
| heldout | H4 | ripple | 0.0623 | <= 0.05 | -0.25 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2328 s |
| model calls | 8 |
| time in model calls | 1792 s |
| prompt tokens | 36205 |
| completion tokens | 68562 |
| of which reasoning tokens | not reported |
| simulations run | 1449 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 10591 s |
| simulation wall time | 1433 s |
| screening simulations | 99 |
| screening wall time | 52 s |
| value sizing wall time | 1180 s |
| designs proposed / invalid / duplicate | 9 / 0 / 1 |
| structures / passed the screen | 8 / 4 |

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
