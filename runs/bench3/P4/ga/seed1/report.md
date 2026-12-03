# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed1`. Stop reason: **sim_budget**. Selected design: **c0079** (ga-021).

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
| 1 | 1 | ga-001 | new_topology | 36d6b731633b | screen_failed | S2 -664927 % S4 -977833 % S6 -195567 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -22 % S4 -32 % S6 -6 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 4567f2867b9e | screen_failed | S2 -651870 % S4 -958632 % S6 -191726 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -687 % S4 -1044 % S6 -400 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -425587 % S4 -625863 % S6 -141994 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 98974729c58a | screen_failed | S2 -91 % S4 -134 % S6 -27 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 628c13f000d7 | screen_failed | S2 -399124 % S4 -586949 % S6 -127237 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -93145 % S4 -136980 % S6 -29899 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | f26ff7d62e5d | evaluated | S2 97 % S4 100 % S6 65 % | c0001 | 0/6 | 9.44 | underpower / overvoltage / slow_start / ripple |
| 4 | 3 | ga-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0e5cb6980898 | screen_failed | S2 -18 % S4 -27 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 1ec01c6727dd | screen_failed | S2 -321943 % S4 -473446 % S6 -100564 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | a2a746ce23a4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 66e3d9bf4d4e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 8547507643cd | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | e3324a88ac45 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | a9c5b32f5cf1 | screen_failed | S2 -17 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 4de7f519b671 | screen_failed | S2 -1 % S4 -0 % S6 2 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 1c2a9dec03e7 | evaluated | S2 152 % S4 180 % S6 97 % | c0026 | 0/6 | 6.32 | underpower / overvoltage / slow_start / not_settled / ripple |
| 8 | 1 | ga-022 | new_topology | 24cdea1d9325 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 825c86a7c5ba | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 1d8c68c25490 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 418b5baf3979 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | c7d84594e54c | screen_failed | S2 -649657 % S4 -955377 % S6 -191075 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 6029a9eb5603 | screen_failed | S2 -17 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 56c34397f54a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | cdc01032c5d3 | screen_failed | S2 -572 % S4 -841 % S6 -358 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 2795630be2b5 | screen_failed | S2 -95 % S4 -140 % S6 -28 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 6a8d6090acc9 | evaluated | S2 112 % S4 122 % S6 73 % | c0059 | 0/6 | 12.37 | underpower / overvoltage / ripple |
| 11 | 2 | ga-032 | new_topology | d68865ede565 | screen_failed | S2 -363372 % S4 -534370 % S6 -115878 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | fc3849d26aa5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | f848df1980c3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 80406db17d04 | screen_failed | S2 -70 % S4 -102 % S6 -22 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 1ea80e08e576 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 7ec8e5e3e418 | screen_failed | S2 -100 % S4 -179 % S6 -55 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | ebeb504f67dc | screen_failed | S2 -112 % S4 -165 % S6 -60 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 75ed1fe06ddd | screen_failed | S2 -65 % S4 -95 % S6 -19 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 6be10ab3ab37 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | c6d4ef6516c0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 4a63d5781ce2 | evaluated | S2 146 % S4 170 % S6 95 % | c0084 | 0/6 | 17.45 | underpower / overvoltage / ripple |
| 15 | 1 | ga-043 | new_topology | a5c99dd76be7 | evaluated | S2 166 % S4 200 % S6 107 % | c0093 | 0/6 | 10.54 | overvoltage / not_settled / ripple |
| 15 | 2 | ga-044 | new_topology | 4aa124f2e906 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | ff2a9ada33c2 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | dedafcf32a52 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 835c744d028d | evaluated | S2 114 % S4 124 % S6 74 % | c0102 | 0/6 | 14.41 | underpower / overvoltage / ripple |
| 16 | 3 | ga-048 | new_topology | 6c4c7cf71ed4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | de76ea003655 | screen_failed | S2 -17 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | e407b8fe2308 | screen_failed | S2 -18 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 3b0405876252 | evaluated | S2 140 % S4 162 % S6 90 % | c0111 | 0/6 | 16.66 | underpower / overvoltage / not_settled / ripple |
| 18 | 1 | ga-052 | new_topology | cd16ccb8064a | evaluated | S2 138 % S4 159 % S6 89 % | c0120 | 0/6 | 7.79 | underpower / overvoltage / slow_start / not_settled / ripple |
| 18 | 2 | ga-053 | new_topology | d0bb5a56f310 | screen_failed | S2 -17 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | cd0d27f50704 | screen_failed | S2 -17 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 3c7bb7eec12b | evaluated | S2 133 % S4 152 % S6 85 % | c0129 | 0/6 | 17.42 | underpower / overvoltage / ripple |
| 19 | 2 | ga-056 | new_topology | 658472fd58c9 | screen_failed | S2 -666051 % S4 -979487 % S6 -195896 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 369b90a3dda0 | screen_failed | S2 -103 % S4 -151 % S6 -59 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | e99f3cf8386c | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | cbcc2c39517b | evaluated | S2 112 % S4 122 % S6 73 % | c0138 | 0/6 | 12.37 | underpower / overvoltage / ripple |
| 20 | 3 | ga-060 | new_topology | 38f5acccef23 | screen_failed | S2 -5 % S4 -40 % S6 3 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 02c6fd75b323 | evaluated | S2 126 % S4 142 % S6 84 % | c0147 | 0/6 | -2.18 | underpower / overvoltage / slow_start / not_settled / ripple |
| 21 | 2 | ga-062 | new_topology | 6fb8932e05c9 | evaluated | S2 122 % S4 136 % S6 81 % | c0148 | 0/6 | 10.20 | underpower / overvoltage / not_settled / ripple |
| 21 | 3 | ga-063 | new_topology | 891090329ff5 | screen_failed | S2 69 % S4 60 % S6 49 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 6d5bc0018865 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | f5faf340836f | evaluated | S2 99 % S4 103 % S6 63 % | c0157 | 0/6 | -1.79 | underpower / overvoltage / slow_start / not_settled / ripple |
| 22 | 3 | ga-066 | new_topology | ae7da1023510 | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 6fc8bc321ce6 | screen_failed | S2 -291 % S4 -444 % S6 -171 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 517d0cb6c573 | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 04c008f5d5e4 | screen_failed | S2 -413467 % S4 -608041 % S6 -131788 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 4704160f2bed | screen_failed | S2 -618 % S4 -914 % S6 -360 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 173a268351b1 | evaluated | S2 112 % S4 122 % S6 73 % | c0174 | 0/6 | 12.37 | underpower / overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | e362246e294c | evaluated | S2 164 % S4 202 % S6 87 % | c0175 | 0/6 | 3.66 | underpower / overvoltage / slow_start / not_settled / ripple |
| 25 | 1 | ga-073 | new_topology | f0cdf0ef0d60 | screen_failed | S2 -24 % S4 -35 % S6 -7 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 5312c2cb1c14 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 58d41a3a0d9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 6abfd7f98c49 | screen_failed | S2 -642869 % S4 -945396 % S6 -189079 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 823da5dc84ac | screen_failed | S2 -19 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | b9b3ff7a65ad | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 37a31f48c185 | screen_failed | S2 -17 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | ad800cc8110b | screen_failed | S2 -237 % S4 -348 % S6 -141 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | c2fed81b2f30 | screen_failed | S2 -364592 % S4 -536177 % S6 -107207 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 59f9aa8c9a04 | screen_failed | S2 -399154 % S4 -586991 % S6 -127243 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | a479b7e66394 | evaluated | S2 112 % S4 122 % S6 73 % | c0208 | 0/6 | 12.37 | underpower / overvoltage / ripple |
| 28 | 3 | ga-084 | new_topology | 6ecea3a5d3de | screen_failed | S2 -121805 % S4 -179158 % S6 -35778 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 66e5595230e7 | evaluated | S2 150 % S4 176 % S6 97 % | c0217 | 0/6 | 9.64 | underpower / overvoltage / not_settled / ripple |
| 29 | 2 | ga-086 | new_topology | 8aff87f3b633 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | ff651a12a41b | screen_failed | S2 -28 % S4 -99 % S6 20 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 3a126bfe7667 | screen_failed | S2 -22 % S4 -33 % S6 -14 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 7ada11c227a6 | evaluated | S2 180 % S4 252 % S6 113 % | c0226 | 0/6 | -1.11 | underpower / overvoltage / ripple |
| 30 | 3 | ga-090 | new_topology | 723eab0bb348 | evaluated | S2 108 % S4 116 % S6 68 % | c0227 | 0/6 | 0.06 | underpower / overvoltage / not_settled / ripple |
| 31 | 1 | ga-091 | new_topology | 6fee59d842c2 | evaluated | S2 135 % S4 155 % S6 88 % | c0236 | 0/6 | 15.39 | underpower / overvoltage / ripple |
| 31 | 2 | ga-092 | new_topology | 61fafc4d973f | evaluated | S2 154 % S4 182 % S6 99 % | c0237 | 0/6 | 12.76 | underpower / overvoltage / not_settled / ripple |
| 31 | 3 | ga-093 | new_topology | 530565e5e8f0 | screen_failed | S2 -2613 % S4 -3881 % S6 -748 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | d836c878d26e | screen_failed | S2 -19 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | e938466e6c32 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | f7a7c4530870 | screen_failed | S2 -319 % S4 -477 % S6 -181 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | b4aef5d13751 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | ca87dfbc79c7 | screen_failed | S2 43 % S4 79 % S6 32 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | ee9bcfd5954a | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 1f3420f62d20 | evaluated | S2 102 % S4 88 % S6 69 % | c0262 | 0/6 | -0.86 | underpower / overvoltage / ripple |
| 34 | 2 | ga-101 | new_topology | 0b9c2eabfa6a | evaluated | S2 114 % S4 124 % S6 71 % | c0263 | 0/6 | 12.36 | underpower / overvoltage / ripple |
| 34 | 3 | ga-102 | new_topology | 79d446dd08c7 | screen_failed | S2 -20 % S4 -30 % S6 -53 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | c762117cff81 | evaluated | S2 117 % S4 121 % S6 75 % | c0272 | 0/6 | -3.06 | overvoltage / ripple / underpower |
| 35 | 2 | ga-104 | new_topology | bb5107f196b2 | screen_failed | S2 -598856 % S4 -880671 % S6 -176135 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | d2513609a53a | evaluated | S2 96 % S4 70 % S6 66 % | c0273 | 0/6 | 0.28 | underpower / overvoltage / not_settled / ripple |
| 36 | 1 | ga-106 | new_topology | d866e2242f51 | evaluated | S2 145 % S4 168 % S6 94 % | c0282 | 0/6 | 12.77 | underpower / ripple |
| 36 | 2 | ga-107 | new_topology | e9bcfc24f1fd | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 48179f3055e0 | screen_failed | S2 84 % S4 39 % S6 51 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-011 | 48 | 9.44 | 18.54 | c0047 | 0/6 |
| c0026 | ga-021 | 48 | 6.32 | 18.60 | c0079 | 0/6 |
| c0084 | ga-042 | 48 | 17.45 | 18.49 | c0134 | 0/6 |
| c0129 | ga-055 | 48 | 17.42 | 18.49 | c0207 | 0/6 |
| c0111 | ga-051 | 48 | 16.66 | 18.56 | c0258 | 0/6 |
| c0236 | ga-091 | 24 | 15.39 | 18.49 | c0289 | 0/6 |

291 designs evaluated on the search conditions, 26 distinct structures (excluding the reference).

## Selected design

**c0079**: ga-021 (origin size, topology 1c2a9dec03e7)

```
D1 D pzp 0 DSI
D2 D 0 pzp DZ33
C1 C pzp pzn 3.28e-09
D3 D pzp pzn DSI
C2 C out pzp 3.43e-07
S1 S pzn out ctrl=G1
R1 R pzp 0 2.66
D4 D pzp out DSI
D5 D 0 pzp DZ33
G1 SYNC ton=8.17e-06s phase=0.0107 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.41 | 2.52 | 228 | 0.0801 | 17.6 | 34.2 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.36 | 2.47 | 237 | 0.18 | 8.16 | 17.4 | ok | ok | **FAIL** | ok | ok |
| S3 | 6.8 | 6.82 | 29.7 | 0.0301 | 9.84 | 15.6 | ok | **FAIL** | ok | ok | ok |
| S4 | 2.4 | 2.49 | 176 | 0.18 | 5.78 | 11.1 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.02 | 2.13 | 204 | 0.0501 | 27.3 | 50.2 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.82 | 1.96 | 285 | 0.12 | 16.5 | 39.5 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.32 | 2.43 | 212 | 0.12 | 11.5 | 24.2 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.7 | 2.82 | 248 | 0.0467 | 33.1 | 65.6 | ok | ok | **FAIL** | ok | ok |
| H3 | 8.35 | 8.36 | 21.2 | 0.0251 | 6.96 | 13.6 | ok | **FAIL** | ok | ok | ok |
| H4 | 2.01 | 2.13 | 236 | 0.167 | 8.62 | 18 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0079: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.228 | <= 0.05 | -3.55 |
| search | S2 | ripple | 0.237 | <= 0.05 | -3.73 |
| search | S3 | vout_max | 6.82 | <= 3.6 | -0.89 |
| search | S4 | ripple | 0.176 | <= 0.05 | -2.53 |
| search | S5 | ripple | 0.204 | <= 0.05 | -3.09 |
| search | S6 | ripple | 0.285 | <= 0.05 | -4.70 |
| heldout | H1 | ripple | 0.212 | <= 0.05 | -3.24 |
| heldout | H2 | ripple | 0.248 | <= 0.05 | -3.97 |
| heldout | H3 | vout_max | 8.36 | <= 3.6 | -1.32 |
| heldout | H4 | ripple | 0.236 | <= 0.05 | -3.73 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3145 s |
| model calls | 37 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3213 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22115 s |
| simulation wall time | 3143 s |
| screening simulations | 1299 |
| screening wall time | 885 s |
| value sizing wall time | 1810 s |
| designs proposed / invalid / duplicate | 108 / 0 / 0 |
| structures / passed the screen | 108 / 26 |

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
