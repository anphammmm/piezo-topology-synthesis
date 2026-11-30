# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed1`. Stop reason: **time_budget**. Selected design: **c0156** (SSHI-FBR-Filtered).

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
| 1 | 1 | Full-SECE | new_topology | fcb6f6a8b4de | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 1 | 2 | FBR-Zener | new_topology | 433624d3651f | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 1 | 3 | Half-SECE | new_topology | 7e0002125efc | screen_failed | S2 -3 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 2 | 1 | SSHI-FBR | new_topology | c364d0f2b6ab | evaluated | S2 250 % S4 962 % S6 515 % | c0001 | 1/6 | 12.24 | slow_start / not_settled / ripple |
| 3 | 1 | SSHI-FBR-Smooth | modify_topology | a7c8b3902977 | evaluated | S2 234 % S4 852 % S6 471 % | c0042 | 0/6 | 18.24 | slow_start / ripple |
| 4 | 1 | SSHI-Doubler | new_topology | ff5d717d9ea0 | screen_failed | S2 -4 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 5 | 1 | SSHI-FBR-LC | new_topology | 7a87dc7c5d58 | evaluated | S2 247 % S4 941 % S6 509 % | c0099 | 0/6 | 19.61 | ripple |
| 5 | 2 | SSHI-FBR-SyncRect | new_topology | 8b99ed4df1e5 | evaluated | S2 224 % S4 806 % S6 438 % | c0100 | 0/6 | 10.84 | slow_start / not_settled / ripple |
| 6 | 1 | SSHI-FBR-Hybrid | new_topology | a51dddbd6d23 | evaluated | S2 215 % S4 731 % S6 434 % | c0109 | 0/6 | 6.74 | slow_start / not_settled / ripple |
| 7 | 1 | SSHI-FBR-Filtered | new_topology | 50082e7d29c6 | evaluated | S2 247 % S4 943 % S6 509 % | c0118 | 1/6 | 33.09 | slow_start / ripple |
| 8 | 1 | SSHI-FBR-Pi | new_topology | a2a8ec0c1662 | evaluated | S2 246 % S4 936 % S6 505 % | c0151 | 0/6 | 22.00 | slow_start / ripple |
| 9 | 1 | SSHI-FBR-SC | new_topology | e85b99984286 | evaluated | S2 240 % S4 902 % S6 492 % | c0184 | 0/6 | 11.22 | overvoltage / slow_start / ripple |
| 10 | 1 | SSHI-FBR-CRC | new_topology | f836b6159309 | evaluated | S2 248 % S4 946 % S6 509 % | c0225 | 1/6 | 14.27 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 280 | 9984 |
| 2 | 1 | 212 | 7571 |
| 3 | 1 | 252 | 8931 |
| 4 | 2 | 194 | 7093 |
| 5 | 1 | 263 | 9275 |
| 6 | 1 | 208 | 7940 |
| 7 | 1 | 194 | 7323 |
| 8 | 1 | 197 | 7335 |
| 9 | 1 | 235 | 8647 |
| 10 | 1 | 250 | 9285 |
| 11 | 1 | 228 | 8479 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI-FBR | 48 | 12.24 | 33.93 | c0044 | 1/6 |
| c0042 | SSHI-FBR-Smooth | 48 | 18.24 | 19.75 | c0097 | 0/6 |
| c0099 | SSHI-FBR-LC | 32 | 19.61 | 22.38 | c0230 | 1/6 |
| c0118 | SSHI-FBR-Filtered | 48 | 33.09 | 34.00 | c0156 | 1/6 |
| c0151 | SSHI-FBR-Pi | 48 | 22.00 | 33.96 | c0198 | 1/6 |

234 designs evaluated on the search conditions, 9 distinct structures (excluding the reference).

## Selected design

**c0156**: SSHI-FBR-Filtered (origin size, topology 50082e7d29c6)

```
D1 D pzp n_bridge DSCH
D2 D pzn n_bridge DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 6.01e-05
G1 SYNC ton=3.68e-06s phase=-0.0108 edges=both
R_filter R n_bridge out 142
C1 C out 0 2.07e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 19.1 | 0.143 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19.4 | 0.163 | 74.7 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 29.6 | 0.0639 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.3 | 0.237 | 11.3 | 69.8 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 19.1 | 0.178 | 24.2 | 94 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 20.8 | 0.149 | 34.6 | 113 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 14.2 | 0.208 | 24.1 | 81.7 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 18.8 | 0.12 | 51.8 | 142 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 30.5 | 0.0585 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 24.8 | 0.222 | 55.7 | 110 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0156: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 19 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 38 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.163 | <= 0.15 | -0.08 |
| search | S3 | ripple | 0.0296 | <= 0.02 | -0.48 |
| search | S4 | startup | 0.237 | <= 0.15 | -0.58 |
| search | S5 | startup | 0.178 | <= 0.15 | -0.19 |
| search | S6 | ripple | 0.0208 | <= 0.02 | -0.04 |
| heldout | H1 | startup | 0.208 | <= 0.15 | -0.39 |
| heldout | H3 | ripple | 0.0305 | <= 0.02 | -0.52 |
| heldout | H4 | ripple | 0.0248 | <= 0.02 | -0.24 |
| heldout | H4 | startup | 0.222 | <= 0.15 | -0.48 |
| heldout | H4 | settled | 0.0586 | <= 0.01 | -4.86 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3870 s |
| model calls | 13 |
| time in model calls | 2513 s |
| prompt tokens | 73037 |
| completion tokens | 91863 |
| of which reasoning tokens | not reported |
| simulations run | 1731 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 24330 s |
| simulation wall time | 3303 s |
| screening simulations | 159 |
| screening wall time | 96 s |
| value sizing wall time | 2890 s |
| designs proposed / invalid / duplicate | 13 / 0 / 0 |
| structures / passed the screen | 13 / 9 |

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
