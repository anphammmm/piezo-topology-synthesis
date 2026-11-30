# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed9`. Stop reason: **stagnation**. Selected design: **c0075** (sshi_fbr_double_smooth).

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
| 1 | 1 | sshi_fbr_zener | new_topology | 40eae91a637a | evaluated | S2 251 % S4 967 % S6 515 % | c0001 | 1/6 | 12.24 | slow_start / not_settled / ripple |
| 1 | 2 | fbr_zener | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 1 | 3 | sshi_half_zener | new_topology | a1a74cee8d90 | screen_failed | S2 -4 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 2 | 1 | sshi_greinacher_zener | new_topology | a083de3687b6 | screen_failed | S2 -4 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 2 | 2 | sshi_fbr_smooth | modify_topology | c2996e3d6878 | evaluated | S2 251 % S4 967 % S6 515 % | c0042 | 0/6 | 20.07 | ripple |
| 3 | 1 | sshi_fbr_double_smooth | modify_topology | b118c281ffd6 | evaluated | S2 251 % S4 967 % S6 515 % | c0075 | 2/6 | 45.32 | slow_start / ripple |
| 4 | 1 | sshi_fbr_lc_filter | new_topology | 797ef4cba6c7 | evaluated | S2 251 % S4 967 % S6 515 % | c0100 | 0/6 | 20.05 | ripple |
| 5 | 1 | sshi_fbr_zener_internal_smooth | modify_topology | 4361cf5a2ec6 | evaluated | S2 251 % S4 967 % S6 515 % | c0133 | 2/6 | 45.31 | slow_start / ripple |
| 6 | 1 | sshi_fbr_lc_filter | new_topology | 797ef4cba6c7 | duplicate | same as c0100 | - | - | - | - |
| 6 | 2 | sshi_fbr_clc_filter | new_topology | 55d1b27ebd06 | evaluated | S2 251 % S4 967 % S6 515 % | c0158 | 0/6 | 22.74 | slow_start / ripple |
| 7 | 1 | sshi_fbr_triple_smooth | new_topology | 589fb7662f46 | evaluated | S2 251 % S4 967 % S6 515 % | c0199 | 1/6 | 32.33 | ripple |
| 8 | 1 | sshi_fbr_lc_filter | new_topology | 797ef4cba6c7 | duplicate | same as c0100 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 173 | 6875 |
| 2 | 1 | 214 | 8339 |
| 3 | 1 | 158 | 6066 |
| 4 | 1 | 145 | 5700 |
| 5 | 1 | 182 | 7181 |
| 6 | 1 | 132 | 5222 |
| 7 | 1 | 186 | 7056 |
| 8 | 1 | 95 | 3818 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_zener | 48 | 12.24 | 23.40 | c0045 | 1/6 |
| c0042 | sshi_fbr_smooth | 32 | 20.07 | 21.95 | c0071 | 0/6 |
| c0075 | sshi_fbr_double_smooth | 48 | 45.32 | 45.23 | c0112 | 2/6 |
| c0133 | sshi_fbr_zener_internal_smooth | 48 | 45.31 | 34.21 | c0160 | 1/6 |
| c0158 | sshi_fbr_clc_filter | 48 | 22.74 | 32.43 | c0268 | 1/6 |
| c0199 | sshi_fbr_triple_smooth | 48 | 32.33 | 32.30 | c0225 | 1/6 |

280 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0075**: sshi_fbr_double_smooth (origin llm, topology b118c281ffd6)

```
L1 L pzp n1 0.005
S1 S n1 pzn ctrl=G1
G1 SYNC ton=3.51e-05s phase=0 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
R1 R n_rect n_filt 100
C1 C n_filt 0 1e-06
R2 R n_filt out 100
Cout C out 0 1e-06
Dz D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.4 | 0.137 | 34.5 | 119 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 18.9 | 0.155 | 74.8 | 118 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 28 | 0.0622 | 5.27 | 243 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.9 | 0.225 | 11.3 | 70.2 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.4 | 0.171 | 24.2 | 94.5 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.9 | 0.142 | 34.6 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 13.7 | 0.198 | 24.1 | 82.2 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 18.7 | 0.115 | 51.8 | 143 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 28.5 | 0.0571 | 1.15 | 304 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 18.8 | 0.212 | 55.9 | 111 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0075: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 62 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 6 % |
| H1 | 0 % |
| H2 | 75 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.155 | <= 0.15 | -0.03 |
| search | S3 | ripple | 0.028 | <= 0.02 | -0.40 |
| search | S4 | startup | 0.225 | <= 0.15 | -0.50 |
| search | S5 | startup | 0.171 | <= 0.15 | -0.14 |
| heldout | H1 | startup | 0.198 | <= 0.15 | -0.32 |
| heldout | H3 | ripple | 0.0285 | <= 0.02 | -0.43 |
| heldout | H4 | startup | 0.212 | <= 0.15 | -0.41 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2151 s |
| model calls | 8 |
| time in model calls | 1284 s |
| prompt tokens | 44840 |
| completion tokens | 50257 |
| of which reasoning tokens | not reported |
| simulations run | 1971 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14486 s |
| simulation wall time | 1977 s |
| screening simulations | 123 |
| screening wall time | 68 s |
| value sizing wall time | 1672 s |
| designs proposed / invalid / duplicate | 12 / 0 / 2 |
| structures / passed the screen | 10 / 7 |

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
