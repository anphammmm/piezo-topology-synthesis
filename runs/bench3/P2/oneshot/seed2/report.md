# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/oneshot/seed2`. Stop reason: **model_done**. Selected design: **c0087** (SSHI_FBR_Both).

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
| 1 | 1 | SSHI_FBR_Both | new_topology | f62104c5fd6f | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 1 | 2 | SSHI_FBR_Pos | new_topology | f6056dc40adb | evaluated | S2 288 % S4 122 % S6 375 % | c0002 | 0/6 | -1.11 | underpower / overvoltage / not_settled / ripple |
| 1 | 3 | SSHI_HalfBridge | new_topology | 8ac9d6a6d5e1 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 2 | 1 | SSHI_FBR_Both | new_topology | f62104c5fd6f | duplicate | same as c0001 | - | - | - | - |
| 2 | 2 | SSHI_FBR_Pos | new_topology | f6056dc40adb | duplicate | same as c0002 | - | - | - | - |
| 2 | 3 | SSHI_HalfBridge | new_topology | 8ac9d6a6d5e1 | duplicate | same as SSHI_HalfBridge | - | - | - | - |
| 3 | 1 | SSHI_FBR_Both | new_topology | f62104c5fd6f | duplicate | same as c0001 | - | - | - | - |
| 3 | 2 | SSHI_FBR_Pos | new_topology | f6056dc40adb | duplicate | same as c0002 | - | - | - | - |
| 3 | 3 | SSHI_HalfBridge | new_topology | 8ac9d6a6d5e1 | duplicate | same as SSHI_HalfBridge | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 234 | 8880 |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | SSHI_FBR_Pos | 48 | -1.11 | 19.83 | c0036 | 1/6 |
| c0001 | SSHI_FBR_Both | 48 | -1.65 | 38.60 | c0087 | 2/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0087**: SSHI_FBR_Both (origin size, topology f62104c5fd6f)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n_l ctrl=G1
L1 L n_l pzn 0.00353
G1 SYNC ton=4.74e-05s phase=-0.0252 edges=both
C1 C out 0 7.56e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.23 | 5.24 | 23.2 | 0.224 | 12.4 | 89.2 | ok | ok | ok | ok | ok |
| S2 | 4.84 | 4.85 | 32 | 0.279 | 23.4 | 90.9 | ok | ok | ok | ok | ok |
| S3 | 11.4 | 11.4 | 29.9 | 0.0626 | 13 | 347 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 3.51 | 3.52 | 13.2 | - | 2.62 | 39.2 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.49 | 5.5 | 37.5 | 0.248 | 9.12 | 77.3 | ok | **FAIL** | ok | ok | **FAIL** |
| S6 | 6.05 | 6.07 | 42.6 | 0.184 | 16.6 | 146 | ok | **FAIL** | ok | ok | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.93 | 3.94 | 15.8 | - | 4.69 | 49.8 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 4.71 | 4.72 | 18.4 | 0.27 | 14.8 | 62.8 | ok | ok | ok | ok | ok |
| H3 | 13.3 | 13.3 | 30.9 | 0.0531 | 8.07 | 469 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 4.04 | 4.07 | 55.5 | - | 10.9 | 89.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0087: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 44 % |
| S2 | 38 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 19 % |
| S6 | 6 % |
| H1 | 12 % |
| H2 | 62 % |
| H3 | 0 % |
| H4 | 12 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 11.4 | <= 5.5 | -1.08 |
| search | S3 | settled | 0.0307 | <= 0.02 | -0.53 |
| search | S4 | vout_min | 3.51 | >= 4.5 | -0.22 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 5.5 | <= 5.5 | -0.00 |
| search | S5 | settled | 0.0319 | <= 0.02 | -0.59 |
| search | S6 | vout_max | 6.07 | <= 5.5 | -0.10 |
| search | S6 | settled | 0.0266 | <= 0.02 | -0.33 |
| heldout | H1 | vout_min | 3.93 | >= 4.5 | -0.13 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 13.3 | <= 5.5 | -1.43 |
| heldout | H3 | settled | 0.038 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 4.04 | >= 4.5 | -0.10 |
| heldout | H4 | ripple | 0.0555 | <= 0.05 | -0.11 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1117 s |
| model calls | 3 |
| time in model calls | 234 s |
| prompt tokens | 2414 |
| completion tokens | 8880 |
| of which reasoning tokens | not reported |
| simulations run | 801 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 6657 s |
| simulation wall time | 882 s |
| screening simulations | 39 |
| screening wall time | 19 s |
| value sizing wall time | 646 s |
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
