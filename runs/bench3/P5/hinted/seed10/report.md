# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed10`. Stop reason: **stagnation**. Selected design: **c0159** (SSHI_FBR_Dual_PiFilter).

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
| 1 | 1 | SSHI_FBR_Zener | new_topology | 40eae91a637a | evaluated | S2 251 % S4 968 % S6 516 % | c0001 | 0/6 | -5.24 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | SSHI_Half_Zener | new_topology | 6c1b59c2baf5 | evaluated | S2 264 % S4 995 % S6 512 % | c0002 | 0/6 | -5.98 | underpower / slow_start / not_settled / ripple |
| 1 | 3 | FBR_Zener_LargeC | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 2 | 1 | SSHI_FBR_Dual_Flip | new_topology | cde0b8dafcf6 | evaluated | S2 249 % S4 951 % S6 511 % | c0051 | 0/6 | -2.71 | underpower / slow_start / not_settled / ripple |
| 2 | 2 | SSHI_FBR_GND_Flip | new_topology | d895bdb69f09 | evaluated | S2 140 % S4 248 % S6 244 % | c0052 | 0/6 | -12.20 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | Dual_Boost_SSHI | new_topology | 91debbbb1096 | screen_failed | S2 -8 % S4 -56 % S6 -19 % | - | - | - | underpower |
| 4 | 1 | SSHI_FBR_LC_Filter | new_topology | 797ef4cba6c7 | evaluated | S2 234 % S4 852 % S6 491 % | c0133 | 0/6 | 18.28 | slow_start / ripple |
| 5 | 1 | SSHI_FBR_PiFilter | new_topology | 55d1b27ebd06 | evaluated | S2 237 % S4 874 % S6 486 % | c0158 | 0/6 | 20.37 | slow_start / ripple |
| 5 | 2 | SSHI_FBR_Dual_PiFilter | new_topology | ed550d654fa6 | evaluated | S2 249 % S4 955 % S6 512 % | c0159 | 2/6 | 45.18 | slow_start / ripple |
| 6 | 1 | SSHI_FBR_LCL_Filter | new_topology | cc9b1e74fe37 | evaluated | S2 249 % S4 955 % S6 513 % | c0192 | 2/6 | 45.17 | slow_start / ripple |
| 7 | 1 | SSHI_FBR_2ndOrderLC_Filter | new_topology | 1ef2ad9b6218 | evaluated | S2 249 % S4 955 % S6 512 % | c0217 | 0/6 | 17.18 | slow_start / not_settled / ripple |
| 8 | 1 | SSHI_FBR_LC_Filter_DualFlip | new_topology | 7bad8c95f018 | evaluated | S2 249 % S4 955 % S6 513 % | c0226 | 1/6 | 23.79 | slow_start / not_settled / ripple |
| 9 | 1 | SSHI_FBR_Triple_C_Filter | new_topology | 1ef2ad9b6218 | duplicate | same as c0217 | - | - | - | - |
| 10 | 1 | SSHI_FBR_PiFilter_Bypass | new_topology | 582a44837617 | evaluated | S2 249 % S4 955 % S6 512 % | c0251 | 2/6 | 45.18 | slow_start / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 155 | 6530 |
| 2 | 1 | 256 | 10251 |
| 3 | 1 | 192 | 7627 |
| 4 | 1 | 224 | 9000 |
| 5 | 1 | 193 | 7552 |
| 6 | 1 | 172 | 6844 |
| 7 | 1 | 266 | 10610 |
| 8 | 1 | 129 | 5178 |
| 9 | 1 | 181 | 7259 |
| 10 | 1 | 160 | 6487 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_Zener | 48 | -5.24 | 18.48 | c0029 | 0/6 |
| c0051 | SSHI_FBR_Dual_Flip | 48 | -2.71 | 18.57 | c0074 | 0/6 |
| c0002 | SSHI_Half_Zener | 48 | -5.98 | 19.04 | c0142 | 0/6 |
| c0133 | SSHI_FBR_LC_Filter | 8 | 18.28 | 21.99 | c0157 | 0/6 |
| c0159 | SSHI_FBR_Dual_PiFilter | 48 | 45.18 | 22.30 | c0204 | 0/6 |
| c0192 | SSHI_FBR_LCL_Filter | 48 | 45.17 | 32.65 | c0300 | 1/6 |
| c0251 | SSHI_FBR_PiFilter_Bypass | 48 | 45.18 | 22.46 | c0291 | 0/6 |

308 designs evaluated on the search conditions, 11 distinct structures (excluding the reference).

## Selected design

**c0159**: SSHI_FBR_Dual_PiFilter (origin llm, topology ed550d654fa6)

```
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C_rect C n_rect 0 1e-06
L_filter L n_rect out 0.01
C_out C out 0 1e-06
DZ1 D 0 out DZ33
L1 L pzp n1 0.001
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.57e-05s phase=0 edges=pos
L2 L pzn n2 0.001
S2 S n2 pzp ctrl=G2
G2 SYNC ton=1.57e-05s phase=0 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.1 | 0.141 | 34.5 | 119 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 18.4 | 0.159 | 74.8 | 118 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 28.3 | 0.063 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.6 | 0.233 | 11.3 | 70.4 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18 | 0.176 | 24.2 | 94.5 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.8 | 0.144 | 34.6 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 13.4 | 0.207 | 24.1 | 82.3 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 18.9 | 0.119 | 51.8 | 143 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 29.1 | 0.0577 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 18.3 | 0.217 | 55.9 | 111 | ok | ok | ok | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0159: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 62 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 12 % |
| H1 | 0 % |
| H2 | 56 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.159 | <= 0.15 | -0.06 |
| search | S3 | ripple | 0.0283 | <= 0.02 | -0.42 |
| search | S4 | startup | 0.233 | <= 0.15 | -0.55 |
| search | S5 | startup | 0.176 | <= 0.15 | -0.18 |
| heldout | H1 | startup | 0.207 | <= 0.15 | -0.38 |
| heldout | H3 | ripple | 0.0291 | <= 0.02 | -0.45 |
| heldout | H4 | startup | 0.217 | <= 0.15 | -0.45 |
| heldout | H4 | settled | 0.0125 | <= 0.01 | -0.25 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3135 s |
| model calls | 10 |
| time in model calls | 1929 s |
| prompt tokens | 65594 |
| completion tokens | 77338 |
| of which reasoning tokens | not reported |
| simulations run | 2175 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21713 s |
| simulation wall time | 2978 s |
| screening simulations | 159 |
| screening wall time | 84 s |
| value sizing wall time | 2618 s |
| designs proposed / invalid / duplicate | 14 / 0 / 1 |
| structures / passed the screen | 13 / 11 |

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
