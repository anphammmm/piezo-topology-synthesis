# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/hinted/seed1`. Stop reason: **stagnation**. Selected design: **c0026** (parallel_sshi_full_bridge).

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
| 1 | 1 | parallel_sshi_full_bridge | new_topology | 40eae91a637a | evaluated | S2 2260 % S4 4209 % S6 2216 % | c0001 | 1/6 | 7.42 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | sece_dual_path | new_topology | b12ad9074039 | screen_failed | S2 -381 % S4 -1233 % S6 -560 % | - | - | - | underpower |
| 1 | 3 | half_bridge_sshi | new_topology | d7bec90a44ee | evaluated | S2 2267 % S4 4128 % S6 2436 % | c0002 | 0/6 | -4.08 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | sece_boost_optimized | new_topology | b12ad9074039 | duplicate | same as sece_dual_path | - | - | - | - |
| 3 | 1 | dual_inductive_boost | new_topology | 42bbd2d86bfe | screen_failed | S2 -182 % S4 -601 % S6 -282 % | - | - | - | underpower |
| 4 | 1 | sece_single_inductor | new_topology | 4317144ebf8f | screen_failed | S2 -382 % S4 -1236 % S6 -562 % | - | - | - | underpower |
| 5 | 1 | symmetric_boost_sshi | new_topology | 91debbbb1096 | screen_failed | S2 -383 % S4 -1239 % S6 -566 % | - | - | - | underpower |
| 6 | 1 | full_wave_half_bridge_sshi | new_topology | 00612befa99b | screen_failed | S2 -226 % S4 -733 % S6 -1117 % | - | - | - | underpower |
| 7 | 1 | dual_sece | new_topology | e3bd0ea7d73f | screen_failed | S2 -380 % S4 -1229 % S6 -559 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 192 | 7908 |
| 2 | 1 | 176 | 6755 |
| 3 | 1 | 167 | 6270 |
| 4 | 1 | 282 | 10498 |
| 5 | 1 | 199 | 7431 |
| 6 | 1 | 172 | 6504 |
| 7 | 1 | 209 | 7877 |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | parallel_sshi_full_bridge | 48 | 7.42 | 53.16 | c0026 | 3/6 |
| c0002 | half_bridge_sshi | 48 | -4.08 | 42.90 | c0088 | 2/6 |

99 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0026**: parallel_sshi_full_bridge (origin size, topology 40eae91a637a)

```
L1 L pzp n1 0.00144
S1 S n1 pzn ctrl=G1
G1 SYNC ton=5.23e-05s phase=-0.0218 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 1.8e-07
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 18.1 | 0.0932 | 0.81 | 19 | ok | ok | ok | ok | ok |
| S2 | 2.79 | 2.8 | 20.5 | 0.0936 | 1.14 | 18.7 | ok | ok | ok | ok | ok |
| S3 | 3.36 | 3.39 | 80.8 | 0.0177 | 0.513 | 87.6 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.8 | 1.8 | 13.2 | 0.49 | 0.147 | 8.29 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.88 | 2.89 | 24.1 | 0.111 | 0.828 | 16 | ok | ok | ok | ok | ok |
| S6 | 0.818 | 0.836 | 36.1 | - | 0.0668 | 4.58 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.33 | 2.34 | 15.2 | 0.135 | 0.363 | 13.1 | ok | ok | ok | ok | ok |
| H2 | 3.34 | 3.36 | 47.6 | 0.0495 | 1.64 | 33.2 | ok | ok | ok | ok | ok |
| H3 | 3.36 | 3.39 | 74.4 | 0.0145 | 0.113 | 116 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.63 | 1.65 | 52.7 | - | 0.389 | 11.7 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0026: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 75 % |
| S3 | 0 % |
| S4 | 31 % |
| S5 | 69 % |
| S6 | 0 % |
| H1 | 56 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | ripple | 0.0808 | <= 0.05 | -0.62 |
| search | S4 | vout_min | 1.8 | >= 1.8 | -0.00 |
| search | S4 | startup | 0.49 | <= 0.4 | -0.22 |
| search | S6 | vout_min | 0.818 | >= 1.8 | -0.55 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | ripple | 0.0744 | <= 0.05 | -0.49 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | ripple | 0.0527 | <= 0.05 | -0.05 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1700 s |
| model calls | 7 |
| time in model calls | 1397 s |
| prompt tokens | 31119 |
| completion tokens | 53243 |
| of which reasoning tokens | not reported |
| simulations run | 861 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 6650 s |
| simulation wall time | 904 s |
| screening simulations | 99 |
| screening wall time | 68 s |
| value sizing wall time | 630 s |
| designs proposed / invalid / duplicate | 9 / 0 / 1 |
| structures / passed the screen | 8 / 2 |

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
