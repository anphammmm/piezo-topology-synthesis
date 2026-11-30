# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/template/seed2`. Stop reason: **model_done**. Selected design: **c0033** (P-SSHI).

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
| 1 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 -204019 % S4 -958890 % S6 -437122 % | - | - | - | underpower |
| 1 | 2 | SSHC+Z | new_topology | 1a1f2e2d3b6b | screen_failed | S2 -203997 % S4 -958879 % S6 -437085 % | - | - | - | underpower |
| 1 | 3 | doubler+Z | new_topology | f19786fd1b44 | screen_failed | S2 -204003 % S4 -958862 % S6 -437086 % | - | - | - | underpower |
| 2 | 1 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 780 % S4 2337 % S6 1572 % | c0001 | 0/6 | -5.82 | overvoltage / slow_start / not_settled / ripple |
| 2 | 2 | S-SSHI+Z | new_topology | 9a766fc77a63 | screen_failed | S2 -204019 % S4 -958889 % S6 -437119 % | - | - | - | underpower |
| 2 | 3 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 -13 % S4 -61 % S6 -97 % | - | - | - | underpower |
| 3 | 1 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 -15 % S4 -71 % S6 -126 % | - | - | - | underpower |
| 3 | 2 | doubler | new_topology | e107a72a71a0 | evaluated | S2 159 % S4 93 % S6 221 % | c0010 | 0/6 | -15.10 | underpower / ripple |
| 3 | 3 | P-SSHI+Z | new_topology | 40eae91a637a | screen_failed | S2 -203961 % S4 -958712 % S6 -436990 % | - | - | - | underpower |
| 4 | 1 | SSHC | new_topology | 10f63d854a6d | screen_failed | S2 165 % S4 -58 % S6 28 % | - | - | - | underpower |
| 4 | 2 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 -204018 % S4 -958886 % S6 -437117 % | - | - | - | underpower |
| 4 | 3 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 5 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | duplicate | same as SECE+Z | - | - | - | - |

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
| c0001 | P-SSHI | 48 | -5.82 | 30.76 | c0033 | 1/6 |
| c0010 | doubler | 48 | -15.10 | 13.91 | c0098 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0033**: P-SSHI (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 3.11e-07
L1 L pzp n1 0.000149
S1 S n1 pzn ctrl=G1
G1 SYNC ton=9.05e-06s phase=0.148 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.42 | 5.44 | 37.8 | 0.109 | 13.4 | 60.7 | ok | ok | ok | ok | ok |
| S2 | 4.9 | 4.93 | 63 | 0.139 | 24.1 | 62.1 | ok | ok | **FAIL** | ok | ok |
| S3 | 12 | 12 | 25 | 0.0327 | 14.3 | 233 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.7 | 3.71 | 17.2 | - | 2.91 | 26.7 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.72 | 5.74 | 36.7 | 0.124 | 9.93 | 52.6 | ok | **FAIL** | ok | ok | ok |
| S6 | 6.04 | 6.07 | 55 | 0.109 | 16.6 | 91 | ok | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.12 | 4.13 | 22.7 | - | 5.14 | 33.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 4.95 | 4.97 | 40 | 0.104 | 16.3 | 48.9 | ok | ok | ok | ok | ok |
| H3 | 14 | 14 | 18.3 | 0.0278 | 8.88 | 313 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.84 | 3.89 | 114 | - | 9.83 | 60.1 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0033: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 44 % |
| S6 | 12 % |
| H1 | 0 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.063 | <= 0.05 | -0.26 |
| search | S3 | vout_max | 12 | <= 5.5 | -1.18 |
| search | S4 | vout_min | 3.7 | >= 4.5 | -0.18 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 5.74 | <= 5.5 | -0.04 |
| search | S6 | vout_max | 6.07 | <= 5.5 | -0.10 |
| search | S6 | ripple | 0.055 | <= 0.05 | -0.10 |
| heldout | H1 | vout_min | 4.12 | >= 4.5 | -0.08 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 14 | <= 5.5 | -1.54 |
| heldout | H4 | vout_min | 3.84 | >= 4.5 | -0.15 |
| heldout | H4 | ripple | 0.114 | <= 0.05 | -1.28 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1018 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 909 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 7458 s |
| simulation wall time | 1017 s |
| screening simulations | 147 |
| screening wall time | 156 s |
| value sizing wall time | 631 s |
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
