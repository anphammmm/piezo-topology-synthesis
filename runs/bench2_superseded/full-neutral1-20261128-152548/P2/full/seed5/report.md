# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/full/seed5`. Stop reason: **stagnation**. Selected design: **c0014** (sshi_fbr).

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
| 1 | 1 | sshi_fbr | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -5.66 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | sync_boost | new_topology | a814429d60b6 | screen_failed | S2 -23 % S4 -108 % S6 -51 % | - | - | - | underpower |
| 2 | 1 | sshi_pos_fbr |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 2 | 2 | sshi_hbr |  |  | invalid | D1: value='DSCH' is not a number / D3: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 3 | 1 | dual_sync_boost |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 4 | 1 | sshi_clamped_fast |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | sshi_fbr_bleed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | sece_with_bleed |  |  | invalid | D1: value='DSCH' is not a number / D_bleed: value='DZ33' is not a number / S1: ctrl must name a SYNC component (got 'SYN | - | - | - | - |
| 7 | 1 | ssh_half_zbleed |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 /  | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 316 | 11246 |
| 2 | 2 | 311 | 11201 |
| 3 | 2 | 250 | 9092 |
| 4 | 2 | 202 | 7235 |
| 5 | 2 | 314 | 11362 |
| 6 | 2 | 242 | 8661 |
| 7 | 2 | 293 | 10780 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr | 48 | -5.66 | 39.80 | c0014 | 2/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0014**: sshi_fbr (origin size, topology 6e6749432f4c)

```
L1 L pzp n_sw 0.00518
S1 S n_sw pzn ctrl=SYNC1
SYNC1 SYNC ton=1.61e-05s phase=0.124 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 6.62e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5 | 5.01 | 20.6 | 0.245 | 11.4 | 57 | ok | ok | ok | ok | ok |
| S2 | 4.6 | 4.61 | 30.5 | 0.365 | 21.1 | 59.8 | ok | ok | ok | ok | ok |
| S3 | 10.9 | 10.9 | 23.2 | 0.0625 | 11.9 | 215 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 3.37 | 3.38 | 11 | - | 2.42 | 24.8 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.25 | 5.26 | 30.8 | 0.261 | 8.35 | 49.5 | ok | ok | ok | ok | **FAIL** |
| S6 | 3.84 | 3.85 | 21.2 | - | 6.69 | 40.4 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.77 | 3.78 | 13.5 | - | 4.31 | 31.7 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 6.02 | 6.03 | 27.9 | 0.153 | 24.1 | 93.3 | ok | **FAIL** | ok | ok | ok |
| H3 | 12.7 | 12.7 | 22.7 | 0.0528 | 7.34 | 289 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 3.74 | 3.77 | 56.3 | - | 9.34 | 62.1 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0014: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 50 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 31 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 10.9 | <= 5.5 | -0.98 |
| search | S3 | settled | 0.0212 | <= 0.02 | -0.06 |
| search | S4 | vout_min | 3.37 | >= 4.5 | -0.25 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0231 | <= 0.02 | -0.16 |
| search | S6 | vout_min | 3.84 | >= 4.5 | -0.15 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.77 | >= 4.5 | -0.16 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 6.03 | <= 5.5 | -0.10 |
| heldout | H3 | vout_max | 12.7 | <= 5.5 | -1.31 |
| heldout | H3 | settled | 0.0264 | <= 0.02 | -0.32 |
| heldout | H4 | vout_min | 3.74 | >= 4.5 | -0.17 |
| heldout | H4 | ripple | 0.0563 | <= 0.05 | -0.13 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2123 s |
| model calls | 14 |
| time in model calls | 1927 s |
| prompt tokens | 54617 |
| completion tokens | 69577 |
| of which reasoning tokens | not reported |
| simulations run | 495 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3430 s |
| simulation wall time | 464 s |
| screening simulations | 27 |
| screening wall time | 17 s |
| value sizing wall time | 269 s |
| designs proposed / invalid / duplicate | 9 / 7 / 0 |
| structures / passed the screen | 2 / 1 |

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
