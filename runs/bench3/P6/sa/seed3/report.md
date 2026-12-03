# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed3`. Stop reason: **search_spec_met**. Selected design: **c0232** (sa-108).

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
| 1 | 1 | sa-001 | new_topology | b466296f34ac | screen_failed | S2 -379111 % S4 -1774564 % S6 -822579 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -460936 % S4 -2157571 % S6 -980714 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | a6b341814b25 | screen_failed | S2 -326145 % S4 -1526636 % S6 -693925 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 20616d059327 | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 7a7466b9a7fa | screen_failed | S2 -317029 % S4 -1483965 % S6 -674530 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 0a661cd3a651 | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | fee8917fac2c | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 8428ccec5ec7 | screen_failed | S2 -357814 % S4 -1674911 % S6 -761323 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | df33854fea89 | screen_failed | S2 -309214 % S4 -1447384 % S6 -657902 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 844cfcec8b50 | screen_failed | S2 -326174 % S4 -1526770 % S6 -693987 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 9979c9d9fc62 | screen_failed | S2 -346528 % S4 -1622048 % S6 -737294 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee6ee0c283d2 | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | ec9206a73c8b | screen_failed | S2 -309221 % S4 -1447406 % S6 -657912 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 2e354c6cbde1 | screen_failed | S2 -309214 % S4 -1447384 % S6 -657902 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 8f689364a3d0 | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 7a23f3d5930c | screen_failed | S2 -359072 % S4 -1680761 % S6 -763989 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 2a8a07fa1f4a | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 192e5e4dfeee | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | bc0a5816119e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 8fc9f2413518 | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 1cdd3e17cdca | screen_failed | S2 -359071 % S4 -1680760 % S6 -763982 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | e4212c0c2991 | screen_failed | S2 -10 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 5d42885bb242 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | f7350a855847 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 7c51fb287762 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3d8977696519 | screen_failed | S2 -220 % S4 -1030 % S6 -498 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 37c41d39a7c8 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 601b58b5d5db | screen_failed | S2 -11 % S4 -45 % S6 -23 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | fa98ddeccafa | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | bb21f2b5cedf | screen_failed | S2 -11 % S4 -45 % S6 -23 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | ee105a268264 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 760a084e1b28 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | b05ade906451 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 8a3f01f28e27 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 5d4636aeaf30 | screen_failed | S2 -10 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 36831e9f62f8 | screen_failed | S2 -951 % S4 -4357 % S6 -2098 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 9c1590676cb5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 61cccb0e7326 | screen_failed | S2 -150 % S4 -701 % S6 -320 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 375f813764d8 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | ff418f62a32a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 722c6b5dbc17 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | da67a911164b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | d73389f6bc9e | screen_failed | S2 -421428 % S4 -1972640 % S6 -896655 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | a731127ad234 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | d97aed6cb547 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 271b81efb38a | screen_failed | S2 -68287 % S4 -319639 % S6 -145288 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 2da7a821d10e | screen_failed | S2 -10 % S4 -49 % S6 -20 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 54b325843559 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | e90792b9f25a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 92561ed1438e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 85e26af51c49 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | e6b7368c1e37 | evaluated | S2 179 % S4 282 % S6 312 % | c0001 | 0/6 | 1.43 | overvoltage / ripple |
| 18 | 2 | sa-053 | new_topology | 190eb159f1c7 | screen_failed | S2 -356232 % S4 -1667468 % S6 -757940 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | cd93a9960437 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | d8cb5ce55f7a | evaluated | S2 179 % S4 282 % S6 311 % | c0010 | 0/6 | 1.42 | overvoltage / ripple |
| 19 | 2 | sa-056 | new_topology | 41bea578f635 | evaluated | S2 179 % S4 282 % S6 312 % | c0011 | 0/6 | 1.43 | overvoltage / ripple |
| 19 | 3 | sa-057 | new_topology | afc82cbb29e7 | evaluated | S2 179 % S4 282 % S6 312 % | c0012 | 0/6 | 1.43 | overvoltage / ripple |
| 20 | 1 | sa-058 | new_topology | 4e0b6bf10ae3 | evaluated | S2 179 % S4 282 % S6 312 % | c0021 | 0/6 | 1.43 | overvoltage / ripple |
| 20 | 2 | sa-059 | new_topology | 1083bfbcfca9 | evaluated | S2 172 % S4 272 % S6 298 % | c0022 | 0/6 | 1.43 | overvoltage / ripple |
| 20 | 3 | sa-060 | new_topology | c7046af8e96a | screen_failed | S2 -315 % S4 -922 % S6 -641 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | e963766a3e05 | evaluated | S2 175 % S4 276 % S6 303 % | c0031 | 0/6 | 1.43 | overvoltage / ripple |
| 21 | 2 | sa-062 | new_topology | e0b85a8c9265 | screen_failed | S2 -343500 % S4 -1608007 % S6 -730861 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 4fd33e060f1e | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 334dcc2a3e54 | evaluated | S2 173 % S4 274 % S6 300 % | c0040 | 0/6 | 1.43 | overvoltage / ripple |
| 22 | 2 | sa-065 | new_topology | ae455cb83445 | screen_failed | S2 -298 % S4 -875 % S6 -600 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | e680a87134f7 | evaluated | S2 164 % S4 259 % S6 281 % | c0041 | 0/6 | 1.44 | overvoltage / ripple |
| 23 | 1 | sa-067 | new_topology | 2717989d6819 | evaluated | S2 164 % S4 259 % S6 281 % | c0050 | 0/6 | 1.44 | overvoltage / ripple |
| 23 | 2 | sa-068 | new_topology | 4ec8e3d51d51 | evaluated | S2 164 % S4 259 % S6 281 % | c0051 | 0/6 | 1.44 | overvoltage / ripple |
| 23 | 3 | sa-069 | new_topology | 6e85b1023f6f | screen_failed | S2 -6 % S4 -40 % S6 -21 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | fe7ac2e93c1e | screen_failed | S2 -9 % S4 -40 % S6 -18 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 0f4ce763f36d | evaluated | S2 174 % S4 303 % S6 301 % | c0060 | 0/6 | 1.63 | overvoltage / ripple |
| 24 | 3 | sa-072 | new_topology | 299b63e427ea | evaluated | S2 168 % S4 265 % S6 288 % | c0061 | 0/6 | 1.44 | overvoltage / ripple |
| 25 | 1 | sa-073 | new_topology | 8d5669ce97c1 | screen_failed | S2 -3 % S4 -12 % S6 -34 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 300fe79512f0 | evaluated | S2 152 % S4 204 % S6 260 % | c0070 | 0/6 | 7.19 | underpower / ripple |
| 25 | 3 | sa-075 | new_topology | 7f2af150173a | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 14a4d1a3b711 | screen_failed | S2 11 % S4 24 % S6 107 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | f1654ec475b2 | screen_failed | S2 -242 % S4 -662 % S6 -481 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | e49eec5c5eef | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | a3ce74cb1205 | evaluated | S2 154 % S4 206 % S6 264 % | c0087 | 0/6 | 7.19 | underpower / ripple |
| 27 | 2 | sa-080 | new_topology | 46c7b85ac26e | evaluated | S2 117 % S4 159 % S6 193 % | c0088 | 0/6 | 7.17 | underpower / ripple |
| 27 | 3 | sa-081 | new_topology | d00683759934 | evaluated | S2 160 % S4 211 % S6 277 % | c0089 | 0/6 | 15.09 | underpower / slow_start / ripple |
| 28 | 1 | sa-082 | new_topology | 8b4d50084174 | evaluated | S2 186 % S4 324 % S6 328 % | c0098 | 0/6 | 17.76 | overvoltage / ripple |
| 28 | 2 | sa-083 | new_topology | a00675529e6f | evaluated | S2 174 % S4 273 % S6 314 % | c0099 | 0/6 | 17.97 | overvoltage / ripple |
| 28 | 3 | sa-084 | new_topology | ac48b9b1d985 | screen_failed | S2 -257 % S4 -701 % S6 -515 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | e36bf5c6e132 | screen_failed | S2 11 % S4 21 % S6 109 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 287f854518fe | evaluated | S2 158 % S4 211 % S6 272 % | c0108 | 1/6 | 33.04 | ripple |
| 29 | 3 | sa-087 | new_topology | 21cbef62e7ed | evaluated | S2 163 % S4 213 % S6 281 % | c0109 | 0/6 | 17.86 | slow_start / not_settled / ripple |
| 30 | 1 | sa-088 | new_topology | 263d4d160fd9 | evaluated | S2 148 % S4 196 % S6 251 % | c0118 | 0/6 | 7.30 | underpower / ripple |
| 30 | 2 | sa-089 | new_topology | af8d7cbfe6b6 | evaluated | S2 152 % S4 204 % S6 260 % | c0119 | 0/6 | 9.60 | underpower / ripple |
| 30 | 3 | sa-090 | new_topology | 9b075ea0522b | evaluated | S2 148 % S4 196 % S6 252 % | c0120 | 0/6 | 7.23 | underpower / ripple |
| 31 | 1 | sa-091 | new_topology | 5b789b11e7f0 | screen_failed | S2 -266 % S4 -726 % S6 -537 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 669d732fd6c1 | evaluated | S2 124 % S4 170 % S6 260 % | c0129 | 1/6 | 30.40 | ripple |
| 31 | 3 | sa-093 | new_topology | 9743bc8e8e29 | screen_failed | S2 -254 % S4 -694 % S6 -509 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 1e5721a9b6bf | evaluated | S2 150 % S4 423 % S6 309 % | c0138 | 1/6 | 23.88 | underpower / slow_start / not_settled / ripple |
| 32 | 2 | sa-095 | new_topology | f6621a65f64f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | c24e23c56055 | evaluated | S2 171 % S4 271 % S6 307 % | c0139 | 1/6 | 29.88 | slow_start / not_settled / ripple |
| 33 | 1 | sa-097 | new_topology | b291eb65d563 | evaluated | S2 163 % S4 218 % S6 283 % | c0148 | 0/6 | 18.64 | ripple |
| 33 | 2 | sa-098 | new_topology | 7706e737532f | evaluated | S2 184 % S4 322 % S6 322 % | c0149 | 2/6 | 44.39 | ripple |
| 33 | 3 | sa-099 | new_topology | 0cce13bfd46d | evaluated | S2 157 % S4 209 % S6 270 % | c0150 | 5/6 | 77.09 | slow_start / not_settled |
| 34 | 1 | sa-100 | new_topology | 7ea5b99bd645 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 546792c92bb5 | screen_failed | S2 -247 % S4 -674 % S6 -492 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 0fd98938d849 | evaluated | S2 183 % S4 320 % S6 321 % | c0159 | 0/6 | 17.68 | overvoltage / ripple |
| 35 | 1 | sa-103 | new_topology | 00035c4532d0 | evaluated | S2 162 % S4 212 % S6 279 % | c0168 | 0/6 | 18.41 | ripple |
| 35 | 2 | sa-104 | new_topology | 9ce1705c87c4 | screen_failed | S2 -266 % S4 -725 % S6 -536 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | bf4c4e704b14 | evaluated | S2 153 % S4 204 % S6 261 % | c0169 | 0/6 | 18.39 | ripple |
| 36 | 1 | sa-106 | new_topology | bf79eb9d28c7 | evaluated | S2 154 % S4 219 % S6 266 % | c0178 | 0/6 | 6.83 | underpower / not_settled / ripple |
| 36 | 2 | sa-107 | new_topology | 787658fbccb2 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 78b92071097b | evaluated | S2 160 % S4 216 % S6 276 % | c0179 | 5/6 | 77.47 | slow_start / not_settled |
| 37 | 1 | sa-109 | new_topology | eec1c9bc2e89 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | a3989efe5a31 | evaluated | S2 155 % S4 206 % S6 265 % | c0188 | 2/6 | 44.69 | ripple |
| 37 | 3 | sa-111 | new_topology | 05904f09b69f | evaluated | S2 148 % S4 196 % S6 251 % | c0189 | 0/6 | 7.23 | underpower / ripple |
| 38 | 1 | sa-112 | new_topology | c9635a8f3602 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 5b12f040cf84 | evaluated | S2 159 % S4 213 % S6 274 % | c0198 | 0/6 | 19.21 | ripple |
| 38 | 3 | sa-114 | new_topology | 65ee7aa1990c | evaluated | S2 151 % S4 162 % S6 255 % | c0199 | 0/6 | 5.08 | sim_failed / overvoltage / ripple |
| 39 | 1 | sa-115 | new_topology | eb4bd90a2085 | evaluated | S2 161 % S4 212 % S6 278 % | c0208 | 1/6 | 30.61 | ripple |
| 39 | 2 | sa-116 | new_topology | 0f41a9aac4e3 | screen_failed | S2 9 % S4 25 % S6 21 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | b157584152af | evaluated | S2 158 % S4 208 % S6 272 % | c0209 | 0/6 | 16.65 | slow_start / not_settled / ripple |
| 40 | 1 | sa-118 | new_topology | e6a1288bb993 | evaluated | S2 155 % S4 206 % S6 265 % | c0218 | 2/6 | 44.69 | ripple |
| 40 | 2 | sa-119 | new_topology | 9854766bc162 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 55f9e7ed7dd3 | evaluated | S2 170 % S4 269 % S6 303 % | c0219 | 0/6 | 17.16 | overvoltage / ripple |
| 41 | 1 | sa-121 | new_topology | 4c2b1091a52b | screen_failed | S2 74 % S4 2 % S6 100 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 1203e3cf17ba | evaluated | S2 127 % S4 173 % S6 263 % | c0228 | 1/6 | 30.37 | ripple |
| 41 | 3 | sa-123 | new_topology | 2c1c381c4692 | evaluated | S2 157 % S4 209 % S6 269 % | c0229 | 0/6 | 7.19 | underpower / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-052 | 16 | 1.43 | 1.43 | c0013 | 0/6 |
| c0022 | sa-059 | 40 | 1.43 | 5.19 | c0065 | 0/6 |
| c0070 | sa-074 | 16 | 7.19 | 7.20 | c0084 | 0/6 |
| c0089 | sa-081 | 16 | 15.09 | 25.27 | c0102 | 1/6 |
| c0108 | sa-086 | 32 | 33.04 | 75.74 | c0132 | 5/6 |
| c0150 | sa-099 | 48 | 77.09 | 79.43 | c0154 | 5/6 |
| c0179 | sa-108 | 24 | 77.47 | 90.48 | c0232 | 6/6 |

238 designs evaluated on the search conditions, 45 distinct structures (excluding the reference).

## Selected design

**c0232**: sa-108 (origin size, topology 78b92071097b)

```
D1 D pzn out DZ33
D2 D 0 n3 DZ33
L1 L out n2 0.00636
L2 L n1 n6 0.000375
L3 L n3 n1 1.11e-05
C1 C pzp n4 1.88e-06
R1 R out n2 17.2
C2 C n4 out 1.52e-06
L4 L n4 n5 2.03e-05
C3 C n5 0 1.03e-06
L5 L n6 pzn 0.00598
D3 D n3 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.71 | 2.72 | 31.3 | 0.156 | 7.32 | 32.1 | ok | ok | ok | ok | ok |
| S2 | 2.67 | 2.69 | 43.1 | 0.198 | 15.2 | 32.2 | ok | ok | ok | ok | ok |
| S3 | 2.72 | 2.73 | 28.3 | 0.0536 | 1.57 | 107 | ok | ok | ok | ok | ok |
| S4 | 2.69 | 2.7 | 12.3 | 0.375 | 3.3 | 7.84 | ok | ok | ok | ok | ok |
| S5 | 2.7 | 2.72 | 35.8 | 0.219 | 7.29 | 23 | ok | ok | ok | ok | ok |
| S6 | 2.76 | 2.78 | 29.5 | 0.175 | 7.63 | 24.2 | ok | ok | ok | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.71 | 2.72 | 21.9 | 0.214 | 4.89 | 19.9 | ok | ok | ok | ok | ok |
| H2 | 2.7 | 2.72 | 36 | 0.12 | 10.7 | 45 | ok | ok | ok | ok | ok |
| H3 | 2.63 | 2.64 | 27.4 | 0.041 | 0.69 | 133 | ok | ok | ok | ok | ok |
| H4 | 2.81 | 2.82 | 38.4 | 0.156 | 11.6 | 32.7 | ok | ok | ok | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0232: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **31 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 100 % |
| S2 | 50 % |
| S3 | 100 % |
| S4 | 81 % |
| S5 | 100 % |
| S6 | 100 % |
| H1 | 100 % |
| H2 | 100 % |
| H3 | 100 % |
| H4 | 88 % |

## Unmet requirements

None: the selected design meets every criterion on every evaluated condition.

## Stop reason

**search_spec_met**: a design met every criterion on every search condition.
Spec met on search conditions: **True**; on all conditions including held-out: **True**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3048 s |
| model calls | 42 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3075 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20014 s |
| simulation wall time | 3045 s |
| screening simulations | 1479 |
| screening wall time | 1083 s |
| value sizing wall time | 1288 s |
| designs proposed / invalid / duplicate | 123 / 0 / 0 |
| structures / passed the screen | 123 / 45 |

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
