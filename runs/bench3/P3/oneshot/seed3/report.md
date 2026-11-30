# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/oneshot/seed3`. Stop reason: **model_done**. Selected design: **c0029** (SSHI_inductor).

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
| 1 | 1 | SSHI_inductor | new_topology | 6e6749432f4c | evaluated | S2 2364 % S4 4542 % S6 2382 % | c0001 | 0/6 | -0.47 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | Boost_converter | new_topology | f2a8463da311 | screen_failed | S2 -180 % S4 -601 % S6 -653 % | - | - | - | underpower |
| 2 | 1 | SSHI_inductor | new_topology | 6e6749432f4c | duplicate | same as c0001 | - | - | - | - |
| 2 | 2 | Boost_converter | new_topology | f2a8463da311 | duplicate | same as Boost_converter | - | - | - | - |
| 3 | 1 | SSHI_inductor | new_topology | 6e6749432f4c | duplicate | same as c0001 | - | - | - | - |
| 3 | 2 | Boost_converter | new_topology | f2a8463da311 | duplicate | same as Boost_converter | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 191 | 7659 |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_inductor | 48 | -0.47 | 65.51 | c0029 | 4/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0029**: SSHI_inductor (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 0.00162
S1 S n1 pzn ctrl=G1
G1 SYNC ton=2.62e-05s phase=-0.0105 edges=both
C1 C out 0 1.58e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.64 | 2.65 | 19.9 | 0.0845 | 0.697 | 17.4 | ok | ok | ok | ok | ok |
| S2 | 2.59 | 2.6 | 22.3 | 0.0885 | 0.985 | 17.1 | ok | ok | ok | ok | ok |
| S3 | 10 | 10 | 28.8 | 0.0167 | 4.57 | 203 | ok | **FAIL** | ok | ok | ok |
| S4 | 1.66 | 1.67 | 14.7 | - | 0.126 | 7.61 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 2.67 | 2.69 | 25.1 | 0.104 | 0.715 | 14.7 | ok | ok | ok | ok | ok |
| S6 | 3.42 | 3.44 | 47.9 | 0.088 | 1.17 | 24.7 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.16 | 2.17 | 16.8 | 0.134 | 0.311 | 12 | ok | ok | ok | ok | ok |
| H2 | 2.03 | 2.04 | 17.8 | 0.0955 | 0.604 | 14.3 | ok | ok | ok | ok | ok |
| H3 | 12.7 | 12.7 | 18.4 | 0.0132 | 1.6 | 322 | ok | **FAIL** | ok | ok | ok |
| H4 | 1.54 | 1.57 | 58.3 | - | 0.348 | 11 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0029: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 88 % |
| S2 | 88 % |
| S3 | 0 % |
| S4 | 50 % |
| S5 | 81 % |
| S6 | 38 % |
| H1 | 62 % |
| H2 | 62 % |
| H3 | 0 % |
| H4 | 19 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 10 | <= 3.6 | -1.79 |
| search | S4 | vout_min | 1.66 | >= 1.8 | -0.08 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 12.7 | <= 3.6 | -2.52 |
| heldout | H4 | vout_min | 1.54 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0583 | <= 0.05 | -0.17 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 808 s |
| model calls | 3 |
| time in model calls | 191 s |
| prompt tokens | 2444 |
| completion tokens | 7659 |
| of which reasoning tokens | not reported |
| simulations run | 495 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 4514 s |
| simulation wall time | 616 s |
| screening simulations | 27 |
| screening wall time | 65 s |
| value sizing wall time | 331 s |
| designs proposed / invalid / duplicate | 6 / 0 / 4 |
| structures / passed the screen | 2 / 1 |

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
