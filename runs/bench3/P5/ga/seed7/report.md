# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed7`. Stop reason: **sim_budget**. Selected design: **c0189** (ga-130).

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
| 1 | 1 | ga-001 | new_topology | 8462338318ec | screen_failed | S2 -65253 % S4 -435017 % S6 -148625 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 8d85f3765471 | screen_failed | S2 -83 % S4 -550 % S6 -182 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 214de4049344 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | b339a502c4a1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -2655 % S4 -17698 % S6 -6070 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 03c46253b9ce | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -69676 % S4 -464506 % S6 -158671 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -145875 % S4 -972497 % S6 -320924 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 786ba8af261f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 420a6bef848a | screen_failed | S2 -51810 % S4 -345307 % S6 -125460 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b7bff2ee5db8 | screen_failed | S2 -3 % S4 -19 % S6 -7 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 3a50c7926ced | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | f4347cfbfc6a | screen_failed | S2 -18569 % S4 -123795 % S6 -42942 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | a1128700d33f | screen_failed | S2 -125949 % S4 -839663 % S6 -277089 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 6ff7361b1b19 | screen_failed | S2 -6 % S4 -38 % S6 -12 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 6ccfc8906faf | screen_failed | S2 -7 % S4 -47 % S6 -15 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 622816c8c09f | screen_failed | S2 -7 % S4 -47 % S6 -16 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 70a31fb2c305 | screen_failed | S2 -442 % S4 -2948 % S6 -973 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | a51c53136809 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | b5195d845b88 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | d1039ed69b6e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 0950d0744f3c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 6a0866015573 | screen_failed | S2 -5 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | f292df481628 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 4b73fce0a9c0 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b56ff2299c83 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 186e6eecd692 | screen_failed | S2 -89755 % S4 -598365 % S6 -206816 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 998b0107a610 | screen_failed | S2 -89821 % S4 -598811 % S6 -206994 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 7a8de1432a68 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 531fce7771a9 | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 1e25aba0fb33 | screen_failed | S2 -3 % S4 -19 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 33c9553c5d06 | screen_failed | S2 -3 % S4 -16 % S6 -5 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 9b4cb057abda | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | e5b23203f432 | screen_failed | S2 -89900 % S4 -599339 % S6 -207176 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | c0fe043b1cbe | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | d86eb839a791 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 07ac9661d6ef | screen_failed | S2 -1 % S4 -4 % S6 -4 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 5b4650514233 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 69296b3451d2 | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | bfaca5addcf1 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 0cca01d85877 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 09b7b6c0196e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | b06066ceaae3 | screen_failed | S2 -70996 % S4 -473309 % S6 -161668 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | f0f34ee8f8b6 | screen_failed | S2 -3 % S4 -19 % S6 -7 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | d484a81ccb3a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | bd8ca10587cd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 206321dd4452 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 766da2f7240d | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | f2c58e56c230 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 3f8680d66efa | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 82e7d546e98f | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 6d8009b64af3 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 81074277cd19 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 527c9aa6f1c5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | a91155fae01f | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 1a3e9e40a48d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 89d9a2078f84 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 0c9c3a4da7c9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 1b7a621253ab | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 29695140e38f | screen_failed | S2 -90703 % S4 -604684 % S6 -209022 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 9d5dab8d99d1 | screen_failed | S2 -0 % S4 -0 % S6 2 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 94624041d0c9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 9b1af2bea9cb | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 36803edb7dd4 | screen_failed | S2 -0 % S4 -0 % S6 2 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | d6737093044b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 158426602d7d | screen_failed | S2 0 % S4 -2 % S6 -12 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 110efcfbeeb8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 1f968a7b47c6 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | b51b9394cd58 | evaluated | S2 78 % S4 170 % S6 153 % | c0001 | 0/6 | 13.24 | underpower / overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | 03ebd2fc8204 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 799684becfde | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 038ee817c36b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | d7c06279d277 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 1038b4a14c4c | evaluated | S2 78 % S4 171 % S6 149 % | c0018 | 0/6 | 13.23 | underpower / overvoltage / ripple |
| 26 | 2 | ga-077 | new_topology | b752728b34a2 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 340653bbdc2a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | dd86f46fa4ce | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | f69324660212 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 4a55fb52bb96 | screen_failed | S2 53 % S4 0 % S6 101 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 667f147c0767 | screen_failed | S2 4 % S4 1 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 5eef8178a998 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 8a9c51c2d461 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | bb21c5ad2aab | evaluated | S2 79 % S4 175 % S6 156 % | c0043 | 0/6 | 9.51 | underpower / overvoltage / ripple |
| 29 | 2 | ga-086 | new_topology | 5b0258a90c79 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | b2be9c72cdd4 | evaluated | S2 80 % S4 182 % S6 164 % | c0044 | 0/6 | 8.03 | underpower / overvoltage / ripple |
| 30 | 1 | ga-088 | new_topology | e732e1dc5c1e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | bd0cf34ede24 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | f58e0b6290da | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | b4023592feef | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 061d635515fa | evaluated | S2 80 % S4 182 % S6 164 % | c0061 | 0/6 | 8.03 | underpower / overvoltage / ripple |
| 31 | 3 | ga-093 | new_topology | 297e51f4a47c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 478b41622aea | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | b412510abe46 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 433196dd0cba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 1ea3d2be7da7 | evaluated | S2 80 % S4 182 % S6 164 % | c0078 | 0/6 | 8.03 | underpower / overvoltage / ripple |
| 33 | 2 | ga-098 | new_topology | e972811593cf | evaluated | S2 80 % S4 182 % S6 164 % | c0079 | 0/6 | 8.03 | underpower / overvoltage / ripple |
| 33 | 3 | ga-099 | new_topology | 6fde59349f17 | evaluated | S2 84 % S4 211 % S6 169 % | c0080 | 0/6 | 9.11 | underpower / overvoltage / ripple |
| 34 | 1 | ga-100 | new_topology | 527ce38863e5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | f05f74128b56 | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 4f2e0797ed42 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | aab6df08dc4e | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 212c3c60703f | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 79bbdb66cd2c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | b63fd3c04107 | evaluated | S2 81 % S4 190 % S6 167 % | c0105 | 0/6 | 8.08 | underpower / overvoltage / ripple |
| 36 | 2 | ga-107 | new_topology | 4fbee54bf56c | evaluated | S2 80 % S4 182 % S6 164 % | c0106 | 0/6 | 8.04 | underpower / overvoltage / ripple |
| 36 | 3 | ga-108 | new_topology | c4d53c1fed38 | screen_failed | S2 0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | b7d2e75fa9eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 303a335f3500 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 286d79459a05 | evaluated | S2 79 % S4 181 % S6 153 % | c0115 | 0/6 | 8.04 | underpower / overvoltage / ripple |
| 38 | 1 | ga-112 | new_topology | 554af6563a89 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 9ee3cae2213d | evaluated | S2 80 % S4 183 % S6 159 % | c0124 | 0/6 | 8.06 | underpower / overvoltage / ripple |
| 38 | 3 | ga-114 | new_topology | 541c356e4b1a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | a17292ade864 | evaluated | S2 84 % S4 211 % S6 169 % | c0133 | 0/6 | 9.11 | underpower / overvoltage / ripple |
| 39 | 2 | ga-116 | new_topology | 5b13e7fff4fd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 5516199ac5ff | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | ae6259954308 | evaluated | S2 80 % S4 182 % S6 164 % | c0142 | 0/6 | 8.04 | underpower / overvoltage / ripple |
| 40 | 2 | ga-119 | new_topology | 4b8e0b3e6236 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | a43b46dd6a12 | evaluated | S2 79 % S4 180 % S6 155 % | c0143 | 0/6 | 8.07 | underpower / overvoltage / ripple |
| 41 | 1 | ga-121 | new_topology | 035951cf6456 | evaluated | S2 84 % S4 212 % S6 163 % | c0152 | 0/6 | 9.11 | underpower / overvoltage / ripple |
| 41 | 2 | ga-122 | new_topology | 5b90184a0c45 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 4049906a6bb2 | evaluated | S2 81 % S4 188 % S6 167 % | c0153 | 0/6 | 8.05 | underpower / overvoltage / ripple |
| 42 | 1 | ga-124 | new_topology | a4680b93ddcd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 8cfce065fc8e | evaluated | S2 79 % S4 180 % S6 154 % | c0162 | 0/6 | 7.00 | underpower / overvoltage / ripple |
| 42 | 3 | ga-126 | new_topology | 06d10aa3bb6c | screen_failed | S2 0 % S4 1 % S6 7 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 29ea4d2d12a0 | evaluated | S2 64 % S4 99 % S6 127 % | c0171 | 0/6 | -1.43 | underpower / overvoltage / ripple |
| 43 | 2 | ga-128 | new_topology | f07cef978bca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 0f4bacd26e4b | evaluated | S2 83 % S4 206 % S6 167 % | c0172 | 0/6 | 9.11 | underpower / overvoltage / ripple |
| 44 | 1 | ga-130 | new_topology | 62ce1f93e898 | evaluated | S2 78 % S4 171 % S6 154 % | c0181 | 0/6 | 13.22 | underpower / overvoltage / ripple |
| 44 | 2 | ga-131 | new_topology | 19ecfded1889 | evaluated | S2 84 % S4 211 % S6 169 % | c0182 | 0/6 | 10.65 | underpower / ripple |
| 44 | 3 | ga-132 | new_topology | c714afa82dc2 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 9e781ccdf0f9 | screen_failed | S2 -274 % S4 -2122 % S6 -632 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | d3ba2f0a6123 | screen_failed | S2 59 % S4 1 % S6 152 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 762626850142 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 2699ee986f9f | evaluated | S2 66 % S4 93 % S6 129 % | c0199 | 0/6 | 12.10 | underpower / overvoltage / ripple |
| 46 | 2 | ga-137 | new_topology | 61e89ab41236 | evaluated | S2 83 % S4 207 % S6 167 % | c0200 | 0/6 | 10.59 | underpower / ripple |
| 46 | 3 | ga-138 | new_topology | fa43c957cf8a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 4e35827a2805 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 1e692528be6f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | e34839b7477f | evaluated | S2 71 % S4 130 % S6 145 % | c0209 | 0/6 | 9.64 | underpower / ripple |
| 48 | 1 | ga-142 | new_topology | 43462e208b22 | screen_failed | S2 -0 % S4 -3 % S6 -15 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | db312dc0b4c8 | evaluated | S2 66 % S4 93 % S6 131 % | c0218 | 0/6 | 12.07 | underpower / overvoltage / ripple |
| 48 | 3 | ga-144 | new_topology | e5aee68802af | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 161edfcc5e0b | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |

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
| 47 | 1 | 0 | - |
| 48 | 1 | 0 | - |
| 49 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-071 | 48 | 13.24 | 15.24 | c0011 | 0/6 |
| c0018 | ga-076 | 48 | 13.23 | 15.24 | c0071 | 0/6 |
| c0043 | ga-085 | 48 | 9.51 | 15.23 | c0132 | 0/6 |
| c0105 | ga-106 | 8 | 8.08 | 8.12 | c0164 | 0/6 |
| c0172 | ga-129 | 8 | 9.11 | 9.11 | c0173 | 0/6 |
| c0181 | ga-130 | 40 | 13.22 | 15.25 | c0189 | 0/6 |

227 designs evaluated on the search conditions, 26 distinct structures (excluding the reference).

## Selected design

**c0189**: ga-130 (origin size, topology 62ce1f93e898)

```
D1 D 0 pzp DSCH
C1 C 0 pzn 7.44e-08
D2 D pzn n1 DSI
C2 C n1 pzn 3.3e-10
D3 D pzn out DSI
C3 C out n3 4.03e-10
D4 D pzp pzn DSI
D5 D n2 pzp DSCH
R1 R n3 n2 6.25e+05
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.37 | 2.69 | 684 | 0.0193 | 17.1 | 24.4 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.41 | 1.8 | 806 | 0.0695 | 13.7 | 23.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 9.84 | 10.1 | 520 | 0.00815 | 44 | 51.3 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.13 | 2.24 | 236 | 0.0488 | 4.53 | 6.64 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.55 | 2.86 | 660 | 0.0238 | 13.9 | 19.4 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.13 | 2.45 | 677 | 0.0283 | 13.9 | 19.8 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.89 | 2.08 | 403 | 0.0396 | 7.63 | 11.6 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.26 | 2.63 | 784 | 0.0159 | 23.5 | 34.1 | ok | ok | **FAIL** | ok | ok |
| H3 | 13.5 | 13.6 | 170 | 0.0079 | 18.2 | 24.2 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.56 | 2.02 | 973 | 0.0291 | 12.6 | 20.9 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0189: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.684 | <= 0.02 | -33.19 |
| search | S2 | vout_min | 1.41 | >= 1.8 | -0.22 |
| search | S2 | ripple | 0.806 | <= 0.02 | -39.32 |
| search | S3 | vout_max | 10.1 | <= 3.6 | -1.80 |
| search | S3 | ripple | 0.52 | <= 0.02 | -25.01 |
| search | S4 | ripple | 0.236 | <= 0.02 | -10.80 |
| search | S5 | ripple | 0.66 | <= 0.02 | -31.99 |
| search | S6 | ripple | 0.677 | <= 0.02 | -32.83 |
| heldout | H1 | ripple | 0.403 | <= 0.02 | -19.16 |
| heldout | H2 | ripple | 0.784 | <= 0.02 | -38.20 |
| heldout | H3 | vout_max | 13.6 | <= 3.6 | -2.77 |
| heldout | H3 | ripple | 0.17 | <= 0.02 | -7.49 |
| heldout | H4 | vout_min | 1.56 | >= 1.8 | -0.13 |
| heldout | H4 | ripple | 0.973 | <= 0.02 | -47.65 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2737 s |
| model calls | 49 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3174 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18801 s |
| simulation wall time | 2734 s |
| screening simulations | 1644 |
| screening wall time | 996 s |
| value sizing wall time | 1318 s |
| designs proposed / invalid / duplicate | 145 / 0 / 0 |
| structures / passed the screen | 145 / 26 |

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
