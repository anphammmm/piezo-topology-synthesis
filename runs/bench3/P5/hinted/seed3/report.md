# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed3`. Stop reason: **stagnation**. Selected design: **c0110** (sshi_fbr_pi_filter).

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
| 1 | 2 | fbr_zener_simple | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_lc_filter | new_topology | 797ef4cba6c7 | evaluated | S2 249 % S4 950 % S6 509 % | c0026 | 0/6 | 19.74 | ripple |
| 3 | 1 | sshi_fbr_zener_optimized | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 4 | 1 | sshi_fbr_pi_filter | new_topology | 55d1b27ebd06 | evaluated | S2 252 % S4 975 % S6 519 % | c0067 | 2/6 | 45.30 | slow_start / ripple |
| 5 | 1 | sshi_pfz_lc | new_topology | d31ca194a3e3 | evaluated | S2 252 % S4 975 % S6 519 % | c0100 | 0/6 | 20.28 | ripple |
| 5 | 2 | sshi_pfz_pi | new_topology | f175c6f663a5 | evaluated | S2 252 % S4 975 % S6 519 % | c0101 | 0/6 | 22.55 | slow_start / ripple |
| 6 | 1 | sshi_fbr_sw_cap | new_topology | b25db282a44a | evaluated | S2 247 % S4 944 % S6 505 % | c0134 | 0/6 | 13.32 | slow_start / ripple |
| 7 | 1 | sshi_fbr_zener_pi | new_topology | 70632d37f9ee | evaluated | S2 245 % S4 964 % S6 499 % | c0175 | 0/6 | -16.47 | underpower / ripple |
| 8 | 1 | sshi_fbr_double_lc | new_topology | 5c879d07024a | evaluated | S2 253 % S4 979 % S6 520 % | c0192 | 0/6 | 19.37 | slow_start / not_settled / ripple |
| 8 | 2 | sshi_fbr_zener_mid | new_topology | bc1ea7a2a638 | evaluated | S2 253 % S4 979 % S6 520 % | c0193 | 0/6 | 19.36 | slow_start / not_settled / ripple |
| 8 | 3 | sshi_fbr_lc_double | new_topology | 97036d946b55 | evaluated | S2 253 % S4 979 % S6 520 % | c0194 | 2/6 | 45.33 | slow_start / ripple |
| 9 | 1 | sshi_fbr_clclc | new_topology | 5c879d07024a | duplicate | same as c0192 | - | - | - | - |
| 9 | 2 | sshi_fbr_clc_zener_mid | new_topology | bc1ea7a2a638 | duplicate | same as c0193 | - | - | - | - |
| 10 | 1 | sshi_fbr_buck_filter | new_topology | e2d6c8cac00e | evaluated | S2 244 % S4 920 % S6 472 % | c0211 | 0/6 | 5.82 | slow_start / not_settled / ripple |
| 11 | 1 | sshi_fbr_lc_simple | new_topology | 797ef4cba6c7 | duplicate | same as c0026 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 155 | 6186 |
| 2 | 1 | 164 | 6333 |
| 3 | 1 | 187 | 7047 |
| 4 | 1 | 210 | 8293 |
| 5 | 1 | 188 | 7363 |
| 6 | 1 | 215 | 8133 |
| 7 | 1 | 215 | 8001 |
| 8 | 1 | 270 | 9392 |
| 9 | 1 | 201 | 7404 |
| 10 | 1 | 235 | 8515 |
| 11 | 1 | 216 | 8300 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_zener | 48 | 12.24 | 22.12 | c0023 | 0/6 |
| c0026 | sshi_fbr_lc_filter | 16 | 19.74 | 19.15 | c0065 | 0/6 |
| c0067 | sshi_fbr_pi_filter | 48 | 45.30 | 45.39 | c0110 | 2/6 |
| c0101 | sshi_pfz_pi | 48 | 22.55 | 32.35 | c0126 | 1/6 |
| c0100 | sshi_pfz_lc | 24 | 20.28 | 30.47 | c0184 | 1/6 |
| c0194 | sshi_fbr_lc_double | 40 | 45.33 | 45.16 | c0230 | 2/6 |

236 designs evaluated on the search conditions, 11 distinct structures (excluding the reference).

## Selected design

**c0110**: sshi_fbr_pi_filter (origin size, topology 55d1b27ebd06)

```
G1 SYNC ton=2.5e-05s phase=-0.0025 edges=both
S1 S n1 pzn ctrl=G1
L1 L pzp n1 0.00245
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C n_rect 0 9.06e-07
L2 L n_rect out 0.0028
C2 C out 0 9.61e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 19.5 | 0.127 | 34.5 | 119 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19.9 | 0.144 | 74.8 | 118 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 29.9 | 0.0577 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.6 | 0.208 | 11.3 | 70.3 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 19.4 | 0.159 | 24.2 | 94.5 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 20.9 | 0.132 | 34.6 | 114 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 14.5 | 0.184 | 24.1 | 82.3 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.39 | 20.5 | 0.107 | 51.8 | 142 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 30.4 | 0.0528 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.35 | 3.36 | 19.8 | 0.197 | 56 | 111 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0110: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 38 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 19 % |
| H1 | 0 % |
| H2 | 19 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0299 | <= 0.02 | -0.49 |
| search | S4 | startup | 0.208 | <= 0.15 | -0.39 |
| search | S5 | startup | 0.159 | <= 0.15 | -0.06 |
| search | S6 | ripple | 0.0209 | <= 0.02 | -0.05 |
| heldout | H1 | startup | 0.184 | <= 0.15 | -0.23 |
| heldout | H2 | ripple | 0.0205 | <= 0.02 | -0.03 |
| heldout | H3 | ripple | 0.0304 | <= 0.02 | -0.52 |
| heldout | H4 | startup | 0.197 | <= 0.15 | -0.31 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4048 s |
| model calls | 11 |
| time in model calls | 2255 s |
| prompt tokens | 63422 |
| completion tokens | 84967 |
| of which reasoning tokens | not reported |
| simulations run | 1731 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 27763 s |
| simulation wall time | 3891 s |
| screening simulations | 147 |
| screening wall time | 113 s |
| value sizing wall time | 3366 s |
| designs proposed / invalid / duplicate | 16 / 0 / 4 |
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
