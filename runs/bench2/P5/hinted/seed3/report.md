# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/hinted/seed3`. Stop reason: **stagnation**. Selected design: **c0012** (sshi_fbr_pi_zener).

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
| 1 | 1 | sshi_fbr_zener | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 1/6 | 12.24 | slow_start / not_settled / ripple |
| 1 | 2 | sshi_fbr_lc_zener | new_topology | 797ef4cba6c7 | evaluated | S2 249 % S4 950 % S6 509 % | c0002 | 0/6 | 19.73 | ripple |
| 1 | 3 | sshi_half_zener | new_topology | aa5d46c1ec9a | evaluated | S2 257 % S4 1004 % S6 490 % | c0003 | 0/6 | -7.46 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | sshi_fbr_pi_zener | new_topology | 55d1b27ebd06 | evaluated | S2 249 % S4 950 % S6 509 % | c0012 | 1/6 | 33.07 | slow_start / ripple |
| 3 | 1 | sshi_fbr_double_l_zener | new_topology | 97036d946b55 | evaluated | S2 249 % S4 950 % S6 509 % | c0045 | 1/6 | 33.07 | slow_start / ripple |
| 4 | 1 | sshi_fbr_pi_filter_zener | new_topology | 55d1b27ebd06 | duplicate | same as c0012 | - | - | - | - |
| 5 | 1 | sshi_fbr_cap_mult_zener | new_topology | debd19c5857e | evaluated | S2 248 % S4 945 % S6 507 % | c0086 | 1/6 | 33.05 | slow_start / ripple |
| 6 | 1 | sshi_sync_pump_zener | new_topology | 651bafb766b2 | screen_failed | S2 -55 % S4 -365 % S6 -120 % | - | - | - | underpower |
| 7 | 1 | hybrid_sshi_sync_transfer | new_topology | 96ed2feecb0a | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 219 | 8395 |
| 2 | 1 | 130 | 5039 |
| 3 | 1 | 172 | 6777 |
| 4 | 1 | 230 | 8940 |
| 5 | 1 | 229 | 8918 |
| 6 | 1 | 240 | 9045 |
| 7 | 1 | 237 | 8746 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | sshi_fbr_lc_zener | 48 | 19.73 | 30.46 | c0166 | 1/6 |
| c0012 | sshi_fbr_pi_zener | 48 | 33.07 | 22.41 | c0054 | 0/6 |
| c0045 | sshi_fbr_double_l_zener | 48 | 33.07 | 31.76 | c0101 | 1/6 |
| c0086 | sshi_fbr_cap_mult_zener | 48 | 33.05 | 22.56 | c0127 | 0/6 |

199 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0012**: sshi_fbr_pi_zener (origin llm, topology 55d1b27ebd06)

```
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.97e-05s phase=0 edges=both
C_rect C n_rect 0 1e-06
L2 L n_rect out 0.01
C1 C out 0 1e-06
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 19.8 | 0.137 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 20.2 | 0.157 | 74.7 | 117 | ok | ok | **FAIL** | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 30.3 | 0.0623 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.8 | 0.227 | 11.3 | 69.9 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 19.6 | 0.171 | 24.2 | 94.1 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 21.2 | 0.143 | 34.6 | 114 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 14.7 | 0.202 | 24.1 | 81.8 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 20.2 | 0.115 | 51.8 | 142 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 31 | 0.0571 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 20.5 | 0.213 | 55.8 | 110 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0012: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 62 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 38 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0202 | <= 0.02 | -0.01 |
| search | S2 | startup | 0.157 | <= 0.15 | -0.05 |
| search | S3 | ripple | 0.0303 | <= 0.02 | -0.52 |
| search | S4 | startup | 0.227 | <= 0.15 | -0.52 |
| search | S5 | startup | 0.171 | <= 0.15 | -0.14 |
| search | S6 | ripple | 0.0212 | <= 0.02 | -0.06 |
| heldout | H1 | startup | 0.202 | <= 0.15 | -0.34 |
| heldout | H2 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H3 | ripple | 0.031 | <= 0.02 | -0.55 |
| heldout | H4 | ripple | 0.0205 | <= 0.02 | -0.03 |
| heldout | H4 | startup | 0.213 | <= 0.15 | -0.42 |
| heldout | H4 | settled | 0.0232 | <= 0.01 | -1.32 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3177 s |
| model calls | 7 |
| time in model calls | 1457 s |
| prompt tokens | 42894 |
| completion tokens | 55860 |
| of which reasoning tokens | not reported |
| simulations run | 1461 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21709 s |
| simulation wall time | 2957 s |
| screening simulations | 99 |
| screening wall time | 53 s |
| value sizing wall time | 2649 s |
| designs proposed / invalid / duplicate | 9 / 0 / 1 |
| structures / passed the screen | 8 / 6 |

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
