# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/template/seed4`. Stop reason: **model_done**. Selected design: **c0089** (P-SSHI).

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
| 1 | 1 | SSHC+Z | new_topology | 1a1f2e2d3b6b | screen_failed | S2 -203999 % S4 -958888 % S6 -437092 % | - | - | - | underpower |
| 1 | 2 | doubler | new_topology | e107a72a71a0 | evaluated | S2 158 % S4 92 % S6 220 % | c0001 | 0/6 | -12.97 | underpower / slow_start / not_settled / ripple |
| 1 | 3 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 -15 % S4 -71 % S6 -126 % | - | - | - | underpower |
| 2 | 1 | SSHC | new_topology | 10f63d854a6d | screen_failed | S2 175 % S4 -59 % S6 42 % | - | - | - | underpower |
| 2 | 2 | P-SSHI+Z | new_topology | 40eae91a637a | screen_failed | S2 -203961 % S4 -958712 % S6 -436990 % | - | - | - | underpower |
| 2 | 3 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 3 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 -204019 % S4 -958890 % S6 -437122 % | - | - | - | underpower |
| 3 | 2 | S-SSHI+Z | new_topology | 9a766fc77a63 | screen_failed | S2 -204019 % S4 -958889 % S6 -437119 % | - | - | - | underpower |
| 3 | 3 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 -13 % S4 -61 % S6 -97 % | - | - | - | underpower |
| 4 | 1 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 -204018 % S4 -958886 % S6 -437117 % | - | - | - | underpower |
| 4 | 2 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 780 % S4 2337 % S6 1572 % | c0026 | 0/6 | -5.82 | overvoltage / slow_start / not_settled / ripple |
| 4 | 3 | doubler+Z | new_topology | f19786fd1b44 | screen_failed | S2 -204003 % S4 -958861 % S6 -437085 % | - | - | - | underpower |
| 5 | 1 | SSHC+Z | new_topology | 1a1f2e2d3b6b | duplicate | same as SSHC+Z | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |
| 5 | 1 | 0 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | doubler | 48 | -12.97 | 13.74 | c0031 | 0/6 |
| c0026 | P-SSHI | 48 | -5.82 | 39.08 | c0089 | 2/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0089**: P-SSHI (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 4.19e-07
L1 L pzp n1 0.00597
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.4e-05s phase=0.0327 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.71 | 4.72 | 25 | 0.174 | 10.1 | 62.9 | ok | ok | ok | ok | ok |
| S2 | 4.39 | 4.41 | 42.9 | - | 19.3 | 66.5 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 10.2 | 10.2 | 16.3 | 0.0348 | 10.4 | 236 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.16 | 3.16 | 11.6 | - | 2.12 | 27.3 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 4.96 | 4.97 | 24.4 | 0.169 | 7.45 | 54.3 | ok | ok | ok | ok | ok |
| S6 | 3.68 | 3.69 | 32.3 | - | 6.15 | 45.3 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.54 | 3.55 | 15.3 | - | 3.8 | 34.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.61 | 5.63 | 32.4 | 0.0947 | 21 | 102 | ok | **FAIL** | ok | ok | ok |
| H3 | 11.9 | 11.9 | 10.9 | 0.0297 | 6.39 | 317 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.69 | 3.73 | 84.5 | - | 9.08 | 71.5 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0089: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 100 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | vout_min | 4.39 | >= 4.5 | -0.02 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 10.2 | <= 5.5 | -0.85 |
| search | S4 | vout_min | 3.16 | >= 4.5 | -0.30 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 3.68 | >= 4.5 | -0.18 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.54 | >= 4.5 | -0.21 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.63 | <= 5.5 | -0.02 |
| heldout | H3 | vout_max | 11.9 | <= 5.5 | -1.16 |
| heldout | H4 | vout_min | 3.69 | >= 4.5 | -0.18 |
| heldout | H4 | ripple | 0.0845 | <= 0.05 | -0.69 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 997 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 909 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 7195 s |
| simulation wall time | 996 s |
| screening simulations | 147 |
| screening wall time | 148 s |
| value sizing wall time | 632 s |
| designs proposed / invalid / duplicate | 13 / 0 / 1 |
| structures / passed the screen | 12 / 2 |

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
