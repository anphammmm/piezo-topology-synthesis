# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/oneshot/seed10`. Stop reason: **round_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 1 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 1 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 1 | sync_bridge_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 2 | fbr_zener_optimized |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 3 | doubler_zener |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 261 | 10755 |
| 2 | 2 | 0 | - |
| 3 | 2 | 0 | - |
| 4 | 2 | 0 | - |
| 5 | 2 | 0 | - |
| 6 | 2 | 0 | - |
| 7 | 2 | 0 | - |
| 8 | 2 | 0 | - |
| 9 | 2 | 0 | - |
| 10 | 2 | 0 | - |
| 11 | 2 | 0 | - |
| 12 | 2 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

## Selected design

**c0000**: FBR reference (4x Schottky, 2.2 uF) (origin reference, topology 3b1b75bd21b9)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 2.2e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 415 s |
| model calls | 24 |
| time in model calls | 261 s |
| prompt tokens | 2428 |
| completion tokens | 10755 |
| of which reasoning tokens | not reported |
| simulations run | 173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1132 s |
| simulation wall time | 154 s |
| screening simulations | 3 |
| screening wall time | 3 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 36 / 36 / 0 |
| structures / passed the screen | 0 / 0 |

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
