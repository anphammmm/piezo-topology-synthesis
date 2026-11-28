# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/hinted/seed3`. Stop reason: **time_budget**. Selected design: **c0102** (P-SSHI-LC).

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
| 1 | 1 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -16.16 | underpower / ripple |
| 1 | 2 | SECE | new_topology | 2d1e8f0ed63e | screen_failed | S2 -23 % S4 -107 % S6 -50 % | - | - | - | underpower |
| 2 | 1 | Boost-Conv-Fixed | new_topology | 8a8f8f879228 | evaluated | S2 98 % S4 456 % S6 8846 % | c0042 | 0/6 | 6.45 | pinned / underpower |
| 3 | 1 | Rectified-Boost | new_topology | baa66dc46bfc | evaluated | S2 453 % S4 809 % S6 826 % | c0051 | 0/6 | -8.03 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | Half-Sync-SSHI | new_topology | 251567637509 | screen_failed | S2 122 % S4 -45 % S6 159 % | - | - | - | underpower |
| 5 | 1 | SSHI-Clamp-LowRipple | new_topology | 4294db5e5d10 | evaluated | S2 635 % S4 1656 % S6 1246 % | c0068 | 0/6 | -13.89 | underpower / overvoltage / slow_start / not_settled / ripple |
| 6 | 1 | P-SSHI-Clamp | new_topology | 2408d9f4905e | evaluated | S2 630 % S4 1654 % S6 853 % | c0077 | 1/6 | 33.93 | ripple |
| 7 | 1 | P-SSHI-LC | new_topology | 54e5ac0e7f06 | evaluated | S2 626 % S4 1638 % S6 851 % | c0102 | 5/6 | 79.10 | slow_start |
| 8 | 1 | P-SSHI-pi-filter | new_topology | 4e6ffabc284a | evaluated | S2 648 % S4 1718 % S6 855 % | c0111 | 4/6 | 68.24 | slow_start / ripple |
| 9 | 1 | P-SSHI-pi-filter-refined | new_topology | 4e6ffabc284a | duplicate | same as c0111 | - | - | - | - |
| 9 | 2 | P-SSHI-LC-tuned | modify_topology | 54e5ac0e7f06 | duplicate | same as c0102 | - | - | - | - |
| 10 | 1 | P-SSHI-HalfBridge-LC | new_topology | c23b415c357d | screen_failed | S2 -50 % S4 -236 % S6 -492 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 192 | 7670 |
| 2 | 2 | 262 | 10247 |
| 3 | 1 | 177 | 7016 |
| 4 | 1 | 217 | 8290 |
| 5 | 1 | 160 | 6270 |
| 6 | 1 | 181 | 7013 |
| 7 | 1 | 142 | 5460 |
| 8 | 1 | 293 | 11015 |
| 9 | 1 | 345 | 12911 |
| 10 | 1 | 226 | 8896 |
| 11 | 1 | 297 | 11653 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | P-SSHI | 48 | -16.16 | 9.86 | c0049 | 0/6 |
| c0051 | Rectified-Boost | 24 | -8.03 | 30.39 | c0073 | 1/6 |
| c0077 | P-SSHI-Clamp | 24 | 33.93 | 79.07 | c0097 | 5/6 |
| c0102 | P-SSHI-LC | 32 | 79.10 | 48.04 | c0123 | 3/6 |

136 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0102**: P-SSHI-LC (origin llm, topology 54e5ac0e7f06)

```
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n_rect out 0.001
C1 C out 0 2.2e-06
L1 L pzp n1 1e-05
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.57e-06s phase=0.0312 edges=both
Dc1 D out nc1 DSI
Dc2 D nc1 nc2 DSI
Dc3 D nc2 nc3 DSI
Dc4 D nc3 nc4 DSI
Zc D 0 nc4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.07 | 5.08 | 25.3 | 0.318 | 11.7 | 196 | ok | ok | ok | ok | ok |
| S2 | 5.04 | 5.05 | 25.4 | 0.333 | 25.4 | 196 | ok | ok | ok | ok | ok |
| S3 | 5.25 | 5.27 | 47.6 | 0.144 | 2.76 | 416 | ok | ok | ok | ok | ok |
| S4 | 4.95 | 4.96 | 18.6 | 0.509 | 5.22 | 126 | ok | ok | ok | **FAIL** | ok |
| S5 | 5.03 | 5.04 | 26.3 | 0.379 | 7.68 | 163 | ok | ok | ok | ok | ok |
| S6 | 4.71 | 4.73 | 25.3 | 0.347 | 10.1 | 178 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.99 | 5 | 19.1 | 0.444 | 7.54 | 143 | ok | ok | ok | **FAIL** | ok |
| H2 | 5.09 | 5.1 | 24.8 | 0.274 | 17.3 | 229 | ok | ok | ok | ok | ok |
| H3 | 5.71 | 5.74 | 55.2 | 0.128 | 1.48 | 541 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.4 | 4.41 | 24.8 | - | 12.9 | 165 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0102: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 50 % |
| S3 | 62 % |
| S4 | 0 % |
| S5 | 38 % |
| S6 | 56 % |
| H1 | 6 % |
| H2 | 56 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S4 | startup | 0.509 | <= 0.4 | -0.27 |
| heldout | H1 | startup | 0.444 | <= 0.4 | -0.11 |
| heldout | H3 | vout_max | 5.74 | <= 5.5 | -0.04 |
| heldout | H3 | ripple | 0.0552 | <= 0.05 | -0.10 |
| heldout | H4 | vout_min | 4.4 | >= 4.5 | -0.02 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 5070 s |
| model calls | 12 |
| time in model calls | 2492 s |
| prompt tokens | 66954 |
| completion tokens | 96441 |
| of which reasoning tokens | not reported |
| simulations run | 1107 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 34506 s |
| simulation wall time | 4739 s |
| screening simulations | 123 |
| screening wall time | 122 s |
| value sizing wall time | 3058 s |
| designs proposed / invalid / duplicate | 12 / 0 / 2 |
| structures / passed the screen | 10 / 7 |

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
