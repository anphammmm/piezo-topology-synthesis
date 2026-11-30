# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/template/seed9`. Stop reason: **model_done**. Selected design: **c0124** (P-SSHI+Z).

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
| 1 | 1 | SECE | new_topology | 3e783bd92c1d | evaluated | S2 439 % S4 175 % S6 61 % | c0001 | 3/6 | 46.23 | sim_failed / underpower / overvoltage |
| 1 | 2 | S-SSHI | new_topology | 50bf70e8a2a0 | evaluated | S2 1626 % S4 248 % S6 1127 % | c0002 | 4/6 | 68.30 | overvoltage / ripple |
| 1 | 3 | doubler+Z | new_topology | f19786fd1b44 | evaluated | S2 200 % S4 252 % S6 77 % | c0003 | 1/6 | 13.21 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | SSHC+Z | new_topology | 1a1f2e2d3b6b | evaluated | S2 342 % S4 393 % S6 127 % | c0012 | 2/6 | 33.70 | slow_start / not_settled / ripple |
| 2 | 2 | FBR | new_topology | 3b1b75bd21b9 | evaluated | S2 223 % S4 161 % S6 61 % | c0013 | 2/6 | 41.77 | underpower / overvoltage / not_settled |
| 2 | 3 | SSHC | new_topology | 10f63d854a6d | evaluated | S2 340 % S4 384 % S6 126 % | c0014 | 0/6 | -3.82 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | FBR+Z | new_topology | ba973e766678 | evaluated | S2 223 % S4 161 % S6 61 % | c0023 | 4/6 | 63.23 | underpower / ripple |
| 3 | 2 | doubler | new_topology | e107a72a71a0 | evaluated | S2 200 % S4 252 % S6 77 % | c0024 | 0/6 | -2.53 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 3 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 557 % S4 782 % S6 242 % | c0025 | 0/6 | -1.59 | overvoltage / not_settled / ripple |
| 4 | 1 | P-SSHI+Z | new_topology | 40eae91a637a | evaluated | S2 557 % S4 782 % S6 242 % | c0034 | 4/6 | 67.31 | not_settled |
| 4 | 2 | SECE+Z | new_topology | 6a1d772fc0ce | evaluated | S2 439 % S4 175 % S6 61 % | c0035 | 4/6 | 57.38 | sim_failed / underpower |
| 4 | 3 | S-SSHI+Z | new_topology | 9a766fc77a63 | evaluated | S2 1626 % S4 248 % S6 1127 % | c0036 | 4/6 | 67.54 | ripple |
| 5 | 1 | SECE | new_topology | 3e783bd92c1d | duplicate | same as c0001 | - | - | - | - |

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
| c0002 | S-SSHI | 48 | 68.30 | 79.49 | c0031 | 5/6 |
| c0036 | S-SSHI+Z | 48 | 67.54 | 79.59 | c0096 | 5/6 |
| c0034 | P-SSHI+Z | 16 | 67.31 | 90.60 | c0124 | 6/6 |

125 designs evaluated on the search conditions, 12 distinct structures (excluding the reference).

## Selected design

**c0124**: P-SSHI+Z (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 1.46e-06
L1 L pzp n1 0.00535
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4e-05s phase=-0.0218 edges=both
DZ D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 27.2 | 0.102 | 34.5 | 117 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.37 | 27.2 | 0.207 | 16.5 | 57.6 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.41 | 28.8 | 0.0482 | 2.46 | 228 | ok | ok | ok | ok | ok |
| S4 | 3.36 | 3.37 | 26.7 | 0.205 | 11.3 | 57.7 | ok | ok | ok | ok | ok |
| S5 | 3.39 | 3.4 | 27.3 | 0.0509 | 76.6 | 238 | ok | ok | ok | ok | ok |
| S6 | 3.33 | 3.35 | 27.8 | 0.158 | 55.6 | 109 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.38 | 26.5 | 0.136 | 24.1 | 87.5 | ok | ok | ok | ok | ok |
| H2 | 3.38 | 3.39 | 29.8 | 0.0683 | 52 | 174 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 31.1 | 0.0437 | 1.15 | 288 | ok | ok | ok | ok | ok |
| H4 | 3.35 | 3.37 | 27.2 | 0.211 | 23.9 | 66.4 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0124: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **69 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 69 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 94 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1447 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1065 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 9569 s |
| simulation wall time | 1446 s |
| screening simulations | 147 |
| screening wall time | 149 s |
| value sizing wall time | 793 s |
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
