# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed9`. Stop reason: **round_budget**. Selected design: **c0150** (SSHI_FBR_DoubleLC_FastStart).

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
| 1 | 1 | SSHI_FBR_Zener | new_topology | c364d0f2b6ab | evaluated | S2 254 % S4 984 % S6 521 % | c0001 | 0/6 | -5.22 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | SemiSync_Zener | new_topology | 1b75a675788c | screen_failed | S2 3 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 1 | 3 | FBR_Zener_Optim | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 2 | 1 | SECE_SyncRect_Fixed | new_topology | 38ecca28f2a6 | screen_failed | S2 1291 % S4 -55 % S6 1414 % | - | - | - | underpower |
| 3 | 1 | SECE_ChargePump_Fixed | new_topology | 5ccb6133b54e | screen_failed | S2 -4 % S4 -29 % S6 -12 % | - | - | - | underpower |
| 4 | 1 | SECE_Dual_Sync | new_topology | b56cf75c1a57 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 5 | 1 | Dual_FlyCap_SECE_Fixed | new_topology | 09532a2d2a1e | screen_failed | S2 -8 % S4 -56 % S6 -20 % | - | - | - | underpower |
| 6 | 1 | Sync_Rectifier_FullBridge | new_topology | b8c15461bdb9 | screen_failed | S2 96 % S4 -37 % S6 145 % | - | - | - | underpower |
| 7 | 1 | SSHI_FBR_LCFilter | modify_topology | 7a87dc7c5d58 | evaluated | S2 250 % S4 961 % S6 516 % | c0050 | 0/6 | 19.96 | ripple |
| 8 | 1 | SSHI_FBR_PiFilter | new_topology | a2a8ec0c1662 | evaluated | S2 250 % S4 962 % S6 515 % | c0059 | 0/6 | 20.64 | ripple |
| 9 | 1 | SSHI_FBR_DoubleLC | new_topology | da6a02facd55 | evaluated | S2 250 % S4 962 % S6 515 % | c0092 | 2/6 | 45.10 | slow_start / ripple |
| 10 | 1 | SSHI_FBR_LCLC | new_topology | 4dabfefce157 | evaluated | S2 250 % S4 961 % S6 516 % | c0141 | 1/6 | 34.19 | slow_start / ripple |
| 11 | 1 | SSHI_FBR_DoubleLC_FastStart | new_topology | 25fb8019f57d | evaluated | S2 250 % S4 962 % S6 515 % | c0150 | 2/6 | 45.10 | slow_start / ripple |
| 12 | 1 | SSHI_FBR_DoubleLC_StartPath | new_topology | 5c845a362d88 | evaluated | S2 250 % S4 962 % S6 515 % | c0175 | 2/6 | 45.10 | slow_start / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 193 | 7583 |
| 2 | 2 | 273 | 10662 |
| 3 | 2 | 236 | 9321 |
| 4 | 1 | 272 | 10892 |
| 5 | 2 | 306 | 12036 |
| 6 | 1 | 199 | 7566 |
| 7 | 1 | 252 | 9778 |
| 8 | 1 | 158 | 6154 |
| 9 | 1 | 149 | 6009 |
| 10 | 1 | 249 | 9940 |
| 11 | 1 | 213 | 8308 |
| 12 | 1 | 149 | 5785 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR_Zener | 48 | -5.22 | 15.37 | c0015 | 1/6 |
| c0050 | SSHI_FBR_LCFilter | 8 | 19.96 | 18.79 | c0058 | 0/6 |
| c0059 | SSHI_FBR_PiFilter | 32 | 20.64 | 33.08 | c0073 | 1/6 |
| c0092 | SSHI_FBR_DoubleLC | 48 | 45.10 | 33.11 | c0128 | 1/6 |
| c0141 | SSHI_FBR_LCLC | 8 | 34.19 | 22.24 | c0144 | 0/6 |
| c0150 | SSHI_FBR_DoubleLC_FastStart | 48 | 45.10 | 33.99 | c0194 | 1/6 |

200 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0150**: SSHI_FBR_DoubleLC_FastStart (origin llm, topology 25fb8019f57d)

```
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n_ind ctrl=G1
L1 L n_ind pzn 0.0001
G1 SYNC ton=4.97e-06s phase=0 edges=both
C_rect C n_rect 0 1e-07
L2 L n_rect n_mid 0.001
C_mid C n_mid 0 1e-06
L3 L n_mid out 0.001
C1 C out 0 1e-06
DZ1 D 0 out DZ33
DZ_fast D out n_rect DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.2 | 0.143 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 18.4 | 0.163 | 74.8 | 118 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 28.5 | 0.0646 | 5.27 | 242 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.7 | 0.237 | 11.3 | 70.1 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.1 | 0.178 | 24.2 | 94.3 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.4 | 0.148 | 34.6 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 13.5 | 0.209 | 24.1 | 82 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 18.7 | 0.122 | 51.8 | 142 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 29.3 | 0.059 | 1.15 | 303 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 19.3 | 0.222 | 55.9 | 110 | ok | ok | ok | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0150: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 25 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 81 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.163 | <= 0.15 | -0.09 |
| search | S3 | ripple | 0.0285 | <= 0.02 | -0.42 |
| search | S4 | startup | 0.237 | <= 0.15 | -0.58 |
| search | S5 | startup | 0.178 | <= 0.15 | -0.19 |
| heldout | H1 | startup | 0.209 | <= 0.15 | -0.39 |
| heldout | H3 | ripple | 0.0293 | <= 0.02 | -0.47 |
| heldout | H4 | startup | 0.222 | <= 0.15 | -0.48 |
| heldout | H4 | settled | 0.0347 | <= 0.01 | -2.47 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3793 s |
| model calls | 15 |
| time in model calls | 2648 s |
| prompt tokens | 75045 |
| completion tokens | 104034 |
| of which reasoning tokens | not reported |
| simulations run | 1539 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16352 s |
| simulation wall time | 2315 s |
| screening simulations | 171 |
| screening wall time | 104 s |
| value sizing wall time | 1933 s |
| designs proposed / invalid / duplicate | 14 / 0 / 0 |
| structures / passed the screen | 14 / 7 |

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
