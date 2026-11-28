# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/no_diag/seed4`. Stop reason: **stagnation**. Selected design: **c0069** (filtered_parallel_sshi).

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
| 1 | 1 | parallel_sshi_fixed | new_topology | 40eae91a637a | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0001 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | damped_sshi_fbr_fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | filtered_parallel_sshi |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | filtered_parallel_sshi | new_topology | c2996e3d6878 | evaluated | S2 1849 % S4 3187 % S6 1716 % | c0050 | 1/6 | 3.78 | underpower / ripple |
| 5 | 1 | sshi_lc_filter | new_topology | 797ef4cba6c7 | evaluated | S2 1874 % S4 3257 % S6 1665 % | c0083 | 1/6 | 16.42 | slow_start / not_settled / ripple |
| 6 | 1 | crc_filtered_parallel_sshi | new_topology | 0eed54354b13 | evaluated | S2 2262 % S4 4594 % S6 2542 % | c0100 | 1/6 | 9.71 | underpower / slow_start / not_settled / ripple |
| 7 | 1 | proper_crc_parallel_sshi | new_topology | 1247f489d52e | evaluated | S2 2103 % S4 3742 % S6 2034 % | c0125 | 1/6 | 9.25 | underpower / slow_start / not_settled / ripple |
| 7 | 2 | double_rc_parallel_sshi | new_topology | b118c281ffd6 | evaluated | S2 1990 % S4 3506 % S6 1827 % | c0126 | 1/6 | 7.37 | underpower / slow_start / not_settled / ripple |
| 8 | 1 | double_r_filtered_sshi | new_topology | d95c14a30999 | evaluated | S2 2041 % S4 3612 % S6 1898 % | c0143 | 1/6 | 20.81 | slow_start / not_settled / ripple |
| 9 | 1 | pi_filtered_parallel_sshi | new_topology | 1247f489d52e | duplicate | same as c0125 | - | - | - | - |
| 10 | 1 | direct_sshi_boost |  |  | invalid | S1: ctrl must name a SYNC component (got 'SYNC1') | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 240 | 8537 |
| 2 | 2 | 349 | 12537 |
| 3 | 2 | 243 | 9302 |
| 4 | 2 | 143 | 5261 |
| 5 | 2 | 204 | 7366 |
| 6 | 2 | 125 | 4608 |
| 7 | 2 | 314 | 10898 |
| 8 | 2 | 229 | 8474 |
| 9 | 2 | 86 | 3165 |
| 10 | 2 | 257 | 9813 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | parallel_sshi_fixed | 48 | 7.25 | 79.29 | c0030 | 5/6 |
| c0050 | filtered_parallel_sshi | 48 | 3.78 | 79.55 | c0069 | 5/6 |
| c0083 | sshi_lc_filter | 48 | 16.42 | 51.13 | c0130 | 3/6 |
| c0143 | double_r_filtered_sshi | 48 | 20.81 | 79.41 | c0178 | 5/6 |
| c0100 | crc_filtered_parallel_sshi | 48 | 9.71 | 52.19 | c0246 | 3/6 |

248 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0069**: filtered_parallel_sshi (origin size, topology c2996e3d6878)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=SYNC1
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
R_filt R n_rect out 1.19e+04
C1 C out 0 3.1e-07
D5 D 0 out DZ33
SYNC1 SYNC ton=5.39e-05s phase=0.046 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.34 | 25.7 | 0.113 | 1.11 | 25.7 | ok | ok | ok | ok | ok |
| S2 | 3.33 | 3.34 | 25.8 | 0.113 | 1.63 | 25.7 | ok | ok | ok | ok | ok |
| S3 | 3.37 | 3.39 | 52.3 | 0.0283 | 0.517 | 97 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.3 | 3.31 | 14 | 0.194 | 0.496 | 16.4 | ok | ok | ok | ok | ok |
| S5 | 3.32 | 3.34 | 27.5 | 0.136 | 1.11 | 21.3 | ok | ok | ok | ok | ok |
| S6 | 3.32 | 3.33 | 25.2 | 0.144 | 1.1 | 24.6 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.32 | 3.33 | 20.3 | 0.143 | 0.735 | 21 | ok | ok | ok | ok | ok |
| H2 | 3.33 | 3.34 | 25.5 | 0.0909 | 1.63 | 31 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 50.3 | 0.0243 | 0.113 | 130 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.27 | 3.29 | 43.4 | 0.223 | 1.58 | 23.8 | ok | ok | ok | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0069: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **12 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 31 % |
| S4 | 69 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 50 % |
| H4 | 19 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0523 | <= 0.05 | -0.05 |
| heldout | H3 | ripple | 0.0503 | <= 0.05 | -0.01 |
| heldout | H4 | settled | 0.0774 | <= 0.02 | -2.87 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3100 s |
| model calls | 20 |
| time in model calls | 2190 s |
| prompt tokens | 103419 |
| completion tokens | 79961 |
| of which reasoning tokens | not reported |
| simulations run | 1743 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16690 s |
| simulation wall time | 2285 s |
| screening simulations | 87 |
| screening wall time | 54 s |
| value sizing wall time | 1972 s |
| designs proposed / invalid / duplicate | 11 / 3 / 1 |
| structures / passed the screen | 7 / 7 |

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
