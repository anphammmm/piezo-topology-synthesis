# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed2`. Stop reason: **stagnation**. Selected design: **c0001** (parallel_sshi_bridge).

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
| 1 | 1 | sync_full_bridge | new_topology | 1fd12fe552d3 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 1 | 2 | fbr_clamped | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 1 | 3 | sync_half_bridge | new_topology | c6dfddae2b2d | screen_failed | S2 -0 % S4 -17 % S6 -2 % | - | - | - | underpower |
| 2 | 1 | sync_doubler_fixed | new_topology | 40d9e90e9fef | screen_failed | S2 -8 % S4 -56 % S6 -19 % | - | - | - | underpower |
| 3 | 1 | sshi_fbr_fixed | new_topology | 5b8947b34dc4 | screen_failed | S2 -9 % S4 -61 % S6 -46 % | - | - | - | underpower |
| 4 | 1 | sshi_fbr_clamp | new_topology | 5dbdf815b760 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 5 | 1 | parallel_sshi_bridge | new_topology | c364d0f2b6ab | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | 22.87 | slow_start / ripple |
| 6 | 1 | half_bridge_sshi | new_topology | 15bde90dfa21 | screen_failed | S2 -4 % S4 -23 % S6 -8 % | - | - | - | underpower |
| 7 | 1 | resonant_sce | new_topology | 5300cabfee8d | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 8 | 1 | symmetric_sece | new_topology | 1feda386579f | screen_failed | S2 362 % S4 -53 % S6 655 % | - | - | - | underpower |
| 9 | 1 | symmetric_parallel_sshi | new_topology | a031c84870c4 | evaluated | S2 244 % S4 923 % S6 500 % | c0050 | 0/6 | 22.61 | slow_start / ripple |
| 10 | 1 | boosted_sshi_rectifier_fixed | new_topology | 26162b75d6d2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 309 | 12474 |
| 2 | 2 | 368 | 14431 |
| 3 | 2 | 218 | 8615 |
| 4 | 1 | 186 | 7531 |
| 5 | 1 | 163 | 6618 |
| 6 | 1 | 168 | 6716 |
| 7 | 1 | 241 | 9704 |
| 8 | 1 | 183 | 6973 |
| 9 | 1 | 182 | 6873 |
| 10 | 2 | 284 | 10576 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | parallel_sshi_bridge | 48 | 22.87 | 22.07 | c0042 | 0/6 |
| c0050 | symmetric_parallel_sshi | 48 | 22.61 | 21.98 | c0077 | 0/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0001**: parallel_sshi_bridge (origin llm, topology c364d0f2b6ab)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.01
G1 SYNC ton=4.97e-05s phase=0 edges=both
C1 C out 0 2.2e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 17.9 | 0.151 | 34.5 | 118 | ok | ok | ok | **FAIL** | ok |
| S2 | 3.35 | 3.36 | 18 | 0.172 | 74.7 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 28.1 | 0.0679 | 5.27 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 11.5 | 0.249 | 11.3 | 69.9 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 17.8 | 0.187 | 24.2 | 94.1 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19.1 | 0.157 | 34.6 | 114 | ok | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 13.2 | 0.221 | 24.1 | 81.8 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 18 | 0.127 | 51.8 | 142 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 29.1 | 0.0625 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 40.4 | 0.233 | 55.6 | 110 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0001: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 31 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 75 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | startup | 0.151 | <= 0.15 | -0.01 |
| search | S2 | startup | 0.172 | <= 0.15 | -0.15 |
| search | S3 | ripple | 0.0281 | <= 0.02 | -0.41 |
| search | S4 | startup | 0.249 | <= 0.15 | -0.66 |
| search | S5 | startup | 0.187 | <= 0.15 | -0.24 |
| search | S6 | startup | 0.157 | <= 0.15 | -0.05 |
| heldout | H1 | startup | 0.221 | <= 0.15 | -0.48 |
| heldout | H3 | ripple | 0.0291 | <= 0.02 | -0.46 |
| heldout | H4 | ripple | 0.0404 | <= 0.02 | -1.02 |
| heldout | H4 | startup | 0.233 | <= 0.15 | -0.55 |
| heldout | H4 | settled | 0.0987 | <= 0.01 | -8.87 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2682 s |
| model calls | 14 |
| time in model calls | 2302 s |
| prompt tokens | 53112 |
| completion tokens | 90511 |
| of which reasoning tokens | not reported |
| simulations run | 909 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 7374 s |
| simulation wall time | 992 s |
| screening simulations | 147 |
| screening wall time | 83 s |
| value sizing wall time | 691 s |
| designs proposed / invalid / duplicate | 12 / 0 / 0 |
| structures / passed the screen | 12 / 2 |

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
