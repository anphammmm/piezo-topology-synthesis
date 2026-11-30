# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/full/seed7`. Stop reason: **time_budget**. Selected design: **c0080** (sshi_fbr_clamped).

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
| 1 | 1 | sync_bridge_sampled | new_topology | b8c15461bdb9 | screen_failed | S2 102 % S4 -10 % S6 160 % | - | - | - | underpower |
| 1 | 2 | sshi_fbr_clamp | new_topology | 5b7d100d6d4b | screen_failed | S2 -3 % S4 -25 % S6 -8 % | - | - | - | underpower |
| 1 | 3 | fbr_clamp_large_c | new_topology | b443fa5ee96b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 2 | 1 | sshi_fbr_boost | new_topology | 5b7d100d6d4b | duplicate | same as sshi_fbr_clamp | - | - | - | - |
| 3 | 1 | sync_rectifier_clamped | new_topology | b8c15461bdb9 | duplicate | same as sync_bridge_sampled | - | - | - | - |
| 4 | 1 | boost_rectifier_clamped_fixed | new_topology | b96d5fdbb6bb | evaluated | S2 181 % S4 501 % S6 349 % | c0001 | 0/6 | -15.13 | underpower / ripple |
| 5 | 1 | sshi_fbr_clamped | new_topology | 40eae91a637a | evaluated | S2 254 % S4 984 % S6 521 % | c0010 | 0/6 | -13.61 | underpower / slow_start / not_settled / ripple |
| 6 | 1 | voltage_doubler | new_topology | d171b36f0fd9 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 6 | 2 | sece_harvester | new_topology | 2c7f143a90f6 | screen_failed | S2 -8 % S4 -56 % S6 -18 % | - | - | - | underpower |
| 6 | 3 | sshi_half_bridge | new_topology | b76af9dccf49 | screen_failed | S2 -4 % S4 -26 % S6 -8 % | - | - | - | underpower |
| 7 | 1 | full_wave_doubler_clamped | new_topology | fe309d96e6de | screen_failed | S2 -1 % S4 -6 % S6 -28 % | - | - | - | underpower |
| 8 | 1 | boost_rectifier_zener | new_topology | 9f937667ea81 | evaluated | S2 56 % S4 83 % S6 100 % | c0035 | 0/6 | -27.14 | sim_failed / underpower / ripple |
| 9 | 1 | boost_rectifier_buffered | new_topology | 9f937667ea81 | duplicate | same as c0035 | - | - | - | - |
| 10 | 1 | switched_cap_boost_fixed | new_topology | a58f01f8822b | screen_failed | S2 92 % S4 -31 % S6 131 % | - | - | - | underpower |
| 11 | 1 | boost_two_stage_filter | new_topology | 9f937667ea81 | duplicate | same as c0035 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 262 | 10864 |
| 2 | 1 | 188 | 7537 |
| 3 | 1 | 198 | 7722 |
| 4 | 2 | 240 | 9447 |
| 5 | 1 | 121 | 4770 |
| 6 | 2 | 271 | 10566 |
| 7 | 1 | 237 | 9226 |
| 8 | 1 | 251 | 9892 |
| 9 | 1 | 187 | 7335 |
| 10 | 2 | 242 | 9515 |
| 11 | 1 | 176 | 6944 |
| 12 | 1 | 154 | 5945 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | boost_rectifier_clamped_fixed | 48 | -15.13 | 18.48 | c0031 | 0/6 |
| c0010 | sshi_fbr_clamped | 48 | -13.61 | 19.14 | c0080 | 0/6 |
| c0035 | boost_rectifier_zener | 8 | -27.14 | -10.13 | c0107 | 0/6 |

108 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0080**: sshi_fbr_clamped (origin size, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 8.81e-07
L1 L pzp n_flip 0.01
S1 S n_flip pzn ctrl=G1
G1 SYNC ton=4.89e-05s phase=0.00804 edges=both
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.39 | 40.1 | 0.062 | 34.5 | 118 | ok | ok | **FAIL** | ok | ok |
| S2 | 3.34 | 3.36 | 44.3 | 0.0694 | 74.6 | 117 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.4 | 3.42 | 46.6 | 0.0277 | 5.26 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.36 | 3.38 | 26.7 | 0.102 | 11.3 | 69.7 | ok | ok | **FAIL** | ok | ok |
| S5 | 3.37 | 3.38 | 39.5 | 0.0773 | 24.1 | 93.9 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.38 | 3.39 | 44.4 | 0.0637 | 34.5 | 113 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.38 | 31.1 | 0.0895 | 24.1 | 81.6 | ok | ok | **FAIL** | ok | ok |
| H2 | 3.37 | 3.39 | 41 | 0.052 | 51.7 | 142 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.39 | 3.4 | 44 | 0.0261 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.36 | 44 | 0.0942 | 55.7 | 110 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0080: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.0401 | <= 0.02 | -1.01 |
| search | S2 | ripple | 0.0443 | <= 0.02 | -1.22 |
| search | S3 | ripple | 0.0466 | <= 0.02 | -1.33 |
| search | S4 | ripple | 0.0267 | <= 0.02 | -0.34 |
| search | S5 | ripple | 0.0395 | <= 0.02 | -0.98 |
| search | S6 | ripple | 0.0444 | <= 0.02 | -1.22 |
| heldout | H1 | ripple | 0.0311 | <= 0.02 | -0.55 |
| heldout | H2 | ripple | 0.041 | <= 0.02 | -1.05 |
| heldout | H3 | ripple | 0.044 | <= 0.02 | -1.20 |
| heldout | H4 | ripple | 0.044 | <= 0.02 | -1.20 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3996 s |
| model calls | 16 |
| time in model calls | 2525 s |
| prompt tokens | 74193 |
| completion tokens | 99763 |
| of which reasoning tokens | not reported |
| simulations run | 951 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22052 s |
| simulation wall time | 3048 s |
| screening simulations | 135 |
| screening wall time | 161 s |
| value sizing wall time | 2570 s |
| designs proposed / invalid / duplicate | 15 / 0 / 4 |
| structures / passed the screen | 11 / 3 |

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
