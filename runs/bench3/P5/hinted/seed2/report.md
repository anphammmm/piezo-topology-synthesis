# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed2`. Stop reason: **stagnation**. Selected design: **c0010** (P-SSHI).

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
| 1 | 1 | P-SSHI | new_topology | c364d0f2b6ab | evaluated | S2 254 % S4 984 % S6 522 % | c0001 | 1/6 | 34.07 | slow_start / ripple |
| 2 | 1 | Half-Bridge-SSHI | new_topology | 9375e33678a0 | screen_failed | S2 -4 % S4 -29 % S6 -16 % | - | - | - | underpower |
| 3 | 1 | P-SSHI-half-bridge | new_topology | b0624b0deab4 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 4 | 1 | No-Clamp-SSHI | new_topology | ea2bea07d459 | screen_failed | S2 -4 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 5 | 1 | S-SSHI | new_topology | d795e995788c | evaluated | S2 164 % S4 442 % S6 321 % | c0050 | 0/6 | -0.36 | slow_start / not_settled / ripple |
| 6 | 1 | Symmetric-SSHI | new_topology | cde0b8dafcf6 | evaluated | S2 249 % S4 956 % S6 512 % | c0091 | 0/6 | 22.83 | slow_start / ripple |
| 7 | 1 | Robust-HalfBridge-SSHI | new_topology | 087e8c1728d0 | evaluated | S2 304 % S4 1125 % S6 584 % | c0124 | 0/6 | 1.01 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 148 | 5531 |
| 2 | 1 | 181 | 6596 |
| 3 | 1 | 272 | 9659 |
| 4 | 1 | 265 | 9155 |
| 5 | 1 | 261 | 9422 |
| 6 | 1 | 254 | 9327 |
| 7 | 1 | 218 | 8154 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | P-SSHI | 48 | 34.07 | 45.31 | c0010 | 2/6 |
| c0050 | S-SSHI | 48 | -0.36 | 17.42 | c0068 | 0/6 |
| c0091 | Symmetric-SSHI | 48 | 22.83 | 21.78 | c0109 | 0/6 |

149 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0010**: P-SSHI (origin size, topology c364d0f2b6ab)

```
S1 S pzp n1 ctrl=G1
L1 L n1 pzn 0.00107
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 1.98e-06
DZ1 D 0 out DZ33
G1 SYNC ton=1.73e-05s phase=0.00934 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.38 | 3.38 | 18.7 | 0.134 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.36 | 19 | 0.153 | 74.8 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 29.1 | 0.0617 | 5.27 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.37 | 3.37 | 12 | 0.222 | 11.3 | 70.1 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.7 | 0.167 | 24.2 | 94.2 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 18.9 | 0.138 | 34.7 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.37 | 3.37 | 13.8 | 0.197 | 24.1 | 82 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.38 | 3.38 | 20.3 | 0.115 | 51.8 | 142 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 29.8 | 0.0566 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.35 | 3.35 | 18.8 | 0.208 | 55.9 | 110 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0010: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 31 % |
| S2 | 6 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 25 % |
| H1 | 0 % |
| H2 | 31 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.153 | <= 0.15 | -0.02 |
| search | S3 | ripple | 0.0291 | <= 0.02 | -0.46 |
| search | S4 | startup | 0.222 | <= 0.15 | -0.48 |
| search | S5 | startup | 0.167 | <= 0.15 | -0.11 |
| heldout | H1 | startup | 0.197 | <= 0.15 | -0.31 |
| heldout | H2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| heldout | H3 | ripple | 0.0298 | <= 0.02 | -0.49 |
| heldout | H4 | startup | 0.208 | <= 0.15 | -0.39 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2084 s |
| model calls | 7 |
| time in model calls | 1598 s |
| prompt tokens | 27549 |
| completion tokens | 57844 |
| of which reasoning tokens | not reported |
| simulations run | 1149 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 9187 s |
| simulation wall time | 1236 s |
| screening simulations | 87 |
| screening wall time | 44 s |
| value sizing wall time | 965 s |
| designs proposed / invalid / duplicate | 7 / 0 / 0 |
| structures / passed the screen | 7 / 4 |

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
