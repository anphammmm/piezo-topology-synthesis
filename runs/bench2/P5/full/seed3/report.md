# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P5/full/seed3`. Stop reason: **search_spec_met**. Selected design: **c0236** (Two-Stage-RC-Filter-FB-SSHI).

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
| 1 | 1 | FB-SSHI | new_topology | c157eb0b2087 | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 1 | 2 | HB-SSHI | new_topology | d7bec90a44ee | screen_failed | S2 -0 % S4 -16 % S6 -3 % | - | - | - | underpower |
| 1 | 3 | FBR-Zener | new_topology | 433624d3651f | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 2 | 1 | FB-SSHI-Corrected | new_topology | 40eae91a637a | evaluated | S2 250 % S4 962 % S6 515 % | c0001 | 0/6 | -5.24 | underpower / slow_start / not_settled / ripple |
| 2 | 2 | HB-SSHI-Corrected | new_topology | 1d3b70da2658 | evaluated | S2 272 % S4 1003 % S6 522 % | c0002 | 0/6 | -6.08 | underpower / slow_start / not_settled / ripple |
| 2 | 3 | Active-Rect-SSHI | new_topology | 7368ffd622b1 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 3 | 1 | Sync-Rect-SSHI | new_topology | cf48aaedab6a | evaluated | S2 226 % S4 712 % S6 402 % | c0043 | 0/6 | -8.11 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | Filtered-FB-SSHI | new_topology | 797ef4cba6c7 | evaluated | S2 224 % S4 818 % S6 458 % | c0076 | 0/6 | 19.15 | ripple |
| 5 | 1 | Pi-Filtered-FB-SSHI | modify_topology | 55d1b27ebd06 | evaluated | S2 225 % S4 822 % S6 459 % | c0085 | 0/6 | -1.02 | slow_start / not_settled / ripple |
| 6 | 1 | RC-Filtered-FB-SSHI | new_topology | 1247f489d52e | evaluated | S2 222 % S4 812 % S6 451 % | c0102 | 1/6 | 32.29 | slow_start / not_settled |
| 7 | 1 | Diode-Bypass-RC-SSHI | new_topology | b2943bd779f1 | evaluated | S2 224 % S4 839 % S6 449 % | c0135 | 1/6 | 16.46 | slow_start / not_settled / ripple |
| 8 | 1 | CLC-Filtered-FB-SSHI | new_topology | 55d1b27ebd06 | duplicate | same as c0085 | - | - | - | - |
| 9 | 1 | CLC-Filter-FB-SSHI | new_topology | 55d1b27ebd06 | duplicate | same as c0085 | - | - | - | - |
| 9 | 2 | Two-Stage-RC-Filter-FB-SSHI | new_topology | 9b62e0b01bc4 | evaluated | S2 213 % S4 800 % S6 432 % | c0160 | 1/6 | 23.37 | slow_start / not_settled / ripple |
| 9 | 3 | RCL-Filter-FB-SSHI | new_topology | 38e100190daf | evaluated | S2 233 % S4 877 % S6 477 % | c0161 | 1/6 | 34.40 | slow_start / ripple |
| 10 | 1 | LCL-Bypass-FB-SSHI | new_topology | 443ea8ff7b83 | evaluated | S2 233 % S4 878 % S6 477 % | c0194 | 0/6 | 19.32 | slow_start / ripple |
| 10 | 2 | Double-RC-Filter-FB-SSHI | new_topology | 9b62e0b01bc4 | duplicate | same as c0160 | - | - | - | - |
| 11 | 1 | LC-Filtered-FB-SSHI | new_topology | 55d1b27ebd06 | duplicate | same as c0085 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 290 | 11854 |
| 2 | 1 | 232 | 9315 |
| 3 | 2 | 267 | 10610 |
| 4 | 1 | 167 | 6716 |
| 5 | 1 | 162 | 6368 |
| 6 | 1 | 234 | 9109 |
| 7 | 1 | 185 | 7280 |
| 8 | 1 | 112 | 4477 |
| 9 | 1 | 200 | 7625 |
| 10 | 1 | 216 | 7948 |
| 11 | 1 | 140 | 5156 |
| 12 | 1 | 125 | 4641 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | FB-SSHI-Corrected | 48 | -5.24 | 30.53 | c0022 | 1/6 |
| c0002 | HB-SSHI-Corrected | 24 | -6.08 | -1.18 | c0070 | 0/6 |
| c0076 | Filtered-FB-SSHI | 32 | 19.15 | 19.39 | c0084 | 0/6 |
| c0102 | RC-Filtered-FB-SSHI | 48 | 32.29 | 79.55 | c0134 | 5/6 |
| c0161 | RCL-Filter-FB-SSHI | 48 | 34.40 | 56.89 | c0190 | 3/6 |
| c0160 | Two-Stage-RC-Filter-FB-SSHI | 32 | 23.37 | 90.56 | c0236 | 6/6 |

243 designs evaluated on the search conditions, 10 distinct structures (excluding the reference).

## Selected design

**c0236**: Two-Stage-RC-Filter-FB-SSHI (origin size, topology 9b62e0b01bc4)

```
D1 D pzp n2 DSCH
D2 D pzn n2 DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.000245
S1 S n1 pzn ctrl=G1
G1 SYNC ton=0.000248s phase=-0.0637 edges=both
C1 C n2 0 2.08e-07
R1 R n2 n3 1.83e+04
C2 C n3 0 2.39e-07
R2 R n3 out 3.49e+03
Cout C out 0 1.99e-07
Z1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.26 | 3.26 | 11.7 | 0.0709 | 32.2 | 79.5 | ok | ok | ok | ok | ok |
| S2 | 2.21 | 2.22 | 14.9 | 0.0998 | 32.5 | 66.9 | ok | ok | ok | ok | ok |
| S3 | 3.39 | 3.4 | 9.19 | 0.0285 | 5.23 | 225 | ok | ok | ok | ok | ok |
| S4 | 2.58 | 2.59 | 7.33 | 0.144 | 6.67 | 32 | ok | ok | ok | ok | ok |
| S5 | 3.3 | 3.3 | 14.4 | 0.0864 | 23.1 | 63.1 | ok | ok | ok | ok | ok |
| S6 | 2.89 | 2.89 | 12.1 | 0.0792 | 25.3 | 70.3 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.54 | 2.54 | 7.94 | 0.124 | 13.7 | 41.1 | ok | ok | ok | ok | ok |
| H2 | 3.14 | 3.14 | 10.8 | 0.061 | 44.8 | 95.9 | ok | ok | ok | ok | ok |
| H3 | 3.38 | 3.39 | 7.64 | 0.0255 | 1.14 | 300 | ok | ok | ok | ok | ok |
| H4 | 1.9 | 1.9 | 16.4 | 0.195 | 18 | 55.7 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0236: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 62 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | startup | 0.195 | <= 0.15 | -0.30 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3353 s |
| model calls | 14 |
| time in model calls | 2329 s |
| prompt tokens | 85750 |
| completion tokens | 91099 |
| of which reasoning tokens | not reported |
| simulations run | 1797 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20597 s |
| simulation wall time | 2800 s |
| screening simulations | 171 |
| screening wall time | 134 s |
| value sizing wall time | 2341 s |
| designs proposed / invalid / duplicate | 18 / 0 / 4 |
| structures / passed the screen | 14 / 10 |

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
