# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/template/seed6`. Stop reason: **model_done**. Selected design: **c0063** (P-SSHI).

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
| 1 | 1 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 -13 % S4 -61 % S6 -97 % | - | - | - | underpower |
| 1 | 2 | P-SSHI+Z | new_topology | 40eae91a637a | screen_failed | S2 -203961 % S4 -958712 % S6 -436990 % | - | - | - | underpower |
| 1 | 3 | doubler | new_topology | e107a72a71a0 | evaluated | S2 158 % S4 92 % S6 219 % | c0001 | 0/6 | -11.37 | underpower / overvoltage / not_settled / ripple |
| 2 | 1 | doubler+Z | new_topology | f19786fd1b44 | screen_failed | S2 -204003 % S4 -958861 % S6 -437086 % | - | - | - | underpower |
| 2 | 2 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 -15 % S4 -71 % S6 -126 % | - | - | - | underpower |
| 2 | 3 | SSHC | new_topology | 10f63d854a6d | screen_failed | S2 123 % S4 -60 % S6 -76 % | - | - | - | underpower |
| 3 | 1 | SSHC+Z | new_topology | 1a1f2e2d3b6b | screen_failed | S2 -203995 % S4 -958869 % S6 -437079 % | - | - | - | underpower |
| 3 | 2 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 3 | 3 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 780 % S4 2337 % S6 1572 % | c0018 | 0/6 | -5.82 | overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | S-SSHI+Z | new_topology | 9a766fc77a63 | screen_failed | S2 -204019 % S4 -958889 % S6 -437119 % | - | - | - | underpower |
| 4 | 2 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 -204018 % S4 -958886 % S6 -437117 % | - | - | - | underpower |
| 4 | 3 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 -204019 % S4 -958890 % S6 -437122 % | - | - | - | underpower |
| 5 | 1 | S-SSHI | new_topology | 50bf70e8a2a0 | duplicate | same as S-SSHI | - | - | - | - |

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
| c0001 | doubler | 48 | -11.37 | 13.65 | c0048 | 0/6 |
| c0018 | P-SSHI | 48 | -5.82 | 50.03 | c0063 | 3/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0063**: P-SSHI (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 5.54e-07
L1 L pzp n1 0.00252
S1 S n1 pzn ctrl=G1
G1 SYNC ton=0.000244s phase=-0.0356 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5 | 5.01 | 23 | 0.189 | 11.4 | 80.2 | ok | ok | ok | ok | ok |
| S2 | 4.63 | 4.65 | 38.2 | 0.259 | 21.5 | 82.5 | ok | ok | ok | ok | ok |
| S3 | 10.9 | 10.9 | 16.6 | 0.0475 | 11.9 | 310 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.35 | 3.35 | 10.8 | - | 2.38 | 35.1 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.26 | 5.27 | 25 | 0.199 | 8.38 | 69.2 | ok | ok | ok | ok | ok |
| S6 | 8.82 | 8.86 | 78.4 | 0.104 | 35.4 | 259 | ok | **FAIL** | **FAIL** | ok | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.75 | 3.76 | 14.2 | - | 4.27 | 44.8 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 7.69 | 7.71 | 40 | 0.0942 | 39.4 | 211 | ok | **FAIL** | ok | ok | ok |
| H3 | 12.7 | 12.8 | 11.9 | 0.0389 | 7.39 | 417 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.86 | 3.9 | 71.4 | - | 9.95 | 83 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0063: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 44 % |
| S2 | 25 % |
| S3 | 0 % |
| S4 | 12 % |
| S5 | 38 % |
| S6 | 19 % |
| H1 | 12 % |
| H2 | 31 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 10.9 | <= 5.5 | -0.99 |
| search | S4 | vout_min | 3.35 | >= 4.5 | -0.26 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_max | 8.86 | <= 5.5 | -0.61 |
| search | S6 | ripple | 0.0784 | <= 0.05 | -0.57 |
| search | S6 | settled | 0.0528 | <= 0.02 | -1.64 |
| heldout | H1 | vout_min | 3.75 | >= 4.5 | -0.17 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 7.71 | <= 5.5 | -0.40 |
| heldout | H3 | vout_max | 12.8 | <= 5.5 | -1.32 |
| heldout | H4 | vout_min | 3.86 | >= 4.5 | -0.14 |
| heldout | H4 | ripple | 0.0714 | <= 0.05 | -0.43 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 888 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 909 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 6357 s |
| simulation wall time | 887 s |
| screening simulations | 147 |
| screening wall time | 137 s |
| value sizing wall time | 559 s |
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
