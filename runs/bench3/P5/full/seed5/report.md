# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed5`. Stop reason: **time_budget**. Selected design: **c0195** (dual_L_pi_sshi).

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
| 1 | 1 | sync_bridge | new_topology | b8c15461bdb9 | screen_failed | S2 105 % S4 -1 % S6 165 % | - | - | - | underpower |
| 1 | 2 | sshi_fbr | new_topology | 2f9c0b621c1a | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 1 | 3 | sync_hybrid | new_topology | 46ef5f42975f | screen_failed | S2 96 % S4 -49 % S6 149 % | - | - | - | underpower |
| 2 | 1 | sshi_correct | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -13.62 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | dual_sync_boost | new_topology | 91debbbb1096 | screen_failed | S2 -8 % S4 -56 % S6 -19 % | - | - | - | underpower |
| 4 | 1 | filtered_sshi | new_topology | 797ef4cba6c7 | evaluated | S2 249 % S4 956 % S6 511 % | c0050 | 0/6 | 19.85 | ripple |
| 5 | 1 | pi_filtered_sshi | modify_topology | 55d1b27ebd06 | evaluated | S2 249 % S4 956 % S6 511 % | c0067 | 1/6 | 34.12 | slow_start / ripple |
| 5 | 2 | pi_filtered_sshi_no_clamp | modify_topology | f0058023f449 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | pi_filtered_sshi_optimized | modify_topology | 55d1b27ebd06 | duplicate | same as c0067 | - | - | - | - |
| 7 | 1 | sync_diode_hybrid | new_topology | 9dbd6087b72b | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 8 | 1 | dual_L_pi_sshi | new_topology | f730eb7df4bc | evaluated | S2 249 % S4 956 % S6 511 % | c0148 | 1/6 | 33.13 | slow_start / ripple |
| 9 | 1 | double_pi_filtered_sshi | new_topology | 5c879d07024a | evaluated | S2 249 % S4 956 % S6 511 % | c0197 | 0/6 | 17.25 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 359 | 9868 |
| 2 | 1 | 250 | 6431 |
| 3 | 1 | 299 | 11295 |
| 4 | 1 | 345 | 11042 |
| 5 | 1 | 173 | 6440 |
| 6 | 1 | 366 | 9708 |
| 7 | 1 | 296 | 11040 |
| 8 | 1 | 461 | 10738 |
| 9 | 1 | 288 | 5960 |
| 10 | 1 | 454 | - |

1 model call(s) failed: ReadTimeout: HTTPConnectionPool(host='gemma-4-31b.cpd-instance.svc', port=3000):

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_correct | 48 | -13.62 | 18.76 | c0031 | 0/6 |
| c0050 | filtered_sshi | 48 | 19.85 | 30.52 | c0120 | 1/6 |
| c0067 | pi_filtered_sshi | 48 | 34.12 | 33.91 | c0094 | 1/6 |
| c0148 | dual_L_pi_sshi | 48 | 33.13 | 45.06 | c0195 | 2/6 |
| c0197 | double_pi_filtered_sshi | 24 | 17.25 | 19.38 | c0216 | 0/6 |

222 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0195**: dual_L_pi_sshi (origin size, topology f730eb7df4bc)

```
L1 L pzp n1 0.00449
S1 S n1 pzn ctrl=G1
G1 SYNC ton=3.5e-05s phase=-0.0165 edges=both
D1 D pzp npre DSCH
D2 D pzn npre DSCH
Cpre C npre 0 8.45e-07
L2a L npre nfil 0.00528
L2b L nfil out 0.00337
Cout C out 0 1.24e-06
DZ1 D 0 out DZ33
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.7 | 0.143 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19 | 0.163 | 74.7 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 29.2 | 0.0646 | 5.27 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.1 | 0.237 | 11.3 | 69.9 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.5 | 0.178 | 24.2 | 93.9 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.2 | 0.148 | 34.6 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 13.8 | 0.209 | 24.1 | 81.7 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.37 | 3.38 | 20.1 | 0.123 | 51.8 | 141 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 30.2 | 0.059 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 20.9 | 0.223 | 55.8 | 110 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0195: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 38 % |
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
| search | S2 | startup | 0.163 | <= 0.15 | -0.09 |
| search | S3 | ripple | 0.0292 | <= 0.02 | -0.46 |
| search | S4 | startup | 0.237 | <= 0.15 | -0.58 |
| search | S5 | startup | 0.178 | <= 0.15 | -0.19 |
| heldout | H1 | startup | 0.209 | <= 0.15 | -0.39 |
| heldout | H2 | ripple | 0.0201 | <= 0.02 | -0.01 |
| heldout | H3 | ripple | 0.0302 | <= 0.02 | -0.51 |
| heldout | H4 | ripple | 0.0209 | <= 0.02 | -0.05 |
| heldout | H4 | startup | 0.223 | <= 0.15 | -0.49 |
| heldout | H4 | settled | 0.0441 | <= 0.01 | -3.41 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4074 s |
| model calls | 10 |
| time in model calls | 3290 s |
| prompt tokens | 42079 |
| completion tokens | 82522 |
| of which reasoning tokens | not reported |
| simulations run | 1635 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18887 s |
| simulation wall time | 2592 s |
| screening simulations | 135 |
| screening wall time | 84 s |
| value sizing wall time | 2282 s |
| designs proposed / invalid / duplicate | 12 / 0 / 1 |
| structures / passed the screen | 11 / 5 |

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
