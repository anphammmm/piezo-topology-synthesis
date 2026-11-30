# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed4`. Stop reason: **round_budget**. Selected design: **c0211** (pi_filter_no_fast_path).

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
| 1 | 1 | parallel_sshi | new_topology | 40eae91a637a | evaluated | S2 253 % S4 982 % S6 521 % | c0001 | 0/6 | -13.61 | underpower / slow_start / not_settled / ripple |
| 1 | 2 | sece | new_topology | eb33d3418fee | screen_failed | S2 58 % S4 -32 % S6 29 % | - | - | - | underpower |
| 2 | 1 | half_bridge_sshi | new_topology | 1d3b70da2658 | evaluated | S2 282 % S4 1054 % S6 538 % | c0042 | 0/6 | -0.46 | slow_start / not_settled / ripple |
| 2 | 2 | boosted_fbr | new_topology | d924269bdfc9 | evaluated | S2 254 % S4 984 % S6 528 % | c0043 | 1/6 | 14.26 | slow_start / not_settled / ripple |
| 3 | 1 | parallel_sshi_filt | modify_topology | 40b954d67be1 | evaluated | S2 253 % S4 980 % S6 521 % | c0060 | 0/6 | 22.93 | slow_start / ripple |
| 4 | 1 | parallel_sshi_pi_filt | new_topology | debd19c5857e | evaluated | S2 253 % S4 980 % S6 521 % | c0069 | 2/6 | 45.28 | slow_start / ripple |
| 5 | 1 | refined_parallel_sshi_pi | modify_topology | 55d1b27ebd06 | evaluated | S2 254 % S4 983 % S6 521 % | c0094 | 0/6 | 22.32 | slow_start / ripple |
| 6 | 1 | double_l_filter_sshi | new_topology | 401b1e78a19e | evaluated | S2 253 % S4 980 % S6 521 % | c0119 | 2/6 | 45.28 | slow_start / ripple |
| 7 | 1 | double_l_no_diode | modify_topology | 97036d946b55 | evaluated | S2 253 % S4 983 % S6 523 % | c0136 | 2/6 | 45.35 | slow_start / ripple |
| 7 | 2 | pi_filter_no_diode | modify_topology | 55d1b27ebd06 | duplicate | same as c0094 | - | - | - | - |
| 8 | 1 | sshi_pi_large_c_small_l | new_topology | 55d1b27ebd06 | duplicate | same as c0094 | - | - | - | - |
| 9 | 1 | simple_lc_filter | new_topology | 797ef4cba6c7 | evaluated | S2 253 % S4 983 % S6 522 % | c0161 | 1/6 | 34.07 | slow_start / ripple |
| 9 | 2 | clc_filter | new_topology | 55d1b27ebd06 | duplicate | same as c0094 | - | - | - | - |
| 10 | 1 | double_l_fast_path | new_topology | fac9bcb2813a | evaluated | S2 253 % S4 983 % S6 522 % | c0170 | 2/6 | 45.39 | slow_start / ripple |
| 11 | 1 | pi_filter_no_fast_path | modify_topology | 776baece5b04 | evaluated | S2 253 % S4 983 % S6 522 % | c0211 | 2/6 | 45.39 | slow_start / ripple |
| 12 | 1 | pi_filter_reservoir_lc | new_topology | 9d91e63ed077 | evaluated | S2 254 % S4 983 % S6 521 % | c0228 | 1/6 | 32.67 | ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 174 | 6936 |
| 2 | 1 | 227 | 8941 |
| 3 | 1 | 153 | 6153 |
| 4 | 1 | 200 | 7838 |
| 5 | 1 | 161 | 6268 |
| 6 | 1 | 174 | 6813 |
| 7 | 1 | 207 | 8126 |
| 8 | 1 | 221 | 8696 |
| 9 | 1 | 208 | 8171 |
| 10 | 1 | 197 | 7709 |
| 11 | 1 | 292 | 10317 |
| 12 | 1 | 236 | 8686 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | parallel_sshi | 48 | -13.61 | 20.28 | c0035 | 0/6 |
| c0043 | boosted_fbr | 8 | 14.26 | -0.81 | c0052 | 0/6 |
| c0060 | parallel_sshi_filt | 8 | 22.93 | 22.14 | c0061 | 0/6 |
| c0069 | parallel_sshi_pi_filt | 48 | 45.28 | 34.00 | c0111 | 1/6 |
| c0119 | double_l_filter_sshi | 16 | 45.28 | 21.11 | c0131 | 0/6 |
| c0136 | double_l_no_diode | 32 | 45.35 | 23.20 | c0155 | 0/6 |
| c0170 | double_l_fast_path | 40 | 45.39 | 45.15 | c0187 | 2/6 |
| c0211 | pi_filter_no_fast_path | 24 | 45.39 | 45.25 | c0217 | 2/6 |

237 designs evaluated on the search conditions, 12 distinct structures (excluding the reference).

## Selected design

**c0211**: pi_filter_no_fast_path (origin llm, topology 776baece5b04)

```
D1 D pzp v_rect DSCH
D2 D pzn v_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.001
S1 S n1 pzn ctrl=G1
G1 SYNC ton=1.57e-05s phase=0 edges=both
L2 L v_rect n_f1 0.005
C2 C n_f1 0 1e-06
L3 L n_f1 out 0.005
C1 C out 0 1e-06
DZ1 D 0 out DZ33
DZ2 D 0 v_rect DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.36 | 3.37 | 17.8 | 0.136 | 34.2 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.33 | 3.34 | 18.2 | 0.153 | 74.1 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.39 | 3.4 | 27.4 | 0.062 | 5.21 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.35 | 3.35 | 11.5 | 0.223 | 11.2 | 70.1 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.35 | 3.36 | 17.7 | 0.168 | 23.9 | 94.1 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.36 | 3.37 | 19.5 | 0.141 | 34.2 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.35 | 3.35 | 13.2 | 0.197 | 23.8 | 81.9 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.36 | 3.37 | 18.5 | 0.115 | 51.3 | 142 | ok | ok | ok | ok | ok |
| H3 | 3.38 | 3.39 | 27.8 | 0.0569 | 1.14 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.33 | 3.33 | 18.1 | 0.208 | 55.3 | 110 | ok | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0211: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 75 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 38 % |
| H1 | 0 % |
| H2 | 75 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.153 | <= 0.15 | -0.02 |
| search | S3 | ripple | 0.0274 | <= 0.02 | -0.37 |
| search | S4 | startup | 0.223 | <= 0.15 | -0.49 |
| search | S5 | startup | 0.168 | <= 0.15 | -0.12 |
| heldout | H1 | startup | 0.197 | <= 0.15 | -0.32 |
| heldout | H3 | ripple | 0.0278 | <= 0.02 | -0.39 |
| heldout | H4 | startup | 0.208 | <= 0.15 | -0.39 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3872 s |
| model calls | 12 |
| time in model calls | 2451 s |
| prompt tokens | 73395 |
| completion tokens | 94654 |
| of which reasoning tokens | not reported |
| simulations run | 1749 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 26463 s |
| simulation wall time | 3697 s |
| screening simulations | 159 |
| screening wall time | 149 s |
| value sizing wall time | 3208 s |
| designs proposed / invalid / duplicate | 16 / 0 / 3 |
| structures / passed the screen | 13 / 12 |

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
