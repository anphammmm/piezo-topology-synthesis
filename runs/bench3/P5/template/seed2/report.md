# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/template/seed2`. Stop reason: **model_done**. Selected design: **c0065** (P-SSHI+Z).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | heavy load | 50 | 100 | 25 | 150 | 27 |
| S3 | search | strong excitation, light load | 100 | 100 | 25 | 2.2e+03 | 27 |
| S4 | search | weak excitation | 30 | 100 | 25 | 1e+03 | 27 |
| S5 | search | low frequency | 40 | 80 | 25 | 470 | 27 |
| S6 | search | Cp +20 %, hot | 50 | 100 | 30 | 330 | 60 |
| H1 | held-out | weak excitation, mid load | 35 | 100 | 25 | 470 | 27 |
| H2 | held-out | high frequency, Cp −15 % | 60 | 120 | 21.2 | 220 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 120 | 100 | 25 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 50 | 100 | 25 | 200 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 247 % S4 -32 % S6 235 % | - | - | - | underpower |
| 1 | 2 | SSHC+Z | new_topology | 1a1f2e2d3b6b | evaluated | S2 153 % S4 317 % S6 274 % | c0001 | 0/6 | -1.97 | underpower / slow_start / not_settled / ripple |
| 1 | 3 | doubler+Z | new_topology | f19786fd1b44 | evaluated | S2 88 % S4 245 % S6 169 % | c0002 | 0/6 | -3.96 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 251 % S4 968 % S6 516 % | c0011 | 0/6 | -8.36 | overvoltage / slow_start / not_settled / ripple |
| 2 | 2 | S-SSHI+Z | new_topology | 9a766fc77a63 | screen_failed | S2 61 % S4 -32 % S6 36 % | - | - | - | underpower |
| 2 | 3 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 61 % S4 -32 % S6 36 % | - | - | - | underpower |
| 3 | 1 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 247 % S4 -33 % S6 235 % | - | - | - | underpower |
| 3 | 2 | doubler | new_topology | e107a72a71a0 | evaluated | S2 90 % S4 248 % S6 173 % | c0020 | 0/6 | -12.59 | underpower / slow_start / not_settled / ripple |
| 3 | 3 | P-SSHI+Z | new_topology | 40eae91a637a | evaluated | S2 251 % S4 968 % S6 516 % | c0021 | 1/6 | 33.96 | slow_start / ripple |
| 4 | 1 | SSHC | new_topology | 10f63d854a6d | evaluated | S2 160 % S4 364 % S6 293 % | c0030 | 0/6 | -7.81 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 2 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 4 | 3 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 5 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | duplicate | same as SECE+Z | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |
| 5 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHC+Z | 48 | -1.97 | 30.47 | c0017 | 1/6 |
| c0021 | P-SSHI+Z | 48 | 33.96 | 34.05 | c0065 | 1/6 |
| c0002 | doubler+Z | 48 | -3.96 | 17.38 | c0131 | 0/6 |
| c0030 | SSHC | 48 | -7.81 | 17.30 | c0182 | 0/6 |
| c0011 | P-SSHI | 48 | -8.36 | 17.76 | c0232 | 0/6 |
| c0020 | doubler | 48 | -12.59 | 15.38 | c0272 | 0/6 |

295 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0065**: P-SSHI+Z (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 2.05e-06
L1 L pzp n1 0.00515
S1 S n1 pzn ctrl=G1
G1 SYNC ton=3.33e-05s phase=-0.0116 edges=both
DZ D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 19 | 0.141 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19.2 | 0.162 | 74.7 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 29.4 | 0.0633 | 5.27 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.2 | 0.233 | 11.3 | 69.9 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.9 | 0.175 | 24.2 | 94 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 21.1 | 0.148 | 34.6 | 113 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 14.1 | 0.207 | 24.1 | 81.8 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.39 | 18.1 | 0.118 | 51.8 | 142 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 30.2 | 0.0581 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 20.4 | 0.218 | 55.8 | 110 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0065: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 25 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 81 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.162 | <= 0.15 | -0.08 |
| search | S3 | ripple | 0.0294 | <= 0.02 | -0.47 |
| search | S4 | startup | 0.233 | <= 0.15 | -0.55 |
| search | S5 | startup | 0.175 | <= 0.15 | -0.16 |
| search | S6 | ripple | 0.0211 | <= 0.02 | -0.05 |
| heldout | H1 | startup | 0.207 | <= 0.15 | -0.38 |
| heldout | H3 | ripple | 0.0302 | <= 0.02 | -0.51 |
| heldout | H4 | ripple | 0.0204 | <= 0.02 | -0.02 |
| heldout | H4 | startup | 0.218 | <= 0.15 | -0.45 |
| heldout | H4 | settled | 0.0355 | <= 0.01 | -2.55 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2315 s |
| model calls | 5 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2085 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17045 s |
| simulation wall time | 2314 s |
| screening simulations | 147 |
| screening wall time | 124 s |
| value sizing wall time | 1922 s |
| designs proposed / invalid / duplicate | 13 / 0 / 1 |
| structures / passed the screen | 12 / 6 |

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
