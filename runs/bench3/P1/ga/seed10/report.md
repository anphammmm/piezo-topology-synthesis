# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/ga/seed10`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | 526a96f97e82 | screen_failed | S2 -4586 % S4 -30223 % S6 -10392 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | a8ea649415ba | screen_failed | S2 -88062 % S4 -587080 % S6 -208307 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 0f96626eab80 | screen_failed | S2 -28507 % S4 -190074 % S6 -68661 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -163 % S4 -1089 % S6 -359 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -207 % S4 -1381 % S6 -468 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a93d2e70cbcf | evaluated | S2 72 % S4 158 % S6 143 % | c0001 | 0/6 | 3.68 | underpower / overvoltage / ripple |
| 3 | 1 | ga-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -140775 % S4 -938501 % S6 -309705 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -1 % S4 -9 % S6 -16 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e34acff509fa | screen_failed | S2 -11 % S4 -74 % S6 -25 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | b83984dceef8 | screen_failed | S2 -9321 % S4 -62138 % S6 -34696 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 5630656b8c77 | screen_failed | S2 -193 % S4 -1281 % S6 -425 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | af881071232c | screen_failed | S2 -27 % S4 -179 % S6 -61 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b705cd27878c | screen_failed | S2 -10 % S4 -63 % S6 -23 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | c7d37c7918da | screen_failed | S2 -2 % S4 -15 % S6 -16 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 0bd116f75164 | screen_failed | S2 -11 % S4 -70 % S6 -23 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | b5529ac12f62 | screen_failed | S2 -11 % S4 -63 % S6 -24 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 1a16a95347de | screen_failed | S2 -15 % S4 -71 % S6 -29 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | a3b9545bbe0e | screen_failed | S2 -9 % S4 -52 % S6 -20 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | b5445832b03c | screen_failed | S2 -60 % S4 -359 % S6 -138 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 2c1a0113075f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 219d01031f46 | screen_failed | S2 -10 % S4 -68 % S6 -23 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 75e0cc2a0328 | screen_failed | S2 -1 % S4 -8 % S6 -14 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 4a4461aabdde | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 316e74b339e6 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 974a74adbeec | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 7eaf46da8873 | screen_failed | S2 -1 % S4 -4 % S6 -15 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 5b700b4f0c19 | screen_failed | S2 -4 % S4 -19 % S6 -19 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 5e938540fb61 | screen_failed | S2 -1 % S4 -8 % S6 -14 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 757e9ad8a213 | screen_failed | S2 -58 % S4 -282 % S6 -119 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | f030404d2e26 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 2ef1787d4b00 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | e42a27e6e04c | screen_failed | S2 -5 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | b5a552f902d1 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | c7c2ee1ab87e | screen_failed | S2 -2 % S4 -11 % S6 -17 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | df0790e5064c | screen_failed | S2 -3 % S4 -10 % S6 -5 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 46266c5193f6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 8a5fae2cc00b | screen_failed | S2 -64058 % S4 -427056 % S6 -157488 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 454aba708f39 | screen_failed | S2 -12270 % S4 -81801 % S6 -36377 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | ef368be31ce9 | screen_failed | S2 -1 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 6b3d3ece54e8 | screen_failed | S2 -5 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | c73a1268be69 | screen_failed | S2 -1 % S4 -8 % S6 -14 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | b621c32fb62d | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 9ee88c8ccb45 | screen_failed | S2 -3 % S4 -14 % S6 -7 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 35e3f0d6c9e2 | evaluated | S2 61 % S4 156 % S6 140 % | c0050 | 0/6 | 0.75 | underpower / overvoltage / ripple |
| 15 | 3 | ga-045 | new_topology | e2e01ddc0b53 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | f7707a3a0b61 | evaluated | S2 84 % S4 209 % S6 169 % | c0051 | 0/6 | 3.89 | underpower / overvoltage / ripple |
| 16 | 2 | ga-047 | new_topology | 5d31f40ed912 | evaluated | S2 71 % S4 156 % S6 141 % | c0052 | 0/6 | -7.77 | sim_failed / overvoltage / ripple / underpower |
| 16 | 3 | ga-048 | new_topology | c28eb0d43b89 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | b196643a417d | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | d255fd566a29 | screen_failed | S2 -1 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 51dab2d8d594 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | d3d087d41075 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | ffa575e91bb7 | screen_failed | S2 -3 % S4 -12 % S6 -8 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 0f6a6efa036c | screen_failed | S2 -33 % S4 -219 % S6 -76 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | efcc454c4150 | screen_failed | S2 -35 % S4 -108 % S6 -58 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 1549cd3c75f2 | screen_failed | S2 -1 % S4 -6 % S6 -15 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 869a42a22113 | screen_failed | S2 -3 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 7dfb7beddbb0 | screen_failed | S2 -4 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | d58bfc81c077 | screen_failed | S2 -83 % S4 -231 % S6 -167 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | a1f84d437dfa | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 426be7c08242 | screen_failed | S2 -60 % S4 -291 % S6 -134 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 89c6fae9ae3e | screen_failed |  | - | - | - | sim_failed |
| 21 | 3 | ga-063 | new_topology | 40edf0594dc2 | evaluated | S2 77 % S4 177 % S6 148 % | c0093 | 0/6 | 4.86 | underpower / overvoltage / ripple |
| 22 | 1 | ga-064 | new_topology | cd18f69e1efa | evaluated | S2 77 % S4 182 % S6 149 % | c0102 | 0/6 | 5.88 | underpower / overvoltage / ripple |
| 22 | 2 | ga-065 | new_topology | e9645bb9dcbd | screen_failed | S2 42 % S4 -26 % S6 75 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 2c43d2916731 | evaluated | S2 58 % S4 52 % S6 111 % | c0103 | 0/6 | -0.11 | underpower / overvoltage / ripple |
| 23 | 1 | ga-067 | new_topology | dd31d47773d6 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 3af8b5b1cad6 | screen_failed | S2 46 % S4 179 % S6 116 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | a65b3f18fd51 | screen_failed | S2 45 % S4 121 % S6 113 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | bf452d16d8c7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 874692abff28 | evaluated | S2 64 % S4 138 % S6 135 % | c0120 | 0/6 | 1.37 | underpower / overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | 8c341890778f | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |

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
| 21 | 1 | 0 | - |
| 22 | 1 | 0 | - |
| 23 | 1 | 0 | - |
| 24 | 1 | 0 | - |
| 25 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-006 | 48 | 3.68 | 7.82 | c0037 | 0/6 |
| c0051 | ga-046 | 48 | 3.89 | 7.84 | c0099 | 0/6 |
| c0102 | ga-064 | 24 | 5.88 | 9.63 | c0113 | 0/6 |

129 designs evaluated on the search conditions, 8 distinct structures (excluding the reference).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 69 % |
| H1 | 0 % |
| H2 | 75 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.05 | -0.69 |
| search | S3 | settled | 0.103 | <= 0.02 | -4.15 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.02 | -0.20 |
| search | S5 | settled | 0.0439 | <= 0.02 | -1.20 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.05 | -1.14 |
| heldout | H3 | settled | 0.136 | <= 0.02 | -5.79 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3777 s |
| model calls | 25 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1805 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23108 s |
| simulation wall time | 3776 s |
| screening simulations | 867 |
| screening wall time | 1462 s |
| value sizing wall time | 1917 s |
| designs proposed / invalid / duplicate | 72 / 0 / 0 |
| structures / passed the screen | 72 / 8 |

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
