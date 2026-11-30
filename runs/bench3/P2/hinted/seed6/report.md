# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed6`. Stop reason: **round_budget**. Selected design: **c0335** (parallel_sshi_zener_clamp).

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
| 1 | 1 | parallel_sshi | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -5.66 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | direct_boost | new_topology | 7ab6874f4f8a | screen_failed | S2 -12 % S4 -58 % S6 -60 % | - | - | - | underpower |
| 1 | 3 | half_bridge_sshi | new_topology | 89e634e6fa47 | evaluated | S2 794 % S4 2282 % S6 1490 % | c0002 | 0/6 | -5.52 | overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | sshi_with_bleeder | modify_topology | a420faa43edf | screen_failed | S2 -115 % S4 -540 % S6 -255 % | - | - | - | underpower |
| 3 | 1 | parallel_sshi_zener | new_topology | 1b57b359d939 | evaluated | S2 750 % S4 2197 % S6 1498 % | c0091 | 0/6 | -6.84 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | parallel_sshi_piezo_clamp | new_topology | 81aec14c3ede | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 5 | 1 | parallel_sshi_bleed_cap | modify_topology | 3c485fc71491 | evaluated | S2 719 % S4 2051 % S6 1432 % | c0148 | 0/6 | -13.95 | underpower / overvoltage / slow_start / not_settled / ripple |
| 6 | 1 | parallel_sshi_regulated | new_topology | 3c485fc71491 | duplicate | same as c0148 | - | - | - | - |
| 7 | 1 | parallel_sshi_clamped | new_topology | 43c712aa120c | evaluated | S2 794 % S4 2404 % S6 1608 % | c0197 | 0/6 | 19.98 | overvoltage / slow_start / not_settled |
| 8 | 1 | parallel_sshi_shunt_clamp | new_topology | 6924fee751cd | screen_failed | S2 -308828 % S4 -1451707 % S6 -757910 % | - | - | - | underpower |
| 9 | 1 | parallel_sshi_zener_diode_clamp | new_topology | b136e2b57625 | evaluated | S2 794 % S4 2404 % S6 1606 % | c0246 | 0/6 | -5.97 | overvoltage / slow_start / not_settled / ripple |
| 10 | 1 | parallel_sshi_zener_clamp_fixed | new_topology | eb4248d8b25d | screen_failed | S2 -308828 % S4 -1451707 % S6 -757910 % | - | - | - | underpower |
| 11 | 1 | parallel_sshi_zener_clamp | new_topology | 2408d9f4905e | evaluated | S2 735 % S4 2127 % S6 1094 % | c0287 | 4/6 | 67.67 | ripple |
| 12 | 1 | parallel_sshi_lc_filter_clamp | new_topology | 54e5ac0e7f06 | evaluated | S2 733 % S4 2119 % S6 1098 % | c0320 | 5/6 | 78.67 | ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 370 | 9537 |
| 2 | 2 | 300 | 9868 |
| 3 | 1 | 178 | 6967 |
| 4 | 1 | 204 | 8029 |
| 5 | 1 | 272 | 10589 |
| 6 | 1 | 193 | 6213 |
| 7 | 1 | 254 | 9957 |
| 8 | 1 | 175 | 6786 |
| 9 | 1 | 176 | 5789 |
| 10 | 1 | 162 | 6309 |
| 11 | 1 | 104 | 3919 |
| 12 | 1 | 184 | 5700 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | half_bridge_sshi | 48 | -5.52 | 36.43 | c0032 | 2/6 |
| c0001 | parallel_sshi | 48 | -5.66 | 30.21 | c0095 | 1/6 |
| c0091 | parallel_sshi_zener | 48 | -6.84 | -6.07 | c0137 | 0/6 |
| c0148 | parallel_sshi_bleed_cap | 48 | -13.95 | 52.10 | c0178 | 3/6 |
| c0197 | parallel_sshi_clamped | 48 | 19.98 | 22.02 | c0235 | 0/6 |
| c0246 | parallel_sshi_zener_diode_clamp | 40 | -5.97 | 51.92 | c0271 | 3/6 |
| c0287 | parallel_sshi_zener_clamp | 48 | 67.67 | 90.42 | c0335 | 6/6 |

337 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

## Selected design

**c0335**: parallel_sshi_zener_clamp (origin size, topology 2408d9f4905e)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n_inv 9.71e-05
S1 S n_inv pzn ctrl=G1
G1 SYNC ton=4.59e-06s phase=0.0272 edges=both
C1 C out 0 1.84e-06
Dc1 D out nc1 DSI
Dc2 D nc1 nc2 DSI
Dc3 D nc2 nc3 DSI
Dc4 D nc3 nc4 DSI
DZ1 D 0 nc4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.1 | 5.11 | 27.1 | 0.249 | 11.8 | 204 | ok | ok | ok | ok | ok |
| S2 | 5.08 | 5.09 | 27.1 | 0.259 | 25.8 | 204 | ok | ok | ok | ok | ok |
| S3 | 5.27 | 5.29 | 50 | 0.118 | 2.77 | 425 | ok | ok | ok | ok | ok |
| S4 | 5.01 | 5.01 | 18.8 | 0.384 | 5.33 | 133 | ok | ok | ok | ok | ok |
| S5 | 5.06 | 5.08 | 28 | 0.298 | 7.77 | 169 | ok | ok | ok | ok | ok |
| S6 | 4.74 | 4.76 | 29 | 0.273 | 10.2 | 184 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.03 | 5.04 | 20.9 | 0.339 | 7.67 | 151 | ok | ok | ok | ok | ok |
| H2 | 5.13 | 5.14 | 25.5 | 0.212 | 17.6 | 241 | ok | ok | ok | ok | ok |
| H3 | 5.73 | 5.75 | 57.9 | 0.104 | 1.49 | 552 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.44 | 4.46 | 26.3 | - | 13.2 | 172 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0335: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 44 % |
| S4 | 56 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 81 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 19 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.75 | <= 5.5 | -0.05 |
| heldout | H3 | ripple | 0.0579 | <= 0.05 | -0.16 |
| heldout | H4 | vout_min | 4.44 | >= 4.5 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3301 s |
| model calls | 13 |
| time in model calls | 2571 s |
| prompt tokens | 80182 |
| completion tokens | 89663 |
| of which reasoning tokens | not reported |
| simulations run | 2349 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18582 s |
| simulation wall time | 2522 s |
| screening simulations | 159 |
| screening wall time | 105 s |
| value sizing wall time | 2140 s |
| designs proposed / invalid / duplicate | 14 / 0 / 1 |
| structures / passed the screen | 13 / 8 |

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
