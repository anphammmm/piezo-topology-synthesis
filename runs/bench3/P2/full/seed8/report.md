# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed8`. Stop reason: **search_spec_met**. Selected design: **c0133** (SSHI_pi_filter).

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
| 1 | 1 | SSHI_with_Zener_Clamp | new_topology | 2408d9f4905e | evaluated | S2 724 % S4 2076 % S6 1054 % | c0001 | 5/6 | 79.28 | slow_start |
| 2 | 1 | SSHI_with_LC_Filter | new_topology | 54e5ac0e7f06 | evaluated | S2 724 % S4 2075 % S6 1054 % | c0042 | 3/6 | 56.58 | ripple |
| 3 | 1 | SSHI_with_LC_Filter_and_Zener | new_topology | 54e5ac0e7f06 | duplicate | same as c0042 | - | - | - | - |
| 4 | 1 | SSHI_LC_Zener_Hybrid | new_topology | 54e5ac0e7f06 | duplicate | same as c0042 | - | - | - | - |
| 5 | 1 | SSHI_with_Sync_Boost | new_topology | 0b2248d8629d | evaluated | S2 502 % S4 1036 % S6 512 % | c0075 | 4/6 | 64.25 | slow_start / not_settled / ripple |
| 6 | 1 | SSHI_LC_Zener | new_topology | 54e5ac0e7f06 | duplicate | same as c0042 | - | - | - | - |
| 7 | 1 | Half_Bridge_SSHI | new_topology | d5ba8ce57eca | evaluated | S2 842 % S4 2533 % S6 1225 % | c0092 | 0/6 | -1.39 | underpower / slow_start / not_settled / ripple |
| 8 | 1 | SSHI_pi_filter | new_topology | 4e6ffabc284a | evaluated | S2 724 % S4 2075 % S6 1054 % | c0101 | 5/6 | 79.39 | slow_start |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 340 | 12836 |
| 2 | 1 | 229 | 8969 |
| 3 | 1 | 142 | 5302 |
| 4 | 1 | 266 | 10439 |
| 5 | 1 | 271 | 10636 |
| 6 | 1 | 221 | 8659 |
| 7 | 1 | 180 | 7372 |
| 8 | 1 | 207 | 8333 |
| 9 | 1 | 224 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_with_Zener_Clamp | 48 | 79.28 | 79.34 | c0048 | 5/6 |
| c0042 | SSHI_with_LC_Filter | 48 | 56.58 | 79.00 | c0073 | 5/6 |
| c0101 | SSHI_pi_filter | 32 | 79.39 | 90.41 | c0133 | 6/6 |

134 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0133**: SSHI_pi_filter (origin size, topology 4e6ffabc284a)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.46e-05s phase=-0.00789 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C_mid C n_rect 0 1.15e-06
L_filt L n_rect out 0.00124
C_out C out 0 7.28e-07
D5 D out n2 DSI
D6 D n2 n3 DSI
D7 D n3 n4 DSI
D8 D n4 n5 DSI
D9 D 0 n5 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.09 | 5.1 | 27.8 | 0.257 | 11.8 | 206 | ok | ok | ok | ok | ok |
| S2 | 5.07 | 5.08 | 27.8 | 0.267 | 25.7 | 205 | ok | ok | ok | ok | ok |
| S3 | 5.26 | 5.29 | 50 | 0.119 | 2.77 | 430 | ok | ok | ok | ok | ok |
| S4 | 4.99 | 5 | 19.4 | 0.399 | 5.31 | 134 | ok | ok | ok | ok | ok |
| S5 | 5.06 | 5.07 | 28.7 | 0.308 | 7.75 | 170 | ok | ok | ok | ok | ok |
| S6 | 4.73 | 4.74 | 29.8 | 0.288 | 10.2 | 184 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.02 | 5.03 | 21.6 | 0.352 | 7.64 | 151 | ok | ok | ok | ok | ok |
| H2 | 5.13 | 5.14 | 24.9 | 0.215 | 17.6 | 244 | ok | ok | ok | ok | ok |
| H3 | 5.72 | 5.75 | 58 | 0.107 | 1.49 | 559 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.44 | 4.45 | 26.8 | - | 13.1 | 173 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0133: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 50 % |
| S4 | 62 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 31 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.75 | <= 5.5 | -0.05 |
| heldout | H3 | ripple | 0.058 | <= 0.05 | -0.16 |
| heldout | H4 | vout_min | 4.44 | >= 4.5 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3144 s |
| model calls | 9 |
| time in model calls | 2079 s |
| prompt tokens | 35617 |
| completion tokens | 72546 |
| of which reasoning tokens | not reported |
| simulations run | 1035 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21025 s |
| simulation wall time | 2803 s |
| screening simulations | 63 |
| screening wall time | 44 s |
| value sizing wall time | 2505 s |
| designs proposed / invalid / duplicate | 8 / 0 / 3 |
| structures / passed the screen | 5 / 5 |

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
