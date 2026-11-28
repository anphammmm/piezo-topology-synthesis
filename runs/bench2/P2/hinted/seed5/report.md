# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/hinted/seed5`. Stop reason: **round_budget**. Selected design: **c0247** (psshi_fbr_lc_clamp).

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
| 1 | 1 | psshi_fbr | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -5.66 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | sep_sym | new_topology | 2073eb017234 | screen_failed | S2 -22 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 1 | 3 | psshi_half | new_topology | ccf98a9c601d | screen_failed | S2 -10 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_shunt | new_topology | fdb0699ec21f | screen_failed | S2 -86 % S4 -1731 % S6 -368 % | - | - | - | underpower |
| 2 | 2 | half_sshi_fbr | new_topology | 38082741481a | evaluated | S2 288 % S4 122 % S6 375 % | c0042 | 0/6 | -15.55 | pinned |
| 3 | 1 | sece_boost | new_topology | 2c10dd79b66d | screen_failed | S2 -23 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 4 | 1 | psshi_fbr_clamped | modify_topology | 4294db5e5d10 | evaluated | S2 567 % S4 1588 % S6 1113 % | c0051 | 0/6 | -4.69 | overvoltage / not_settled / ripple |
| 5 | 1 | psshi_fbr_zshunt | new_topology | 8bb63dcbf451 | evaluated | S2 370 % S4 787 % S6 669 % | c0092 | 0/6 | -2.71 | overvoltage / not_settled / ripple |
| 6 | 1 | psshi_fbr_smart_clamp | new_topology | 95c200acb44c | evaluated | S2 632 % S4 1645 % S6 738 % | c0133 | 4/6 | 68.29 | overvoltage / slow_start |
| 7 | 1 | psshi_fbr_dual_clamp | new_topology | bc1325104828 | screen_failed | S2 -562 % S4 -3956 % S6 -2088 % | - | - | - | underpower |
| 8 | 1 | psshi_fbr_lc_clamp | new_topology | cfb0ceb2ce2a | evaluated | S2 631 % S4 1642 % S6 741 % | c0198 | 4/6 | 68.40 | overvoltage / slow_start |
| 9 | 1 | psshi_fbr_pi_clamp | new_topology | 3b779abbaa67 | evaluated | S2 632 % S4 1644 % S6 737 % | c0207 | 1/6 | 31.18 | overvoltage / slow_start / not_settled / ripple |
| 10 | 1 | psshi_fbr_lc_hard_clamp | new_topology | 042a4f0c29dd | screen_failed | S2 -308829 % S4 -1451711 % S6 -757911 % | - | - | - | underpower |
| 11 | 1 | psshi_fbr_pi_filter_clamp | new_topology | 3b779abbaa67 | duplicate | same as c0207 | - | - | - | - |
| 12 | 1 | psshi_fbr_clamp_2d | new_topology | 61a7228dcf53 | screen_failed | S2 -2164 % S4 -10171 % S6 -5164 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 263 | 10278 |
| 2 | 1 | 233 | 8858 |
| 3 | 1 | 229 | 8765 |
| 4 | 1 | 231 | 8721 |
| 5 | 1 | 237 | 9305 |
| 6 | 1 | 218 | 8478 |
| 7 | 1 | 207 | 8117 |
| 8 | 1 | 202 | 7903 |
| 9 | 1 | 132 | 5200 |
| 10 | 1 | 137 | 5352 |
| 11 | 1 | 150 | 6036 |
| 12 | 1 | 241 | 9453 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | psshi_fbr | 48 | -5.66 | 39.80 | c0014 | 2/6 |
| c0051 | psshi_fbr_clamped | 48 | -4.69 | 50.83 | c0069 | 3/6 |
| c0092 | psshi_fbr_zshunt | 48 | -2.71 | 13.39 | c0182 | 0/6 |
| c0133 | psshi_fbr_smart_clamp | 48 | 68.29 | 78.31 | c0169 | 5/6 |
| c0198 | psshi_fbr_lc_clamp | 48 | 68.40 | 90.42 | c0247 | 6/6 |

248 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0247**: psshi_fbr_lc_clamp (origin size, topology cfb0ceb2ce2a)

```
L1 L pzp n1 0.00341
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.81e-05s phase=-0.00515 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L_filt L n_rect out 0.01
C1 C out 0 1.85e-06
R_clamp R out nc1 5.71e+03
Dc1 D nc1 nc2 DSI
Dc2 D nc2 nc3 DSI
Dc3 D nc3 nc4 DSI
DZ_clamp D 0 nc4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.87 | 4.88 | 25 | 0.247 | 10.8 | 199 | ok | ok | ok | ok | ok |
| S2 | 4.84 | 4.85 | 25 | 0.257 | 23.4 | 198 | ok | ok | ok | ok | ok |
| S3 | 5.22 | 5.24 | 46.7 | 0.117 | 2.73 | 429 | ok | ok | ok | ok | ok |
| S4 | 4.73 | 4.74 | 17.6 | 0.382 | 4.76 | 129 | ok | ok | ok | ok | ok |
| S5 | 4.81 | 4.82 | 25.9 | 0.297 | 7.01 | 164 | ok | ok | ok | ok | ok |
| S6 | 4.59 | 4.6 | 27.6 | 0.283 | 9.56 | 183 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.77 | 4.77 | 19.5 | 0.337 | 6.88 | 146 | ok | ok | ok | ok | ok |
| H2 | 4.92 | 4.93 | 24.1 | 0.211 | 16.1 | 235 | ok | ok | ok | ok | ok |
| H3 | 5.63 | 5.66 | 54.3 | 0.103 | 1.44 | 553 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.33 | 4.34 | 24.5 | - | 12.5 | 171 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0247: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 56 % |
| S4 | 69 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.66 | <= 5.5 | -0.03 |
| heldout | H3 | ripple | 0.0543 | <= 0.05 | -0.09 |
| heldout | H4 | vout_min | 4.33 | >= 4.5 | -0.04 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3769 s |
| model calls | 12 |
| time in model calls | 2481 s |
| prompt tokens | 68788 |
| completion tokens | 96466 |
| of which reasoning tokens | not reported |
| simulations run | 1827 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22661 s |
| simulation wall time | 3028 s |
| screening simulations | 171 |
| screening wall time | 94 s |
| value sizing wall time | 2485 s |
| designs proposed / invalid / duplicate | 15 / 0 / 1 |
| structures / passed the screen | 14 / 7 |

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
