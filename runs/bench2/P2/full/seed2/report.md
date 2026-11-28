# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/full/seed2`. Stop reason: **round_budget**. Selected design: **c0020** (Bridge-Boost-Converter).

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
| 1 | 1 | SSHI-Bridge | new_topology | fb1820b9f608 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 1 | 2 | SECE-Dual | new_topology | 230932b4ea65 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 1 | 3 | SSHI-Conservative | new_topology | c7430bf88060 | screen_failed | S2 -13 % S4 -63 % S6 -98 % | - | - | - | underpower |
| 2 | 1 | Dual-Inductive-Boost | new_topology | 25cfbc8f96a4 | screen_failed | S2 -10 % S4 -51 % S6 -25 % | - | - | - | underpower |
| 3 | 1 | Dual-Inductive-Boost-Corrected | new_topology | 994a33b7e096 | evaluated | S2 1221 % S4 1466 % S6 823 % | c0001 | 0/6 | -30.00 | sim_failed |
| 4 | 1 | Single-Inductor-Dual-Switch-Boost | new_topology | cfbe1b901583 | screen_failed | S2 -23 % S4 -110 % S6 -86 % | - | - | - | underpower |
| 5 | 1 | Single-Inductor-SECE | new_topology | cfbe1b901583 | duplicate | same as Single-Inductor-Dual-Switch-Boost | - | - | - | - |
| 5 | 2 | Symmetric-SECE-Optimized | new_topology | b736943b0d49 | screen_failed | S2 -24 % S4 -115 % S6 -123 % | - | - | - | underpower |
| 6 | 1 | L-First-Dual-SECE | new_topology | 25cfbc8f96a4 | duplicate | same as Dual-Inductive-Boost | - | - | - | - |
| 7 | 1 | SIDS-SECE | new_topology | cfbe1b901583 | duplicate | same as Single-Inductor-Dual-Switch-Boost | - | - | - | - |
| 8 | 1 | Bridge-Boost-Converter | new_topology | baa66dc46bfc | evaluated | S2 455 % S4 815 % S6 828 % | c0002 | 0/6 | -11.66 | underpower / overvoltage / not_settled / ripple |
| 9 | 1 | Symmetric-Inductive-Boost | new_topology | cfbe1b901583 | duplicate | same as Single-Inductor-Dual-Switch-Boost | - | - | - | - |
| 10 | 1 | Symmetric-Inductive-Boost-with-Clamp | new_topology | 4aea2e078790 | screen_failed | S2 -263 % S4 -1237 % S6 -2273 % | - | - | - | underpower |
| 11 | 1 | Clamped-Bridge-Boost | new_topology | f508fa3c0d4d | evaluated | S2 69 % S4 336 % S6 149 % | c0027 | 0/6 | -13.04 | underpower / ripple |
| 12 | 1 | Symmetric-SECE-Sourced | new_topology | cfbe1b901583 | duplicate | same as Single-Inductor-Dual-Switch-Boost | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 270 | 10263 |
| 2 | 1 | 264 | 9796 |
| 3 | 1 | 177 | 6616 |
| 4 | 1 | 294 | 11030 |
| 5 | 1 | 242 | 9173 |
| 6 | 1 | 263 | 10281 |
| 7 | 1 | 193 | 7604 |
| 8 | 1 | 196 | 7775 |
| 9 | 1 | 199 | 7926 |
| 10 | 1 | 226 | 8908 |
| 11 | 1 | 142 | 5632 |
| 12 | 1 | 232 | 8581 |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | Bridge-Boost-Converter | 40 | -11.66 | 37.60 | c0020 | 2/6 |

44 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0020**: Bridge-Boost-Converter (origin size, topology baa66dc46bfc)

```
D1 D pzp vpos DSCH
D2 D 0 pzp DSCH
D3 D pzn vpos DSCH
D4 D 0 pzn DSCH
L1 L vpos n1 0.00399
S1 S n1 0 ctrl=G1
D5 D n1 out DSCH
C1 C out 0 3.69e-07
G1 SYNC ton=2.79e-05s phase=0.154 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.39 | 5.4 | 30.6 | 0.152 | 13.2 | 46.8 | ok | ok | ok | ok | ok |
| S2 | 4.77 | 4.78 | 34.4 | 0.21 | 22.7 | 50.7 | ok | ok | ok | ok | ok |
| S3 | 17.1 | 17.5 | 786 | 0.0386 | 29.2 | 182 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 3.54 | 3.55 | 14.6 | - | 2.67 | 20.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 5.74 | 5.77 | 42.7 | 0.162 | 10 | 40.4 | ok | **FAIL** | ok | ok | ok |
| S6 | 4.48 | 4.5 | 29 | 0.607 | 9.14 | 39.3 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.98 | 3.99 | 17.5 | - | 4.81 | 26.3 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 5.93 | 5.94 | 27.2 | 0.108 | 23.4 | 64.1 | ok | **FAIL** | ok | ok | ok |
| H3 | 21 | 21.6 | 1.12e+03 | 0.0336 | 20.1 | 247 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 3.91 | 3.93 | 61 | - | 10.2 | 51.5 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0020: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 62 % |
| S2 | 69 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 12 % |
| S6 | 31 % |
| H1 | 0 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S3 | vout_max | 17.5 | <= 5.5 | -2.18 |
| search | S3 | ripple | 0.786 | <= 0.05 | -14.72 |
| search | S3 | settled | 0.794 | <= 0.02 | -38.69 |
| search | S4 | vout_min | 3.54 | >= 4.5 | -0.21 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_max | 5.77 | <= 5.5 | -0.05 |
| search | S6 | vout_min | 4.48 | >= 4.5 | -0.00 |
| search | S6 | startup | 0.607 | <= 0.4 | -0.52 |
| heldout | H1 | vout_min | 3.98 | >= 4.5 | -0.11 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_max | 5.94 | <= 5.5 | -0.08 |
| heldout | H3 | vout_max | 21.6 | <= 5.5 | -2.92 |
| heldout | H3 | ripple | 1.12 | <= 0.05 | -21.37 |
| heldout | H3 | settled | 1.14 | <= 0.02 | -56.17 |
| heldout | H4 | vout_min | 3.91 | >= 4.5 | -0.13 |
| heldout | H4 | ripple | 0.061 | <= 0.05 | -0.22 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**round_budget**: the maximum number of rounds was reached.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4721 s |
| model calls | 12 |
| time in model calls | 2697 s |
| prompt tokens | 45270 |
| completion tokens | 103585 |
| of which reasoning tokens | not reported |
| simulations run | 555 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19816 s |
| simulation wall time | 2822 s |
| screening simulations | 123 |
| screening wall time | 131 s |
| value sizing wall time | 1537 s |
| designs proposed / invalid / duplicate | 15 / 0 / 5 |
| structures / passed the screen | 10 / 3 |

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
