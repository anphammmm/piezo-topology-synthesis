# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed8`. Stop reason: **stagnation**. Selected design: **c0050** (sync_bridge_LCR_zener).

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
| 1 | 1 | sync_bridge_lc_zener_fixed | new_topology | f5cf98bad746 | evaluated | S2 1376 % S4 584 % S6 1806 % | c0001 | 1/6 | 25.12 | overvoltage / ripple |
| 2 | 1 | sync_rectifier_clamped | new_topology | 11f5fddfea1d | screen_failed | S2 95 % S4 -53 % S6 151 % | - | - | - | underpower |
| 3 | 1 | sync_doubler_lc_zener | new_topology | 75c2e808a5f8 | screen_failed | S2 -10 % S4 -68 % S6 -22 % | - | - | - | underpower |
| 4 | 1 | sync_bridge_zener_pre_filter | new_topology | 296a5f7a15a5 | screen_failed |  | - | - | - | sim_failed |
| 4 | 2 | sync_bridge_large_C | new_topology | b8c15461bdb9 | screen_failed | S2 96 % S4 -36 % S6 145 % | - | - | - | underpower |
| 5 | 1 | sync_doubler_zener | new_topology | 1a9288a8fbde | screen_failed | S2 -8 % S4 -55 % S6 -18 % | - | - | - | underpower |
| 5 | 2 | sync_bridge_C_zener_v2 | new_topology | b8c15461bdb9 | duplicate | same as sync_bridge_large_C | - | - | - | - |
| 5 | 3 | sync_bridge_LCR_zener | new_topology | 8f79a5e4f334 | evaluated | S2 341 % S4 129 % S6 466 % | c0050 | 3/6 | 54.95 | slow_start / ripple |
| 6 | 1 | sshi_diode_bridge | new_topology | c364d0f2b6ab | evaluated | S2 253 % S4 980 % S6 520 % | c0083 | 0/6 | -5.23 | underpower / slow_start / not_settled / ripple |
| 7 | 1 | sync_bridge_pi_filter | new_topology | d6348d6e7360 | screen_failed | S2 102 % S4 2 % S6 160 % | - | - | - | underpower |
| 8 | 1 | sync_bridge_freewheel_LC | new_topology | bc1eff5d1238 | evaluated | S2 424 % S4 554 % S6 791 % | c0148 | 2/6 | 18.49 | sim_failed / ripple |
| 9 | 1 | sync_bridge_pi_lcr_zener | new_topology | 36334250345b | screen_failed | S2 101 % S4 2 % S6 159 % | - | - | - | underpower |
| 10 | 1 | sync_bridge_pi_filter_zener | new_topology | d6348d6e7360 | duplicate | same as sync_bridge_pi_filter | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 261 | 10800 |
| 2 | 1 | 214 | 8733 |
| 3 | 1 | 153 | 6344 |
| 4 | 1 | 240 | 9813 |
| 5 | 2 | 229 | 9370 |
| 6 | 1 | 136 | 5550 |
| 7 | 1 | 176 | 7112 |
| 8 | 1 | 183 | 7306 |
| 9 | 1 | 133 | 5205 |
| 10 | 1 | 164 | 6411 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sync_bridge_lc_zener_fixed | 48 | 25.12 | 54.54 | c0039 | 3/6 |
| c0050 | sync_bridge_LCR_zener | 48 | 54.95 | 54.88 | c0090 | 3/6 |
| c0083 | sshi_diode_bridge | 48 | -5.23 | 22.49 | c0142 | 1/6 |
| c0148 | sync_bridge_freewheel_LC | 24 | 18.49 | 19.29 | c0164 | 1/6 |

173 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0050**: sync_bridge_LCR_zener (origin llm, topology 8f79a5e4f334)

```
S1 S pzp n1 ctrl=G1
S2 S pzn 0 ctrl=G1
S3 S pzn n1 ctrl=G2
S4 S pzp 0 ctrl=G2
G1 SYNC ton=2.22e-05s phase=0 edges=pos
G2 SYNC ton=2.22e-05s phase=0 edges=neg
L1 L n1 n2 0.002
R1 R n2 out 100
C1 C out 0 3e-06
D1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.87 | 2.88 | 16.5 | 0.095 | 25 | 31.2 | ok | ok | ok | ok | ok |
| S2 | 2.59 | 2.61 | 30.5 | 0.1 | 44.9 | 58.5 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.4 | 3.52 | 145 | 0.045 | 5.24 | 580 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.82 | 1.82 | 5.18 | 0.41 | 3.31 | 5.52 | ok | ok | ok | **FAIL** | ok |
| S5 | 2.89 | 2.9 | 17.3 | 0.125 | 17.8 | 23.3 | ok | ok | ok | ok | ok |
| S6 | 2.39 | 2.4 | 14 | 0.125 | 17.3 | 22.1 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.05 | 2.06 | 9.33 | 0.195 | 8.98 | 12.1 | ok | ok | ok | **FAIL** | ok |
| H2 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| H3 | 3.38 | 3.56 | 192 | 0.04 | 1.14 | 994 | ok | ok | **FAIL** | ok | ok |
| H4 | 2.71 | 2.73 | 24.4 | 0.095 | 36.8 | 46.7 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0050: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 88 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 94 % |
| S6 | 81 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0305 | <= 0.02 | -0.53 |
| search | S3 | ripple | 0.145 | <= 0.02 | -6.27 |
| search | S4 | startup | 0.41 | <= 0.15 | -1.73 |
| heldout | H1 | startup | 0.195 | <= 0.15 | -0.30 |
| heldout | H2 | vout_min | not reached | >= 1.8 | -1.00 |
| heldout | H2 | vout_max | not reached | <= 3.6 | -1.00 |
| heldout | H2 | ripple | not reached | <= 0.02 | -1.00 |
| heldout | H2 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H2 | settled | not reached | <= 0.01 | -1.00 |
| heldout | H3 | ripple | 0.192 | <= 0.02 | -8.59 |
| heldout | H4 | ripple | 0.0244 | <= 0.02 | -0.22 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3841 s |
| model calls | 12 |
| time in model calls | 1890 s |
| prompt tokens | 56578 |
| completion tokens | 76644 |
| of which reasoning tokens | not reported |
| simulations run | 1341 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21733 s |
| simulation wall time | 3005 s |
| screening simulations | 135 |
| screening wall time | 96 s |
| value sizing wall time | 2614 s |
| designs proposed / invalid / duplicate | 13 / 0 / 2 |
| structures / passed the screen | 11 / 4 |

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
