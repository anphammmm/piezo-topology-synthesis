# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/full/seed4`. Stop reason: **search_spec_met**. Selected design: **c0158** (sshi_clc_filter).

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
| 1 | 1 | half_wave_sshi |  |  | invalid | D1: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / node pzn is not connected to any com | - | - | - | - |
| 1 | 2 | sece_hybrid |  |  | invalid | D1: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / node pzn is not connected to any com | - | - | - | - |
| 1 | 3 | charge_pump_doubler |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D1: diode model | - | - | - | - |
| 2 | 1 | sshi_fbr_clamp | new_topology | c364d0f2b6ab | evaluated | S2 2143 % S4 3832 % S6 2013 % | c0001 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | doubler_sshi |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | sshi_fbr_filter | new_topology | 7a87dc7c5d58 | evaluated | S2 1874 % S4 3257 % S6 1665 % | c0050 | 1/6 | 16.42 | slow_start / not_settled / ripple |
| 5 | 1 | sshi_rc_filter | new_topology | 50082e7d29c6 | evaluated | S2 1874 % S4 3257 % S6 1663 % | c0067 | 1/6 | 16.42 | slow_start / not_settled / ripple |
| 6 | 1 | sshi_clc_filter | new_topology | a2a8ec0c1662 | evaluated | S2 2342 % S4 4494 % S6 2354 % | c0076 | 1/6 | 9.26 | underpower / slow_start / not_settled / ripple |
| 7 | 1 | sshi_greinacher_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D5: value='DZ33' is not a number / D1: diode model | - | - | - | - |
| 7 | 2 | sshi_fbr_pi_refined |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 1 | sshi_fbr_double_l_filter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 306 | 11281 |
| 2 | 1 | 235 | 8458 |
| 3 | 2 | 252 | 8893 |
| 4 | 2 | 214 | 7540 |
| 5 | 2 | 250 | 8798 |
| 6 | 2 | 154 | 5471 |
| 7 | 2 | 330 | 11456 |
| 8 | 2 | 217 | 7965 |
| 9 | 1 | 190 | 6793 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_clamp | 48 | 7.25 | 79.29 | c0030 | 5/6 |
| c0050 | sshi_fbr_filter | 48 | 16.42 | 79.38 | c0061 | 5/6 |
| c0067 | sshi_rc_filter | 48 | 16.42 | 52.15 | c0128 | 3/6 |
| c0076 | sshi_clc_filter | 16 | 9.26 | 90.59 | c0158 | 6/6 |

165 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0158**: sshi_clc_filter (origin size, topology a2a8ec0c1662)

```
S1 S pzp n1 ctrl=SYNC1
L1 L n1 pzn 0.000188
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C n_rect 0 1.66e-07
L2 L n_rect out 0.00552
Cout C out 0 2.59e-07
D5 D 0 out DZ33
SYNC1 SYNC ton=7.6e-06s phase=0.00976 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.34 | 22.1 | 0.142 | 1.11 | 26.6 | ok | ok | ok | ok | ok |
| S2 | 3.33 | 3.34 | 22.2 | 0.143 | 1.63 | 26.6 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 47.8 | 0.0365 | 0.518 | 93.8 | ok | ok | ok | ok | ok |
| S4 | 3.31 | 3.32 | 12.8 | 0.24 | 0.498 | 17.2 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 23.2 | 0.172 | 1.11 | 22.1 | ok | ok | ok | ok | ok |
| S6 | 3.33 | 3.34 | 22.2 | 0.168 | 1.11 | 26.1 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.33 | 17.8 | 0.178 | 0.737 | 21.9 | ok | ok | ok | ok | ok |
| H2 | 3.33 | 3.34 | 20.9 | 0.119 | 1.63 | 31.6 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 46.6 | 0.0318 | 0.113 | 123 | ok | ok | ok | ok | ok |
| H4 | 3.29 | 3.31 | 55 | 0.263 | 1.59 | 25.1 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0158: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **38 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 69 % |
| S4 | 69 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 94 % |
| H3 | 81 % |
| H4 | 38 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.055 | <= 0.05 | -0.10 |
| heldout | H4 | settled | 0.131 | <= 0.02 | -5.53 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2603 s |
| model calls | 16 |
| time in model calls | 2148 s |
| prompt tokens | 82811 |
| completion tokens | 76655 |
| of which reasoning tokens | not reported |
| simulations run | 1209 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12486 s |
| simulation wall time | 1759 s |
| screening simulations | 51 |
| screening wall time | 25 s |
| value sizing wall time | 1517 s |
| designs proposed / invalid / duplicate | 11 / 7 / 0 |
| structures / passed the screen | 4 / 4 |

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
