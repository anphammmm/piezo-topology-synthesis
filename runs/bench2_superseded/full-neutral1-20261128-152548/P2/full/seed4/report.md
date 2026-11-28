# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/full/seed4`. Stop reason: **stagnation**. Selected design: **c0020** (SSHI_FBR_fixed).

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
| 1 | 1 | SSHI_FBR_fixed | new_topology | ae1109bf11d5 | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -5.66 | overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | SSHI_FBR_Shunt_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | SSHI_FBR_Clamped |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | SSHI_HalfWave |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 4 | 2 | SSHI_FBR_Damped |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 1 | SSHI_FBR_HalfWave |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 5 | 2 | SSHI_HalfBridge_HalfWave |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 5 | 3 | Zener_Clamped_SSHI |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 6 | 1 | SSHI_FBR_ZenerBleeder |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 7 | 1 | SSHI_FBR_Bleeder_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 348 | 12663 |
| 2 | 2 | 227 | 7895 |
| 3 | 2 | 156 | 5546 |
| 4 | 2 | 276 | 9759 |
| 5 | 2 | 312 | 11276 |
| 6 | 2 | 273 | 9528 |
| 7 | 2 | 214 | 7604 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_fixed | 48 | -5.66 | 38.90 | c0020 | 2/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0020**: SSHI_FBR_fixed (origin size, topology ae1109bf11d5)

```
L1 L pzp n_sw 0.00235
S1 S n_sw pzn ctrl=SYNC1
SYNC1 SYNC ton=0.000276s phase=0.00899 edges=both
D1 D pzp out DSCH
D2 D 0 pzn DSCH
D3 D pzn out DSCH
D4 D 0 pzp DSCH
C1 C out 0 4.79e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 7.59 | 7.61 | 37.7 | 0.0943 | 26.2 | 184 | ok | **FAIL** | ok | ok | ok |
| S2 | 6.8 | 6.83 | 55.9 | 0.103 | 46.2 | 176 | ok | **FAIL** | **FAIL** | ok | ok |
| S3 | 16.8 | 16.8 | 39.7 | 0.0372 | 28.1 | 756 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 5.22 | 5.23 | 19.4 | 0.219 | 5.81 | 83.1 | ok | ok | ok | ok | ok |
| S5 | 8.02 | 8.05 | 51.8 | 0.111 | 19.5 | 161 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S6 | 4.79 | 4.81 | 33 | 0.189 | 10.4 | 92.7 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.8 | 5.81 | 24.3 | 0.164 | 10.2 | 105 | ok | **FAIL** | ok | ok | ok |
| H2 | 6.1 | 6.11 | 31.2 | 0.0987 | 24.8 | 129 | ok | **FAIL** | ok | ok | ok |
| H3 | 19.7 | 19.7 | 37.7 | 0.0323 | 17.7 | 1.03e+03 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 5.74 | 5.78 | 84.5 | 0.153 | 22 | 158 | ok | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0020: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 31 % |
| S2 | 25 % |
| S3 | 0 % |
| S4 | 12 % |
| S5 | 12 % |
| S6 | 31 % |
| H1 | 25 % |
| H2 | 19 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 7.61 | <= 5.5 | -0.38 |
| search | S2 | vout_max | 6.83 | <= 5.5 | -0.24 |
| search | S2 | ripple | 0.0559 | <= 0.05 | -0.12 |
| search | S3 | vout_max | 16.8 | <= 5.5 | -2.05 |
| search | S3 | settled | 0.0328 | <= 0.02 | -0.64 |
| search | S5 | vout_max | 8.05 | <= 5.5 | -0.46 |
| search | S5 | ripple | 0.0518 | <= 0.05 | -0.04 |
| search | S5 | settled | 0.0329 | <= 0.02 | -0.65 |
| heldout | H1 | vout_max | 5.81 | <= 5.5 | -0.06 |
| heldout | H2 | vout_max | 6.11 | <= 5.5 | -0.11 |
| heldout | H3 | vout_max | 19.7 | <= 5.5 | -2.59 |
| heldout | H3 | settled | 0.0416 | <= 0.02 | -1.08 |
| heldout | H4 | vout_max | 5.78 | <= 5.5 | -0.05 |
| heldout | H4 | ripple | 0.0845 | <= 0.05 | -0.69 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2033 s |
| model calls | 14 |
| time in model calls | 1806 s |
| prompt tokens | 54770 |
| completion tokens | 64271 |
| of which reasoning tokens | not reported |
| simulations run | 483 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3562 s |
| simulation wall time | 481 s |
| screening simulations | 15 |
| screening wall time | 7 s |
| value sizing wall time | 287 s |
| designs proposed / invalid / duplicate | 10 / 9 / 0 |
| structures / passed the screen | 1 / 1 |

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
