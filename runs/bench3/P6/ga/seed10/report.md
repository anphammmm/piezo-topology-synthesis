# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed10`. Stop reason: **time_budget**. Selected design: **c0141** (ga-035).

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
| 1 | 1 | ga-001 | new_topology | 526a96f97e82 | screen_failed | S2 -9287 % S4 -42919 % S6 -20178 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | a8ea649415ba | screen_failed | S2 -317186 % S4 -1484700 % S6 -705697 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 0f96626eab80 | screen_failed | S2 -108945 % S4 -509977 % S6 -261130 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -418 % S4 -1957 % S6 -890 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -639 % S4 -2990 % S6 -1387 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a93d2e70cbcf | evaluated | S2 162 % S4 247 % S6 290 % | c0001 | 0/6 | -0.06 | overvoltage / ripple |
| 3 | 1 | ga-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -441095 % S4 -2064698 % S6 -938499 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -4 % S4 -17 % S6 -36 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e34acff509fa | screen_failed | S2 -24 % S4 -111 % S6 -52 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | b83984dceef8 | screen_failed | S2 -101792 % S4 -476487 % S6 -256171 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 5630656b8c77 | screen_failed | S2 -496 % S4 -2311 % S6 -1054 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | af881071232c | screen_failed | S2 -81 % S4 -381 % S6 -177 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b705cd27878c | screen_failed | S2 -22 % S4 -98 % S6 -49 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | c7d37c7918da | screen_failed | S2 -5 % S4 -21 % S6 -36 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 0bd116f75164 | screen_failed | S2 -22 % S4 -102 % S6 -47 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | b5529ac12f62 | screen_failed | S2 -24 % S4 -101 % S6 -50 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 48111b924517 | screen_failed | S2 -10 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 14dce6f6d273 | screen_failed | S2 -11 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 249242a46be0 | evaluated | S2 147 % S4 214 % S6 261 % | c0042 | 0/6 | -7.50 | underpower / overvoltage / ripple |
| 7 | 2 | ga-020 | new_topology | c6c6f94b2689 | screen_failed | S2 -23 % S4 -90 % S6 -52 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | bb54f23702f8 | evaluated | S2 164 % S4 228 % S6 264 % | c0043 | 0/6 | 9.73 | underpower / overvoltage / ripple |
| 8 | 1 | ga-022 | new_topology | 16d1f9564d0a | screen_failed | S2 -14 % S4 -66 % S6 -58 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 0941d5f3e973 | screen_failed | S2 -25 % S4 -116 % S6 -54 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 6bbc2c491478 | evaluated | S2 155 % S4 222 % S6 247 % | c0052 | 0/6 | 0.60 | overvoltage / ripple |
| 9 | 1 | ga-025 | new_topology | 41f1ac8ad580 | screen_failed | S2 -10 % S4 -45 % S6 -23 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | b76a0333000a | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 2e303b9d4370 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b8297dadf8c6 | evaluated | S2 175 % S4 300 % S6 293 % | c0069 | 0/6 | 8.80 | underpower / overvoltage / not_settled / ripple |
| 10 | 2 | ga-029 | new_topology | ebae787b8d32 | screen_failed | S2 -14 % S4 -66 % S6 -58 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | a75b52372303 | evaluated | S2 159 % S4 234 % S6 256 % | c0070 | 0/6 | 1.97 | underpower / overvoltage / ripple |
| 11 | 1 | ga-031 | new_topology | f28fee4a8bdd | screen_failed | S2 -9 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 1bdddbf096f8 | evaluated | S2 168 % S4 280 % S6 251 % | c0079 | 0/6 | -4.10 | overvoltage / ripple |
| 11 | 3 | ga-033 | new_topology | 97f171d496de | screen_failed | S2 64 % S4 -40 % S6 57 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | f5bc739480c4 | screen_failed | S2 -2 % S4 -30 % S6 -12 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 4d92d4dc7146 | evaluated | S2 166 % S4 234 % S6 242 % | c0088 | 0/6 | 17.29 | overvoltage / ripple |
| 12 | 3 | ga-036 | new_topology | 89bb8922adb4 | screen_failed | S2 -121 % S4 -481 % S6 -291 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | ad722d67efa3 | evaluated | S2 193 % S4 356 % S6 331 % | c0097 | 0/6 | -6.92 | overvoltage / ripple |
| 13 | 2 | ga-038 | new_topology | 83619867f32e | screen_failed | S2 -11 % S4 -53 % S6 -52 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 1a9c45f348be | evaluated | S2 155 % S4 210 % S6 276 % | c0098 | 0/6 | 2.05 | underpower / overvoltage / ripple |
| 14 | 1 | ga-040 | new_topology | 316447aedcf3 | screen_failed | S2 -10 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 4ce790549102 | screen_failed |  | - | - | - | sim_failed |
| 14 | 3 | ga-042 | new_topology | 8988b30deea3 | screen_failed | S2 -11 % S4 -53 % S6 -80 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 6e9a71966962 | evaluated | S2 164 % S4 228 % S6 264 % | c0115 | 0/6 | 0.67 | sim_failed / underpower / ripple |
| 15 | 2 | ga-044 | new_topology | 341de6da4dd1 | screen_failed | S2 65 % S4 -46 % S6 91 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | c650f7db9bd6 | evaluated | S2 184 % S4 308 % S6 254 % | c0116 | 0/6 | 1.75 | overvoltage / ripple |
| 16 | 1 | ga-046 | new_topology | a7778f21b063 | screen_failed | S2 114 % S4 14 % S6 174 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 6e928d305e23 | screen_failed | S2 -10 % S4 -50 % S6 -51 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 429f8c283d76 | evaluated | S2 145 % S4 161 % S6 223 % | c0125 | 0/6 | 0.15 | overvoltage / ripple |
| 17 | 1 | ga-049 | new_topology | 71695decbc5a | evaluated | S2 153 % S4 190 % S6 267 % | c0134 | 0/6 | 2.25 | underpower / overvoltage / ripple |
| 17 | 2 | ga-050 | new_topology | b676ab7333c3 | evaluated | S2 130 % S4 106 % S6 194 % | c0135 | 0/6 | -7.55 | underpower / overvoltage / not_settled / ripple |
| 17 | 3 | ga-051 | new_topology | cad4cc853e9a | screen_failed | S2 -11 % S4 -51 % S6 -23 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | e00177512bc7 | evaluated | S2 156 % S4 194 % S6 244 % | c0144 | 0/6 | 13.99 | underpower / overvoltage / ripple |
| 18 | 2 | ga-053 | new_topology | 883bc5fffe17 | screen_failed | S2 -13 % S4 -66 % S6 -29 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | fa5b966bcdb8 | screen_failed | S2 -11 % S4 -53 % S6 -81 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 42168cc8d11b | screen_failed | S2 -370232 % S4 -1733096 % S6 -787732 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 97c83db2bc3a | evaluated | S2 157 % S4 198 % S6 274 % | c0153 | 0/6 | 14.01 | underpower / overvoltage / ripple |
| 19 | 3 | ga-057 | new_topology | 4c51abc00361 | evaluated | S2 156 % S4 194 % S6 244 % | c0154 | 0/6 | 10.84 | underpower / overvoltage / ripple |
| 20 | 1 | ga-058 | new_topology | 3dd39f6b7349 | evaluated | S2 187 % S4 341 % S6 347 % | c0163 | 0/6 | -5.33 | overvoltage / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-006 | 40 | -0.06 | 2.63 | c0037 | 0/6 |
| c0043 | ga-021 | 48 | 9.73 | 14.96 | c0085 | 0/6 |
| c0088 | ga-035 | 48 | 17.29 | 17.34 | c0141 | 0/6 |
| c0153 | ga-056 | 8 | 14.01 | 14.95 | c0161 | 0/6 |

164 designs evaluated on the search conditions, 19 distinct structures (excluding the reference).

## Selected design

**c0141**: ga-035 (origin size, topology 4d92d4dc7146)

```
L1 L n1 pzn 1e-05
S1 S out n1 ctrl=G1
D1 D pzp pzn DSI
D2 D pzn n1 DSCH
S2 S pzp 0 ctrl=G1
D3 D 0 out DSCH
D4 D pzn out DSCH
D5 D n4 pzn DZ33
D6 D 0 pzp DZ33
C1 C pzn 0 5.09e-07
D7 D 0 out DSCH
C2 C n5 pzn 1e-10
D8 D pzp pzn DSI
D9 D pzn n5 DZ33
S3 S out n4 ctrl=G1
G1 SYNC ton=0.001s phase=-0.147 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.93 | 3.17 | 364 | 0.131 | 8.61 | 30.7 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.84 | 3.1 | 389 | 0.148 | 17.1 | 31.3 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.31 | 3.76 | 861 | 0.0474 | 2.35 | 100 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.89 | 3.03 | 194 | 0.248 | 3.79 | 8.75 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.9 | 3.15 | 363 | 0.175 | 8.42 | 28.1 | ok | ok | **FAIL** | ok | ok |
| S6 | 3 | 3.15 | 249 | 0.164 | 9.02 | 23.7 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.92 | 3.11 | 278 | 0.164 | 5.7 | 19.4 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.93 | 3.2 | 418 | 0.0979 | 12.7 | 43.6 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.19 | 3.82 | 1.13e+03 | 0.0461 | 1.04 | 124 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.81 | 2 | 342 | - | 4.82 | 30.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0141: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.364 | <= 0.05 | -6.29 |
| search | S2 | ripple | 0.389 | <= 0.05 | -6.79 |
| search | S3 | vout_max | 3.76 | <= 3.6 | -0.05 |
| search | S3 | ripple | 0.861 | <= 0.05 | -16.23 |
| search | S4 | ripple | 0.194 | <= 0.05 | -2.88 |
| search | S5 | ripple | 0.363 | <= 0.05 | -6.27 |
| search | S6 | ripple | 0.249 | <= 0.05 | -3.97 |
| heldout | H1 | ripple | 0.278 | <= 0.05 | -4.56 |
| heldout | H2 | ripple | 0.418 | <= 0.05 | -7.35 |
| heldout | H3 | vout_max | 3.82 | <= 3.6 | -0.06 |
| heldout | H3 | ripple | 1.13 | <= 0.05 | -21.62 |
| heldout | H4 | vout_min | 1.81 | >= 2.5 | -0.28 |
| heldout | H4 | ripple | 0.342 | <= 0.05 | -5.83 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4022 s |
| model calls | 20 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1851 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 26832 s |
| simulation wall time | 4020 s |
| screening simulations | 699 |
| screening wall time | 1415 s |
| value sizing wall time | 1866 s |
| designs proposed / invalid / duplicate | 58 / 0 / 0 |
| structures / passed the screen | 58 / 19 |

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
