# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/hinted/seed1`. Stop reason: **stagnation**. Selected design: **c0087** (sshi_fbr_both).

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
| 1 | 1 | sshi_fbr_both | new_topology | 6e6749432f4c | evaluated | S2 794 % S4 2404 % S6 1608 % | c0001 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 1 | 2 | sshi_fbr_pos | new_topology | 38082741481a | evaluated | S2 298 % S4 128 % S6 391 % | c0002 | 0/6 | -0.88 | underpower / overvoltage / not_settled / ripple |
| 1 | 3 | sshi_half_both | new_topology | 465cda203ef8 | screen_failed | S2 -12 % S4 -56 % S6 -61 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_clamped | new_topology | 1b57b359d939 | evaluated | S2 296 % S4 66 % S6 521 % | c0027 | 0/6 | -12.89 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | sshi_half_rect | new_topology | 89e634e6fa47 | evaluated | S2 808 % S4 2413 % S6 1578 % | c0068 | 0/6 | -6.78 | overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | sshi_fbr_pos_shunt | new_topology | a4af748c00d5 | screen_failed | S2 271 % S4 3 % S6 332 % | - | - | - | underpower |
| 5 | 1 | sshi_greinacher_both | new_topology | c9112ba5e982 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 6 | 1 | sshi_fbr_dual_zener | modify_topology | 43c712aa120c | evaluated | S2 506 % S4 1500 % S6 988 % | c0189 | 0/6 | 12.26 | overvoltage / ripple |
| 7 | 1 | sshi_fbr_pos_shunt | new_topology | a4af748c00d5 | duplicate | same as sshi_fbr_pos_shunt | - | - | - | - |
| 7 | 2 | sshi_fbr_both_shunt | new_topology | 1b57b359d939 | duplicate | same as c0027 | - | - | - | - |
| 8 | 1 | sshi_fbr_both_bleed | new_topology | 3c485fc71491 | evaluated | S2 782 % S4 2345 % S6 1580 % | c0246 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 9 | 1 | sshi_hb_basic | new_topology | 2475e5c6470b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 9 | 2 | sshi_hb_clamped | new_topology | defccf234cc1 | screen_failed | S2 -534391 % S4 -2511636 % S6 -1200685 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 189 | 7319 |
| 2 | 1 | 124 | 4556 |
| 3 | 1 | 222 | 8650 |
| 4 | 1 | 208 | 8307 |
| 5 | 1 | 243 | 9509 |
| 6 | 1 | 212 | 8260 |
| 7 | 1 | 219 | 8536 |
| 8 | 1 | 209 | 8214 |
| 9 | 1 | 225 | 8782 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | sshi_fbr_pos | 48 | -0.88 | 16.21 | c0021 | 0/6 |
| c0001 | sshi_fbr_both | 48 | -1.65 | 51.94 | c0087 | 3/6 |
| c0068 | sshi_half_rect | 48 | -6.78 | 12.81 | c0147 | 0/6 |
| c0027 | sshi_fbr_clamped | 48 | -12.89 | 25.41 | c0168 | 1/6 |
| c0189 | sshi_fbr_dual_zener | 48 | 12.26 | 39.75 | c0211 | 2/6 |
| c0246 | sshi_fbr_both_bleed | 48 | -1.65 | 40.88 | c0270 | 2/6 |

295 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0087**: sshi_fbr_both (origin size, topology 6e6749432f4c)

```
L1 L pzp n1 0.00117
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.24e-05s phase=0.137 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 4.75e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.04 | 5.06 | 23.8 | 0.184 | 11.6 | 54.5 | ok | ok | ok | ok | ok |
| S2 | 4.61 | 4.63 | 39.6 | 0.27 | 21.3 | 56.8 | ok | ok | ok | ok | ok |
| S3 | 11.1 | 11.1 | 17.4 | 0.0476 | 12.2 | 206 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.41 | 3.42 | 11.1 | - | 2.48 | 23.7 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.32 | 5.34 | 26 | 0.193 | 8.59 | 47.3 | ok | ok | ok | ok | ok |
| S6 | 3.21 | 3.23 | 26.8 | - | 4.69 | 21.5 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.81 | 3.82 | 14.5 | - | 4.41 | 30.2 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 8.76 | 8.79 | 68.1 | 0.0986 | 51.2 | 177 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H3 | 12.9 | 12.9 | 14 | 0.0387 | 7.6 | 278 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.68 | 3.72 | 75 | - | 9.05 | 58.1 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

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
| S1 | 25 % |
| S2 | 25 % |
| S3 | 0 % |
| S4 | 12 % |
| S5 | 38 % |
| S6 | 0 % |
| H1 | 19 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 11.1 | <= 5.5 | -1.01 |
| search | S4 | vout_min | 3.41 | >= 4.5 | -0.24 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 3.21 | >= 4.5 | -0.29 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.81 | >= 4.5 | -0.15 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 8.79 | <= 5.5 | -0.60 |
| heldout | H2 | ripple | 0.0681 | <= 0.05 | -0.36 |
| heldout | H2 | settled | 0.041 | <= 0.02 | -1.05 |
| heldout | H3 | vout_max | 12.9 | <= 5.5 | -1.35 |
| heldout | H4 | vout_min | 3.68 | >= 4.5 | -0.18 |
| heldout | H4 | ripple | 0.075 | <= 0.05 | -0.50 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2485 s |
| model calls | 9 |
| time in model calls | 1850 s |
| prompt tokens | 55556 |
| completion tokens | 72133 |
| of which reasoning tokens | not reported |
| simulations run | 2073 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16299 s |
| simulation wall time | 2187 s |
| screening simulations | 135 |
| screening wall time | 73 s |
| value sizing wall time | 1858 s |
| designs proposed / invalid / duplicate | 13 / 0 / 2 |
| structures / passed the screen | 11 / 6 |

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
