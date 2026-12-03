# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed5`. Stop reason: **sim_budget**. Selected design: **c0208** (sa-100).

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
| 1 | 1 | sa-001 | new_topology | 34fcd91db293 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | sa-003 | new_topology | 98d67c240a14 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 7b4e5d771fec | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | cc672863f6dd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6cbc6cb3c794 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | cd15ef466c5b | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | e31131dba6b5 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 5f842528fb87 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | d3718083aa93 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c76f4dc3ba6f | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 35fd26d59693 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 1800cb6eaa86 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 222492c3df8d | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 2f53844fe135 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | cae1f67115f7 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 28c253fd5c4b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | aa657215bd0b | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 916520e507e5 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 929afb07aa01 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | b8bfb8cb10f2 | screen_failed | S2 2 % S4 8 % S6 5 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 9adcb67ad111 | screen_failed | S2 1 % S4 5 % S6 5 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | a4064518daf8 | screen_failed | S2 3 % S4 12 % S6 7 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 26e60546a4bf | screen_failed | S2 2 % S4 8 % S6 5 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 4a61c15033a1 | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 908892bd1c37 | screen_failed | S2 3 % S4 12 % S6 7 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 80e6378c59d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 2b58a1b674bc | screen_failed | S2 1 % S4 5 % S6 3 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 65a8518fb0e7 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 2b8892d7d656 | screen_failed | S2 -0 % S4 -4 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 0415e83e87fd | screen_failed | S2 3 % S4 12 % S6 6 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 04654a58e189 | screen_failed | S2 3 % S4 12 % S6 7 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 3c5183cedaf7 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c23ead7f5530 | screen_failed | S2 5 % S4 18 % S6 13 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | f61890bf21e4 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 066a24a196a0 | screen_failed | S2 1 % S4 5 % S6 5 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 609e8053b5a7 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 858104fd77e5 | screen_failed | S2 -59 % S4 -398 % S6 -134 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | d67d38e14eaf | screen_failed | S2 5 % S4 20 % S6 14 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 68d8f40225ce | screen_failed | S2 7 % S4 26 % S6 12 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 65ec15db1d61 | screen_failed | S2 6 % S4 22 % S6 14 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 578b41b7e611 | screen_failed | S2 4 % S4 12 % S6 10 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | b4299045e28a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 4641a3d20f34 | screen_failed | S2 6 % S4 22 % S6 12 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 7e7ab3a07b53 | screen_failed | S2 -2 % S4 -20 % S6 1 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 1c30e26d1ace | screen_failed | S2 6 % S4 21 % S6 12 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 18f5fcf7ab80 | screen_failed | S2 -146953 % S4 -979687 % S6 -323297 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 8927756d7ab0 | screen_failed | S2 3 % S4 14 % S6 8 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 05fed7b851f4 | screen_failed | S2 5 % S4 21 % S6 12 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 7d56630c3418 | screen_failed | S2 3 % S4 12 % S6 7 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | d64483a145ce | screen_failed | S2 1 % S4 -10 % S6 1 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | d81d4c8c26e1 | screen_failed | S2 25 % S4 31 % S6 47 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | e654f7283979 | screen_failed | S2 3 % S4 14 % S6 6 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 53f1173d8fb2 | screen_failed | S2 3 % S4 12 % S6 7 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 822f4662f04b | evaluated | S2 115 % S4 415 % S6 253 % | c0001 | 0/6 | -1.97 | underpower / ripple |
| 19 | 2 | sa-056 | new_topology | be97950a9832 | screen_failed | S2 -256 % S4 -1705 % S6 -563 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 56c8ee976daf | screen_failed | S2 30 % S4 108 % S6 66 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 3dea456db994 | evaluated | S2 109 % S4 391 % S6 239 % | c0002 | 0/6 | -6.93 | underpower / ripple |
| 20 | 2 | sa-059 | new_topology | 85c739ab2288 | evaluated | S2 124 % S4 475 % S6 270 % | c0003 | 0/6 | -1.91 | underpower / ripple |
| 20 | 3 | sa-060 | new_topology | 9fb77d072012 | evaluated | S2 113 % S4 408 % S6 249 % | c0004 | 0/6 | 12.79 | underpower / ripple |
| 21 | 1 | sa-061 | new_topology | b3c23d03a967 | evaluated | S2 113 % S4 408 % S6 249 % | c0013 | 0/6 | 17.13 | underpower / ripple |
| 21 | 2 | sa-062 | new_topology | f52244aa825c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | d95ba3681cb7 | evaluated | S2 89 % S4 254 % S6 151 % | c0014 | 0/6 | 17.14 | underpower / ripple |
| 22 | 1 | sa-064 | new_topology | a3ddf75395b0 | evaluated | S2 89 % S4 254 % S6 151 % | c0023 | 0/6 | 17.14 | underpower / ripple |
| 22 | 2 | sa-065 | new_topology | 868f2d0949ec | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 10fce4c8a1db | evaluated | S2 91 % S4 258 % S6 152 % | c0024 | 0/6 | 17.18 | underpower / ripple |
| 23 | 1 | sa-067 | new_topology | 43c41e6c024d | evaluated | S2 89 % S4 254 % S6 151 % | c0033 | 0/6 | 17.13 | underpower / ripple |
| 23 | 2 | sa-068 | new_topology | f4d0a7c8850a | evaluated | S2 95 % S4 290 % S6 153 % | c0034 | 0/6 | 17.21 | underpower / ripple |
| 23 | 3 | sa-069 | new_topology | 03bd88310156 | evaluated | S2 90 % S4 256 % S6 151 % | c0035 | 0/6 | 10.50 | underpower / ripple |
| 24 | 1 | sa-070 | new_topology | 2d1a9945fa40 | evaluated | S2 77 % S4 164 % S6 153 % | c0044 | 0/6 | 12.78 | underpower / ripple |
| 24 | 2 | sa-071 | new_topology | 6ed763a447d2 | evaluated | S2 96 % S4 291 % S6 153 % | c0045 | 0/6 | -12.49 | underpower / slow_start / not_settled / ripple |
| 24 | 3 | sa-072 | new_topology | a23b74457c94 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 79406592cde5 | evaluated | S2 96 % S4 292 % S6 153 % | c0054 | 0/6 | 17.19 | underpower / ripple |
| 25 | 2 | sa-074 | new_topology | 6ea5713b9ca6 | evaluated | S2 96 % S4 292 % S6 153 % | c0055 | 0/6 | 15.14 | underpower / overvoltage / ripple |
| 25 | 3 | sa-075 | new_topology | 1a54d4cc4afd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | b3641a5fdb65 | evaluated | S2 95 % S4 289 % S6 153 % | c0064 | 0/6 | 17.12 | underpower / ripple |
| 26 | 2 | sa-077 | new_topology | df81e2717eaa | evaluated | S2 96 % S4 292 % S6 153 % | c0065 | 0/6 | 17.24 | underpower / ripple |
| 26 | 3 | sa-078 | new_topology | 30f7d0bf379f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 7f3968592b21 | evaluated | S2 95 % S4 290 % S6 151 % | c0074 | 0/6 | 17.15 | underpower / ripple |
| 27 | 2 | sa-080 | new_topology | 727b785b4b2c | evaluated | S2 95 % S4 290 % S6 153 % | c0075 | 0/6 | 17.21 | underpower / ripple |
| 27 | 3 | sa-081 | new_topology | 39221546941f | evaluated | S2 90 % S4 254 % S6 134 % | c0076 | 0/6 | 4.46 | underpower / ripple |
| 28 | 1 | sa-082 | new_topology | f095e482b024 | evaluated | S2 95 % S4 290 % S6 152 % | c0085 | 0/6 | -11.21 | underpower / not_settled / ripple |
| 28 | 2 | sa-083 | new_topology | eda01abf232c | evaluated | S2 95 % S4 289 % S6 153 % | c0086 | 0/6 | 12.86 | underpower / ripple |
| 28 | 3 | sa-084 | new_topology | 81d657573ba2 | evaluated | S2 99 % S4 315 % S6 152 % | c0087 | 0/6 | 13.41 | underpower / overvoltage / not_settled / ripple |
| 29 | 1 | sa-085 | new_topology | 8f72b3614f8d | evaluated | S2 77 % S4 163 % S6 153 % | c0096 | 0/6 | 12.89 | underpower / ripple |
| 29 | 2 | sa-086 | new_topology | 1fb92675d5ef | evaluated | S2 95 % S4 288 % S6 152 % | c0097 | 0/6 | 15.10 | underpower / overvoltage / ripple |
| 29 | 3 | sa-087 | new_topology | 50ca7f7aabf6 | evaluated | S2 86 % S4 225 % S6 144 % | c0098 | 0/6 | 16.09 | underpower / ripple |
| 30 | 1 | sa-088 | new_topology | 16ca272ecccb | evaluated | S2 96 % S4 292 % S6 153 % | c0107 | 0/6 | 12.73 | underpower / ripple |
| 30 | 2 | sa-089 | new_topology | 4cfd607ec208 | evaluated | S2 95 % S4 291 % S6 153 % | c0108 | 0/6 | 14.98 | underpower / ripple |
| 30 | 3 | sa-090 | new_topology | 334460fdc9cf | evaluated | S2 94 % S4 287 % S6 152 % | c0109 | 0/6 | 17.14 | underpower / ripple |
| 31 | 1 | sa-091 | new_topology | 636a0cb925df | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 028dea1d396b | evaluated | S2 116 % S4 429 % S6 252 % | c0118 | 0/6 | 17.23 | underpower / ripple |
| 31 | 3 | sa-093 | new_topology | 102f094970d0 | evaluated | S2 96 % S4 294 % S6 153 % | c0119 | 0/6 | 15.76 | underpower / overvoltage / ripple |
| 32 | 1 | sa-094 | new_topology | 813f83e327b5 | evaluated | S2 116 % S4 427 % S6 251 % | c0128 | 0/6 | 5.50 | underpower / ripple |
| 32 | 2 | sa-095 | new_topology | 7507eabfd52e | evaluated | S2 77 % S4 371 % S6 108 % | c0129 | 0/6 | -4.27 | pinned / underpower |
| 32 | 3 | sa-096 | new_topology | 85a7f8200826 | evaluated | S2 116 % S4 426 % S6 258 % | c0130 | 0/6 | 4.40 | underpower / ripple |
| 33 | 1 | sa-097 | new_topology | 9dedb4d5caaa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | c62034ca3b03 | evaluated | S2 82 % S4 199 % S6 169 % | c0139 | 0/6 | 17.16 | underpower / ripple |
| 33 | 3 | sa-099 | new_topology | e9e9f25e93d5 | evaluated | S2 114 % S4 422 % S6 247 % | c0140 | 0/6 | 17.18 | underpower / ripple |
| 34 | 1 | sa-100 | new_topology | 552fe6169bbf | evaluated | S2 110 % S4 389 % S6 234 % | c0149 | 0/6 | 17.27 | underpower / ripple |
| 34 | 2 | sa-101 | new_topology | 6ff5d8c7da69 | evaluated | S2 115 % S4 423 % S6 248 % | c0150 | 0/6 | -13.41 | underpower / slow_start / not_settled / ripple |
| 34 | 3 | sa-102 | new_topology | 00462fd7074d | evaluated | S2 114 % S4 422 % S6 247 % | c0151 | 0/6 | 10.82 | underpower / ripple |
| 35 | 1 | sa-103 | new_topology | 319f3056a3bd | evaluated | S2 80 % S4 193 % S6 152 % | c0160 | 0/6 | -9.70 | underpower / slow_start / ripple |
| 35 | 2 | sa-104 | new_topology | 121a00697cff | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 85e1e59d8802 | evaluated | S2 111 % S4 392 % S6 236 % | c0161 | 0/6 | 12.04 | underpower / ripple |
| 36 | 1 | sa-106 | new_topology | 0900a125692d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | bfc4d9eea1c5 | evaluated | S2 89 % S4 253 % S6 151 % | c0170 | 0/6 | 17.13 | underpower / ripple |
| 36 | 3 | sa-108 | new_topology | 1085d382f6ca | evaluated | S2 110 % S4 391 % S6 236 % | c0171 | 0/6 | 11.99 | underpower / ripple |
| 37 | 1 | sa-109 | new_topology | 38d9dd8708e8 | evaluated | S2 111 % S4 393 % S6 236 % | c0180 | 0/6 | 17.08 | underpower / ripple |
| 37 | 2 | sa-110 | new_topology | 4cbcd8b8b096 | evaluated | S2 113 % S4 405 % S6 247 % | c0181 | 0/6 | 17.10 | underpower / ripple |
| 37 | 3 | sa-111 | new_topology | 4fd98618c5f9 | evaluated | S2 95 % S4 290 % S6 168 % | c0182 | 0/6 | 17.20 | underpower / ripple |
| 38 | 1 | sa-112 | new_topology | 20092f8b39e9 | evaluated | S2 112 % S4 402 % S6 245 % | c0191 | 0/6 | 3.31 | underpower / not_settled / ripple |
| 38 | 2 | sa-113 | new_topology | 8e4cd11c95fd | screen_failed | S2 -44 % S4 -29 % S6 -84 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | b88396520ffc | evaluated | S2 107 % S4 376 % S6 228 % | c0192 | 0/6 | 17.18 | underpower / ripple |
| 39 | 1 | sa-115 | new_topology | 42306fb80f8c | evaluated | S2 111 % S4 392 % S6 236 % | c0201 | 0/6 | 17.14 | underpower / ripple |
| 39 | 2 | sa-116 | new_topology | a66a71fa527a | evaluated | S2 111 % S4 393 % S6 237 % | c0202 | 0/6 | 17.20 | underpower / ripple |
| 39 | 3 | sa-117 | new_topology | 80ddb8b4f20b | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | edc5c80e9ee4 | evaluated | S2 86 % S4 222 % S6 171 % | c0211 | 0/6 | 16.10 | underpower / overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | 143e14298898 | evaluated | S2 109 % S4 387 % S6 233 % | c0212 | 0/6 | 17.18 | underpower / ripple |
| 40 | 3 | sa-120 | new_topology | a2443af4b52d | evaluated | S2 111 % S4 394 % S6 237 % | c0213 | 0/6 | 17.19 | underpower / ripple |
| 41 | 1 | sa-121 | new_topology | b6253c57ab4a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | d57f47482380 | evaluated | S2 111 % S4 394 % S6 237 % | c0222 | 0/6 | 14.91 | underpower / ripple |
| 41 | 3 | sa-123 | new_topology | 603a4ae832e1 | evaluated | S2 111 % S4 394 % S6 237 % | c0223 | 0/6 | 17.18 | underpower / ripple |
| 42 | 1 | sa-124 | new_topology | 2612e8cc5c0e | evaluated | S2 109 % S4 387 % S6 233 % | c0232 | 0/6 | 12.15 | underpower / ripple |
| 42 | 2 | sa-125 | new_topology | f045262ee484 | evaluated | S2 109 % S4 387 % S6 233 % | c0233 | 0/6 | -15.53 | underpower / ripple |
| 42 | 3 | sa-126 | new_topology | 7812feedd405 | evaluated | S2 119 % S4 449 % S6 251 % | c0234 | 0/6 | 15.14 | underpower / overvoltage / ripple |
| 43 | 1 | sa-127 | new_topology | 9a0521a91d2f | evaluated | S2 111 % S4 393 % S6 237 % | c0243 | 0/6 | 17.13 | underpower / ripple |
| 43 | 2 | sa-128 | new_topology | aa5cc8c72e71 | evaluated | S2 98 % S4 315 % S6 211 % | c0244 | 0/6 | 10.43 | underpower / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0004 | sa-060 | 8 | 12.79 | 13.89 | c0007 | 0/6 |
| c0014 | sa-063 | 16 | 17.14 | 17.20 | c0031 | 0/6 |
| c0034 | sa-068 | 48 | 17.21 | 17.23 | c0143 | 0/6 |
| c0065 | sa-077 | 48 | 17.24 | 17.24 | c0124 | 0/6 |
| c0149 | sa-100 | 48 | 17.27 | 22.04 | c0208 | 1/6 |
| c0118 | sa-092 | 16 | 17.23 | 17.29 | c0238 | 0/6 |

245 designs evaluated on the search conditions, 60 distinct structures (excluding the reference).

## Selected design

**c0208**: sa-100 (origin size, topology 552fe6169bbf)

```
L1 L pzp n4 0.000785
C1 C pzn out 3.86e-06
L2 L out n1 0.00994
C2 C 0 n3 3.72e-06
D1 D 0 pzp DSI
C3 C n3 n5 6.69e-07
C4 C n3 n2 2.64e-09
L3 L n2 out 1e-05
D2 D n4 n2 DSI
C5 C n1 out 1.79e-10
D3 D pzp pzn DZ33
L4 L n5 n1 5.07e-05
D4 D n5 n1 DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.55 | 2.6 | 102 | 0.128 | 19.8 | 26.8 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.54 | 1.6 | 124 | - | 15.8 | 24.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 3.42 | 3.42 | 19.3 | 0.0388 | 5.3 | 90.9 | ok | ok | ok | ok | ok |
| S4 | 2.25 | 2.27 | 46.4 | 0.259 | 5.05 | 7.28 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.73 | 2.78 | 105 | 0.148 | 15.9 | 21.3 | ok | ok | **FAIL** | ok | **FAIL** |
| S6 | 2.37 | 2.42 | 95 | 0.138 | 17.1 | 22.4 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.04 | 2.07 | 62.1 | 0.259 | 8.9 | 12.7 | ok | ok | **FAIL** | **FAIL** | ok |
| H2 | 2.43 | 2.48 | 116 | 0.107 | 26.8 | 36.9 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.33 | 3.34 | 7.92 | 0.0368 | 1.11 | 118 | ok | ok | ok | ok | ok |
| H4 | 1.97 | 2.03 | 122 | 0.169 | 19.4 | 25.7 | ok | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0208: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 75 % |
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
| search | S1 | ripple | 0.102 | <= 0.02 | -4.11 |
| search | S2 | vout_min | 1.54 | >= 1.8 | -0.14 |
| search | S2 | ripple | 0.124 | <= 0.02 | -5.22 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | ripple | 0.0464 | <= 0.02 | -1.32 |
| search | S4 | startup | 0.259 | <= 0.15 | -0.73 |
| search | S4 | settled | 0.0211 | <= 0.01 | -1.11 |
| search | S5 | ripple | 0.105 | <= 0.02 | -4.23 |
| search | S5 | settled | 0.0141 | <= 0.01 | -0.41 |
| search | S6 | ripple | 0.095 | <= 0.02 | -3.75 |
| heldout | H1 | ripple | 0.0621 | <= 0.02 | -2.10 |
| heldout | H1 | startup | 0.259 | <= 0.15 | -0.73 |
| heldout | H2 | ripple | 0.116 | <= 0.02 | -4.78 |
| heldout | H4 | ripple | 0.122 | <= 0.02 | -5.11 |
| heldout | H4 | startup | 0.169 | <= 0.15 | -0.13 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2838 s |
| model calls | 43 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18759 s |
| simulation wall time | 2835 s |
| screening simulations | 1539 |
| screening wall time | 894 s |
| value sizing wall time | 1212 s |
| designs proposed / invalid / duplicate | 128 / 0 / 0 |
| structures / passed the screen | 128 / 60 |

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
