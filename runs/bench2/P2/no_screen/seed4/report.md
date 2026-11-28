# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/no_screen/seed4`. Stop reason: **stagnation**. Selected design: **c0040** (P-SSHI_Corrected_Model).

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
| 1 | 1 | P-SSHI_corrected | new_topology | fb1820b9f608 | evaluated |  | c0001 | 0/6 | 6.45 | pinned |
| 2 | 1 | SSHI_Bridge_Corrected |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 3 | 1 | SSHI_Bridge_Fixed |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 1 | SSHI_FullBridge |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 4 | 2 | SSHI_HalfBridge |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 5 | 1 | P-SSHI_Corrected_Model | new_topology | 6e6749432f4c | evaluated |  | c0002 | 0/6 | -13.88 | underpower / overvoltage / slow_start / not_settled / ripple |
| 6 | 1 | Piezo_Boost_Converter |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D1: diode model | - | - | - | - |
| 7 | 1 | P-SSHI_with_Zener_Clamp |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 1 | P-SSHI_with_Zener_Clamp |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 8 | 2 | C-SSHI_Standard_with_Clamp |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 9 | 1 | Standard_P_SSHI |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 9 | 2 | P_SSHI_with_Zener_Clamp |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D3: value='DSCH' is not a number / D4: value='DSCH | - | - | - | - |
| 10 | 1 | P-SSHI_with_Zener |  |  | invalid | S1: value='ctrl=SYNC1' is not a number / SYNC1: value='ton=7.77e-05 phase=-0.0282 edges=both' is not a number / D1: valu | - | - | - | - |
| 11 | 1 | P-SSHI_Simplified |  |  | invalid | D1: value='DSCH' is not a number / D2: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 / D | - | - | - | - |
| 11 | 2 | SECE_Standard |  |  | invalid | D1: value='DSCH' is not a number / D1: diode model must be one of DSCH, DSI, DZ33 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 254 | 8947 |
| 2 | 2 | 199 | 7180 |
| 3 | 2 | 252 | 9365 |
| 4 | 2 | 220 | 7838 |
| 5 | 1 | 211 | 7606 |
| 6 | 2 | 227 | 7913 |
| 7 | 2 | 347 | 12163 |
| 8 | 2 | 347 | 12298 |
| 9 | 2 | 310 | 10991 |
| 10 | 2 | 271 | 9543 |
| 11 | 2 | 290 | 10509 |

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | P-SSHI_Corrected_Model | 48 | -13.88 | 26.91 | c0040 | 1/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0040**: P-SSHI_Corrected_Model (origin size, topology 6e6749432f4c)

```
L1 L pzp n1 0.01
S1 S n1 pzn ctrl=SYNC1
SYNC1 SYNC ton=7.77e-05s phase=-0.0282 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 6.8e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.79 | 5.8 | 27 | 0.174 | 15.2 | 112 | ok | **FAIL** | ok | ok | ok |
| S2 | 5.31 | 5.33 | 37.6 | 0.195 | 28.2 | 112 | ok | ok | ok | ok | ok |
| S3 | 12.7 | 12.7 | 34.2 | 0.0535 | 16 | 445 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 3.9 | 3.91 | 15.1 | - | 3.24 | 49.7 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 6.07 | 6.09 | 42.4 | 0.193 | 11.2 | 97.2 | ok | **FAIL** | ok | ok | **FAIL** |
| S6 | 6.73 | 6.75 | 49.4 | 0.149 | 20.6 | 174 | ok | **FAIL** | ok | ok | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.37 | 4.38 | 18.2 | - | 5.78 | 63 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.12 | 5.13 | 21.6 | 0.183 | 17.5 | 83.3 | ok | ok | ok | ok | ok |
| H3 | 14.8 | 14.8 | 35.1 | 0.0475 | 9.99 | 604 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 4.44 | 4.47 | 62.6 | - | 13.1 | 106 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0040: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 50 % |
| S2 | 62 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 19 % |
| H2 | 62 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 5.8 | <= 5.5 | -0.05 |
| search | S3 | vout_max | 12.7 | <= 5.5 | -1.31 |
| search | S3 | settled | 0.0342 | <= 0.02 | -0.71 |
| search | S4 | vout_min | 3.9 | >= 4.5 | -0.13 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 6.09 | <= 5.5 | -0.11 |
| search | S5 | settled | 0.0346 | <= 0.02 | -0.73 |
| search | S6 | vout_max | 6.75 | <= 5.5 | -0.23 |
| search | S6 | settled | 0.0302 | <= 0.02 | -0.51 |
| heldout | H1 | vout_min | 4.37 | >= 4.5 | -0.03 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 14.8 | <= 5.5 | -1.70 |
| heldout | H3 | settled | 0.0425 | <= 0.02 | -1.13 |
| heldout | H4 | vout_min | 4.44 | >= 4.5 | -0.01 |
| heldout | H4 | ripple | 0.0626 | <= 0.05 | -0.25 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3137 s |
| model calls | 21 |
| time in model calls | 2927 s |
| prompt tokens | 90253 |
| completion tokens | 104353 |
| of which reasoning tokens | not reported |
| simulations run | 474 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3430 s |
| simulation wall time | 464 s |
| screening simulations | 0 |
| screening wall time | 0 s |
| value sizing wall time | 279 s |
| designs proposed / invalid / duplicate | 15 / 13 / 0 |
| structures / passed the screen | 2 / 0 |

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
