# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/oneshot/seed4`. Stop reason: **model_done**. Selected design: **c0046** (parallel_sshi_full_bridge).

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
| 1 | 1 | parallel_sshi_full_bridge | new_topology | f62104c5fd6f | evaluated | S2 794 % S4 2404 % S6 1608 % | c0001 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 1 | 2 | parallel_sshi_half_bridge | new_topology | 8ac9d6a6d5e1 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 1 | 3 | charge_pump_sync |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | parallel_sshi_full_bridge | new_topology | f62104c5fd6f | duplicate | same as c0001 | - | - | - | - |
| 2 | 2 | parallel_sshi_half_bridge | new_topology | 8ac9d6a6d5e1 | duplicate | same as parallel_sshi_half_bridge | - | - | - | - |
| 2 | 3 | charge_pump_sync |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 3 | 1 | parallel_sshi_full_bridge | new_topology | f62104c5fd6f | duplicate | same as c0001 | - | - | - | - |
| 3 | 2 | parallel_sshi_half_bridge | new_topology | 8ac9d6a6d5e1 | duplicate | same as parallel_sshi_half_bridge | - | - | - | - |
| 3 | 3 | charge_pump_sync |  |  | invalid | node pzn is not connected to any component | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 144 | 5990 |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | parallel_sshi_full_bridge | 48 | -1.65 | 27.44 | c0046 | 1/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0046**: parallel_sshi_full_bridge (origin size, topology f62104c5fd6f)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp nl ctrl=G1
L1 L nl pzn 0.01
G1 SYNC ton=2.85e-05s phase=0.00827 edges=both
Cout C out 0 2.55e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 7.9 | 7.93 | 62 | 0.0495 | 28.4 | 198 | ok | **FAIL** | **FAIL** | ok | ok |
| S2 | 7.05 | 7.09 | 103 | 0.0537 | 49.7 | 188 | ok | **FAIL** | **FAIL** | ok | ok |
| S3 | 17.5 | 17.5 | 39.8 | 0.0188 | 30.7 | 815 | ok | **FAIL** | ok | ok | ok |
| S4 | 5.45 | 5.47 | 27.2 | 0.109 | 6.33 | 89.4 | ok | ok | ok | ok | ok |
| S5 | 8.35 | 8.38 | 59.1 | 0.06 | 21.1 | 172 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 5.58 | 5.62 | 66 | 0.0694 | 14.2 | 125 | ok | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 6.05 | 6.07 | 37 | 0.0839 | 11.1 | 112 | ok | **FAIL** | ok | ok | ok |
| H2 | 10.2 | 10.3 | 86.2 | 0.0394 | 69.5 | 334 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 20.6 | 20.6 | 25.4 | 0.0175 | 19.3 | 1.12e+03 | ok | **FAIL** | ok | ok | ok |
| H4 | 5.96 | 6.03 | 153 | 0.0785 | 23.7 | 169 | ok | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0046: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 44 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 7.93 | <= 5.5 | -0.44 |
| search | S1 | ripple | 0.062 | <= 0.05 | -0.24 |
| search | S2 | vout_max | 7.09 | <= 5.5 | -0.29 |
| search | S2 | ripple | 0.103 | <= 0.05 | -1.05 |
| search | S3 | vout_max | 17.5 | <= 5.5 | -2.19 |
| search | S5 | vout_max | 8.38 | <= 5.5 | -0.52 |
| search | S5 | ripple | 0.0591 | <= 0.05 | -0.18 |
| search | S6 | vout_max | 5.62 | <= 5.5 | -0.02 |
| search | S6 | ripple | 0.066 | <= 0.05 | -0.32 |
| heldout | H1 | vout_max | 6.07 | <= 5.5 | -0.10 |
| heldout | H2 | vout_max | 10.3 | <= 5.5 | -0.86 |
| heldout | H2 | ripple | 0.0862 | <= 0.05 | -0.72 |
| heldout | H3 | vout_max | 20.6 | <= 5.5 | -2.75 |
| heldout | H4 | vout_max | 6.03 | <= 5.5 | -0.10 |
| heldout | H4 | ripple | 0.153 | <= 0.05 | -2.05 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 679 s |
| model calls | 3 |
| time in model calls | 144 s |
| prompt tokens | 2414 |
| completion tokens | 5990 |
| of which reasoning tokens | not reported |
| simulations run | 495 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3997 s |
| simulation wall time | 535 s |
| screening simulations | 27 |
| screening wall time | 18 s |
| value sizing wall time | 321 s |
| designs proposed / invalid / duplicate | 9 / 3 / 4 |
| structures / passed the screen | 2 / 1 |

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
