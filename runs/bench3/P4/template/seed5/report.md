# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/template/seed5`. Stop reason: **model_done**. Selected design: **c0131** (P-SSHI+Z).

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
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SSHC | new_topology | 10f63d854a6d | evaluated | S2 352 % S4 404 % S6 133 % | c0001 | 0/6 | 1.36 | underpower / overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | doubler | new_topology | e107a72a71a0 | evaluated | S2 201 % S4 253 % S6 78 % | c0002 | 0/6 | 7.93 | underpower / overvoltage / not_settled / ripple |
| 1 | 3 | SSHC+Z | new_topology | 1a1f2e2d3b6b | evaluated | S2 322 % S4 339 % S6 117 % | c0003 | 2/6 | 34.23 | slow_start / not_settled / ripple |
| 2 | 1 | S-SSHI+Z | new_topology | 9a766fc77a63 | evaluated | S2 1626 % S4 248 % S6 1127 % | c0012 | 4/6 | 67.54 | ripple |
| 2 | 2 | FBR+Z | new_topology | ba973e766678 | evaluated | S2 223 % S4 161 % S6 61 % | c0013 | 1/6 | 22.10 | underpower / slow_start / not_settled / ripple |
| 2 | 3 | doubler+Z | new_topology | f19786fd1b44 | evaluated | S2 200 % S4 252 % S6 77 % | c0014 | 1/6 | 13.21 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | S-SSHI | new_topology | 50bf70e8a2a0 | evaluated | S2 1626 % S4 248 % S6 1127 % | c0023 | 4/6 | 68.30 | overvoltage / ripple |
| 3 | 2 | FBR | new_topology | 3b1b75bd21b9 | evaluated | S2 223 % S4 161 % S6 61 % | c0024 | 1/6 | 27.34 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 3 | SECE | new_topology | 3e783bd92c1d | evaluated | S2 439 % S4 175 % S6 61 % | c0025 | 4/6 | 57.38 | sim_failed / underpower |
| 4 | 1 | P-SSHI+Z | new_topology | 40eae91a637a | evaluated | S2 557 % S4 782 % S6 242 % | c0034 | 4/6 | 67.31 | not_settled |
| 4 | 2 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 557 % S4 782 % S6 242 % | c0035 | 0/6 | -1.59 | overvoltage / not_settled / ripple |
| 4 | 3 | SECE+Z | new_topology | 6a1d772fc0ce | evaluated | S2 439 % S4 175 % S6 61 % | c0036 | 4/6 | 57.38 | sim_failed / underpower |
| 5 | 1 | SSHC | new_topology | 10f63d854a6d | duplicate | same as c0001 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |
| 5 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0003 | SSHC+Z | 8 | 34.23 | 65.21 | c0004 | 4/6 |
| c0012 | S-SSHI+Z | 48 | 67.54 | 78.91 | c0107 | 5/6 |
| c0023 | S-SSHI | 48 | 68.30 | 79.47 | c0051 | 5/6 |
| c0034 | P-SSHI+Z | 16 | 67.31 | 90.58 | c0131 | 6/6 |

133 designs evaluated on the search conditions, 12 distinct structures (excluding the reference).

## Selected design

**c0131**: P-SSHI+Z (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 1.35e-06
L1 L pzp n1 0.00323
S1 S n1 pzn ctrl=G1
G1 SYNC ton=8.69e-05s phase=-0.0279 edges=both
DZ D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 31.9 | 0.0973 | 34.4 | 115 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 31.9 | 0.198 | 16.5 | 56.6 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.4 | 27.5 | 0.0513 | 2.44 | 148 | ok | ok | ok | ok | ok |
| S4 | 3.34 | 3.35 | 31.6 | 0.218 | 11.1 | 49.8 | ok | ok | ok | ok | ok |
| S5 | 3.36 | 3.38 | 32.5 | 0.0549 | 75.3 | 205 | ok | ok | ok | ok | ok |
| S6 | 3.31 | 3.32 | 33.3 | 0.153 | 54.8 | 107 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 32.6 | 0.131 | 24 | 85 | ok | ok | ok | ok | ok |
| H2 | 3.36 | 3.38 | 33.7 | 0.0694 | 51.5 | 150 | ok | ok | ok | ok | ok |
| H3 | 3.38 | 3.39 | 32.7 | 0.0461 | 1.14 | 200 | ok | ok | ok | ok | ok |
| H4 | 3.33 | 3.35 | 34.9 | 0.214 | 23.6 | 62.4 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0131: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **38 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 69 % |
| S5 | 100 % |
| S6 | 62 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 50 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1863 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1113 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12516 s |
| simulation wall time | 1862 s |
| screening simulations | 147 |
| screening wall time | 211 s |
| value sizing wall time | 1112 s |
| designs proposed / invalid / duplicate | 13 / 0 / 1 |
| structures / passed the screen | 12 / 12 |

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
