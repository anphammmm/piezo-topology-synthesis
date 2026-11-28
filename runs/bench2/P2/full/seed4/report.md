# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/full/seed4`. Stop reason: **stagnation**. Selected design: **c0037** (sshi_fbr_boost).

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
| 1 | 1 | dual_peak_inductive_boost | new_topology | cfbe1b901583 | screen_failed | S2 -23 % S4 -110 % S6 -86 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_boost | new_topology | d85696844c6d | evaluated | S2 313 % S4 151 % S6 440 % | c0001 | 0/6 | -6.30 | underpower / overvoltage / slow_start / not_settled / ripple |
| 3 | 1 | sshi_fbr_lc_filter | new_topology | 715f6e5f711b | evaluated | S2 794 % S4 2401 % S6 1614 % | c0042 | 0/6 | -8.71 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | sshi_fbr_boost_clamped | modify_topology | dc4b2f5051e5 | screen_failed | S2 225 % S4 -207 % S6 155 % | - | - | - | underpower |
| 5 | 1 | sshi_fbr_boost_clamped_dsi | modify_topology | 5219919d59d8 | screen_failed | S2 242 % S4 -130 % S6 -100 % | - | - | - | underpower |
| 6 | 1 | sshi_fbr_boost_clamped | new_topology | 0e3e62e2bca8 | screen_failed | S2 -2500 % S4 -12924 % S6 -22860 % | - | - | - | underpower |
| 7 | 1 | rectifier_boost_converter | new_topology | baa66dc46bfc | evaluated | S2 453 % S4 806 % S6 823 % | c0091 | 0/6 | -7.65 | sim_failed / overvoltage / not_settled / ripple |
| 8 | 1 | sshi_fbr_boost_zener_clamp | modify_topology | 4d5b47f8fb7b | screen_failed | S2 207 % S4 -323 % S6 206 % | - | - | - | underpower |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 196 | 8199 |
| 2 | 1 | 213 | 8798 |
| 3 | 1 | 235 | 9285 |
| 4 | 1 | 183 | 7421 |
| 5 | 1 | 187 | 7616 |
| 6 | 1 | 211 | 8574 |
| 7 | 1 | 254 | 10281 |
| 8 | 1 | 178 | 7182 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sshi_fbr_boost | 48 | -6.30 | 30.75 | c0037 | 1/6 |
| c0042 | sshi_fbr_lc_filter | 48 | -8.71 | 25.20 | c0094 | 1/6 |
| c0091 | rectifier_boost_converter | 32 | -7.65 | 12.37 | c0119 | 0/6 |

132 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0037**: sshi_fbr_boost (origin size, topology d85696844c6d)

```
S1 S pzp n1 ctrl=G1
S2 S pzn n1 ctrl=G2
L1 L n1 0 0.00556
G1 SYNC ton=0.000622s phase=0.0403 edges=pos
G2 SYNC ton=8.87e-05s phase=0.079 edges=neg
D1 D pzp out DSCH
D2 D 0 pzn DSCH
D3 D pzn out DSCH
D4 D 0 pzp DSCH
C1 C out 0 4.76e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 6.42 | 6.44 | 41 | 0.11 | 18.8 | 129 | ok | **FAIL** | ok | ok | ok |
| S2 | 5.83 | 5.86 | 58.6 | 0.124 | 34 | 127 | ok | **FAIL** | **FAIL** | ok | ok |
| S3 | 14 | 14.1 | 44.9 | 0.0382 | 19.7 | 508 | ok | **FAIL** | ok | ok | ok |
| S4 | 4.4 | 4.41 | 22.9 | - | 4.11 | 58.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 6.75 | 6.77 | 46.9 | 0.129 | 13.8 | 112 | ok | **FAIL** | ok | ok | ok |
| S6 | 5.33 | 5.35 | 45.2 | 0.144 | 12.9 | 109 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.89 | 4.91 | 27.7 | 0.239 | 7.25 | 73.7 | ok | ok | ok | ok | ok |
| H2 | 7.12 | 7.14 | 46.2 | 0.0866 | 33.8 | 170 | ok | **FAIL** | ok | ok | ok |
| H3 | 16.4 | 16.5 | 54.2 | 0.0332 | 12.3 | 687 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 4.9 | 4.94 | 88.5 | 0.21 | 16 | 119 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0037: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 69 % |
| H1 | 100 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 6.44 | <= 5.5 | -0.17 |
| search | S2 | vout_max | 5.86 | <= 5.5 | -0.07 |
| search | S2 | ripple | 0.0586 | <= 0.05 | -0.17 |
| search | S3 | vout_max | 14.1 | <= 5.5 | -1.55 |
| search | S4 | vout_min | 4.4 | >= 4.5 | -0.02 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 6.77 | <= 5.5 | -0.23 |
| heldout | H2 | vout_max | 7.14 | <= 5.5 | -0.30 |
| heldout | H3 | vout_max | 16.5 | <= 5.5 | -1.99 |
| heldout | H3 | ripple | 0.0542 | <= 0.05 | -0.08 |
| heldout | H3 | settled | 0.0245 | <= 0.02 | -0.23 |
| heldout | H4 | ripple | 0.0885 | <= 0.05 | -0.77 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3930 s |
| model calls | 8 |
| time in model calls | 1658 s |
| prompt tokens | 36753 |
| completion tokens | 67356 |
| of which reasoning tokens | not reported |
| simulations run | 1059 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 25904 s |
| simulation wall time | 3520 s |
| screening simulations | 99 |
| screening wall time | 63 s |
| value sizing wall time | 3121 s |
| designs proposed / invalid / duplicate | 8 / 0 / 0 |
| structures / passed the screen | 8 / 3 |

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
