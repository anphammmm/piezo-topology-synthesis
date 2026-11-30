# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/hinted/seed6`. Stop reason: **stagnation**. Selected design: **c0099** (SSHI_FullBridge_LCL_Filter).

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
| 1 | 1 | SSHI_FullBridge_Zener | new_topology | 40eae91a637a | evaluated | S2 249 % S4 951 % S6 509 % | c0001 | 0/6 | -16.27 | underpower / ripple |
| 1 | 2 | FBR_Zener_LargeCap | new_topology | ba973e766678 | screen_failed | S2 96 % S4 -3 % S6 141 % | - | - | - | underpower |
| 2 | 1 | SSHI_HalfBridge_Floating | new_topology | f3091caf51f9 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 2 | 2 | Piezo_Doubler | new_topology | 048efa2752b0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | SSHI_FullBridge_LCFilter | new_topology | d31ca194a3e3 | evaluated | S2 221 % S4 842 % S6 451 % | c0050 | 0/6 | 19.18 | ripple |
| 4 | 1 | SSHI_FullBridge_PiFilter | new_topology | 55d1b27ebd06 | evaluated | S2 223 % S4 851 % S6 456 % | c0067 | 0/6 | 17.80 | slow_start / ripple |
| 5 | 1 | SSHI_FullBridge_LCL_Filter | new_topology | f3ffb694f5e8 | evaluated | S2 249 % S4 950 % S6 509 % | c0084 | 1/6 | 34.20 | slow_start / ripple |
| 6 | 1 | SSHI_PiFilter_LowESR | modify_topology | 55d1b27ebd06 | duplicate | same as c0067 | - | - | - | - |
| 7 | 1 | SSHI_LCL_ZenerOut | modify_topology | 97036d946b55 | evaluated | S2 250 % S4 959 % S6 513 % | c0125 | 1/6 | 34.14 | slow_start / ripple |
| 8 | 1 | SSHI_FullBridge_CLCLC_Filter | new_topology | 05ee17fdd009 | evaluated | S2 250 % S4 960 % S6 512 % | c0142 | 0/6 | 17.26 | slow_start / not_settled / ripple |
| 9 | 1 | SSHI_PiFilter_Refined | new_topology | f175c6f663a5 | evaluated | S2 250 % S4 960 % S6 513 % | c0159 | 0/6 | 22.24 | slow_start / ripple |
| 10 | 1 | SSHI_PiFilter_ZenerOut | new_topology | 55d1b27ebd06 | duplicate | same as c0067 | - | - | - | - |
| 11 | 1 | SSHI_LCL_C_Buffered | new_topology | 05ee17fdd009 | duplicate | same as c0142 | - | - | - | - |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 172 | 6608 |
| 2 | 1 | 265 | 10233 |
| 3 | 1 | 291 | 11031 |
| 4 | 1 | 117 | 4557 |
| 5 | 1 | 202 | 7947 |
| 6 | 1 | 212 | 8439 |
| 7 | 1 | 161 | 6392 |
| 8 | 1 | 195 | 7268 |
| 9 | 1 | 215 | 8268 |
| 10 | 1 | 159 | 6050 |
| 11 | 1 | 219 | 8183 |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | SSHI_FullBridge_Zener | 48 | -16.27 | 19.45 | c0034 | 0/6 |
| c0050 | SSHI_FullBridge_LCFilter | 48 | 19.18 | 22.40 | c0242 | 0/6 |
| c0084 | SSHI_FullBridge_LCL_Filter | 48 | 34.20 | 45.14 | c0099 | 2/6 |
| c0125 | SSHI_LCL_ZenerOut | 48 | 34.14 | 45.04 | c0183 | 2/6 |
| c0159 | SSHI_PiFilter_Refined | 48 | 22.24 | 33.04 | c0193 | 1/6 |

248 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0099**: SSHI_FullBridge_LCL_Filter (origin size, topology f3ffb694f5e8)

```
L1 L pzp n1 0.00759
S1 S n1 pzn ctrl=G1
G1 SYNC ton=4.6e-05s phase=0.00215 edges=both
D1 D pzp n_rect DSCH
D2 D pzn n_rect DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
Dz D 0 n_rect DZ33
L2 L n_rect n_mid 0.00804
C1 C n_mid 0 5.22e-07
L3 L n_mid out 0.00757
Cout C out 0 1.55e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.37 | 3.38 | 18.6 | 0.142 | 34.5 | 118 | ok | ok | ok | ok | ok |
| S2 | 3.35 | 3.35 | 19.3 | 0.162 | 74.6 | 117 | ok | ok | ok | **FAIL** | ok |
| S3 | 3.4 | 3.42 | 27.9 | 0.0637 | 5.27 | 241 | ok | ok | **FAIL** | ok | ok |
| S4 | 3.36 | 3.37 | 12.1 | 0.236 | 11.3 | 69.8 | ok | ok | ok | **FAIL** | ok |
| S5 | 3.37 | 3.38 | 18.5 | 0.177 | 24.2 | 94 | ok | ok | ok | **FAIL** | ok |
| S6 | 3.38 | 3.39 | 19 | 0.147 | 34.6 | 114 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.36 | 3.37 | 13.9 | 0.208 | 24.1 | 81.7 | ok | ok | ok | **FAIL** | ok |
| H2 | 3.37 | 3.38 | 19.8 | 0.122 | 51.7 | 141 | ok | ok | ok | ok | ok |
| H3 | 3.39 | 3.4 | 28.7 | 0.0584 | 1.15 | 302 | ok | ok | **FAIL** | ok | ok |
| H4 | 3.34 | 3.35 | 22.5 | 0.222 | 55.7 | 110 | ok | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0099: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 31 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 6 % |
| H1 | 0 % |
| H2 | 44 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S2 | startup | 0.162 | <= 0.15 | -0.08 |
| search | S3 | ripple | 0.0279 | <= 0.02 | -0.40 |
| search | S4 | startup | 0.236 | <= 0.15 | -0.58 |
| search | S5 | startup | 0.177 | <= 0.15 | -0.18 |
| heldout | H1 | startup | 0.208 | <= 0.15 | -0.39 |
| heldout | H3 | ripple | 0.0287 | <= 0.02 | -0.43 |
| heldout | H4 | ripple | 0.0225 | <= 0.02 | -0.13 |
| heldout | H4 | startup | 0.222 | <= 0.15 | -0.48 |
| heldout | H4 | settled | 0.0488 | <= 0.01 | -3.88 |

## Stop reason

**stagnation**: the best score stopped improving.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3699 s |
| model calls | 11 |
| time in model calls | 2208 s |
| prompt tokens | 60217 |
| completion tokens | 84976 |
| of which reasoning tokens | not reported |
| simulations run | 1779 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23826 s |
| simulation wall time | 3235 s |
| screening simulations | 123 |
| screening wall time | 76 s |
| value sizing wall time | 2895 s |
| designs proposed / invalid / duplicate | 13 / 0 / 3 |
| structures / passed the screen | 10 / 7 |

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
