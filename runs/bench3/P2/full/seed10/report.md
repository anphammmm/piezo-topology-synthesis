# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/full/seed10`. Stop reason: **round_budget**. Selected design: **c0145** (SSHI_DSI_Clamp).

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
| 1 | 1 | DualSwitchBoost | new_topology | 2c10dd79b66d | screen_failed | S2 -23 % S4 -106 % S6 -50 % | - | - | - | underpower |
| 1 | 2 | FBRBoost | new_topology | 18b5cb21c8d2 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 1 | 3 | ChargePump |  |  | invalid | node pzn is not connected to any component | - | - | - | - |
| 2 | 1 | SSHI_Rectifier | new_topology | d41ac6702961 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 3 | 1 | BridgeBoost | new_topology | baa66dc46bfc | evaluated | S2 453 % S4 808 % S6 825 % | c0001 | 0/6 | -8.03 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 1 | BalancedBridgeBoost | modify_topology | 5351e654306a | evaluated | S2 405 % S4 581 % S6 719 % | c0010 | 0/6 | -12.28 | pinned |
| 5 | 1 | BleederBoost | new_topology | 5351e654306a | duplicate | same as c0010 | - | - | - | - |
| 6 | 1 | SSHI_Bridge_Clamp | new_topology | 194d97a35ab1 | screen_failed | S2 -163 % S4 -2064 % S6 -9018 % | - | - | - | underpower |
| 7 | 1 | SymmetricBoost | new_topology | 311ed835dc86 | screen_failed | S2 -113 % S4 -530 % S6 -250 % | - | - | - | underpower |
| 8 | 1 | SSHI_with_Bleeder | new_topology | 55d767380a98 | evaluated | S2 757 % S4 2230 % S6 1526 % | c0051 | 0/6 | -1.65 | overvoltage / not_settled / ripple |
| 9 | 1 | SSHI_Zener_Clamp | modify_topology | 0a1c89e06c49 | screen_failed | S2 -447675 % S4 -2104222 % S6 -1042625 % | - | - | - | underpower |
| 10 | 1 | SSHI_with_Voltage_Clamp | new_topology | e233532533c2 | screen_failed | S2 522 % S4 1174 % S6 -711 % | - | - | - | underpower |
| 11 | 1 | SSHI_Zener_Clamp | new_topology | 94aeba838989 | screen_failed | S2 522 % S4 1174 % S6 -712 % | - | - | - | underpower |
| 12 | 1 | SSHI_DSI_Clamp | new_topology | c59f7a20c037 | evaluated | S2 728 % S4 2137 % S6 1079 % | c0100 | 4/6 | 67.57 | ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 204 | 8506 |
| 2 | 1 | 201 | 8296 |
| 3 | 1 | 151 | 6332 |
| 4 | 1 | 244 | 9744 |
| 5 | 1 | 224 | 8849 |
| 6 | 1 | 250 | 9789 |
| 7 | 1 | 194 | 7536 |
| 8 | 1 | 265 | 10286 |
| 9 | 1 | 271 | 10357 |
| 10 | 1 | 200 | 7816 |
| 11 | 1 | 212 | 8453 |
| 12 | 1 | 181 | 7330 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | BridgeBoost | 48 | -8.03 | 12.45 | c0027 | 0/6 |
| c0051 | SSHI_with_Bleeder | 48 | -1.65 | 43.14 | c0091 | 2/6 |
| c0100 | SSHI_DSI_Clamp | 48 | 67.57 | 90.44 | c0145 | 6/6 |

149 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0145**: SSHI_DSI_Clamp (origin size, topology c59f7a20c037)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
S1 S pzp n_flip ctrl=G1
L1 L n_flip pzn 0.000352
G1 SYNC ton=9.71e-06s phase=-0.00853 edges=both
C1 C out 0 1.76e-06
D5 D out n1 DSI
D6 D n1 n2 DSI
D7 D n2 n3 DSI
D8 D n3 n4 DSI
DZ1 D 0 n4 DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.11 | 5.12 | 26.2 | 0.233 | 11.9 | 208 | ok | ok | ok | ok | ok |
| S2 | 5.09 | 5.1 | 26.1 | 0.242 | 25.9 | 208 | ok | ok | ok | ok | ok |
| S3 | 5.27 | 5.29 | 48.6 | 0.111 | 2.78 | 433 | ok | ok | ok | ok | ok |
| S4 | 5.02 | 5.03 | 18.4 | 0.357 | 5.36 | 136 | ok | ok | ok | ok | ok |
| S5 | 5.07 | 5.08 | 27.1 | 0.279 | 7.79 | 172 | ok | ok | ok | ok | ok |
| S6 | 4.77 | 4.78 | 26.8 | 0.247 | 10.3 | 191 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.04 | 5.05 | 20.4 | 0.316 | 7.71 | 154 | ok | ok | ok | ok | ok |
| H2 | 5.13 | 5.14 | 27.5 | 0.203 | 17.5 | 243 | ok | ok | ok | ok | ok |
| H3 | 5.73 | 5.76 | 56.1 | 0.0982 | 1.49 | 561 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 4.46 | 4.47 | 25.5 | - | 13.2 | 175 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0145: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 50 % |
| S4 | 75 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 0 % |
| H4 | 31 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| heldout | H3 | vout_max | 5.76 | <= 5.5 | -0.05 |
| heldout | H3 | ripple | 0.0561 | <= 0.05 | -0.12 |
| heldout | H4 | vout_min | 4.46 | >= 4.5 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **True**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3637 s |
| model calls | 12 |
| time in model calls | 2599 s |
| prompt tokens | 54778 |
| completion tokens | 103294 |
| of which reasoning tokens | not reported |
| simulations run | 1209 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18415 s |
| simulation wall time | 2478 s |
| screening simulations | 147 |
| screening wall time | 98 s |
| value sizing wall time | 2124 s |
| designs proposed / invalid / duplicate | 14 / 1 / 1 |
| structures / passed the screen | 12 / 4 |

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
