# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/hinted/seed2`. Stop reason: **stagnation**. Selected design: **c0080** (Filtered_Parallel_SSHI).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SSH_Parallel_FullBridge | new_topology | 40eae91a637a | evaluated | S2 2142 % S4 3830 % S6 2040 % | c0001 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | SSHI_Tuned_Cap | modify_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 2 | 2 | SSHI_Low_L | new_topology | 40eae91a637a | duplicate | same as c0001 | - | - | - | - |
| 3 | 1 | Filtered_Parallel_SSHI | new_topology | 797ef4cba6c7 | evaluated | S2 1428 % S4 2411 % S6 987 % | c0050 | 0/6 | 21.05 | ripple |
| 4 | 1 | SSH_Parallel_PiFilter | new_topology | 55d1b27ebd06 | evaluated | S2 1103 % S4 1364 % S6 1159 % | c0067 | 1/6 | 3.39 | underpower / ripple |
| 5 | 1 | SSHI_Optimized_LC_Filter | modify_topology | 797ef4cba6c7 | duplicate | same as c0050 | - | - | - | - |
| 6 | 1 | SSHI_Voltage_Doubler | new_topology | 4df784fe51ea | screen_failed | S2 -183 % S4 -599 % S6 -273 % | - | - | - | underpower |
| 7 | 1 | SSHI_Doubler_PiFilter | new_topology | 383bb84e9f23 | screen_failed | S2 -192 % S4 -622 % S6 -279 % | - | - | - | underpower |
| 8 | 1 | SSHI_Parallel_PiFilter | new_topology | 55d1b27ebd06 | duplicate | same as c0067 | - | - | - | - |
| 9 | 1 | SSHI_PiFilter_HighStability | new_topology | 55d1b27ebd06 | duplicate | same as c0067 | - | - | - | - |
| 10 | 1 | SSHI_Parallel_PiFilter_Robust | new_topology | 55d1b27ebd06 | duplicate | same as c0067 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 121 | 4568 |
| 2 | 1 | 356 | 13657 |
| 3 | 1 | 177 | 7141 |
| 4 | 1 | 160 | 6531 |
| 5 | 1 | 245 | 9533 |
| 6 | 1 | 230 | 9139 |
| 7 | 1 | 211 | 8317 |
| 8 | 1 | 165 | 6554 |
| 9 | 1 | 163 | 6471 |
| 10 | 1 | 212 | 8226 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSH_Parallel_FullBridge | 48 | 7.25 | 65.69 | c0012 | 4/6 |
| c0050 | Filtered_Parallel_SSHI | 48 | 21.05 | 66.59 | c0080 | 4/6 |
| c0067 | SSH_Parallel_PiFilter | 48 | 3.39 | 23.36 | c0143 | 1/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0080**: Filtered_Parallel_SSHI (origin size, topology 797ef4cba6c7)

```
L1 L pzp n1 0.00168
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.55e-05s phase=-0.0756 edges=both
D1 D pzp n2 DSCH
D2 D pzn n2 DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n2 out 0.00574
C1 C out 0 8.73e-08
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.97 | 2.99 | 40.4 | 0.0536 | 0.884 | 18.7 | ok | ok | ok | ok | ok |
| S2 | 2.9 | 2.92 | 45.6 | 0.0539 | 1.24 | 18.3 | ok | ok | ok | ok | ok |
| S3 | 3.35 | 3.39 | 110 | 0.0116 | 0.509 | 80.3 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.87 | 1.89 | 29.2 | 0.184 | 0.159 | 8.14 | ok | ok | ok | ok | ok |
| S5 | 2.99 | 3.01 | 49.8 | 0.0666 | 0.892 | 15.7 | ok | ok | ok | ok | ok |
| S6 | 3.27 | 3.33 | 96.3 | 0.0587 | 1.07 | 22.3 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.44 | 2.46 | 33.7 | 0.0787 | 0.396 | 12.9 | ok | ok | ok | ok | ok |
| H2 | 2.16 | 2.18 | 35.8 | 0.0573 | 0.686 | 15.2 | ok | ok | ok | ok | ok |
| H3 | 3.34 | 3.39 | 98.2 | 0.00829 | 0.112 | 106 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.5 | 1.56 | 116 | - | 0.332 | 10.2 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0080: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 69 % |
| S2 | 44 % |
| S3 | 0 % |
| S4 | 25 % |
| S5 | 31 % |
| S6 | 0 % |
| H1 | 62 % |
| H2 | 56 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.11 | <= 0.05 | -1.19 |
| search | S6 | ripple | 0.0963 | <= 0.05 | -0.93 |
| heldout | H3 | ripple | 0.0982 | <= 0.05 | -0.96 |
| heldout | H4 | vout_min | 1.5 | >= 1.8 | -0.17 |
| heldout | H4 | ripple | 0.116 | <= 0.05 | -1.32 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3408 s |
| model calls | 10 |
| time in model calls | 2042 s |
| prompt tokens | 45028 |
| completion tokens | 80137 |
| of which reasoning tokens | not reported |
| simulations run | 1119 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19312 s |
| simulation wall time | 2588 s |
| screening simulations | 63 |
| screening wall time | 36 s |
| value sizing wall time | 1593 s |
| designs proposed / invalid / duplicate | 11 / 0 / 6 |
| structures / passed the screen | 5 / 3 |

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
