# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/hinted/seed3`. Stop reason: **search_spec_met**. Selected design: **c0151** (sshi_bridge_ladder_filter).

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
| 1 | 1 | sshi_bridge | new_topology | 40eae91a637a | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0001 | 1/6 | 7.42 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | boost_piezo |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 1 | 3 | sshi_single | new_topology | d7bec90a44ee | evaluated | S2 2267 % S4 4128 % S6 2436 % | c0002 | 0/6 | -4.08 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | dual_boost_sshi | new_topology | fe394ea6c894 | screen_failed | S2 -372 % S4 -1212 % S6 -552 % | - | - | - | underpower |
| 3 | 1 | sshi_symmetric | new_topology | cde0b8dafcf6 | evaluated | S2 2063 % S4 3570 % S6 1924 % | c0091 | 1/6 | 20.65 | slow_start / not_settled / ripple |
| 4 | 1 | sshi_bridge_lc | new_topology | 797ef4cba6c7 | evaluated | S2 2250 % S4 4178 % S6 2202 % | c0116 | 3/6 | 46.11 | slow_start / not_settled / ripple |
| 5 | 1 | sshi_bridge_lc_filt | new_topology | 797ef4cba6c7 | duplicate | same as c0116 | - | - | - | - |
| 6 | 1 | sshi_bridge_pi_filter | new_topology | 55d1b27ebd06 | evaluated | S2 2252 % S4 4182 % S6 2202 % | c0133 | 1/6 | 9.08 | underpower / slow_start / not_settled / ripple |
| 7 | 1 | sshi_bridge_dual_cap | new_topology | 7ee40f063a22 | evaluated | S2 2206 % S4 4034 % S6 2309 % | c0142 | 5/6 | 76.51 | not_settled / ripple |
| 8 | 1 | sshi_bridge_ladder_filter | new_topology | 97036d946b55 | evaluated | S2 2208 % S4 4095 % S6 2139 % | c0151 | 6/6 | 90.57 | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 247 | 9309 |
| 2 | 1 | 321 | 11778 |
| 3 | 1 | 261 | 9761 |
| 4 | 1 | 151 | 5715 |
| 5 | 1 | 118 | 4765 |
| 6 | 1 | 194 | 7637 |
| 7 | 1 | 185 | 7004 |
| 8 | 1 | 172 | 6714 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_bridge | 48 | 7.42 | 79.38 | c0034 | 5/6 |
| c0002 | sshi_single | 48 | -4.08 | 22.89 | c0093 | 1/6 |
| c0091 | sshi_symmetric | 16 | 20.65 | 35.98 | c0109 | 2/6 |
| c0116 | sshi_bridge_lc | 32 | 46.11 | 79.47 | c0141 | 5/6 |

152 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0151**: sshi_bridge_ladder_filter (origin llm, topology 97036d946b55)

```
L1 L pzp n1 0.0046
S1 S n1 pzn ctrl=G1
G1 SYNC ton=3.37e-05s phase=-0.0304 edges=both
D1 D pzp n2 DSCH
D2 D pzn n2 DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L2 L n2 n3 0.000448
C1 C n3 0 2.88e-07
L3 L n3 out 0.000448
C2 C out 0 2.88e-07
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.34 | 3.35 | 17.6 | 0.183 | 1.12 | 26.9 | ok | ok | ok | ok | ok |
| S2 | 3.34 | 3.35 | 17.6 | 0.184 | 1.64 | 26.8 | ok | ok | ok | ok | ok |
| S3 | 3.38 | 3.39 | 39.9 | 0.0479 | 0.518 | 93.1 | ok | ok | ok | ok | ok |
| S4 | 3.32 | 3.33 | 11.5 | 0.302 | 0.502 | 17.6 | ok | ok | ok | ok | ok |
| S5 | 3.33 | 3.34 | 18.2 | 0.223 | 1.11 | 22.3 | ok | ok | ok | ok | ok |
| S6 | 3.32 | 3.33 | 17.5 | 0.244 | 1.1 | 25.3 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.33 | 3.34 | 14.7 | 0.228 | 0.74 | 22.2 | ok | ok | ok | ok | ok |
| H2 | 3.35 | 3.35 | 18.7 | 0.144 | 1.65 | 33.6 | ok | ok | ok | ok | ok |
| H3 | 3.37 | 3.38 | 40.3 | 0.0423 | 0.114 | 122 | ok | ok | ok | ok | ok |
| H4 | 3.25 | 3.32 | 199 | 0.334 | 1.55 | 24.9 | ok | ok | **FAIL** | ok | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0151: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **6 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 94 % |
| S4 | 38 % |
| S5 | 94 % |
| S6 | 50 % |
| H1 | 81 % |
| H2 | 88 % |
| H3 | 69 % |
| H4 | 25 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H4 | ripple | 0.199 | <= 0.05 | -2.97 |
| heldout | H4 | settled | 0.275 | <= 0.02 | -12.73 |

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2807 s |
| model calls | 8 |
| time in model calls | 1649 s |
| prompt tokens | 44708 |
| completion tokens | 62683 |
| of which reasoning tokens | not reported |
| simulations run | 1179 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18794 s |
| simulation wall time | 2560 s |
| screening simulations | 99 |
| screening wall time | 75 s |
| value sizing wall time | 1768 s |
| designs proposed / invalid / duplicate | 10 / 1 / 1 |
| structures / passed the screen | 8 / 7 |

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
