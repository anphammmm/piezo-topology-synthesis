# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/no_screen/seed5`. Stop reason: **stagnation**. Selected design: **c0097** (sync_bridge_lfilter).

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
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | fbr_zener_fixed | new_topology | 433624d3651f | evaluated |  | c0001 | 0/6 | 6.45 | pinned |
| 1 | 2 | sync_zener_fixed | new_topology | 1fd12fe552d3 | evaluated |  | c0002 | 0/6 | 6.45 | pinned |
| 1 | 3 | sync_diode_zener_fixed | new_topology | 5b47f3b8a814 | evaluated |  | c0003 | 0/6 | 6.45 | pinned |
| 2 | 1 | sync_bridge_zener |  |  | invalid | DZ1: value='DZ33' is not a number / DZ1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 3 | 1 | fbr_corrected | new_topology | ba973e766678 | evaluated |  | c0004 | 1/6 | 22.10 | underpower / slow_start / not_settled / ripple |
| 3 | 2 | sync_bridge | new_topology | b8c15461bdb9 | evaluated |  | c0005 | 2/6 | 33.78 | underpower / slow_start / not_settled / ripple |
| 3 | 3 | sync_half_bridge | new_topology | 701ec5eac69a | evaluated |  | c0006 | 0/6 | 6.45 | pinned |
| 4 | 1 | boost_rectifier | new_topology | 1653b5523a2a | evaluated |  | c0063 | 0/6 | 0.38 | sim_failed / pinned |
| 4 | 2 | sync_boost_half | new_topology | 797b3cf2a840 | evaluated |  | c0064 | 0/6 | -30.00 | sim_failed |
| 5 | 1 | sync_bridge_lfilter | new_topology | 60774daa6a9a | evaluated |  | c0097 | 4/6 | 66.95 | not_settled / ripple |
| 5 | 2 | fbr_lfilter | new_topology | 03b9257386ac | evaluated |  | c0098 | 4/6 | 64.33 | underpower |
| 6 | 1 | sync_bridge_pi_filter |  |  | invalid | DZ1: value='DZ33' is not a number / DZ1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 7 | 1 | sync_bridge_pi_filter |  |  | invalid | DZ1: value='DZ33' is not a number / DZ1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 8 | 1 | sync_pi_filter_fixed |  |  | invalid | DZ1: value='DZ33' is not a number / DZ1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |
| 9 | 1 | sync_bridge_pi_filter_fixed |  |  | invalid | D1: value='DSCH' is not a number / DZ1: value='DZ33' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 /  | - | - | - | - |
| 10 | 1 | sync_bridge_pi_filter_fixed |  |  | invalid | DZ1: value='DZ33' is not a number / DZ1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 228 | 8515 |
| 2 | 2 | 201 | 7202 |
| 3 | 2 | 311 | 11043 |
| 4 | 2 | 316 | 11052 |
| 5 | 2 | 183 | 6423 |
| 6 | 2 | 173 | 6038 |
| 7 | 2 | 185 | 6568 |
| 8 | 2 | 174 | 6051 |
| 9 | 2 | 219 | 7713 |
| 10 | 2 | 184 | 6618 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0005 | sync_bridge | 48 | 33.78 | 56.98 | c0047 | 3/6 |
| c0004 | fbr_corrected | 48 | 22.10 | 64.35 | c0091 | 4/6 |
| c0097 | sync_bridge_lfilter | 48 | 66.95 | 64.47 | c0133 | 4/6 |
| c0098 | fbr_lfilter | 48 | 64.33 | 64.35 | c0202 | 4/6 |

203 designs evaluated on the search conditions, 10 distinct structures (excluding the reference).

## Selected design

**c0097**: sync_bridge_lfilter (origin llm, topology 60774daa6a9a)

```
S1 S pzp n1 ctrl=SYNC1
S2 S pzn 0 ctrl=SYNC1
S3 S pzn n1 ctrl=SYNC2
S4 S pzp 0 ctrl=SYNC2
SYNC1 SYNC ton=0.0002s phase=0 edges=pos
SYNC2 SYNC ton=0.0002s phase=0 edges=neg
L1 L n1 out 0.001
D1 D n1 out DSCH
C1 C out 0 1e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.37 | 2.4 | 46.1 | 0.12 | 17 | 26.3 | ok | ok | ok | ok | ok |
| S2 | 2.3 | 2.33 | 63.6 | 0.26 | 7.75 | 14.7 | ok | ok | **FAIL** | ok | **FAIL** |
| S3 | 3.37 | 3.39 | 42.8 | 0.0475 | 2.41 | 69.6 | ok | ok | ok | ok | ok |
| S4 | 2.01 | 2.03 | 43.4 | 0.32 | 4.03 | 7.71 | ok | ok | ok | ok | ok |
| S5 | 1.89 | 1.91 | 41.8 | 0.09 | 23.8 | 33.4 | ok | ok | ok | ok | ok |
| S6 | 2.03 | 2.06 | 59.5 | 0.145 | 20.6 | 35.8 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.08 | 2.11 | 46.1 | 0.2 | 9.23 | 15.7 | ok | ok | ok | ok | ok |
| H2 | 2.71 | 2.74 | 51.5 | 0.07 | 33.4 | 53.5 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.36 | 3.42 | 73.5 | 0.04 | 1.13 | 152 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.89 | 1.92 | 50 | 0.317 | 7.62 | 13.6 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0097: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 56 % |
| S2 | 0 % |
| S3 | 81 % |
| S4 | 88 % |
| S5 | 62 % |
| S6 | 0 % |
| H1 | 56 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 25 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | ripple | 0.0636 | <= 0.05 | -0.27 |
| search | S2 | settled | 0.0208 | <= 0.02 | -0.04 |
| search | S6 | ripple | 0.0595 | <= 0.05 | -0.19 |
| heldout | H2 | ripple | 0.0515 | <= 0.05 | -0.03 |
| heldout | H3 | ripple | 0.0735 | <= 0.05 | -0.47 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2906 s |
| model calls | 20 |
| time in model calls | 2175 s |
| prompt tokens | 120371 |
| completion tokens | 77223 |
| of which reasoning tokens | not reported |
| simulations run | 1386 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13629 s |
| simulation wall time | 1911 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 1354 s |
| designs proposed / invalid / duplicate | 16 / 6 / 0 |
| structures / passed the screen | 10 / 0 |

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
