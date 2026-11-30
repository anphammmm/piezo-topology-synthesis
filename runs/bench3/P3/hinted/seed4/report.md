# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed4`. Stop reason: **search_spec_met**. Selected design: **c0247** (Symmetric SSHI Zener-Pre-Filter).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Full-Bridge SSHI | new_topology | 40eae91a637a | evaluated | S2 2143 % S4 3832 % S6 2012 % | c0001 | 1/6 | 7.25 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | Half-Bridge SSHI | new_topology | 8d8baae78b88 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 1 | 3 | SECE SSHI |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | Half-Bridge SSHI | new_topology | aa5d46c1ec9a | evaluated | S2 2862 % S4 5760 % S6 3406 % | c0026 | 0/6 | -13.25 | underpower / slow_start / not_settled / ripple |
| 3 | 1 | Symmetric Boost SSHI | new_topology | 91debbbb1096 | screen_failed | S2 -383 % S4 -1239 % S6 -567 % | - | - | - | underpower |
| 4 | 1 | Full-Bridge SSHI with Pi-Filter | new_topology | 1247f489d52e | evaluated | S2 2190 % S4 4149 % S6 2116 % | c0099 | 1/6 | 7.69 | underpower / slow_start / not_settled / ripple |
| 4 | 2 | Symmetric SSHI | new_topology | cde0b8dafcf6 | evaluated | S2 2162 % S4 3890 % S6 2088 % | c0100 | 1/6 | 21.18 | slow_start / not_settled / ripple |
| 5 | 1 | SSHI with LC-Filter | new_topology | 797ef4cba6c7 | evaluated | S2 2207 % S4 4183 % S6 2175 % | c0133 | 1/6 | 33.54 | ripple |
| 6 | 1 | SSHI with RC-Filter | new_topology | 1247f489d52e | duplicate | same as c0099 | - | - | - | - |
| 7 | 1 | Full-Bridge SSHI with C-C Filter | new_topology | 989f75896ee4 | evaluated | S2 1111 % S4 2158 % S6 1234 % | c0182 | 0/6 | -12.52 | underpower / slow_start / not_settled / ripple |
| 8 | 1 | Symmetric SSHI with LC-Filter | new_topology | 7bad8c95f018 | evaluated | S2 2124 % S4 3766 % S6 2243 % | c0199 | 5/6 | 79.34 | ripple |
| 9 | 1 | Symmetric SSHI Zener-Pre-Filter | modify_topology | 382bd3e50b5b | evaluated | S2 2124 % S4 3767 % S6 2243 % | c0208 | 5/6 | 79.36 | ripple |
| 10 | 1 | Symmetric SSHI Pi-Filter | modify_topology | 3fa70e11cbcc | evaluated | S2 2137 % S4 3810 % S6 2232 % | c0217 | 1/6 | 16.06 | slow_start / not_settled / ripple |
| 11 | 1 | Symmetric SSHI Pi-Filter Output Zener | new_topology | ed550d654fa6 | evaluated | S2 2137 % S4 3810 % S6 2232 % | c0234 | 1/6 | 16.06 | slow_start / not_settled / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 170 | 6359 |
| 2 | 1 | 131 | 4721 |
| 3 | 1 | 211 | 7626 |
| 4 | 1 | 266 | 10027 |
| 5 | 1 | 193 | 6938 |
| 6 | 1 | 136 | 5375 |
| 7 | 1 | 311 | 11858 |
| 8 | 1 | 217 | 7638 |
| 9 | 1 | 109 | 4072 |
| 10 | 1 | 82 | 3010 |
| 11 | 1 | 187 | 7004 |
| 12 | 1 | 180 | 6752 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | Full-Bridge SSHI | 48 | 7.25 | 79.16 | c0041 | 5/6 |
| c0026 | Half-Bridge SSHI | 48 | -13.25 | 14.90 | c0096 | 1/6 |
| c0100 | Symmetric SSHI | 48 | 21.18 | 65.43 | c0131 | 4/6 |
| c0133 | SSHI with LC-Filter | 48 | 33.54 | 79.33 | c0175 | 5/6 |
| c0199 | Symmetric SSHI with LC-Filter | 8 | 79.34 | 56.95 | c0203 | 3/6 |
| c0208 | Symmetric SSHI Zener-Pre-Filter | 40 | 79.36 | 90.58 | c0247 | 6/6 |

251 designs evaluated on the search conditions, 10 distinct structures (excluding the reference).

## Selected design

**c0247**: Symmetric SSHI Zener-Pre-Filter (origin size, topology 382bd3e50b5b)

```
L1 L pzp n1 0.00234
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.45e-05s phase=0.0212 edges=pos
L2 L pzn n2 0.0011
S2 S n2 pzp ctrl=G2
G2 SYNC ton=1.53e-05s phase=0.0626 edges=neg
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
DZ1 D 0 n_rect DZ33
L_filt L n_rect out 0.0068
C_out C out 0 4.36e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.35 | 23.7 | 0.158 | 1.11 | 26 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.35 | 23.7 | 0.159 | 1.64 | 26 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 49.9 | 0.0387 | 0.518 | 90.2 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.32 | 15.2 | 0.275 | 0.5 | 17 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 24.7 | 0.198 | 1.11 | 21.6 | ok | ok | ok | ok | ok |
| S6 | 3.31 | 3.32 | 26 | 0.224 | 1.1 | 24.1 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.34 | 19.7 | 0.202 | 0.739 | 21.5 | ok | ok | ok | ok | ok |
| H2 | 3.34 | 3.35 | 23.8 | 0.12 | 1.64 | 32.7 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 49.1 | 0.0337 | 0.113 | 118 | ok | ok | ok | ok | ok |
| H4 | 3.25 | 3.31 | 180 | 0.319 | 1.55 | 24.1 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0247: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **6 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 38 % |
| S4 | 69 % |
| S5 | 100 % |
| S6 | 62 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 44 % |
| H4 | 38 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.18 | <= 0.05 | -2.61 |
| heldout | H4 | settled | 0.249 | <= 0.02 | -11.47 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3171 s |
| model calls | 12 |
| time in model calls | 2192 s |
| prompt tokens | 67152 |
| completion tokens | 81380 |
| of which reasoning tokens | not reported |
| simulations run | 1821 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21746 s |
| simulation wall time | 2977 s |
| screening simulations | 147 |
| screening wall time | 87 s |
| value sizing wall time | 2580 s |
| designs proposed / invalid / duplicate | 14 / 1 / 1 |
| structures / passed the screen | 12 / 10 |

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
