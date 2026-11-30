# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed4`. Stop reason: **stagnation**. Selected design: **c0060** (SSHI_FullBridge_Corrected).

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
| 1 | 1 | SSHI_FullBridge | new_topology | 5dbdf815b760 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 1 | 2 | SSHI_HalfBridge | new_topology | 3be50bad8e3c | evaluated | S2 233 % S4 903 % S6 458 % | c0001 | 0/6 | -15.40 | underpower / ripple |
| 1 | 3 | SyncRect_L | new_topology | 83d35f29da4e | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 2 | 1 | SSHI_FullBridge_Corrected | new_topology | c364d0f2b6ab | evaluated | S2 254 % S4 984 % S6 522 % | c0034 | 1/6 | 34.07 | slow_start / ripple |
| 3 | 1 | SyncRect_SSHI_Hybrid | new_topology | 2eb57f4087e9 | evaluated | S2 248 % S4 952 % S6 524 % | c0067 | 0/6 | 11.53 | slow_start / ripple |
| 4 | 1 | SECE_Enhanced_Dual | new_topology | 5300cabfee8d | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 5 | 1 | SyncFullBridge_NoFlip | new_topology | 46ef5f42975f | screen_failed | S2 96 % S4 -46 % S6 151 % | - | - | - | underpower |
| 6 | 1 | SSHI_FullBridge_PiFilter | new_topology | a2a8ec0c1662 | evaluated | S2 253 % S4 981 % S6 520 % | c0148 | 2/6 | 45.32 | slow_start / ripple |
| 7 | 1 | SSHI_FullBridge_LCFilter | new_topology | 7a87dc7c5d58 | evaluated | S2 253 % S4 981 % S6 521 % | c0181 | 0/6 | 20.39 | ripple |
| 8 | 1 | SSHI_FullBridge_PiFilter_Optimized | new_topology | a2a8ec0c1662 | duplicate | same as c0148 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 258 | 9848 |
| 2 | 1 | 198 | 7258 |
| 3 | 1 | 237 | 8867 |
| 4 | 1 | 250 | 9488 |
| 5 | 1 | 212 | 8298 |
| 6 | 1 | 203 | 7852 |
| 7 | 1 | 201 | 7751 |
| 8 | 1 | 206 | 8037 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_HalfBridge | 48 | -15.40 | 6.41 | c0137 | 0/6 |
| c0034 | SSHI_FullBridge_Corrected | 48 | 34.07 | 45.38 | c0060 | 2/6 |
| c0067 | SyncRect_SSHI_Hybrid | 48 | 11.53 | 17.43 | c0128 | 0/6 |
| c0148 | SSHI_FullBridge_PiFilter | 48 | 45.32 | 34.43 | c0192 | 1/6 |
| c0181 | SSHI_FullBridge_LCFilter | 48 | 20.39 | 21.26 | c0241 | 0/6 |

246 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0060**: SSHI_FullBridge_Corrected (origin size, topology c364d0f2b6ab)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n_flip ctrl=G1
L1 L n_flip pzn 0.00122
G1 SYNC ton=1.75e-05s phase=0.0135 edges=both
C1 C out 0 1.88e-06
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 19.3 | 0.128 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19.6 | 0.147 | 74.8 | 117 | ok | ok | ok | ok | ok |
| S3 | 3.4 | 3.42 | 29.8 | 0.0581 | 5.27 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12.3 | 0.212 | 11.3 | 70.1 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 19.2 | 0.16 | 24.2 | 94.1 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 20.7 | 0.133 | 34.6 | 114 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 14.2 | 0.187 | 24.1 | 81.9 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.39 | 20 | 0.109 | 51.8 | 142 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 30.3 | 0.0532 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.35 | 3.36 | 19.5 | 0.198 | 56 | 110 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0060: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 12 % |
| H1 | 0 % |
| H2 | 69 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0298 | <= 0.02 | -0.49 |
| search | S4 | startup | 0.212 | <= 0.15 | -0.41 |
| search | S5 | startup | 0.16 | <= 0.15 | -0.06 |
| search | S6 | ripple | 0.0207 | <= 0.02 | -0.03 |
| heldout | H1 | startup | 0.187 | <= 0.15 | -0.25 |
| heldout | H2 | ripple | 0.02 | <= 0.02 | -0.00 |
| heldout | H3 | ripple | 0.0303 | <= 0.02 | -0.51 |
| heldout | H4 | startup | 0.198 | <= 0.15 | -0.32 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3977 s |
| model calls | 9 |
| time in model calls | 1765 s |
| prompt tokens | 46492 |
| completion tokens | 67399 |
| of which reasoning tokens | not reported |
| simulations run | 1755 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 26702 s |
| simulation wall time | 3574 s |
| screening simulations | 111 |
| screening wall time | 75 s |
| value sizing wall time | 3266 s |
| designs proposed / invalid / duplicate | 10 / 0 / 1 |
| structures / passed the screen | 9 / 5 |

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
