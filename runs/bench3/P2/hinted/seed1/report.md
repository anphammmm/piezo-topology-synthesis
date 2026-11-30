# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/hinted/seed1`. Stop reason: **stagnation**. Selected design: **c0039** (parallel_sshi).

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
| 1 | 1 | boost_sece | new_topology | 25cfbc8f96a4 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 1 | 2 | parallel_sshi | new_topology | 6e6749432f4c | evaluated | S2 780 % S4 2337 % S6 1572 % | c0001 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 1 | 3 | single_inductor_boost | new_topology | dcfc5ee99619 | screen_failed | S2 -22 % S4 -106 % S6 -49 % | - | - | - | underpower |
| 2 | 1 | sshi_with_clamp | new_topology | dfb18d36f9a5 | screen_failed | S2 -249677 % S4 -1173806 % S6 -677808 % | - | - | - | underpower |
| 3 | 1 | sece_with_clamp | new_topology | fc79b21916ea | screen_failed | S2 -185088 % S4 -869915 % S6 -501760 % | - | - | - | underpower |
| 4 | 1 | sece_with_clamp | new_topology | 556815c2acc9 | screen_failed | S2 -308955 % S4 -1452123 % S6 -758185 % | - | - | - | underpower |
| 5 | 1 | dual_boost_converter | new_topology | a814429d60b6 | screen_failed | S2 -23 % S4 -108 % S6 -51 % | - | - | - | underpower |
| 6 | 1 | parallel_sshi_clamped | modify_topology | 2646447fcf1c | screen_failed | S2 -534296 % S4 -2511346 % S6 -1200485 % | - | - | - | underpower |
| 7 | 1 | sece_with_precision_clamp | new_topology | a98670d07027 | screen_failed | S2 -308962 % S4 -1452123 % S6 -758186 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 252 | 9720 |
| 2 | 1 | 196 | 7589 |
| 3 | 1 | 190 | 7682 |
| 4 | 1 | 206 | 8277 |
| 5 | 1 | 182 | 7241 |
| 6 | 1 | 230 | 8682 |
| 7 | 1 | 216 | 8136 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | parallel_sshi | 48 | -1.65 | 39.08 | c0039 | 2/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0039**: parallel_sshi (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.00728
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.56e-05s phase=-0.00715 edges=both
C1 C out 0 5.6e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 4.72 | 4.73 | 20.4 | 0.23 | 10.1 | 66 | ok | ok | ok | ok | ok |
| S2 | 4.39 | 4.41 | 34.2 | - | 19.3 | 69.3 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 10.2 | 10.2 | 14.1 | 0.0478 | 10.5 | 249 | ok | **FAIL** | ok | ok | ok |
| S4 | 3.15 | 3.15 | 9.75 | - | 2.11 | 28.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 4.96 | 4.97 | 21.5 | 0.225 | 7.46 | 57 | ok | ok | ok | ok | ok |
| S6 | 3.66 | 3.68 | 26 | - | 6.1 | 47.2 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.53 | 3.54 | 12.7 | - | 3.79 | 36.6 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.64 | 5.65 | 26.3 | 0.124 | 21.2 | 107 | ok | **FAIL** | ok | ok | ok |
| H3 | 11.9 | 11.9 | 9.95 | 0.0393 | 6.47 | 335 | ok | **FAIL** | ok | ok | ok |
| H4 | 3.68 | 3.71 | 65.8 | - | 9.05 | 73.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0039: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 94 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 100 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 19 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | vout_min | 4.39 | >= 4.5 | -0.02 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 10.2 | <= 5.5 | -0.86 |
| search | S4 | vout_min | 3.15 | >= 4.5 | -0.30 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 3.66 | >= 4.5 | -0.19 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 3.53 | >= 4.5 | -0.21 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.65 | <= 5.5 | -0.03 |
| heldout | H3 | vout_max | 11.9 | <= 5.5 | -1.17 |
| heldout | H4 | vout_min | 3.68 | >= 4.5 | -0.18 |
| heldout | H4 | ripple | 0.0658 | <= 0.05 | -0.32 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1808 s |
| model calls | 7 |
| time in model calls | 1472 s |
| prompt tokens | 25773 |
| completion tokens | 57327 |
| of which reasoning tokens | not reported |
| simulations run | 579 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 4835 s |
| simulation wall time | 659 s |
| screening simulations | 111 |
| screening wall time | 73 s |
| value sizing wall time | 360 s |
| designs proposed / invalid / duplicate | 9 / 0 / 0 |
| structures / passed the screen | 9 / 1 |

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
