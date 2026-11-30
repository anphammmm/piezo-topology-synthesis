# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/oneshot/seed10`. Stop reason: **round_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 1 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 1 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 2 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 3 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 4 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 5 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 6 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 7 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 8 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 9 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 10 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 11 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 1 | Half-Bridge SSHI |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 2 | Half-Bridge SSHI-Neg |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |
| 12 | 3 | Synchronous Rectifier |  |  | invalid | Z1: nodes ["out", "0"] put the anode on out, so the diode is forward-biased, holds out near 0.3-0.7 V and drains the sto | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 336 | 9577 |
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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 19 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 504 s |
| model calls | 24 |
| time in model calls | 336 s |
| prompt tokens | 2424 |
| completion tokens | 9577 |
| of which reasoning tokens | not reported |
| simulations run | 173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1258 s |
| simulation wall time | 168 s |
| screening simulations | 3 |
| screening wall time | 4 s |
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
