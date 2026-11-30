# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed1`. Stop reason: **round_budget**. Selected design: **c0228** (sshi_fbr_double_l_pi_bypass).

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
| 1 | 1 | p_sshi_fbr_zener | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -13.62 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | p_sshi_fbr_lc_zener | new_topology | 797ef4cba6c7 | evaluated | S2 249 % S4 950 % S6 509 % | c0002 | 0/6 | -5.25 | underpower / slow_start / not_settled / ripple |
| 1 | 3 | s_sshi_fbr_zener | new_topology | 3bc74616a622 | evaluated | S2 174 % S4 457 % S6 333 % | c0003 | 0/6 | -13.84 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | sync_boost_harvester | new_topology | 2c7f143a90f6 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 3 | 1 | sshi_fbr_pi_filter | new_topology | 55d1b27ebd06 | evaluated | S2 254 % S4 983 % S6 521 % | c0044 | 0/6 | 19.39 | slow_start / not_settled / ripple |
| 4 | 1 | sshi_fbr_pi_bypass | modify_topology | 443ea8ff7b83 | evaluated | S2 254 % S4 983 % S6 521 % | c0077 | 0/6 | 19.39 | slow_start / not_settled / ripple |
| 5 | 1 | sshi_fbr_lc_optimized | new_topology | 797ef4cba6c7 | duplicate | same as c0002 | - | - | - | - |
| 6 | 1 | sshi_fbr_double_l_pi | new_topology | f730eb7df4bc | evaluated | S2 251 % S4 969 % S6 516 % | c0134 | 2/6 | 45.10 | slow_start / ripple |
| 7 | 1 | sshi_fbr_pi_filter_bypass | new_topology | 9e4d1a5bf9b8 | evaluated | S2 251 % S4 969 % S6 516 % | c0159 | 0/6 | 17.13 | slow_start / not_settled / ripple |
| 8 | 1 | sshi_fbr_lclc_bypass | new_topology | efaf82ddbf76 | evaluated | S2 251 % S4 969 % S6 516 % | c0192 | 0/6 | 17.13 | slow_start / not_settled / ripple |
| 9 | 1 | sshi_fbr_double_l_pi_bypass | new_topology | 2dd96c3d24e1 | evaluated | S2 251 % S4 969 % S6 516 % | c0201 | 2/6 | 45.10 | slow_start / ripple |
| 9 | 2 | sshi_fbr_lclc_bypass | new_topology | efaf82ddbf76 | duplicate | same as c0192 | - | - | - | - |
| 10 | 1 | sshi_fbr_lcl_filter_bypass | new_topology | efaf82ddbf76 | duplicate | same as c0192 | - | - | - | - |
| 11 | 1 | sshi_fbr_lcl_filter_bypass | new_topology | 7c6f3eefc14c | evaluated | S2 251 % S4 968 % S6 516 % | c0242 | 1/6 | 34.23 | slow_start / ripple |
| 12 | 1 | sshi_fbr_clclc_filter | new_topology | 5c879d07024a | evaluated | S2 251 % S4 969 % S6 516 % | c0267 | 0/6 | 17.67 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 224 | 9061 |
| 2 | 1 | 197 | 7347 |
| 3 | 1 | 200 | 7870 |
| 4 | 1 | 202 | 7808 |
| 5 | 1 | 136 | 5102 |
| 6 | 1 | 228 | 8601 |
| 7 | 1 | 154 | 5969 |
| 8 | 1 | 174 | 6383 |
| 9 | 1 | 186 | 6714 |
| 10 | 1 | 112 | 4313 |
| 11 | 1 | 126 | 4751 |
| 12 | 1 | 152 | 5699 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | p_sshi_fbr_lc_zener | 48 | -5.25 | 18.48 | c0036 | 0/6 |
| c0044 | sshi_fbr_pi_filter | 48 | 19.39 | 21.94 | c0073 | 0/6 |
| c0077 | sshi_fbr_pi_bypass | 48 | 19.39 | 22.21 | c0124 | 0/6 |
| c0134 | sshi_fbr_double_l_pi | 48 | 45.10 | 34.27 | c0179 | 1/6 |
| c0201 | sshi_fbr_double_l_pi_bypass | 48 | 45.10 | 45.25 | c0228 | 2/6 |
| c0242 | sshi_fbr_lcl_filter_bypass | 48 | 34.23 | 34.15 | c0293 | 1/6 |
| c0267 | sshi_fbr_clclc_filter | 48 | 17.67 | 20.07 | c0340 | 0/6 |

348 designs evaluated on the search conditions, 11 distinct structures (excluding the reference).

## Selected design

**c0228**: sshi_fbr_double_l_pi_bypass (origin size, topology 2dd96c3d24e1)

```
L1 L pzp n1 0.0035
S1 S n1 pzn ctrl=G1
G1 SYNC ton=3.05e-05s phase=0.00194 edges=both
D1 D pzp n2 DSCH
D2 D pzn n2 DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C n2 0 5.44e-07
L2 L n2 n3 0.01
L3 L n3 out 0.00581
Cout C out 0 1.45e-06
D5 D n2 out DSCH
Dz D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 19.1 | 0.137 | 34.5 | 119 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19.4 | 0.154 | 74.8 | 118 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 29.5 | 0.0621 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.3 | 0.224 | 11.3 | 70.2 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.9 | 0.17 | 24.2 | 94.4 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.9 | 0.141 | 34.6 | 115 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 14.1 | 0.198 | 24.1 | 82.2 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 20.4 | 0.115 | 51.8 | 142 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 30.2 | 0.057 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 19.1 | 0.209 | 55.9 | 111 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0228: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 25 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 25 % |
| H1 | 0 % |
| H2 | 38 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.154 | <= 0.15 | -0.03 |
| search | S3 | ripple | 0.0295 | <= 0.02 | -0.48 |
| search | S4 | startup | 0.224 | <= 0.15 | -0.49 |
| search | S5 | startup | 0.17 | <= 0.15 | -0.14 |
| heldout | H1 | startup | 0.198 | <= 0.15 | -0.32 |
| heldout | H2 | ripple | 0.0204 | <= 0.02 | -0.02 |
| heldout | H3 | ripple | 0.0302 | <= 0.02 | -0.51 |
| heldout | H4 | startup | 0.209 | <= 0.15 | -0.39 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3759 s |
| model calls | 12 |
| time in model calls | 2090 s |
| prompt tokens | 76304 |
| completion tokens | 79618 |
| of which reasoning tokens | not reported |
| simulations run | 2403 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 26220 s |
| simulation wall time | 3533 s |
| screening simulations | 147 |
| screening wall time | 89 s |
| value sizing wall time | 3122 s |
| designs proposed / invalid / duplicate | 15 / 0 / 3 |
| structures / passed the screen | 12 / 11 |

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
