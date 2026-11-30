# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed4`. Stop reason: **search_spec_met**. Selected design: **c0188** (P-SSHI-ZClamp-RFilter).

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
| 1 | 1 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 764 % S4 2260 % S6 1527 % | c0001 | 0/6 | -5.66 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | P-SSHI-shunt | new_topology | 3c485fc71491 | evaluated | S2 664 % S4 1790 % S6 1307 % | c0002 | 0/6 | -4.52 | overvoltage / slow_start / not_settled / ripple |
| 1 | 3 | P-SSHI-largeC | new_topology | 6e6749432f4c | duplicate | same as c0001 | - | - | - | - |
| 2 | 1 | P-SSHI-clamp | new_topology | bc0336d28458 | screen_failed | S2 -184887 % S4 -869303 % S6 -501373 % | - | - | - | underpower |
| 3 | 1 | P-SSHI-ZClamp | new_topology | 2408d9f4905e | evaluated | S2 724 % S4 2076 % S6 1054 % | c0059 | 1/6 | 10.19 | underpower / slow_start / not_settled / ripple |
| 4 | 1 | P-SSHI-ZClamp-Refined | modify_topology | 2408d9f4905e | duplicate | same as c0059 | - | - | - | - |
| 5 | 1 | P-SSHI-ZClamp-SmallCap | new_topology | 2408d9f4905e | duplicate | same as c0059 | - | - | - | - |
| 6 | 1 | P-SSHI-ZClamp-Filter | new_topology | 4e6ffabc284a | evaluated | S2 658 % S4 1890 % S6 921 % | c0140 | 4/6 | 68.17 | slow_start / ripple |
| 7 | 1 | P-SSHI-ZClamp-RFilter | new_topology | 85699fb2baae | evaluated | S2 697 % S4 2015 % S6 1005 % | c0173 | 5/6 | 79.35 | slow_start |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 223 | 8661 |
| 2 | 1 | 146 | 5553 |
| 3 | 1 | 188 | 7441 |
| 4 | 1 | 188 | 7274 |
| 5 | 1 | 169 | 6626 |
| 6 | 1 | 174 | 7074 |
| 7 | 1 | 189 | 7429 |
| 8 | 1 | 127 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | P-SSHI-shunt | 48 | -4.52 | 15.25 | c0015 | 0/6 |
| c0001 | P-SSHI | 48 | -5.66 | 41.17 | c0089 | 2/6 |
| c0059 | P-SSHI-ZClamp | 48 | 10.19 | 79.25 | c0146 | 5/6 |
| c0140 | P-SSHI-ZClamp-Filter | 24 | 68.17 | 78.99 | c0159 | 5/6 |
| c0173 | P-SSHI-ZClamp-RFilter | 16 | 79.35 | 90.44 | c0188 | 6/6 |

190 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0188**: P-SSHI-ZClamp-RFilter (origin size, topology 85699fb2baae)

```
L1 L pzp n1 0.00926
S1 S n1 pzn ctrl=G1
G1 SYNC ton=3.89e-05s phase=0.0407 edges=both
D1 D pzp n_bulk DSCH
D2 D pzn n_bulk DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Cb C n_bulk 0 8.92e-07
Rf R n_bulk out 1.81e+03
Co C out 0 6.58e-07
Dc1 D out nc1 DSI
Dc2 D nc1 nc2 DSI
Dc3 D nc2 nc3 DSI
Dc4 D nc3 nc4 DSI
DZc D 0 nc4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.06 | 5.08 | 24 | 0.229 | 11.7 | 195 | ok | ok | ok | ok | ok |
| S2 | 5.04 | 5.05 | 24.1 | 0.239 | 25.4 | 194 | ok | ok | ok | ok | ok |
| S3 | 5.25 | 5.27 | 42.6 | 0.104 | 2.75 | 417 | ok | ok | ok | ok | ok |
| S4 | 4.96 | 4.96 | 16.2 | 0.364 | 5.22 | 125 | ok | ok | ok | ok | ok |
| S5 | 5.03 | 5.04 | 27.3 | 0.273 | 7.67 | 162 | ok | ok | ok | ok | ok |
| S6 | 4.68 | 4.69 | 24.1 | 0.268 | 9.95 | 169 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.99 | 4.99 | 18.3 | 0.319 | 7.53 | 142 | ok | ok | ok | ok | ok |
| H2 | 5.11 | 5.12 | 20.4 | 0.188 | 17.4 | 235 | ok | ok | ok | ok | ok |
| H3 | 5.71 | 5.73 | 47 | 0.093 | 1.48 | 543 | ok | **FAIL** | ok | ok | ok |
| H4 | 4.4 | 4.41 | 24.1 | - | 12.9 | 164 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0188: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| H3 | 0 % |
| H4 | 19 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.73 | <= 5.5 | -0.04 |
| heldout | H4 | vout_min | 4.4 | >= 4.5 | -0.02 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1976 s |
| model calls | 8 |
| time in model calls | 1403 s |
| prompt tokens | 36213 |
| completion tokens | 50058 |
| of which reasoning tokens | not reported |
| simulations run | 1383 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12996 s |
| simulation wall time | 1752 s |
| screening simulations | 75 |
| screening wall time | 48 s |
| value sizing wall time | 1429 s |
| designs proposed / invalid / duplicate | 9 / 0 / 3 |
| structures / passed the screen | 6 / 5 |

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
