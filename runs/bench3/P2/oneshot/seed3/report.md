# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/oneshot/seed3`. Stop reason: **round_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 1 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 1 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 2 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 2 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 2 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 3 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 3 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 3 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 4 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 4 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 4 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 5 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 5 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 5 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 6 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 6 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 6 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 7 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 7 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 7 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 8 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 8 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 8 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 9 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 9 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 9 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 10 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 10 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 10 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 11 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 11 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 11 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |
| 12 | 1 | sync_boost |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 12 | 2 | sshi |  |  | invalid | C1: value 0.0022 outside [1e-10, 4.7e-05] | - | - | - | - |
| 12 | 3 | charge_pump_doubler |  |  | invalid | C1: value 0.001 outside [1e-10, 4.7e-05] / C2: value 0.001 outside [1e-10, 4.7e-05] / C3: value 0.0022 outside [1e-10, 4 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 235 | 8966 |
| 2 | 2 | 0 | - |
| 3 | 2 | 0 | - |
| 4 | 2 | 0 | - |
| 5 | 2 | 0 | - |
| 6 | 2 | 0 | - |
| 7 | 2 | 0 | - |
| 8 | 2 | 0 | - |
| 9 | 2 | 0 | - |
| 10 | 2 | 0 | - |
| 11 | 2 | 0 | - |
| 12 | 2 | 0 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

## Selected design

**c0000**: FBR reference (4x Schottky, 2.2 uF) (origin reference, topology 3b1b75bd21b9)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 2.2e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 398 s |
| model calls | 24 |
| time in model calls | 235 s |
| prompt tokens | 2414 |
| completion tokens | 8966 |
| of which reasoning tokens | not reported |
| simulations run | 173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1227 s |
| simulation wall time | 163 s |
| screening simulations | 3 |
| screening wall time | 3 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 36 / 36 / 0 |
| structures / passed the screen | 0 / 0 |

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
