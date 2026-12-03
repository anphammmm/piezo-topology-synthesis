# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed9`. Stop reason: **sim_budget**. Selected design: **c0018** (ga-022).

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
| 1 | 1 | ga-001 | new_topology | fb5f2c3638af | screen_failed | S2 -189 % S4 -1136 % S6 -522 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -117912 % S4 -786082 % S6 -264898 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -148 % S4 -731 % S6 -335 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 0833d9277817 | screen_failed | S2 -21512 % S4 -143415 % S6 -47327 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 10982d523eda | screen_failed | S2 -109895 % S4 -732632 % S6 -248998 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | c14cc0229076 | screen_failed | S2 -124522 % S4 -830149 % S6 -273949 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 3483780d3328 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e5fbfac0916a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -100 % S4 -319 % S6 -205 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | ga-012 | new_topology | 564be67efecb | screen_failed | S2 -138247 % S4 -921645 % S6 -304143 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 59b93c133fe3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 14031b6d237d | screen_failed | S2 -377 % S4 -2512 % S6 -831 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 1d7e5a33b4c5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | db3913e98725 | screen_failed | S2 -99346 % S4 -662309 % S6 -218562 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ebcc695030a1 | screen_failed | S2 4 % S4 -12 % S6 4 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | f2e8365a290d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | a5c21d7a4ab3 | screen_failed | S2 -35 % S4 -235 % S6 -78 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | c8e3db277783 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | a4c26d82aa58 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 57c37d36c2d6 | evaluated | S2 81 % S4 197 % S6 151 % | c0001 | 0/6 | -13.67 | underpower / slow_start / not_settled / ripple |
| 8 | 2 | ga-023 | new_topology | 655c1dccfa96 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | d7ba61f3e4d6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | b301358d6eb6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 8323b3fcbf65 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | dae8d48312d1 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 7a9d37aabe17 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | c538b1213c06 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | d3f8d391ebfd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | d77f6401e4e4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 41506d225d9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 317fa62d89cc | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 52fa5286170f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 9b8b68acf6d9 | screen_failed | S2 14 % S4 -15 % S6 26 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 33c7564e12cf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 5ebd8c3f94c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 8f934c6a0268 | screen_failed | S2 -5 % S4 -30 % S6 -23 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 0422fc09a91d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 2c177be76cb7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 073d96535eb5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 7fcf7becebec | screen_failed | S2 -134391 % S4 -895943 % S6 -295661 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | d833f817c8d9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 69e53fd61b76 | evaluated | S2 79 % S4 183 % S6 152 % | c0050 | 0/6 | -12.95 | underpower / slow_start / not_settled / ripple |
| 15 | 3 | ga-045 | new_topology | cfdbafa5e7c9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 42b2286dc521 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 80f96feb3810 | evaluated | S2 59 % S4 118 % S6 97 % | c0059 | 0/6 | -16.01 | underpower / ripple |
| 16 | 3 | ga-048 | new_topology | 97b6781c3d9e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | fbf13c8047cc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | ed6e44908ec4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | e23675d7096f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 495bb8f1e45d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | e58eb5e8307a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | e4d5c553828a | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | cc9801465222 | screen_failed | S2 0 % S4 3 % S6 1 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 0d38a6486b96 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 23a859ad5946 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | d2b59a58b37d | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 2c1073b3524b | evaluated | S2 63 % S4 136 % S6 104 % | c0092 | 0/6 | -0.14 | underpower / overvoltage / slow_start / not_settled / ripple |
| 20 | 3 | ga-060 | new_topology | 92a2561d4e2f | screen_failed | S2 -5 % S4 -35 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 138aeab5d57c | screen_failed | S2 -3 % S4 -24 % S6 -8 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 4ef01693357c | evaluated | S2 98 % S4 348 % S6 208 % | c0101 | 0/6 | -1.17 | pinned / underpower |
| 21 | 3 | ga-063 | new_topology | bc8438b72343 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 55d0dca7bd71 | screen_failed | S4 -28 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 93e375476181 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 4a7bb8181617 | screen_failed | S2 7 % S4 -36 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | e8b9cc607a6c | screen_failed | S2 31 % S4 50 % S6 70 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | a87ddd1bde46 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 5395ca097628 | evaluated | S2 81 % S4 187 % S6 156 % | c0118 | 0/6 | -12.73 | underpower / slow_start / not_settled / ripple |
| 24 | 1 | ga-070 | new_topology | 1641ee276038 | screen_failed | S2 -66 % S4 -211 % S6 -128 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | b30eb0f72727 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | c4f69c660c4d | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 044c4b7f4672 | screen_failed | S2 13 % S4 -28 % S6 6 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 85e444aae342 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 48145e45efbb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | ef1fea3a8b91 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 88b8581ef083 | screen_failed | S2 1 % S4 5 % S6 2 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 22f4caead9a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 03517fd900d4 | screen_failed | S2 9 % S4 3 % S6 20 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 83fb7548967a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | b98fe0a6f7f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 204539ba4197 | screen_failed | S2 12 % S4 20 % S6 28 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | f517732c3b7d | evaluated | S2 83 % S4 293 % S6 167 % | c0159 | 0/6 | 0.23 | underpower / ripple |
| 28 | 3 | ga-084 | new_topology | 2cbeed28f737 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 0d78a0e2b880 | screen_failed | S2 -60 % S4 -238 % S6 -132 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 80ffe77d3831 | evaluated | S2 108 % S4 411 % S6 225 % | c0168 | 0/6 | -16.77 | pinned |
| 29 | 3 | ga-087 | new_topology | 6746d19ee09c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 3ede0a0883b0 | evaluated | S2 72 % S4 128 % S6 138 % | c0177 | 0/6 | -11.62 | pinned / underpower |
| 30 | 2 | ga-089 | new_topology | 0aa88672a67f | evaluated | S2 84 % S4 219 % S6 167 % | c0178 | 0/6 | 9.09 | underpower / overvoltage / ripple |
| 30 | 3 | ga-090 | new_topology | 2eef78df3b8a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 2c3fb1ac4da6 | screen_failed |  | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 6c5d01ceee0d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 876cf08f1431 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 85dec01ad4fe | screen_failed | S2 -122776 % S4 -818535 % S6 -270107 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | bdbd1e2e1f1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 39124d3abfa3 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | b5364f7d9a65 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 31eafbe4917d | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 6dffe331a9b1 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 12f9e9916d5c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 664b8de2c792 | screen_failed | S2 -37 % S4 -239 % S6 -79 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 43e40f17879f | evaluated | S2 79 % S4 183 % S6 151 % | c0211 | 0/6 | -12.86 | underpower / slow_start / not_settled / ripple |
| 35 | 1 | ga-103 | new_topology | 7716f0bfc176 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 98255ec8d370 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 68160adf96c3 | evaluated | S2 87 % S4 252 % S6 177 % | c0220 | 0/6 | -15.79 | underpower / ripple |
| 36 | 1 | ga-106 | new_topology | bfb2136b1e7c | screen_failed | S2 -14 % S4 -3 % S6 -29 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 9e13cf8f8c98 | evaluated | S2 94 % S4 332 % S6 197 % | c0229 | 0/6 | 1.87 | pinned / underpower |
| 36 | 3 | ga-108 | new_topology | 5619fc12b160 | evaluated | S2 99 % S4 354 % S6 209 % | c0230 | 0/6 | -2.79 | pinned / underpower |
| 37 | 1 | ga-109 | new_topology | 481dfc0ca681 | evaluated | S2 75 % S4 156 % S6 138 % | c0239 | 0/6 | 9.89 | underpower / ripple |
| 37 | 2 | ga-110 | new_topology | 927cfb6c8f67 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | c5eb636e5421 | screen_failed | S2 -97 % S4 -308 % S6 -202 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 95d2b2706830 | evaluated | S2 110 % S4 422 % S6 235 % | c0248 | 0/6 | 9.03 | underpower / overvoltage / ripple |
| 38 | 2 | ga-113 | new_topology | be58814014dc | evaluated | S2 75 % S4 155 % S6 136 % | c0249 | 0/6 | 7.98 | underpower / overvoltage / ripple |
| 38 | 3 | ga-114 | new_topology | 3f357748bcbe | screen_failed | S2 33 % S4 59 % S6 77 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 2e40805057ca | evaluated | S2 79 % S4 182 % S6 151 % | c0258 | 0/6 | -15.27 | underpower / ripple |
| 39 | 2 | ga-116 | new_topology | 5c87b52ac5a9 | evaluated | S2 84 % S4 212 % S6 159 % | c0259 | 0/6 | 9.21 | underpower / overvoltage / ripple |
| 39 | 3 | ga-117 | new_topology | e0013df6db52 | evaluated | S2 85 % S4 222 % S6 168 % | c0260 | 0/6 | -12.05 | underpower / overvoltage / not_settled / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-022 | 48 | -13.67 | 21.32 | c0018 | 1/6 |
| c0050 | ga-044 | 48 | -12.95 | 15.77 | c0098 | 0/6 |
| c0092 | ga-059 | 48 | -0.14 | 15.34 | c0146 | 0/6 |
| c0118 | ga-069 | 8 | -12.73 | -6.59 | c0154 | 0/6 |
| c0159 | ga-083 | 24 | 0.23 | 6.81 | c0171 | 0/6 |
| c0178 | ga-089 | 48 | 9.09 | 9.11 | c0200 | 0/6 |
| c0239 | ga-109 | 24 | 9.89 | 9.89 | c0267 | 0/6 |

269 designs evaluated on the search conditions, 20 distinct structures (excluding the reference).

## Selected design

**c0018**: ga-022 (origin size, topology 57c37d36c2d6)

```
R1 R n3 pzp 3.43e+04
C1 C pzp pzn 1.05e-10
C2 C out 0 6.53e-07
D1 D 0 pzp DZ33
D2 D pzn pzp DSCH
R2 R n1 pzn 1e+08
S1 S pzp n1 ctrl=G1
R3 R 0 pzn 227
D3 D n3 out DSCH
S2 S pzp n3 ctrl=G1
G1 SYNC ton=0.001s phase=-0.0144 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.32 | 2.37 | 83.1 | 0.135 | 16.3 | 32.2 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.6 | 1.66 | 117 | - | 17 | 33 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 3.11 | 3.12 | 19.7 | 0.0534 | 4.4 | 85.1 | ok | ok | ok | ok | ok |
| S4 | 2.35 | 2.38 | 60.1 | 0.265 | 5.53 | 9.36 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.47 | 2.52 | 80.7 | 0.167 | 13 | 25 | ok | ok | **FAIL** | **FAIL** | ok |
| S6 | 2.27 | 2.32 | 90.8 | 0.155 | 15.7 | 28.1 | ok | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.14 | 2.17 | 66.8 | 0.255 | 9.73 | 15.6 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.12 | 2.17 | 89.8 | 0.12 | 20.4 | 44.2 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.12 | 3.12 | 8.06 | 0.0539 | 0.971 | 109 | ok | ok | ok | ok | ok |
| H4 | 1.47 | 1.53 | 122 | - | 10.8 | 30.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0018: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 56 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.0831 | <= 0.02 | -3.15 |
| search | S2 | vout_min | 1.6 | >= 1.8 | -0.11 |
| search | S2 | ripple | 0.117 | <= 0.02 | -4.87 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | ripple | 0.0601 | <= 0.02 | -2.01 |
| search | S4 | startup | 0.265 | <= 0.15 | -0.77 |
| search | S4 | settled | 0.0331 | <= 0.01 | -2.31 |
| search | S5 | ripple | 0.0807 | <= 0.02 | -3.03 |
| search | S5 | startup | 0.167 | <= 0.15 | -0.11 |
| search | S6 | ripple | 0.0908 | <= 0.02 | -3.54 |
| search | S6 | startup | 0.155 | <= 0.15 | -0.03 |
| heldout | H1 | ripple | 0.0668 | <= 0.02 | -2.34 |
| heldout | H1 | startup | 0.255 | <= 0.15 | -0.70 |
| heldout | H1 | settled | 0.0119 | <= 0.01 | -0.19 |
| heldout | H2 | ripple | 0.0898 | <= 0.02 | -3.49 |
| heldout | H4 | vout_min | 1.47 | >= 1.8 | -0.19 |
| heldout | H4 | ripple | 0.122 | <= 0.02 | -5.10 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3340 s |
| model calls | 40 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3189 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22158 s |
| simulation wall time | 3337 s |
| screening simulations | 1407 |
| screening wall time | 1417 s |
| value sizing wall time | 1549 s |
| designs proposed / invalid / duplicate | 117 / 0 / 0 |
| structures / passed the screen | 117 / 20 |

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
