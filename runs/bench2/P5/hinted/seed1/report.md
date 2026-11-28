# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/hinted/seed1`. Stop reason: **stagnation**. Selected design: **c0050** (SSHI_FBR_LC_Filter).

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
| 1 | 1 | SSHI_FBR_Zener | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -5.25 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | SSHI_Doubler_Clamp | new_topology | a083de3687b6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 1 | SSHI_FBR_LC_Filter | new_topology | 797ef4cba6c7 | evaluated | S2 253 % S4 979 % S6 521 % | c0050 | 2/6 | 45.33 | slow_start / ripple |
| 4 | 1 | SSHI_FBR_Pi_Filter | modify_topology | 55d1b27ebd06 | evaluated | S2 253 % S4 980 % S6 520 % | c0059 | 2/6 | 45.33 | slow_start / ripple |
| 5 | 1 | SSHI_FBR_HighL_LowC | modify_topology | 797ef4cba6c7 | duplicate | same as c0050 | - | - | - | - |
| 6 | 1 | SSHI_FBR_DoubleLC | new_topology | 97036d946b55 | evaluated | S2 253 % S4 979 % S6 520 % | c0084 | 2/6 | 45.33 | slow_start / ripple |
| 7 | 1 | SSHI_FBR_PreC_LC | new_topology | 55d1b27ebd06 | duplicate | same as c0059 | - | - | - | - |
| 8 | 1 | SSHI_BridgeDoubler_LC | new_topology | 383bb84e9f23 | screen_failed | S2 -3 % S4 -28 % S6 -6 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 240 | 8862 |
| 2 | 1 | 211 | 7606 |
| 3 | 1 | 298 | 10748 |
| 4 | 1 | 136 | 4640 |
| 5 | 1 | 171 | 6270 |
| 6 | 1 | 237 | 8917 |
| 7 | 1 | 180 | 6635 |
| 8 | 1 | 168 | 6540 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_Zener | 48 | -5.25 | 30.47 | c0037 | 1/6 |
| c0050 | SSHI_FBR_LC_Filter | 48 | 45.33 | 22.68 | c0099 | 0/6 |
| c0084 | SSHI_FBR_DoubleLC | 48 | 45.33 | 34.09 | c0124 | 1/6 |
| c0059 | SSHI_FBR_Pi_Filter | 48 | 45.33 | 34.27 | c0194 | 1/6 |

197 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0050**: SSHI_FBR_LC_Filter (origin llm, topology 797ef4cba6c7)

```
L1 L pzp n1 0.002
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.22e-05s phase=0 edges=both
D1 D pzp n2 DSCH
D2 D pzn n2 DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n2 out 0.005
Cout C out 0 2e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.2 | 0.136 | 34.5 | 119 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 18.5 | 0.154 | 74.9 | 118 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 28.4 | 0.062 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.7 | 0.223 | 11.3 | 70.4 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.1 | 0.168 | 24.2 | 94.5 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.7 | 0.142 | 34.6 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 13.4 | 0.198 | 24.1 | 82.3 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.39 | 18.8 | 0.115 | 51.8 | 143 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 29 | 0.0569 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.35 | 3.36 | 18.3 | 0.208 | 56 | 111 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0050: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 44 % |
| S2 | 6 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 19 % |
| H1 | 0 % |
| H2 | 56 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.154 | <= 0.15 | -0.02 |
| search | S3 | ripple | 0.0284 | <= 0.02 | -0.42 |
| search | S4 | startup | 0.223 | <= 0.15 | -0.49 |
| search | S5 | startup | 0.168 | <= 0.15 | -0.12 |
| heldout | H1 | startup | 0.198 | <= 0.15 | -0.32 |
| heldout | H3 | ripple | 0.029 | <= 0.02 | -0.45 |
| heldout | H4 | startup | 0.208 | <= 0.15 | -0.39 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3911 s |
| model calls | 8 |
| time in model calls | 1641 s |
| prompt tokens | 37024 |
| completion tokens | 60218 |
| of which reasoning tokens | not reported |
| simulations run | 1425 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 25195 s |
| simulation wall time | 3428 s |
| screening simulations | 75 |
| screening wall time | 43 s |
| value sizing wall time | 3034 s |
| designs proposed / invalid / duplicate | 8 / 0 / 2 |
| structures / passed the screen | 6 / 4 |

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
