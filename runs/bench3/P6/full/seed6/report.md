# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/full/seed6`. Stop reason: **search_spec_met**. Selected design: **c0002** (SSHI-Bridge-Harvester).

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
| 1 | 1 | HBR-Z-fixed | new_topology | 078b4877de0c | screen_failed | S2 0 % S4 0 % S6 10 % | - | - | - | underpower |
| 1 | 2 | SSHI-HBR-Z-fixed | new_topology | 9375e33678a0 | screen_failed | S2 -9 % S4 -44 % S6 -28 % | - | - | - | underpower |
| 1 | 3 | Sampled-Full-Bridge-fixed | new_topology | b8c15461bdb9 | screen_failed | S2 162 % S4 -347 % S6 120 % | - | - | - | underpower |
| 2 | 1 | SSHI-FBR-Z | new_topology | 5dbdf815b760 | screen_failed | S2 -11 % S4 -53 % S6 -80 % | - | - | - | underpower |
| 3 | 1 | Dual-Path-Boost-Fixed | new_topology | 91debbbb1096 | screen_failed | S2 -19 % S4 -89 % S6 -41 % | - | - | - | underpower |
| 4 | 1 | SSHI-FBR-Z-Corrected | new_topology | c157eb0b2087 | screen_failed | S2 -11 % S4 -53 % S6 -80 % | - | - | - | underpower |
| 5 | 1 | Inductive-Boost-Harvester-Corrected | new_topology | ebbd5dfb2a87 | evaluated | S2 213 % S4 648 % S6 310 % | c0001 | 0/6 | -16.29 | pinned |
| 6 | 1 | SSHI-Bridge-Harvester | new_topology | c364d0f2b6ab | evaluated | S2 649 % S4 1919 % S6 1280 % | c0002 | 6/6 | 90.51 | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 2 | 264 | 9836 |
| 2 | 1 | 187 | 6950 |
| 3 | 2 | 230 | 8119 |
| 4 | 2 | 168 | 6130 |
| 5 | 2 | 319 | 12055 |
| 6 | 1 | 163 | 5847 |

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

3 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0002**: SSHI-Bridge-Harvester (origin llm, topology c364d0f2b6ab)

```
S1 S pzp n_l ctrl=SYNC1
L1 L n_l pzn 4.7e-05
SYNC1 SYNC ton=4.67e-06s phase=0 edges=both
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzn DSCH
D4 D 0 pzp DSCH
C1 C out 0 2.2e-06
DZ1 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.39 | 3.4 | 32.7 | 0.169 | 11.5 | 142 | ok | ok | ok | ok | ok |
| S2 | 3.38 | 3.4 | 33.9 | 0.173 | 24.3 | 142 | ok | ok | ok | ok | ok |
| S3 | 3.41 | 3.42 | 43.6 | 0.0791 | 2.47 | 290 | ok | ok | ok | ok | ok |
| S4 | 3.38 | 3.39 | 24.6 | 0.256 | 5.18 | 93.2 | ok | ok | ok | ok | ok |
| S5 | 3.38 | 3.39 | 33.1 | 0.228 | 11.4 | 106 | ok | ok | ok | ok | ok |
| S6 | 3.39 | 3.41 | 35.4 | 0.173 | 11.5 | 136 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.38 | 3.39 | 29 | 0.204 | 7.62 | 117 | ok | ok | ok | ok | ok |
| H2 | 3.39 | 3.4 | 33 | 0.145 | 16.9 | 166 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.41 | 41.7 | 0.072 | 1.15 | 353 | ok | ok | ok | ok | ok |
| H4 | 3.39 | 3.41 | 35.8 | 0.22 | 16.9 | 134 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0002: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **100 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 100 % |
| S3 | 100 % |
| S4 | 100 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 100 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 1606 s |
| model calls | 10 |
| time in model calls | 1330 s |
| prompt tokens | 33875 |
| completion tokens | 48937 |
| of which reasoning tokens | not reported |
| simulations run | 285 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 1912 s |
| simulation wall time | 276 s |
| screening simulations | 99 |
| screening wall time | 67 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 8 / 0 / 0 |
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
