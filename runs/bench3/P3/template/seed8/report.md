# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/template/seed8`. Stop reason: **model_done**. Selected design: **c0038** (P-SSHI).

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
| 1 | 2 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 -288 % S4 -933 % S6 -1243 % | - | - | - | underpower |
| 1 | 3 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0001 | 0/6 | -8.64 | underpower / overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 -38 % S4 -122 % S6 -839 % | - | - | - | underpower |
| 2 | 2 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 -251 % S4 -813 % S6 -1346 % | - | - | - | underpower |
| 2 | 3 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 -38 % S4 -122 % S6 -839 % | - | - | - | underpower |
| 3 | 1 | SSHC | new_topology | 10f63d854a6d | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 3 | 2 | SSHC+Z | new_topology | 1a1f2e2d3b6b | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 3 | 3 | doubler | new_topology | e107a72a71a0 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 4 | 1 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 4 | 2 | P-SSHI+Z | new_topology | 40eae91a637a | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0026 | 1/6 | 7.42 | underpower / slow_start / not_settled / ripple |
| 4 | 3 | doubler+Z | new_topology | f19786fd1b44 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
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
| c0001 | P-SSHI | 48 | -8.64 | 53.93 | c0038 | 3/6 |
| c0026 | P-SSHI+Z | 48 | 7.42 | 50.31 | c0079 | 3/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0038**: P-SSHI (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 8.45e-08
L1 L pzp n1 0.000407
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.32e-05s phase=0.115 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.04 | 2.05 | 28.5 | 0.0895 | 0.415 | 9.43 | ok | ok | ok | ok | ok |
| S2 | 2 | 2.01 | 31.5 | 0.0945 | 0.586 | 9.32 | ok | ok | ok | ok | ok |
| S3 | 7.87 | 7.89 | 43.2 | 0.0125 | 2.82 | 111 | ok | **FAIL** | ok | ok | ok |
| S4 | 1.26 | 1.27 | 20.9 | - | 0.0725 | 4.1 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.06 | 2.08 | 35.5 | 0.106 | 0.424 | 8.01 | ok | ok | ok | ok | ok |
| S6 | 2.35 | 2.38 | 64.8 | 0.0944 | 0.555 | 12.4 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.66 | 1.67 | 24.1 | - | 0.183 | 6.51 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 1.66 | 1.67 | 26.3 | - | 0.405 | 7.93 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 9.84 | 9.85 | 32.6 | 0.00892 | 0.968 | 173 | ok | **FAIL** | ok | ok | ok |
| H4 | 0.987 | 1.03 | 93.3 | - | 0.144 | 5.29 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0038: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 56 % |
| S3 | 0 % |
| S4 | 6 % |
| S5 | 50 % |
| S6 | 6 % |
| H1 | 25 % |
| H2 | 25 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 7.89 | <= 3.6 | -1.19 |
| search | S4 | vout_min | 1.26 | >= 1.8 | -0.30 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | ripple | 0.0648 | <= 0.05 | -0.30 |
| heldout | H1 | vout_min | 1.66 | >= 1.8 | -0.08 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 1.66 | >= 1.8 | -0.08 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 9.85 | <= 3.6 | -1.74 |
| heldout | H4 | vout_min | 0.987 | >= 1.8 | -0.45 |
| heldout | H4 | ripple | 0.0933 | <= 0.05 | -0.87 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 905 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 909 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 6454 s |
| simulation wall time | 905 s |
| screening simulations | 147 |
| screening wall time | 130 s |
| value sizing wall time | 578 s |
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
