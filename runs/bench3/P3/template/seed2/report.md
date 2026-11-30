# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/template/seed2`. Stop reason: **model_done**. Selected design: **c0073** (P-SSHI+Z).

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
| 1 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 -251 % S4 -813 % S6 -1346 % | - | - | - | underpower |
| 1 | 2 | SSHC+Z | new_topology | 1a1f2e2d3b6b | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 1 | 3 | doubler+Z | new_topology | f19786fd1b44 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 2 | 1 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0001 | 0/6 | -8.64 | underpower / overvoltage / slow_start / not_settled / ripple |
| 2 | 2 | S-SSHI+Z | new_topology | 9a766fc77a63 | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 2 | 3 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 3 | 1 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 -251 % S4 -813 % S6 -1346 % | - | - | - | underpower |
| 3 | 2 | doubler | new_topology | e107a72a71a0 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 3 | 3 | P-SSHI+Z | new_topology | 40eae91a637a | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0010 | 1/6 | 7.42 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | SSHC | new_topology | 10f63d854a6d | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 4 | 2 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 -38 % S4 -122 % S6 -839 % | - | - | - | underpower |
| 4 | 3 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 -38 % S4 -122 % S6 -839 % | - | - | - | underpower |
| 5 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | duplicate | same as SECE+Z | - | - | - | - |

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
| c0001 | P-SSHI | 48 | -8.64 | 22.40 | c0046 | 1/6 |
| c0010 | P-SSHI+Z | 48 | 7.42 | 65.30 | c0073 | 4/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0073**: P-SSHI+Z (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 5.27e-07
L1 L pzp n1 0.00158
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.75e-05s phase=-0.00826 edges=both
DZ D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.34 | 18.7 | 0.169 | 1.11 | 26.9 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.34 | 18.8 | 0.172 | 1.64 | 26.9 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 42.3 | 0.0434 | 0.518 | 94.1 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.32 | 11.4 | 0.287 | 0.5 | 17.5 | ok | ok | ok | ok | **FAIL** |
| S5 | 3.33 | 3.34 | 19.5 | 0.209 | 1.11 | 22.4 | ok | ok | ok | ok | ok |
| S6 | 3.06 | 3.12 | 130 | 0.259 | 0.935 | 22.4 | ok | ok | **FAIL** | ok | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.34 | 15.3 | 0.213 | 0.739 | 22.2 | ok | ok | ok | ok | ok |
| H2 | 3.35 | 3.36 | 18.6 | 0.124 | 1.65 | 34.5 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 42.1 | 0.038 | 0.114 | 124 | ok | ok | ok | ok | ok |
| H4 | 3.21 | 3.3 | 210 | 0.313 | 1.52 | 24.7 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0073: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **12 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 31 % |
| S5 | 100 % |
| S6 | 25 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 25 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | settled | 0.0243 | <= 0.02 | -0.22 |
| search | S6 | ripple | 0.13 | <= 0.05 | -1.60 |
| search | S6 | settled | 0.137 | <= 0.02 | -5.85 |
| heldout | H4 | ripple | 0.21 | <= 0.05 | -3.20 |
| heldout | H4 | settled | 0.242 | <= 0.02 | -11.10 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1046 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 909 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 7680 s |
| simulation wall time | 1046 s |
| screening simulations | 147 |
| screening wall time | 137 s |
| value sizing wall time | 676 s |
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
