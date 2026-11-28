# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/no_diag/seed3`. Stop reason: **stagnation**. Selected design: **c0008** (SSHI_LC_Zener).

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
| 1 | 1 | FBR_LC_Zener | new_topology | 03d9868853a5 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 1 | 2 | Doubler_LC_Zener | new_topology | 2ca2c1a90b8f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | SSHI_LC_Zener | new_topology | 7a87dc7c5d58 | evaluated | S2 253 % S4 983 % S6 522 % | c0001 | 0/6 | 20.44 | ripple |
| 2 | 1 | SSHI_Pi_Zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 2 | 2 | SECE_Hybrid_Zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | SECE_Zener_Fixed |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 /  | - | - | - | - |
| 4 | 1 | SSHI_FullBridge_LC_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | SSHI_Doubler_LC_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / DZ1: value='DZ3 | - | - | - | - |
| 6 | 1 | SSHI_PiFilter_Zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | SSHI_PiFilter_Zener |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 349 | 12848 |
| 2 | 2 | 277 | 10062 |
| 3 | 2 | 204 | 7299 |
| 4 | 2 | 219 | 8078 |
| 5 | 2 | 274 | 9928 |
| 6 | 2 | 285 | 10074 |
| 7 | 2 | 249 | 9067 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_LC_Zener | 48 | 20.44 | 21.49 | c0008 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0008**: SSHI_LC_Zener (origin size, topology 7a87dc7c5d58)

```
S1 S pzp n1 ctrl=SYNC1
L1 L n1 pzn 0.000291
SYNC1 SYNC ton=2.38e-05s phase=-0.0229 edges=both
D1 D pzp n2 DSCH
D2 D pzn n2 DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n2 out 0.00202
C1 C out 0 1.59e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 28.4 | 0.117 | 34.4 | 113 | ok | ok | **FAIL** | ok | ok |
| S2 | 3.32 | 3.33 | 29.5 | 0.134 | 73.5 | 112 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.4 | 3.42 | 40.8 | 0.0516 | 5.26 | 235 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.35 | 3.36 | 17.2 | 0.199 | 11.3 | 65.4 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.36 | 3.38 | 28.3 | 0.146 | 24.1 | 90.2 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.31 | 3.32 | 24.8 | 0.143 | 33.2 | 84 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.35 | 3.36 | 20.5 | 0.174 | 23.9 | 77.2 | ok | ok | **FAIL** | **FAIL** | ok |
| H2 | 3.37 | 3.38 | 26.4 | 0.0943 | 51.7 | 140 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 40.4 | 0.047 | 1.15 | 296 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.15 | 3.19 | 87 | 0.188 | 49.6 | 100 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0008: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.0284 | <= 0.02 | -0.42 |
| search | S2 | ripple | 0.0295 | <= 0.02 | -0.48 |
| search | S3 | ripple | 0.0408 | <= 0.02 | -1.04 |
| search | S4 | startup | 0.199 | <= 0.15 | -0.32 |
| search | S5 | ripple | 0.0283 | <= 0.02 | -0.41 |
| search | S6 | ripple | 0.0248 | <= 0.02 | -0.24 |
| heldout | H1 | ripple | 0.0205 | <= 0.02 | -0.02 |
| heldout | H1 | startup | 0.174 | <= 0.15 | -0.16 |
| heldout | H2 | ripple | 0.0264 | <= 0.02 | -0.32 |
| heldout | H3 | ripple | 0.0404 | <= 0.02 | -1.02 |
| heldout | H4 | ripple | 0.087 | <= 0.02 | -3.35 |
| heldout | H4 | startup | 0.188 | <= 0.15 | -0.25 |
| heldout | H4 | settled | 0.0742 | <= 0.01 | -6.42 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3300 s |
| model calls | 14 |
| time in model calls | 1856 s |
| prompt tokens | 56113 |
| completion tokens | 67356 |
| of which reasoning tokens | not reported |
| simulations run | 507 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21371 s |
| simulation wall time | 2799 s |
| screening simulations | 39 |
| screening wall time | 22 s |
| value sizing wall time | 1760 s |
| designs proposed / invalid / duplicate | 10 / 7 / 0 |
| structures / passed the screen | 3 / 1 |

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
