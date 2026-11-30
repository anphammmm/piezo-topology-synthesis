# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/full/seed2`. Stop reason: **search_spec_met**. Selected design: **c0119** (sshi_l_filter).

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
| 1 | 1 | synchronous_bridge | new_topology | b8c15461bdb9 | screen_failed | S2 93 % S4 -49 % S6 139 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_fixed | new_topology | 2ccd779baebc | evaluated | S2 140 % S4 248 % S6 244 % | c0001 | 0/6 | -10.14 | underpower / not_settled / ripple |
| 3 | 1 | sshi_full_bridge_fixed | new_topology | c364d0f2b6ab | evaluated | S2 249 % S4 951 % S6 509 % | c0026 | 0/6 | -12.89 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | full_sshi_bridge | new_topology | c364d0f2b6ab | duplicate | same as c0026 | - | - | - | - |
| 5 | 1 | sshi_fbr_across | new_topology | c364d0f2b6ab | duplicate | same as c0026 | - | - | - | - |
| 6 | 1 | sshi_fbr_lc | new_topology | d0f80e47c331 | evaluated | S2 139 % S4 243 % S6 243 % | c0099 | 0/6 | 21.06 | not_settled / ripple |
| 7 | 1 | sshi_pi_filter | new_topology | a2a8ec0c1662 | evaluated | S2 217 % S4 825 % S6 442 % | c0108 | 1/6 | 34.87 | ripple |
| 8 | 1 | sshi_l_filter | new_topology | 7a87dc7c5d58 | evaluated | S2 229 % S4 825 % S6 433 % | c0117 | 4/6 | 66.53 | not_settled |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 174 | 6545 |
| 2 | 2 | 251 | 9309 |
| 3 | 2 | 157 | 5831 |
| 4 | 1 | 160 | 6011 |
| 5 | 2 | 219 | 8285 |
| 6 | 1 | 190 | 7632 |
| 7 | 1 | 177 | 6922 |
| 8 | 1 | 195 | 7726 |
| 9 | 1 | 167 | 6632 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_fixed | 48 | -10.14 | 56.67 | c0037 | 3/6 |
| c0026 | sshi_full_bridge_fixed | 48 | -12.89 | 68.24 | c0089 | 4/6 |
| c0099 | sshi_fbr_lc | 16 | 21.06 | 51.64 | c0103 | 3/6 |
| c0117 | sshi_l_filter | 8 | 66.53 | 90.61 | c0119 | 6/6 |

126 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0119**: sshi_l_filter (origin size, topology 7a87dc7c5d58)

```
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L_filt L n_rect out 0.00392
C_out C out 0 2.27e-06
Z1 D 0 out DZ33
S1 S pzp nl ctrl=G1
L_sshi L nl pzn 0.01
G1 SYNC ton=5.33e-05s phase=0.0237 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 18.1 | 0.158 | 34.5 | 116 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.35 | 18.3 | 0.182 | 74.6 | 115 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 29.1 | 0.0719 | 5.27 | 238 | ok | ok | ok | ok | ok |
| S4 | 3.36 | 3.37 | 11.4 | 0.263 | 11.3 | 68.6 | ok | ok | ok | ok | ok |
| S5 | 3.37 | 3.38 | 18 | 0.197 | 24.2 | 92.5 | ok | ok | ok | ok | ok |
| S6 | 3.38 | 3.39 | 18.2 | 0.163 | 34.6 | 112 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 13.2 | 0.233 | 24.1 | 80.3 | ok | ok | ok | ok | ok |
| H2 | 3.37 | 3.38 | 19 | 0.136 | 51.7 | 139 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 30.3 | 0.0661 | 1.15 | 298 | ok | ok | ok | ok | ok |
| H4 | 3.27 | 3.33 | 138 | 0.248 | 53.4 | 106 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0119: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **31 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 94 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 31 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.138 | <= 0.05 | -1.75 |
| heldout | H4 | settled | 0.161 | <= 0.02 | -7.05 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2472 s |
| model calls | 12 |
| time in model calls | 1689 s |
| prompt tokens | 55054 |
| completion tokens | 64893 |
| of which reasoning tokens | not reported |
| simulations run | 999 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14267 s |
| simulation wall time | 1936 s |
| screening simulations | 75 |
| screening wall time | 61 s |
| value sizing wall time | 1379 s |
| designs proposed / invalid / duplicate | 8 / 0 / 2 |
| structures / passed the screen | 6 / 5 |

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
