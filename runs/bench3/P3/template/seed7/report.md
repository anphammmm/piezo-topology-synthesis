# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/template/seed7`. Stop reason: **model_done**. Selected design: **c0080** (P-SSHI+Z).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | S-SSHI+Z | new_topology | 9a766fc77a63 | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 1 | 2 | SSHC+Z | new_topology | 1a1f2e2d3b6b | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 1 | 3 | doubler+Z | new_topology | f19786fd1b44 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 2 | 1 | SSHC | new_topology | 10f63d854a6d | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 2 | 2 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 -288 % S4 -935 % S6 -1005 % | - | - | - | underpower |
| 2 | 3 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0001 | 0/6 | -8.64 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 -250 % S4 -810 % S6 -1283 % | - | - | - | underpower |
| 3 | 2 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 -38 % S4 -122 % S6 -839 % | - | - | - | underpower |
| 3 | 3 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 -38 % S4 -122 % S6 -839 % | - | - | - | underpower |
| 4 | 1 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 4 | 2 | doubler | new_topology | e107a72a71a0 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 4 | 3 | P-SSHI+Z | new_topology | 40eae91a637a | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0018 | 1/6 | 7.42 | underpower / slow_start / not_settled / ripple |
| 5 | 1 | S-SSHI+Z | new_topology | 9a766fc77a63 | duplicate | same as S-SSHI+Z | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |
| 5 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | P-SSHI | 48 | -8.64 | 50.37 | c0041 | 3/6 |
| c0018 | P-SSHI+Z | 48 | 7.42 | 52.65 | c0080 | 3/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0080**: P-SSHI+Z (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 3.47e-07
L1 L pzp n1 0.00125
S1 S n1 pzn ctrl=G1
G1 SYNC ton=5.07e-05s phase=0.0661 edges=both
DZ D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.3 | 3.31 | 16.8 | 0.148 | 1.09 | 21.9 | ok | ok | ok | ok | ok |
| S2 | 3.3 | 3.31 | 16.9 | 0.149 | 1.6 | 21.9 | ok | ok | ok | ok | ok |
| S3 | 3.37 | 3.39 | 59.6 | 0.0331 | 0.515 | 82.4 | ok | ok | **FAIL** | ok | ok |
| S4 | 2.53 | 2.56 | 63.8 | 0.298 | 0.29 | 11 | ok | ok | **FAIL** | ok | **FAIL** |
| S5 | 3.3 | 3.31 | 18.7 | 0.179 | 1.09 | 18.3 | ok | ok | ok | ok | ok |
| S6 | 1.08 | 1.09 | 16.2 | - | 0.118 | 5.83 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.24 | 3.26 | 52.8 | 0.195 | 0.7 | 17.4 | ok | ok | **FAIL** | ok | **FAIL** |
| H2 | 3.33 | 3.34 | 25.1 | 0.103 | 1.63 | 29.2 | ok | ok | ok | ok | ok |
| H3 | 3.36 | 3.38 | 57.9 | 0.0284 | 0.113 | 109 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.1 | 2.13 | 64.1 | 0.404 | 0.65 | 14 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0080: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 88 % |
| S2 | 81 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 69 % |
| S6 | 6 % |
| H1 | 38 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 12 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0596 | <= 0.05 | -0.19 |
| search | S4 | ripple | 0.0638 | <= 0.05 | -0.28 |
| search | S4 | settled | 0.0725 | <= 0.02 | -2.63 |
| search | S6 | vout_min | 1.08 | >= 1.8 | -0.40 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | ripple | 0.0528 | <= 0.05 | -0.06 |
| heldout | H1 | settled | 0.0782 | <= 0.02 | -2.91 |
| heldout | H3 | ripple | 0.0579 | <= 0.05 | -0.16 |
| heldout | H4 | ripple | 0.0641 | <= 0.05 | -0.28 |
| heldout | H4 | startup | 0.404 | <= 0.4 | -0.01 |
| heldout | H4 | settled | 0.0496 | <= 0.02 | -1.48 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1025 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 909 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 7454 s |
| simulation wall time | 1024 s |
| screening simulations | 147 |
| screening wall time | 160 s |
| value sizing wall time | 640 s |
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
