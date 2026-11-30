# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/full/seed4`. Stop reason: **search_spec_met**. Selected design: **c0083** (s_sshi_fbr_zener).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | fbr_zener_fixed | new_topology | ba973e766678 | screen_failed | S2 138 % S4 -8 % S6 63 % | - | - | - | underpower |
| 1 | 2 | sshi_fbr_zener_fixed | new_topology | 40eae91a637a | evaluated | S2 78 % S4 110 % S6 85 % | c0001 | 0/6 | -8.00 | underpower / not_settled / ripple |
| 1 | 3 | sshi_half_zener_fixed | new_topology | 8d8baae78b88 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 2 | 1 | full_wave_boost | new_topology | 4bdecaaf337e | screen_failed | S2 -20 % S4 -92 % S6 -70 % | - | - | - | underpower |
| 3 | 1 | sshi_single_diode | new_topology | aa5d46c1ec9a | evaluated | S2 660 % S4 2032 % S6 1210 % | c0050 | 0/6 | 6.47 | not_settled / ripple |
| 4 | 1 | s_sshi_fbr_zener | new_topology | cde0b8dafcf6 | evaluated | S2 668 % S4 2006 % S6 1326 % | c0083 | 6/6 | 90.53 | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 291 | 10311 |
| 2 | 1 | 182 | 6303 |
| 3 | 1 | 253 | 9164 |
| 4 | 1 | 202 | 7437 |

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_zener_fixed | 48 | -8.00 | 68.44 | c0019 | 4/6 |
| c0050 | sshi_single_diode | 32 | 6.47 | 35.72 | c0072 | 2/6 |

84 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0083**: s_sshi_fbr_zener (origin llm, topology cde0b8dafcf6)

```
L1 L pzp n1 0.001
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.15e-05s phase=0 edges=pos
L2 L pzn n2 0.001
S2 S n2 pzp ctrl=G2
G2 SYNC ton=2.15e-05s phase=0 edges=neg
D1 D pzp out DSCH
D2 D 0 pzn DSCH
D3 D pzn out DSCH
D4 D 0 pzp DSCH
DZ1 D 0 out DZ33
Cout C out 0 2.5e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.39 | 3.4 | 26.9 | 0.19 | 11.5 | 143 | ok | ok | ok | ok | ok |
| S2 | 3.38 | 3.4 | 27.6 | 0.198 | 24.4 | 143 | ok | ok | ok | ok | ok |
| S3 | 3.41 | 3.42 | 37.6 | 0.0895 | 2.47 | 291 | ok | ok | ok | ok | ok |
| S4 | 3.38 | 3.39 | 20 | 0.29 | 5.19 | 94.4 | ok | ok | ok | ok | ok |
| S5 | 3.38 | 3.39 | 27.2 | 0.261 | 11.4 | 107 | ok | ok | ok | ok | ok |
| S6 | 3.4 | 3.41 | 29.6 | 0.196 | 11.5 | 138 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.38 | 3.39 | 23.6 | 0.23 | 7.63 | 119 | ok | ok | ok | ok | ok |
| H2 | 3.39 | 3.4 | 27.4 | 0.163 | 16.9 | 167 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.41 | 36.5 | 0.0821 | 1.15 | 354 | ok | ok | ok | ok | ok |
| H4 | 3.39 | 3.41 | 28.8 | 0.246 | 16.9 | 135 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0083: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **100 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 100 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1245 s |
| model calls | 5 |
| time in model calls | 927 s |
| prompt tokens | 20167 |
| completion tokens | 33215 |
| of which reasoning tokens | not reported |
| simulations run | 747 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 5962 s |
| simulation wall time | 810 s |
| screening simulations | 75 |
| screening wall time | 40 s |
| value sizing wall time | 536 s |
| designs proposed / invalid / duplicate | 6 / 0 / 0 |
| structures / passed the screen | 6 / 3 |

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
