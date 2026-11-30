# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed2`. Stop reason: **search_spec_met**. Selected design: **c0115** (sshi_lc_filter_no_crect).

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
| 1 | 1 | dual_inductive_boost | new_topology | ae7543e6b3c0 | screen_failed | S2 -414 % S4 -1343 % S6 -882 % | - | - | - | underpower |
| 2 | 1 | sshi_full_bridge | new_topology | 40eae91a637a | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0001 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | sece_dual_switch | new_topology | 7ff5158ce40f | screen_failed | S2 -380 % S4 -1232 % S6 -562 % | - | - | - | underpower |
| 4 | 1 | dual_inductor_boost | new_topology | fe394ea6c894 | screen_failed | S2 -370 % S4 -1208 % S6 -550 % | - | - | - | underpower |
| 5 | 1 | sshi_filter | new_topology | 55d1b27ebd06 | evaluated | S2 1679 % S4 2611 % S6 1839 % | c0050 | 1/6 | 11.19 | underpower / slow_start / not_settled / ripple |
| 6 | 1 | sshi_semi_sync_rect | new_topology | e5f64e725337 | screen_failed | S2 -1931 % S4 -6268 % S6 -4581 % | - | - | - | underpower |
| 7 | 1 | sshi_lc_filter_no_crect | new_topology | 797ef4cba6c7 | evaluated | S2 2141 % S4 3828 % S6 2012 % | c0099 | 1/6 | 22.33 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 237 | 9594 |
| 2 | 1 | 143 | 5993 |
| 3 | 1 | 192 | 7808 |
| 4 | 1 | 180 | 7406 |
| 5 | 1 | 233 | 9539 |
| 6 | 1 | 258 | 10266 |
| 7 | 1 | 166 | 6464 |
| 8 | 1 | 236 | 8880 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_full_bridge | 48 | 7.25 | 65.47 | c0048 | 4/6 |
| c0050 | sshi_filter | 48 | 11.19 | 65.91 | c0067 | 4/6 |
| c0099 | sshi_lc_filter_no_crect | 16 | 22.33 | 90.59 | c0115 | 6/6 |

116 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0115**: sshi_lc_filter_no_crect (origin size, topology 797ef4cba6c7)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=5.24e-05s phase=0.0299 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L_filter L n_rect out 0.00608
C_out C out 0 4.78e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.34 | 19.6 | 0.159 | 1.11 | 26.2 | ok | ok | ok | ok | ok |
| S2 | 3.33 | 3.34 | 19.7 | 0.162 | 1.63 | 26.2 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 45.6 | 0.0415 | 0.518 | 91.9 | ok | ok | ok | ok | ok |
| S4 | 3.31 | 3.32 | 11.2 | 0.27 | 0.499 | 17 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 20.5 | 0.196 | 1.11 | 21.7 | ok | ok | ok | ok | ok |
| S6 | 3.32 | 3.33 | 18.9 | 0.207 | 1.1 | 24.9 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.33 | 15.7 | 0.2 | 0.737 | 21.5 | ok | ok | ok | ok | ok |
| H2 | 3.34 | 3.35 | 20.2 | 0.128 | 1.64 | 32.1 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 45.1 | 0.0364 | 0.113 | 121 | ok | ok | ok | ok | ok |
| H4 | 3.18 | 3.28 | 204 | 0.303 | 1.49 | 23.8 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0115: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **12 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 88 % |
| S4 | 56 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 94 % |
| H4 | 25 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.204 | <= 0.05 | -3.09 |
| heldout | H4 | settled | 0.22 | <= 0.02 | -10.02 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2393 s |
| model calls | 8 |
| time in model calls | 1645 s |
| prompt tokens | 32230 |
| completion tokens | 65950 |
| of which reasoning tokens | not reported |
| simulations run | 951 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 11895 s |
| simulation wall time | 1599 s |
| screening simulations | 87 |
| screening wall time | 101 s |
| value sizing wall time | 969 s |
| designs proposed / invalid / duplicate | 7 / 0 / 0 |
| structures / passed the screen | 7 / 3 |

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
