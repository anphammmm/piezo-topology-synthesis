# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/oneshot/seed2`. Stop reason: **model_done**. Selected design: **c0034** (SSHI_Zener_FBR).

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
| 1 | 1 | SSHI_Zener_FBR | new_topology | c364d0f2b6ab | evaluated | S2 655 % S4 1946 % S6 1289 % | c0001 | 1/6 | 5.78 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | Zener_FBR | new_topology | ba973e766678 | screen_failed | S2 138 % S4 -8 % S6 63 % | - | - | - | underpower |
| 1 | 3 | SSHI_FBR | new_topology | f62104c5fd6f | evaluated | S2 655 % S4 1946 % S6 1289 % | c0002 | 0/6 | -9.84 | underpower / overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | SSHI_Zener_FBR | new_topology | c364d0f2b6ab | duplicate | same as c0001 | - | - | - | - |
| 2 | 2 | Zener_FBR | new_topology | ba973e766678 | duplicate | same as Zener_FBR | - | - | - | - |
| 2 | 3 | SSHI_FBR | new_topology | f62104c5fd6f | duplicate | same as c0002 | - | - | - | - |
| 3 | 1 | SSHI_Zener_FBR | new_topology | c364d0f2b6ab | duplicate | same as c0001 | - | - | - | - |
| 3 | 2 | Zener_FBR | new_topology | ba973e766678 | duplicate | same as Zener_FBR | - | - | - | - |
| 3 | 3 | SSHI_FBR | new_topology | f62104c5fd6f | duplicate | same as c0002 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 190 | 7443 |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_Zener_FBR | 32 | 5.78 | 90.47 | c0034 | 6/6 |

35 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0034**: SSHI_Zener_FBR (origin size, topology c364d0f2b6ab)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
DZ1 D 0 out DZ33
C1 C out 0 2.58e-06
L1 L n1 pzn 0.01
S1 S pzp n1 ctrl=G1
G1 SYNC ton=4.34e-05s phase=0.00631 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.39 | 32.2 | 0.223 | 11.4 | 124 | ok | ok | ok | ok | ok |
| S2 | 3.37 | 3.38 | 33.2 | 0.237 | 24.2 | 124 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 48.3 | 0.0971 | 2.46 | 272 | ok | ok | ok | ok | ok |
| S4 | 3.36 | 3.37 | 19.4 | 0.373 | 5.12 | 76 | ok | ok | ok | ok | ok |
| S5 | 3.37 | 3.38 | 32.5 | 0.306 | 11.3 | 92.8 | ok | ok | ok | ok | ok |
| S6 | 3.37 | 3.39 | 29.8 | 0.249 | 11.4 | 107 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.38 | 26.4 | 0.28 | 7.57 | 100 | ok | ok | ok | ok | ok |
| H2 | 3.38 | 3.4 | 32.6 | 0.182 | 16.8 | 156 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.41 | 46.8 | 0.0887 | 1.15 | 333 | ok | ok | ok | ok | ok |
| H4 | 3.37 | 3.39 | 34.9 | 0.304 | 16.7 | 118 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0034: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **31 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 81 % |
| S4 | 50 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 81 % |
| H4 | 100 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 713 s |
| model calls | 3 |
| time in model calls | 190 s |
| prompt tokens | 2424 |
| completion tokens | 7443 |
| of which reasoning tokens | not reported |
| simulations run | 417 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3832 s |
| simulation wall time | 523 s |
| screening simulations | 39 |
| screening wall time | 24 s |
| value sizing wall time | 231 s |
| designs proposed / invalid / duplicate | 9 / 0 / 6 |
| structures / passed the screen | 3 / 2 |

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
