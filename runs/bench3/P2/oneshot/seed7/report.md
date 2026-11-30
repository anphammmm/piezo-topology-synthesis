# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/oneshot/seed7`. Stop reason: **model_done**. Selected design: **c0041** (SSHI_FBR).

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
| 1 | 1 | SSHI_FBR | new_topology | 6e6749432f4c | evaluated | S2 775 % S4 2312 % S6 1568 % | c0001 | 0/6 | -5.78 | overvoltage / slow_start / not_settled / ripple |
| 1 | 2 | Greinacher_Doubler | new_topology | 598c0e5f5ac2 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 2 | 1 | SSHI_FBR | new_topology | 6e6749432f4c | duplicate | same as c0001 | - | - | - | - |
| 2 | 2 | Greinacher_Doubler | new_topology | 598c0e5f5ac2 | duplicate | same as Greinacher_Doubler | - | - | - | - |
| 3 | 1 | SSHI_FBR | new_topology | 6e6749432f4c | duplicate | same as c0001 | - | - | - | - |
| 3 | 2 | Greinacher_Doubler | new_topology | 598c0e5f5ac2 | duplicate | same as Greinacher_Doubler | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 214 | 8158 |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FBR | 48 | -5.78 | 30.85 | c0041 | 1/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0041**: SSHI_FBR (origin size, topology 6e6749432f4c)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
L1 L pzp n1 9e-05
S1 S n1 pzn ctrl=SYNC1
SYNC1 SYNC ton=4.42e-05s phase=-0.0782 edges=both
Cout C out 0 3.79e-07
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 7.37 | 7.39 | 48 | 0.0881 | 24.7 | 173 | ok | **FAIL** | ok | ok | ok |
| S2 | 6.52 | 6.56 | 76.3 | 0.0939 | 42.5 | 163 | ok | **FAIL** | **FAIL** | ok | ok |
| S3 | 16.5 | 16.6 | 37.6 | 0.0326 | 27.4 | 722 | ok | **FAIL** | ok | ok | ok |
| S4 | 5.07 | 5.08 | 20.9 | 0.214 | 5.47 | 78.8 | ok | ok | ok | ok | ok |
| S5 | 7.78 | 7.8 | 54 | 0.104 | 18.3 | 151 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 4.5 | 4.52 | 46.1 | 0.294 | 9.2 | 86.8 | **FAIL** | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 5.63 | 5.65 | 29.9 | 0.154 | 9.61 | 98.9 | ok | **FAIL** | ok | ok | ok |
| H2 | 4.85 | 4.87 | 37.6 | 0.133 | 15.7 | 81.7 | ok | ok | ok | ok | ok |
| H3 | 19.5 | 19.5 | 30.3 | 0.0279 | 17.3 | 990 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 5.33 | 5.38 | 119 | 0.159 | 18.9 | 142 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0041: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 25 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 6 % |
| S5 | 38 % |
| S6 | 0 % |
| H1 | 6 % |
| H2 | 31 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 7.39 | <= 5.5 | -0.34 |
| search | S2 | vout_max | 6.56 | <= 5.5 | -0.19 |
| search | S2 | ripple | 0.0763 | <= 0.05 | -0.53 |
| search | S3 | vout_max | 16.6 | <= 5.5 | -2.01 |
| search | S5 | vout_max | 7.8 | <= 5.5 | -0.42 |
| search | S5 | ripple | 0.054 | <= 0.05 | -0.08 |
| search | S6 | vout_min | 4.5 | >= 4.5 | -0.00 |
| heldout | H1 | vout_max | 5.65 | <= 5.5 | -0.03 |
| heldout | H3 | vout_max | 19.5 | <= 5.5 | -2.55 |
| heldout | H3 | settled | 0.0219 | <= 0.02 | -0.09 |
| heldout | H4 | ripple | 0.119 | <= 0.05 | -1.38 |

## Stop reason

**model_done**: the model declared that no further structural change would help.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 707 s |
| model calls | 3 |
| time in model calls | 214 s |
| prompt tokens | 2414 |
| completion tokens | 8158 |
| of which reasoning tokens | not reported |
| simulations run | 495 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 3609 s |
| simulation wall time | 492 s |
| screening simulations | 27 |
| screening wall time | 20 s |
| value sizing wall time | 280 s |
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
