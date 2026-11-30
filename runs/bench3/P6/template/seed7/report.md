# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/template/seed7`. Stop reason: **search_spec_met**. Selected design: **c0030** (P-SSHI+Z).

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
| 1 | 1 | S-SSHI+Z | new_topology | 9a766fc77a63 | screen_failed | S2 535 % S4 -53 % S6 -49 % | - | - | - | underpower |
| 1 | 2 | SSHC+Z | new_topology | 1a1f2e2d3b6b | evaluated | S2 268 % S4 216 % S6 361 % | c0001 | 2/6 | 41.25 | slow_start / not_settled / ripple |
| 1 | 3 | doubler+Z | new_topology | f19786fd1b44 | evaluated | S2 210 % S4 436 % S6 375 % | c0002 | 0/6 | -0.42 | underpower / slow_start / not_settled / ripple |
| 2 | 1 | SSHC | new_topology | 10f63d854a6d | evaluated | S2 269 % S4 166 % S6 350 % | c0011 | 2/6 | 40.95 | overvoltage / slow_start / not_settled / ripple |
| 2 | 2 | SECE | new_topology | 3e783bd92c1d | screen_failed | S2 72 % S4 -56 % S6 -30 % | - | - | - | underpower |
| 2 | 3 | P-SSHI | new_topology | 6e6749432f4c | evaluated | S2 667 % S4 2001 % S6 1319 % | c0012 | 0/6 | -5.67 | overvoltage / not_settled / ripple |
| 3 | 1 | SECE+Z | new_topology | 6a1d772fc0ce | screen_failed | S2 72 % S4 -56 % S6 -30 % | - | - | - | underpower |
| 3 | 2 | FBR+Z | new_topology | ba973e766678 | screen_failed | S2 138 % S4 -8 % S6 63 % | - | - | - | underpower |
| 3 | 3 | FBR | new_topology | 3b1b75bd21b9 | screen_failed | S2 138 % S4 -8 % S6 63 % | - | - | - | underpower |
| 4 | 1 | S-SSHI | new_topology | 50bf70e8a2a0 | screen_failed | S2 535 % S4 -53 % S6 -49 % | - | - | - | underpower |
| 4 | 2 | doubler | new_topology | e107a72a71a0 | evaluated | S2 209 % S4 434 % S6 373 % | c0029 | 0/6 | -12.90 | underpower / overvoltage / slow_start / not_settled / ripple |
| 4 | 3 | P-SSHI+Z | new_topology | 40eae91a637a | evaluated | S2 667 % S4 2001 % S6 1319 % | c0030 | 6/6 | 90.52 | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHC+Z | 24 | 41.25 | 67.76 | c0010 | 4/6 |

31 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0030**: P-SSHI+Z (origin llm, topology 40eae91a637a)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 2.2e-06
L1 L pzp n1 0.0047
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.67e-05s phase=0 edges=both
DZ D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.39 | 3.4 | 30.9 | 0.164 | 11.5 | 143 | ok | ok | ok | ok | ok |
| S2 | 3.38 | 3.4 | 31.9 | 0.172 | 24.4 | 143 | ok | ok | ok | ok | ok |
| S3 | 3.41 | 3.42 | 41.4 | 0.0788 | 2.47 | 291 | ok | ok | ok | ok | ok |
| S4 | 3.38 | 3.39 | 23.3 | 0.253 | 5.18 | 94 | ok | ok | ok | ok | ok |
| S5 | 3.38 | 3.39 | 31.2 | 0.226 | 11.4 | 106 | ok | ok | ok | ok | ok |
| S6 | 3.39 | 3.41 | 33.9 | 0.171 | 11.5 | 138 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.38 | 3.39 | 27.4 | 0.198 | 7.63 | 118 | ok | ok | ok | ok | ok |
| H2 | 3.39 | 3.4 | 31.3 | 0.141 | 16.9 | 167 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.41 | 39.8 | 0.0717 | 1.15 | 354 | ok | ok | ok | ok | ok |
| H4 | 3.39 | 3.41 | 33.7 | 0.214 | 16.9 | 135 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0030: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **100 %** of samples meet every criterion on every condition.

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
| wall time | 554 s |
| model calls | 4 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 501 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3727 s |
| simulation wall time | 554 s |
| screening simulations | 147 |
| screening wall time | 157 s |
| value sizing wall time | 152 s |
| designs proposed / invalid / duplicate | 12 / 0 / 0 |
| structures / passed the screen | 12 / 6 |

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
