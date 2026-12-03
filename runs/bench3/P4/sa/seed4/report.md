# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed4`. Stop reason: **time_budget**. Selected design: **c0111** (sa-021).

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
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 5 % S4 -16 % S6 -38 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -447375 % S4 -657904 % S6 -131581 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -426717 % S4 -627529 % S6 -125510 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | c45df2061f1d | screen_failed | S2 -20 % S4 -46 % S6 -54 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9e30dc3e72d3 | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 41d4d6feebeb | screen_failed | S2 -522203 % S4 -767946 % S6 -161674 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 29fb99915a50 | screen_failed | S2 -42 % S4 -62 % S6 -61 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 430d28683fc0 | screen_failed | S2 -36 % S4 -53 % S6 -60 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 9d7418857a64 | evaluated | S2 151 % S4 175 % S6 78 % | c0001 | 0/6 | 5.29 | underpower / overvoltage / ripple |
| 4 | 1 | sa-010 | new_topology | 026e0912a6e6 | evaluated | S2 122 % S4 126 % S6 68 % | c0010 | 0/6 | 8.69 | underpower / overvoltage / ripple |
| 4 | 2 | sa-011 | new_topology | 81120d59c2d4 | screen_failed | S2 -33 % S4 -49 % S6 -57 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 4666a16ccaac | evaluated | S2 159 % S4 188 % S6 85 % | c0011 | 0/6 | 8.01 | underpower / overvoltage / ripple |
| 5 | 1 | sa-013 | new_topology | 18c473bdbb8a | screen_failed | S2 -10 % S4 -27 % S6 2 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | c9551709fb2b | screen_failed | S2 73 % S4 59 % S6 41 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | c24026ab3410 | evaluated | S2 130 % S4 137 % S6 71 % | c0020 | 0/6 | 6.66 | underpower / overvoltage / ripple |
| 6 | 1 | sa-016 | new_topology | eb637e5cb2f3 | evaluated | S2 136 % S4 139 % S6 99 % | c0029 | 0/6 | 4.72 | underpower / overvoltage / ripple |
| 6 | 2 | sa-017 | new_topology | 97e8c0ca2037 | screen_failed | S2 28 % S4 -18 % S6 28 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | f41af509a5b6 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | b84f9bf19615 | screen_failed | S2 -11630 % S4 -17149 % S6 -6855 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | ca0c1ee53764 | evaluated | S2 158 % S4 179 % S6 84 % | c0038 | 0/6 | 5.85 | underpower / overvoltage / ripple |
| 7 | 3 | sa-021 | new_topology | 1914082e3091 | evaluated | S2 164 % S4 198 % S6 85 % | c0039 | 0/6 | 8.81 | underpower / overvoltage / ripple |
| 8 | 1 | sa-022 | new_topology | 80604e6cc73e | screen_failed | S2 -30 % S4 -44 % S6 -11 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 0be17c7e913f | screen_failed | S2 -17 % S4 -32 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 70fdc04fc42d | evaluated | S2 202 % S4 244 % S6 105 % | c0048 | 0/6 | -0.58 | sim_failed / underpower / overvoltage / ripple |
| 9 | 1 | sa-025 | new_topology | e4ad25f3c592 | evaluated | S2 165 % S4 197 % S6 107 % | c0057 | 0/6 | 6.13 | underpower / overvoltage / ripple |
| 9 | 2 | sa-026 | new_topology | 4f78b3d4fec7 | evaluated | S2 148 % S4 172 % S6 99 % | c0058 | 0/6 | 5.85 | underpower / overvoltage / ripple |
| 9 | 3 | sa-027 | new_topology | 0c387f5a2bd3 | screen_failed | S2 -16 % S4 -31 % S6 -4 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 25638054b593 | evaluated | S2 188 % S4 200 % S6 128 % | c0067 | 0/6 | 2.68 | overvoltage / ripple |
| 10 | 2 | sa-029 | new_topology | aa8af8e019f1 | screen_failed | S2 52 % S4 41 % S6 47 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 0b5b23355a2b | evaluated | S2 175 % S4 209 % S6 114 % | c0068 | 0/6 | 7.87 | underpower / overvoltage / ripple |
| 11 | 1 | sa-031 | new_topology | ee9db1f04fa0 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 00b6737b6629 | evaluated | S2 163 % S4 188 % S6 109 % | c0077 | 0/6 | 5.75 | underpower / overvoltage / ripple |
| 11 | 3 | sa-033 | new_topology | 1edede23e620 | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 138f1b31863b | evaluated | S2 149 % S4 174 % S6 102 % | c0086 | 0/6 | 7.11 | underpower / overvoltage / ripple |
| 12 | 2 | sa-035 | new_topology | 4dc8ca94f8e5 | screen_failed | S2 -44 % S4 -65 % S6 -15 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | f744c74837e6 | screen_failed | S2 -11 % S4 -24 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | e7b54b2b6963 | evaluated | S2 131 % S4 144 % S6 90 % | c0095 | 0/6 | 7.09 | underpower / overvoltage / ripple |
| 13 | 2 | sa-038 | new_topology | 8b25f4792b11 | evaluated | S2 134 % S4 152 % S6 93 % | c0096 | 0/6 | 1.95 | sim_failed / underpower / overvoltage / ripple |
| 13 | 3 | sa-039 | new_topology | a0d4deeeff6c | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 92e5e3bd9303 | evaluated | S2 131 % S4 144 % S6 90 % | c0105 | 0/6 | 7.09 | underpower / overvoltage / ripple |
| 14 | 2 | sa-041 | new_topology | f8c187ad3622 | screen_failed | S2 64 % S4 64 % S6 44 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 22132035783d | evaluated | S2 131 % S4 144 % S6 89 % | c0106 | 0/6 | 7.09 | underpower / overvoltage / ripple |
| 15 | 1 | sa-043 | new_topology | 63ee49954b4a | evaluated | S2 131 % S4 144 % S6 90 % | c0115 | 0/6 | 7.09 | underpower / overvoltage / ripple |
| 15 | 2 | sa-044 | new_topology | f6ae63feb00a | evaluated | S2 85 % S4 86 % S6 56 % | c0116 | 0/6 | 8.86 | underpower / overvoltage / ripple |
| 15 | 3 | sa-045 | new_topology | b13572c95f8a | screen_failed | S2 -10 % S4 -21 % S6 2 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | b207c6a89291 | screen_failed | S2 59 % S4 56 % S6 41 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 783e33b86078 | screen_failed | S2 65 % S4 62 % S6 44 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | a6e30294def8 | screen_failed | S2 -465 % S4 -695 % S6 -279 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 8e64ea4129b4 | evaluated | S2 78 % S4 78 % S6 50 % | c0133 | 0/6 | 1.18 | sim_failed / underpower / overvoltage / ripple |
| 17 | 2 | sa-050 | new_topology | dd09b966bf9e | screen_failed | S2 76 % S4 79 % S6 46 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 05d4991b49e4 | screen_failed | S2 -14 % S4 -23 % S6 -5 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 320e7e2c8ded | screen_failed | S2 63 % S4 62 % S6 19 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 41150e47ae13 | screen_failed | S2 64 % S4 59 % S6 46 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 30be7a19d89b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | d3ebd4778201 | screen_failed | S2 55 % S4 52 % S6 40 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | d51664ddb9b2 | screen_failed | S2 60 % S4 56 % S6 41 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | ae7faed3cd5a | evaluated | S2 100 % S4 106 % S6 63 % | c0150 | 0/6 | 4.29 | underpower / overvoltage / ripple |

Model calls per round:

| round | calls | model s | completion tokens |
|---|---|---|---|
| 1 | 1 | 0 | - |
| 2 | 1 | 0 | - |
| 3 | 1 | 0 | - |
| 4 | 1 | 0 | - |
| 5 | 1 | 0 | - |
| 6 | 1 | 0 | - |
| 7 | 1 | 0 | - |
| 8 | 1 | 0 | - |
| 9 | 1 | 0 | - |
| 10 | 1 | 0 | - |
| 11 | 1 | 0 | - |
| 12 | 1 | 0 | - |
| 13 | 1 | 0 | - |
| 14 | 1 | 0 | - |
| 15 | 1 | 0 | - |
| 16 | 1 | 0 | - |
| 17 | 1 | 0 | - |
| 18 | 1 | 0 | - |
| 19 | 1 | 0 | - |
| 20 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-009 | 48 | 5.29 | 9.91 | c0044 | 0/6 |
| c0039 | sa-021 | 48 | 8.81 | 10.96 | c0111 | 0/6 |
| c0116 | sa-044 | 40 | 8.86 | 9.23 | c0147 | 0/6 |

159 designs evaluated on the search conditions, 22 distinct structures (excluding the reference).

## Selected design

**c0111**: sa-021 (origin size, topology 1914082e3091)

```
C1 C pzp pzn 2.13e-08
D1 D pzp n1 DSI
S1 S pzn out ctrl=G1
C2 C 0 pzn 4.31e-07
D2 D 0 pzp DSI
D3 D 0 pzp DSCH
R1 R 0 pzp 6.87e+05
D4 D n1 out DSI
L1 L pzp n1 0.00321
G1 SYNC ton=0.001s phase=-0.042 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.05 | 2.36 | 2.47e+03 | 0.00319 | 5.97 | 12.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 0.825 | 2.17 | 2.45e+03 | 0.00669 | 2.25 | 6.81 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 2.19 | 3.47 | 3.85e+03 | 0.0013 | 1.39 | 10.9 | ok | ok | **FAIL** | ok | ok |
| S4 | 0.756 | 1.96 | 2.3e+03 | 0.00756 | 1.3 | 5.08 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.09 | 2.1 | 2.08e+03 | 0.0018 | 11.5 | 20 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 0.851 | 1.96 | 2.05e+03 | 0.00361 | 6.57 | 14.5 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.902 | 2.18 | 2.38e+03 | 0.00453 | 3.44 | 10.1 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.31 | 2.71 | 2.75e+03 | 0.00193 | 12.4 | 21.6 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 2.52 | 4.04 | 4.66e+03 | 0.00123 | 0.894 | 14 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 0.792 | 1.91 | 2.06e+03 | 0.00634 | 2.63 | 7.35 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0111: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.05 | >= 1.8 | -0.41 |
| search | S1 | ripple | 2.47 | <= 0.05 | -48.49 |
| search | S2 | vout_min | 0.825 | >= 1.8 | -0.54 |
| search | S2 | ripple | 2.45 | <= 0.05 | -48.10 |
| search | S3 | ripple | 3.85 | <= 0.05 | -75.98 |
| search | S4 | vout_min | 0.756 | >= 1.8 | -0.58 |
| search | S4 | ripple | 2.3 | <= 0.05 | -44.96 |
| search | S5 | vout_min | 1.09 | >= 1.8 | -0.40 |
| search | S5 | ripple | 2.08 | <= 0.05 | -40.70 |
| search | S6 | vout_min | 0.851 | >= 1.8 | -0.53 |
| search | S6 | ripple | 2.05 | <= 0.05 | -39.95 |
| heldout | H1 | vout_min | 0.902 | >= 1.8 | -0.50 |
| heldout | H1 | ripple | 2.38 | <= 0.05 | -46.51 |
| heldout | H1 | settled | 0.0308 | <= 0.02 | -0.54 |
| heldout | H2 | vout_min | 1.31 | >= 1.8 | -0.27 |
| heldout | H2 | ripple | 2.75 | <= 0.05 | -53.90 |
| heldout | H3 | vout_max | 4.04 | <= 3.6 | -0.12 |
| heldout | H3 | ripple | 4.66 | <= 0.05 | -92.15 |
| heldout | H4 | vout_min | 0.792 | >= 1.8 | -0.56 |
| heldout | H4 | ripple | 2.06 | <= 0.05 | -40.29 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4499 s |
| model calls | 20 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1809 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 28253 s |
| simulation wall time | 4497 s |
| screening simulations | 687 |
| screening wall time | 644 s |
| value sizing wall time | 2116 s |
| designs proposed / invalid / duplicate | 57 / 0 / 0 |
| structures / passed the screen | 57 / 22 |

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
