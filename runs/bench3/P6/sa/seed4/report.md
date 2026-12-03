# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed4`. Stop reason: **time_budget**. Selected design: **c0136** (sa-052).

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
| 1 | 1 | sa-001 | new_topology | 6a981fb6cee4 | screen_failed | S2 4 % S4 -49 % S6 -42 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 5f7b4158fd68 | screen_failed | S2 -309214 % S4 -1447384 % S6 -657902 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c4f74146b6a9 | screen_failed | S2 -294939 % S4 -1380575 % S6 -627532 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | c45df2061f1d | screen_failed | S2 -17 % S4 -84 % S6 -68 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9e30dc3e72d3 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 41d4d6feebeb | screen_failed | S2 -382616 % S4 -1790977 % S6 -830244 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 486d0a640ba2 | screen_failed | S2 -11 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 51a68e659448 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e14a8716b329 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 6cd3615f6716 | evaluated | S2 150 % S4 147 % S6 260 % | c0001 | 0/6 | -3.57 | overvoltage / ripple |
| 4 | 2 | sa-011 | new_topology | 95fab28ea0cc | screen_failed | S2 -11 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 553dcee61405 | screen_failed | S2 -9 % S4 -46 % S6 -52 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | ce59684d2c0d | screen_failed | S2 -11 % S4 -50 % S6 -27 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 0041f26e79c9 | evaluated | S2 172 % S4 249 % S6 308 % | c0002 | 0/6 | -5.24 | overvoltage / ripple |
| 5 | 3 | sa-015 | new_topology | ff8cff68592d | screen_failed | S2 -13 % S4 -59 % S6 -30 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | d8fbc3760db1 | screen_failed | S2 -13 % S4 -57 % S6 -29 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 70d9473cd658 | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 280a4af86011 | screen_failed | S2 108 % S4 -19 % S6 175 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 55d0c4203562 | screen_failed | S2 -11 % S4 -51 % S6 -27 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | a522f92fb8a2 | screen_failed | S2 114 % S4 21 % S6 191 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | a414474bf3f7 | screen_failed | S2 37 % S4 -44 % S6 37 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 20b43eb9ac2c | screen_failed | S2 95 % S4 -38 % S6 150 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 5987fcddcac0 | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 5891be44d8bd | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | a7e785659daf | screen_failed | S2 -309142 % S4 -1447235 % S6 -657752 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | ef7d2a76a918 | screen_failed | S2 -78 % S4 -241 % S6 -143 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 77515ef120fb | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | ac7ebd7515a1 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | d07c6ee4fdb6 | screen_failed | S2 120 % S4 11 % S6 190 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | fb8b791cc73e | screen_failed | S2 80 % S4 -31 % S6 115 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | a0f530958759 | evaluated | S2 149 % S4 159 % S6 232 % | c0003 | 0/6 | -3.73 | underpower / overvoltage / ripple |
| 11 | 2 | sa-032 | new_topology | da3b78c9f5f7 | screen_failed | S2 112 % S4 -16 % S6 187 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 9b94912efdcd | screen_failed | S2 0 % S4 -18 % S6 -4 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | fb0664b79eee | evaluated | S2 153 % S4 167 % S6 235 % | c0004 | 0/6 | -1.89 | underpower / overvoltage / ripple |
| 12 | 2 | sa-035 | new_topology | 506aa80304b6 | evaluated | S2 175 % S4 269 % S6 302 % | c0005 | 0/6 | -0.12 | underpower / overvoltage / ripple |
| 12 | 3 | sa-036 | new_topology | 672ff74ed23c | screen_failed | S2 -5 % S4 -41 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 39d9fb3e99d2 | screen_failed | S2 -289 % S4 -1354 % S6 -645 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 4eb81178d556 | evaluated | S2 179 % S4 282 % S6 298 % | c0014 | 0/6 | 0.91 | underpower / overvoltage / ripple |
| 13 | 3 | sa-039 | new_topology | d7b9e4c59e9c | evaluated | S2 103 % S4 143 % S6 178 % | c0015 | 0/6 | -3.25 | sim_failed / underpower / overvoltage / ripple |
| 14 | 1 | sa-040 | new_topology | 978fb08d6f15 | evaluated | S2 163 % S4 227 % S6 261 % | c0024 | 0/6 | -0.98 | overvoltage / ripple |
| 14 | 2 | sa-041 | new_topology | d0fe0bbc7a05 | evaluated | S2 180 % S4 284 % S6 299 % | c0025 | 0/6 | 7.18 | underpower / overvoltage / not_settled / ripple |
| 14 | 3 | sa-042 | new_topology | 908f244d5298 | evaluated | S2 175 % S4 268 % S6 302 % | c0026 | 0/6 | 0.45 | underpower / overvoltage / ripple |
| 15 | 1 | sa-043 | new_topology | f490d3d6143e | evaluated | S2 176 % S4 270 % S6 305 % | c0035 | 0/6 | 9.94 | overvoltage / not_settled / ripple |
| 15 | 2 | sa-044 | new_topology | df43fc8fa3dc | screen_failed | S2 -70 % S4 -328 % S6 -203 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 62a8ce6173d4 | evaluated | S2 163 % S4 226 % S6 276 % | c0036 | 0/6 | 8.73 | overvoltage / not_settled / ripple |
| 16 | 1 | sa-046 | new_topology | 17253810602a | evaluated | S2 169 % S4 234 % S6 302 % | c0045 | 0/6 | 8.76 | overvoltage / not_settled / ripple |
| 16 | 2 | sa-047 | new_topology | d3103ce013f0 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | ce91f50d6511 | evaluated | S2 174 % S4 262 % S6 301 % | c0046 | 0/6 | 10.05 | overvoltage / not_settled / ripple |
| 17 | 1 | sa-049 | new_topology | a42e1b3a58d9 | evaluated | S2 213 % S4 328 % S6 403 % | c0055 | 0/6 | 6.13 | overvoltage / not_settled / ripple |
| 17 | 2 | sa-050 | new_topology | 07447f44b77b | evaluated | S2 177 % S4 273 % S6 306 % | c0056 | 0/6 | -1.66 | overvoltage / ripple |
| 17 | 3 | sa-051 | new_topology | 67d785e482fd | evaluated | S2 90 % S4 157 % S6 117 % | c0057 | 0/6 | 7.57 | underpower / not_settled / ripple |
| 18 | 1 | sa-052 | new_topology | 7843cdb8af0b | evaluated | S2 176 % S4 267 % S6 304 % | c0066 | 0/6 | 12.17 | overvoltage / not_settled / ripple |
| 18 | 2 | sa-053 | new_topology | 3391080f7213 | evaluated | S2 142 % S4 155 % S6 240 % | c0067 | 0/6 | 2.48 | underpower / overvoltage / ripple |
| 18 | 3 | sa-054 | new_topology | c40df83daf19 | evaluated | S2 163 % S4 225 % S6 275 % | c0068 | 0/6 | 8.89 | overvoltage / not_settled / ripple |
| 19 | 1 | sa-055 | new_topology | 7884d7bc2388 | evaluated | S2 171 % S4 251 % S6 294 % | c0077 | 0/6 | 7.21 | underpower / overvoltage / not_settled / ripple |
| 19 | 2 | sa-056 | new_topology | ca64a809065e | screen_failed | S2 -43 % S4 -756 % S6 -181 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 352beca46e02 | evaluated | S2 166 % S4 232 % S6 287 % | c0078 | 0/6 | 9.98 | overvoltage / not_settled / ripple |
| 20 | 1 | sa-058 | new_topology | 4edae65e9f1b | screen_failed | S2 -292 % S4 -839 % S6 -596 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | eb8eb834f5d8 | evaluated | S2 92 % S4 161 % S6 121 % | c0087 | 0/6 | 8.01 | underpower / ripple |
| 20 | 3 | sa-060 | new_topology | b947e6e63f0d | evaluated | S2 154 % S4 164 % S6 261 % | c0088 | 0/6 | 9.36 | underpower / ripple |
| 21 | 1 | sa-061 | new_topology | 2cf93ca432d1 | evaluated | S2 190 % S4 336 % S6 344 % | c0097 | 0/6 | 9.52 | overvoltage / not_settled / ripple |
| 21 | 2 | sa-062 | new_topology | 8774662c4907 | evaluated | S2 179 % S4 283 % S6 312 % | c0098 | 0/6 | 8.52 | overvoltage / not_settled / ripple |
| 21 | 3 | sa-063 | new_topology | 2d92921b595a | screen_failed | S2 -14 % S4 -66 % S6 -59 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | da64271d8936 | evaluated | S2 204 % S4 398 % S6 362 % | c0107 | 0/6 | 7.86 | overvoltage / not_settled / ripple |
| 22 | 2 | sa-065 | new_topology | f223f40c84e0 | evaluated | S2 178 % S4 277 % S6 309 % | c0108 | 0/6 | 8.55 | overvoltage / not_settled / ripple |
| 22 | 3 | sa-066 | new_topology | 2521544f098e | evaluated | S2 179 % S4 282 % S6 312 % | c0109 | 0/6 | 5.94 | underpower / overvoltage / not_settled / ripple |
| 23 | 1 | sa-067 | new_topology | ea513fbb2aef | evaluated | S2 174 % S4 261 % S6 301 % | c0118 | 0/6 | 9.71 | overvoltage / not_settled / ripple |
| 23 | 2 | sa-068 | new_topology | a147f69a824f | evaluated | S2 178 % S4 277 % S6 309 % | c0119 | 0/6 | -4.54 | sim_failed / overvoltage / not_settled / ripple |
| 23 | 3 | sa-069 | new_topology | 739722efeec6 | evaluated | S2 176 % S4 266 % S6 304 % | c0120 | 0/6 | 11.13 | overvoltage / not_settled / ripple |
| 24 | 1 | sa-070 | new_topology | dd53b7f373ed | evaluated | S2 165 % S4 262 % S6 290 % | c0129 | 0/6 | 12.30 | underpower / overvoltage / not_settled / ripple |
| 24 | 2 | sa-071 | new_topology | 7b4e307c4138 | screen_failed | S2 -11 % S4 -54 % S6 -54 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 634264bd409a | evaluated | S2 130 % S4 71 % S6 225 % | c0130 | 0/6 | 7.76 | underpower / overvoltage / ripple |
| 25 | 1 | sa-073 | new_topology | 4aff37a4ed05 | evaluated | S2 179 % S4 282 % S6 313 % | c0139 | 0/6 | -0.46 | sim_failed / underpower / overvoltage / ripple |
| 25 | 2 | sa-074 | new_topology | da20696f887e | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | a9a54ee067e4 | screen_failed | S2 -7181 % S4 -33648 % S6 -15618 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 7b8f433ffb71 | evaluated | S2 63 % S4 84 % S6 67 % | c0148 | 0/6 | 7.45 | underpower / ripple |
| 26 | 2 | sa-077 | new_topology | 864200f7fa22 | evaluated | S2 175 % S4 267 % S6 304 % | c0149 | 0/6 | 10.06 | overvoltage / not_settled / ripple |
| 26 | 3 | sa-078 | new_topology | c8a8560d61da | evaluated | S2 151 % S4 151 % S6 255 % | c0150 | 0/6 | 5.26 | underpower / overvoltage / ripple |
| 27 | 1 | sa-079 | new_topology | d04e96b7aedb | evaluated | S2 166 % S4 232 % S6 288 % | c0159 | 0/6 | 9.98 | overvoltage / not_settled / ripple |
| 27 | 2 | sa-080 | new_topology | ef53ca464765 | evaluated | S2 167 % S4 238 % S6 290 % | c0160 | 0/6 | -0.64 | sim_failed / underpower / overvoltage / ripple |
| 27 | 3 | sa-081 | new_topology | 3ea7c62899ca | screen_failed | S2 -9848 % S4 -46648 % S6 -21040 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 52990ccc480a | evaluated | S2 165 % S4 230 % S6 274 % | c0169 | 0/6 | 10.00 | overvoltage / not_settled / ripple |
| 28 | 2 | sa-083 | new_topology | 5edd120b880e | evaluated | S2 166 % S4 218 % S6 292 % | c0170 | 0/6 | 11.16 | underpower / overvoltage / not_settled / ripple |
| 28 | 3 | sa-084 | new_topology | 1485dbb82c35 | evaluated | S2 142 % S4 111 % S6 228 % | c0171 | 0/6 | 9.94 | underpower / overvoltage / not_settled / ripple |
| 29 | 1 | sa-085 | new_topology | d4793969c0ac | screen_failed | S2 -10 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | f62541dec8f4 | evaluated | S2 176 % S4 271 % S6 304 % | c0180 | 0/6 | -0.20 | underpower / overvoltage / ripple |
| 29 | 3 | sa-087 | new_topology | 47a91b37e306 | evaluated | S2 144 % S4 258 % S6 310 % | c0181 | 0/6 | 10.96 | underpower / ripple |
| 30 | 1 | sa-088 | new_topology | 9b548ef00936 | evaluated | S2 163 % S4 225 % S6 275 % | c0190 | 0/6 | 8.89 | overvoltage / not_settled / ripple |
| 30 | 2 | sa-089 | new_topology | 47b30fb349ac | evaluated | S2 86 % S4 123 % S6 107 % | c0191 | 0/6 | 1.17 | sim_failed / underpower / ripple |
| 30 | 3 | sa-090 | new_topology | 3a316fee8e07 | evaluated | S2 166 % S4 233 % S6 288 % | c0192 | 0/6 | 9.97 | overvoltage / not_settled / ripple |
| 31 | 1 | sa-091 | new_topology | 3aaa5b79ad9f | screen_failed | S2 -61 % S4 -836 % S6 -214 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 2838c257def5 | evaluated | S2 166 % S4 232 % S6 287 % | c0201 | 0/6 | 9.98 | overvoltage / not_settled / ripple |
| 31 | 3 | sa-093 | new_topology | a9a44c2226c0 | evaluated | S2 179 % S4 283 % S6 313 % | c0202 | 0/6 | 12.24 | overvoltage / not_settled / ripple |
| 32 | 1 | sa-094 | new_topology | 2d51283f17b7 | evaluated | S2 166 % S4 233 % S6 288 % | c0211 | 0/6 | 9.98 | overvoltage / not_settled / ripple |
| 32 | 2 | sa-095 | new_topology | f8acde5e0b19 | screen_failed | S2 -303 % S4 -880 % S6 -621 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 336c9213f8cd | evaluated | S2 52 % S4 65 % S6 51 % | c0212 | 0/6 | 7.51 | underpower / ripple |
| 33 | 1 | sa-097 | new_topology | d69113295514 | screen_failed | S2 -14 % S4 -66 % S6 -58 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | e64a475d22b2 | evaluated | S2 89 % S4 126 % S6 130 % | c0221 | 0/6 | 7.49 | underpower / ripple |
| 33 | 3 | sa-099 | new_topology | 82d0f7286ae5 | screen_failed | S4 228 % S6 286 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 580fd0e22bab | screen_failed | S2 47 % S4 51 % S6 29 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 2277be7f428c | screen_failed | S2 14 % S4 -7 % S6 9 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 95d521173776 | evaluated | S2 51 % S4 57 % S6 57 % | c0230 | 0/6 | 6.25 | underpower / overvoltage / ripple |
| 35 | 1 | sa-103 | new_topology | d944a7379f94 | screen_failed | S2 -11 % S4 -52 % S6 -23 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 38ec271a7456 | screen_failed | S2 49 % S4 53 % S6 59 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | b773a969317c | screen_failed | S2 48 % S4 52 % S6 51 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | cf47dd3ad35b | screen_failed | S2 48 % S4 52 % S6 51 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 0389ff633dee | screen_failed | S2 47 % S4 51 % S6 60 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 6ecfe110fe09 | screen_failed | S2 49 % S4 55 % S6 55 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0005 | sa-035 | 8 | -0.12 | 0.89 | c0007 | 0/6 |
| c0014 | sa-038 | 8 | 0.91 | 1.32 | c0021 | 0/6 |
| c0025 | sa-041 | 48 | 7.18 | 15.96 | c0054 | 0/6 |
| c0066 | sa-052 | 48 | 12.17 | 17.22 | c0136 | 0/6 |
| c0129 | sa-070 | 48 | 12.30 | 15.46 | c0209 | 0/6 |
| c0202 | sa-093 | 40 | 12.24 | 14.79 | c0247 | 0/6 |

255 designs evaluated on the search conditions, 54 distinct structures (excluding the reference).

## Selected design

**c0136**: sa-052 (origin size, topology 7843cdb8af0b)

```
C1 C 0 n2 1.27e-09
D1 D pzp out DSCH
R1 R n2 n1 1
S1 S pzn out ctrl=G1
C2 C 0 pzn 4.2e-07
D2 D 0 pzp DZ33
D3 D pzp n3 DSI
D4 D n1 out DSCH
R2 R n2 pzn 10.6
D5 D n2 out DSI
C3 C n3 pzn 6.13e-07
G1 SYNC ton=0.001s phase=-0.123 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.99 | 3.28 | 509 | 0.0552 | 8.98 | 31.5 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.5 | 3.26 | 1.06e+03 | 0.0559 | 13.5 | 36.1 | ok | ok | **FAIL** | ok | ok |
| S3 | 3.54 | 4.02 | 980 | 0.0224 | 2.7 | 102 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.93 | 3.18 | 334 | 0.105 | 3.91 | 7.66 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.72 | 3.27 | 820 | 0.0943 | 7.45 | 29.7 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.97 | 3.35 | 542 | 0.0711 | 8.85 | 25.1 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.03 | 3.28 | 396 | 0.0719 | 6.14 | 19.2 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.91 | 3.28 | 632 | 0.046 | 12.5 | 45.7 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.49 | 4.14 | 1.28e+03 | 0.0192 | 1.23 | 126 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.5 | 3.38 | 1.18e+03 | 0.0705 | 9.34 | 39.2 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0136: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.509 | <= 0.05 | -9.18 |
| search | S2 | ripple | 1.06 | <= 0.05 | -20.29 |
| search | S3 | vout_max | 4.02 | <= 3.6 | -0.12 |
| search | S3 | ripple | 0.98 | <= 0.05 | -18.60 |
| search | S4 | ripple | 0.334 | <= 0.05 | -5.68 |
| search | S5 | ripple | 0.82 | <= 0.05 | -15.39 |
| search | S6 | ripple | 0.542 | <= 0.05 | -9.84 |
| heldout | H1 | ripple | 0.396 | <= 0.05 | -6.92 |
| heldout | H2 | ripple | 0.632 | <= 0.05 | -11.65 |
| heldout | H3 | vout_max | 4.14 | <= 3.6 | -0.15 |
| heldout | H3 | ripple | 1.28 | <= 0.05 | -24.70 |
| heldout | H4 | vout_min | 2.5 | >= 2.5 | -0.00 |
| heldout | H4 | ripple | 1.18 | <= 0.05 | -22.69 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3784 s |
| model calls | 37 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2997 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20732 s |
| simulation wall time | 3781 s |
| screening simulations | 1299 |
| screening wall time | 1191 s |
| value sizing wall time | 1323 s |
| designs proposed / invalid / duplicate | 108 / 0 / 0 |
| structures / passed the screen | 108 / 54 |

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
