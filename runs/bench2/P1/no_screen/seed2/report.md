# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P1/no_screen/seed2`. Stop reason: **stagnation**. Selected design: **c0085** (sshi_inductor_flip_fixed).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | fbr_clamp |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 2 | ssh_rectifier |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 1 | 3 | half_bridge_sync |  |  | invalid | D3: value='DSCH' is not a number / D4: value='DSCH' is not a number / D5: value='DZ33' is not a number / D3: diode model | - | - | - | - |
| 2 | 1 | sync_bridge_clamp | new_topology | b8c15461bdb9 | evaluated |  | c0001 | 0/6 | 11.54 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | sshi_fbr_clamp | new_topology | c157eb0b2087 | evaluated |  | c0050 | 0/6 | 6.45 | pinned |
| 4 | 1 | sshi_half_bridge |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DZ33' is not a number / SYNC1: value='t | - | - | - | - |
| 4 | 2 | sshi_sync_half |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DZ33' is not a number / SYNC1: value='ton=0.001,phase=0,edges=both' is not | - | - | - | - |
| 5 | 1 | sshi_diode_bridge |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | sync_bridge_lc_filter |  |  | invalid | D1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 7 | 1 | dual_phase_boost_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DZ33' is not a number / S1: ctrl must n | - | - | - | - |
| 8 | 1 | sshi_inductor_flip_fixed | new_topology | 40eae91a637a | evaluated |  | c0051 | 0/6 | -10.02 | underpower / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 282 | 10761 |
| 2 | 1 | 223 | 8077 |
| 3 | 2 | 232 | 8076 |
| 4 | 2 | 268 | 9395 |
| 5 | 2 | 242 | 8601 |
| 6 | 2 | 225 | 8195 |
| 7 | 2 | 324 | 11579 |
| 8 | 2 | 278 | 9925 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sync_bridge_clamp | 48 | 11.54 | 54.18 | c0036 | 3/6 |
| c0051 | sshi_inductor_flip_fixed | 48 | -10.02 | 79.34 | c0085 | 5/6 |

100 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0085**: sshi_inductor_flip_fixed (origin size, topology 40eae91a637a)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=SYNC1
SYNC1 SYNC ton=0.000254s phase=0.107 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 9.9e-07
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.36 | 40.1 | 0.103 | 33.8 | 73.9 | ok | ok | ok | ok | ok |
| S2 | 2.55 | 2.57 | 46.2 | 0.133 | 43.4 | 60 | ok | ok | ok | ok | ok |
| S3 | 3.39 | 3.41 | 59.7 | 0.0421 | 5.22 | 163 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.31 | 3.32 | 17.2 | 0.184 | 11 | 39.7 | ok | ok | ok | ok | ok |
| S5 | 3.34 | 3.36 | 40.1 | 0.123 | 23.7 | 60 | ok | ok | ok | ok | ok |
| S6 | 3.03 | 3.04 | 40.4 | 0.118 | 27.7 | 55 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.29 | 3.3 | 31.2 | 0.163 | 23 | 47.8 | ok | ok | ok | ok | **FAIL** |
| H2 | 3.01 | 3.03 | 37 | 0.0944 | 41.2 | 63.6 | ok | ok | ok | ok | ok |
| H3 | 3.38 | 3.4 | 57.7 | 0.0375 | 1.14 | 207 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.08 | 2.1 | 50.5 | 0.254 | 21.6 | 47.1 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0085: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 81 % |
| S3 | 0 % |
| S4 | 44 % |
| S5 | 88 % |
| S6 | 100 % |
| H1 | 50 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 31 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0597 | <= 0.05 | -0.19 |
| heldout | H1 | settled | 0.0284 | <= 0.02 | -0.42 |
| heldout | H3 | ripple | 0.0577 | <= 0.05 | -0.15 |
| heldout | H4 | ripple | 0.0505 | <= 0.05 | -0.01 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2586 s |
| model calls | 15 |
| time in model calls | 2075 s |
| prompt tokens | 62095 |
| completion tokens | 74609 |
| of which reasoning tokens | not reported |
| simulations run | 768 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 5333 s |
| simulation wall time | 721 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 525 s |
| designs proposed / invalid / duplicate | 11 / 8 / 0 |
| structures / passed the screen | 3 / 0 |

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
