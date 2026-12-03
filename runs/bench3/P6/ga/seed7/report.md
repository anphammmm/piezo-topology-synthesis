# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 8462338318ec | screen_failed | S2 -256233 % S4 -1199390 % S6 -555660 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -4 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 8d85f3765471 | screen_failed | S2 -213 % S4 -995 % S6 -454 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 214de4049344 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | b339a502c4a1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -8634 % S4 -40413 % S6 -18864 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 03c46253b9ce | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -273909 % S4 -1282125 % S6 -593908 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -457073 % S4 -2139493 % S6 -972497 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 786ba8af261f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 420a6bef848a | screen_failed | S2 -204442 % S4 -956945 % S6 -465406 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b7bff2ee5db8 | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 3a50c7926ced | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | f4347cfbfc6a | screen_failed | S2 -66011 % S4 -308987 % S6 -144907 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | a1128700d33f | screen_failed | S2 -392897 % S4 -1839093 % S6 -835951 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 6ff7361b1b19 | screen_failed | S2 -14 % S4 -66 % S6 -30 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 6ccfc8906faf | screen_failed | S2 -18 % S4 -86 % S6 -39 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 622816c8c09f | screen_failed | S2 -18 % S4 -86 % S6 -40 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 70a31fb2c305 | screen_failed | S2 -1385 % S4 -6485 % S6 -2948 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | a51c53136809 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | b5195d845b88 | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | d1039ed69b6e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 0950d0744f3c | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 6a0866015573 | screen_failed | S2 -12 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | f292df481628 | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 4b73fce0a9c0 | screen_failed | S2 -3 % S4 -13 % S6 -6 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b56ff2299c83 | screen_failed | S2 -16 % S4 -76 % S6 -35 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | cd5b07701fb4 | screen_failed | S2 -10 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | c8d4d18869db | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 0ba642d998f0 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 3f8680d66efa | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 91559eb8b6ad | screen_failed | S2 -449268 % S4 -2102958 % S6 -955890 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 9dd285d1e063 | screen_failed | S2 -330166 % S4 -1545457 % S6 -722595 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 5749ea8c4d02 | screen_failed | S2 -6 % S4 -28 % S6 -14 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 06a726ee9b7b | screen_failed | S2 -13 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 4da8d4ad2da5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 41f51560a835 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 2eb91fdd2245 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | fbbf13594948 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | f15dc5f4257c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 04b1f0165558 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | cedec79837a0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | dab2fbe05a79 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | eb40bd454d0a | screen_failed | S2 -308628 % S4 -1444825 % S6 -656659 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 7c6aebec918b | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 9ae39acc9d87 | screen_failed | S2 -334411 % S4 -1565326 % S6 -711512 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 0b4f76b97668 | screen_failed | S2 -9 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | a3ef2db801cd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 8557dc48c3e2 | screen_failed | S2 -391027 % S4 -1830350 % S6 -831974 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 487d0f7829db | screen_failed | S2 -267 % S4 -694 % S6 -547 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 0413f55c7409 | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | e2cd5642b990 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 8bf4961dc173 | screen_failed | S2 -285 % S4 -777 % S6 -582 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | aacbb987fcc8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 767965885b2a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 9adee768f793 | screen_failed | S2 -94191 % S4 -440892 % S6 -217274 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | c83bc04af031 | evaluated | S2 184 % S4 307 % S6 330 % | c0001 | 0/6 | 1.75 | overvoltage / ripple |
| 20 | 2 | ga-059 | new_topology | 78a344caab50 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 15a398ad6246 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 94cfc6b1a00c | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | e9227f84910e | screen_failed | S2 -285 % S4 -776 % S6 -576 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 15b7fa9a663b | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | f847e0fdf932 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 414df5027cbd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | ed581d718ff4 | evaluated | S2 258 % S4 670 % S6 689 % | c0018 | 0/6 | 2.20 | overvoltage / not_settled / ripple |
| 23 | 1 | ga-067 | new_topology | 4e0b14fe19e2 | screen_failed | S2 -345944 % S4 -1619315 % S6 -736051 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | daa5037585ae | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | a462162be8c9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | b77851a5696e | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | d1dc7bec58c1 | evaluated | S2 184 % S4 307 % S6 330 % | c0035 | 0/6 | 1.75 | overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | bacef0678b0b | screen_failed | S2 -279202 % S4 -1306907 % S6 -605360 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | f069bffe51b3 | evaluated | S2 175 % S4 313 % S6 628 % | c0044 | 0/6 | -2.83 | overvoltage / not_settled / ripple |
| 25 | 2 | ga-074 | new_topology | 92998de86f6e | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | a3fa3e9ee6d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 2fa0236eb7e9 | screen_failed | S2 -1 % S4 -5 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 1d78be185cf4 | screen_failed | S2 -208627 % S4 -976553 % S6 -452127 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | b3b023920678 | evaluated | S2 189 % S4 363 % S6 348 % | c0053 | 0/6 | -2.34 | overvoltage / ripple |
| 27 | 1 | ga-079 | new_topology | 514d8e4d3801 | evaluated | S2 254 % S4 661 % S6 678 % | c0062 | 0/6 | -1.53 | overvoltage / not_settled / ripple |
| 27 | 2 | ga-080 | new_topology | 7005d8f3324e | screen_failed | S2 -71649 % S4 -335379 % S6 -165375 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | a586149b884a | evaluated | S2 259 % S4 675 % S6 687 % | c0063 | 0/6 | 2.08 | overvoltage / not_settled / ripple |
| 28 | 1 | ga-082 | new_topology | 8b86f512fb6f | evaluated | S2 194 % S4 443 % S6 598 % | c0072 | 0/6 | -0.31 | underpower / overvoltage / ripple |
| 28 | 2 | ga-083 | new_topology | 819213b9628f | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 277b18fc1be1 | evaluated | S2 207 % S4 415 % S6 376 % | c0073 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 29 | 1 | ga-085 | new_topology | d81e0ea94c87 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 6537538a17f0 | evaluated | S2 207 % S4 414 % S6 375 % | c0082 | 0/6 | 3.66 | overvoltage / not_settled / ripple |
| 29 | 3 | ga-087 | new_topology | bec7b07a5fce | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 62ccc59cb5c9 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 31f90e94702b | screen_failed | S2 28 % S4 108 % S6 70 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | ea22f9ca5b72 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 736e8376f5bc | evaluated | S2 160 % S4 236 % S6 282 % | c0099 | 0/6 | 2.79 | underpower / overvoltage / ripple |
| 31 | 2 | ga-092 | new_topology | 2c9a664f7175 | screen_failed | S2 14 % S4 59 % S6 27 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 8154d7dad3bd | evaluated | S2 207 % S4 414 % S6 376 % | c0100 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 32 | 1 | ga-094 | new_topology | 6322640d686b | evaluated | S2 207 % S4 414 % S6 376 % | c0109 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 32 | 2 | ga-095 | new_topology | 1936e663c8fb | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | f6cc35d8327a | evaluated | S2 173 % S4 256 % S6 306 % | c0110 | 0/6 | 2.48 | underpower / overvoltage / ripple |
| 33 | 1 | ga-097 | new_topology | 839869e16684 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 6c0584557daa | evaluated | S2 184 % S4 330 % S6 324 % | c0119 | 0/6 | 0.19 | overvoltage / ripple |
| 33 | 3 | ga-099 | new_topology | 3d82ae4cfedc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | c7f29f405b23 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | ef9a45fbf3f9 | screen_failed | S2 -1 % S4 -3 % S6 -18 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | a71d1f42b7f0 | screen_failed | S2 -11 % S4 -51 % S6 -30 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | b04248505dcd | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | a415d3da7191 | screen_failed | S2 -2 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | f3e4efff36cd | evaluated | S2 183 % S4 300 % S6 326 % | c0136 | 0/6 | 2.74 | underpower / overvoltage / ripple |
| 36 | 1 | ga-106 | new_topology | 47c5c0b51bc8 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | c12715984e1e | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | bebc7137fc43 | evaluated | S2 211 % S4 431 % S6 378 % | c0145 | 0/6 | 3.63 | overvoltage / not_settled / ripple |
| 37 | 1 | ga-109 | new_topology | 8df19ae3075c | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | a8f1a484b388 | evaluated | S2 208 % S4 422 % S6 378 % | c0154 | 0/6 | 3.62 | overvoltage / not_settled / ripple |
| 37 | 3 | ga-111 | new_topology | a03df3d1b0c9 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | a3bc5be8ce77 | evaluated | S2 201 % S4 385 % S6 367 % | c0163 | 0/6 | 3.69 | overvoltage / not_settled / ripple |
| 38 | 2 | ga-113 | new_topology | fc42b66674b6 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 2d8f3da420d7 | evaluated | S2 214 % S4 443 % S6 383 % | c0164 | 0/6 | 3.62 | overvoltage / not_settled / ripple |
| 39 | 1 | ga-115 | new_topology | 74b6e7168963 | screen_failed | S2 -1 % S4 -5 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 787a74278bc6 | evaluated | S2 207 % S4 414 % S6 376 % | c0173 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 39 | 3 | ga-117 | new_topology | 5895667fac5e | screen_failed | S2 -6 % S4 -25 % S6 -40 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | f7badb29d2ae | evaluated | S2 211 % S4 432 % S6 364 % | c0182 | 0/6 | 3.62 | overvoltage / not_settled / ripple |
| 40 | 2 | ga-119 | new_topology | db4d44be6651 | evaluated | S2 170 % S4 292 % S6 505 % | c0183 | 0/6 | 0.66 | underpower / overvoltage / not_settled / ripple |
| 40 | 3 | ga-120 | new_topology | 91a1bdea858f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | b6683ca256ec | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 1209c34b46b6 | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 5294c307d71a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | d0da5aff9145 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 1b48f9903b36 | screen_failed | S2 -1 % S4 -5 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 974afbb666f5 | evaluated | S2 207 % S4 415 % S6 376 % | c0200 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 43 | 1 | ga-127 | new_topology | bf050f47e992 | screen_failed | S2 -11 % S4 -54 % S6 -20 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | b07307d9f4ab | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | d46d3d2bd41c | screen_failed | S2 -1 % S4 -5 % S6 323 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 237a30802e56 | evaluated | S2 192 % S4 345 % S6 319 % | c0217 | 0/6 | 1.85 | overvoltage / ripple |
| 44 | 2 | ga-131 | new_topology | 5998b1a2262e | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | faeb28dbb332 | evaluated | S2 207 % S4 415 % S6 376 % | c0218 | 0/6 | 3.65 | overvoltage / not_settled / ripple |
| 45 | 1 | ga-133 | new_topology | 5676b3aea099 | screen_failed | S2 -1 % S4 -4 % S6 -17 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 1175265036f2 | screen_failed | S2 -1 % S4 -6 % S6 -12 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 5389d804bfa7 | evaluated | S2 201 % S4 386 % S6 367 % | c0227 | 0/6 | 3.69 | overvoltage / not_settled / ripple |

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
| 26 | 1 | 0 | - |
| 27 | 1 | 0 | - |
| 28 | 1 | 0 | - |
| 29 | 1 | 0 | - |
| 30 | 1 | 0 | - |
| 31 | 1 | 0 | - |
| 32 | 1 | 0 | - |
| 33 | 1 | 0 | - |
| 34 | 1 | 0 | - |
| 35 | 1 | 0 | - |
| 36 | 1 | 0 | - |
| 37 | 1 | 0 | - |
| 38 | 1 | 0 | - |
| 39 | 1 | 0 | - |
| 40 | 1 | 0 | - |
| 41 | 1 | 0 | - |
| 42 | 1 | 0 | - |
| 43 | 1 | 0 | - |
| 44 | 1 | 0 | - |
| 45 | 1 | 0 | - |
| 46 | 1 | 0 | - |

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-058 | 16 | 1.75 | 1.75 | c0010 | 0/6 |
| c0018 | ga-066 | 48 | 2.20 | 3.75 | c0056 | 0/6 |
| c0073 | ga-084 | 8 | 3.65 | 3.65 | c0074 | 0/6 |
| c0082 | ga-086 | 48 | 3.66 | 5.70 | c0126 | 0/6 |
| c0100 | ga-093 | 32 | 3.65 | 3.66 | c0220 | 0/6 |
| c0163 | ga-112 | 48 | 3.69 | 3.72 | c0210 | 0/6 |
| c0227 | ga-135 | 8 | 3.69 | 3.69 | c0234 | 0/6 |

236 designs evaluated on the search conditions, 27 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 12 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2896 s |
| model calls | 46 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3176 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20043 s |
| simulation wall time | 2894 s |
| screening simulations | 1596 |
| screening wall time | 1072 s |
| value sizing wall time | 1388 s |
| designs proposed / invalid / duplicate | 135 / 0 / 0 |
| structures / passed the screen | 135 / 27 |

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
