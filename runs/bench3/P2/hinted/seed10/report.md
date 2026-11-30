# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed10`. Stop reason: **stagnation**. Selected design: **c0036** (psshi_fbr).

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
| 1 | 1 | psshi_fbr | new_topology | 6e6749432f4c | evaluated | S2 794 % S4 2404 % S6 1608 % | c0001 | 0/6 | -8.70 | underpower / overvoltage / slow_start / not_settled / ripple |
| 2 | 1 | psshi_sync_rect | new_topology | a82e81db2cf4 | evaluated | S2 554 % S4 1282 % S6 1027 % | c0042 | 0/6 | -13.95 | pinned |
| 3 | 1 | psshi_fbr_bleed | modify_topology | 5aea3cc39d6c | screen_failed | S2 -32531 % S4 -154124 % S6 -71932 % | - | - | - | underpower |
| 4 | 1 | psshi_fbr_zener_clamp | new_topology | 7faa94e0c0a9 | screen_failed | S2 -203964 % S4 -958720 % S6 -436996 % | - | - | - | underpower |
| 5 | 1 | psshi_fbr_input_clamp | new_topology | 1642d3420120 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 6 | 1 | psshi_sync_half | new_topology | a82e81db2cf4 | duplicate | same as c0042 | - | - | - | - |
| 6 | 2 | psshi_fbr_shunt | new_topology | 3c485fc71491 | evaluated | S2 774 % S4 2307 % S6 1564 % | c0051 | 0/6 | -5.76 | overvoltage / slow_start / not_settled / ripple |
| 7 | 1 | psshi_half_rect_shunt | new_topology | c89dd0b52afe | screen_failed | S2 -31 % S4 -147 % S6 -69 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 228 | 8963 |
| 2 | 1 | 199 | 7989 |
| 3 | 1 | 154 | 6181 |
| 4 | 2 | 262 | 10540 |
| 5 | 1 | 269 | 10678 |
| 6 | 1 | 332 | 12923 |
| 7 | 1 | 231 | 9043 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | psshi_fbr | 48 | -8.70 | 41.67 | c0036 | 2/6 |
| c0051 | psshi_fbr_shunt | 48 | -5.76 | 40.70 | c0096 | 2/6 |

100 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0036**: psshi_fbr (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.00053
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.86e-05s phase=0.0453 edges=both
C1 C out 0 2.85e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.05 | 5.07 | 38.5 | 0.0942 | 11.6 | 75.7 | ok | ok | ok | ok | ok |
| S2 | 4.67 | 4.7 | 65.9 | 0.124 | 21.9 | 78.5 | ok | ok | **FAIL** | ok | ok |
| S3 | 10.9 | 10.9 | 24.9 | 0.0237 | 11.9 | 288 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.41 | 3.42 | 17.5 | - | 2.47 | 33.3 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.32 | 5.33 | 37.1 | 0.0993 | 8.57 | 65.5 | ok | ok | ok | ok | ok |
| S6 | 5.78 | 5.81 | 57.8 | 0.0746 | 15.2 | 128 | ok | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.81 | 3.83 | 23.2 | - | 4.41 | 42.4 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 4.62 | 4.64 | 40.8 | 0.116 | 14.2 | 52.6 | ok | ok | ok | ok | ok |
| H3 | 12.8 | 12.8 | 16.7 | 0.0223 | 7.41 | 391 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.93 | 3.99 | 124 | - | 10.3 | 80.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0036: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 69 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 56 % |
| S6 | 12 % |
| H1 | 6 % |
| H2 | 56 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0659 | <= 0.05 | -0.32 |
| search | S3 | vout_max | 10.9 | <= 5.5 | -0.99 |
| search | S4 | vout_min | 3.41 | >= 4.5 | -0.24 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_max | 5.81 | <= 5.5 | -0.06 |
| search | S6 | ripple | 0.0578 | <= 0.05 | -0.16 |
| heldout | H1 | vout_min | 3.81 | >= 4.5 | -0.15 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 12.8 | <= 5.5 | -1.32 |
| heldout | H4 | vout_min | 3.93 | >= 4.5 | -0.13 |
| heldout | H4 | ripple | 0.124 | <= 0.05 | -1.49 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2005 s |
| model calls | 8 |
| time in model calls | 1676 s |
| prompt tokens | 36731 |
| completion tokens | 66317 |
| of which reasoning tokens | not reported |
| simulations run | 855 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 5911 s |
| simulation wall time | 804 s |
| screening simulations | 87 |
| screening wall time | 41 s |
| value sizing wall time | 573 s |
| designs proposed / invalid / duplicate | 8 / 0 / 1 |
| structures / passed the screen | 7 / 3 |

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
