# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/uct/seed10`. Stop reason: **time_budget**. Selected design: **c0077** (uct-151).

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
| 1 | 1 | uct-001 | new_topology | 04ebd2ea2b24 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 23cda637c4ed | screen_failed |  | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | ca332a32ec08 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | b886ea2e9d3b | screen_failed | S2 -166 % S4 -244 % S6 -91 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 5ecef4b98f79 | screen_failed | S2 -110790 % S4 -162925 % S6 -32585 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 6acec68e99f5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | ee1b21e0a9ed | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | fa948da68020 | screen_failed | S2 -291124 % S4 -428124 % S6 -103350 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | b74dba43bb69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | f60f2bbdf9a8 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 492e2704135a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | c9e9063c1625 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 25550d7f364f | screen_failed | S2 -11 % S4 -14 % S6 -50 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 93fdb5b26807 | screen_failed | S2 -338 % S4 -497 % S6 -193 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | e0c1944031cd | screen_failed | S2 -7 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | b45f2e764bbb | screen_failed | S2 -296688 % S4 -436305 % S6 -105328 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 37ee2d9350f5 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 0772781c9cf7 | screen_failed | S2 -337 % S4 -492 % S6 -159 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 1c518849d69a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | d9ace05d660d | screen_failed | S2 -314479 % S4 -462469 % S6 -98244 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 3fd18ff473b8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 2ba9d151c3ca | screen_failed | S2 -499356 % S4 -734347 % S6 -147252 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | ff071bc3ac05 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b7e4f2bbffa1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 418f55634542 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 8944491b41be | screen_failed | S2 -662764 % S4 -974653 % S6 -194931 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | f266d9758811 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 1d501fe20690 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | a69c1f9794c9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 0fb553202ed2 | screen_failed | S2 -20 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 13e8780b507c | screen_failed |  | - | - | - | sim_failed |
| 11 | 2 | uct-032 | new_topology | a5c32a4281bf | screen_failed | S2 -657637 % S4 -967113 % S6 -193423 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 6aaa9ab989aa | screen_failed | S2 -116 % S4 -171 % S6 -63 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | f8abb9ba8d3c | screen_failed | S2 -640599 % S4 -942059 % S6 -188408 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 1fad0ddfbccc | screen_failed | S2 -523886 % S6 -154084 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | ea9e1f405d72 | screen_failed | S2 -4279 % S4 -6289 % S6 -2762 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 1bd7fbadf86d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | deb30a485fb8 | screen_failed | S2 -24 % S4 -35 % S6 -8 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 8fe5494a8790 | screen_failed | S2 -39 % S4 -58 % S6 -12 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | b57c54739db9 | screen_failed | S2 -506239 % S4 -744469 % S6 -148894 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | abe9188d517b | screen_failed | S2 -212526 % S4 -312538 % S6 -62508 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | dd625544c566 | screen_failed | S2 -586360 % S4 -862295 % S6 -172465 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 6c5ac0b7c342 | evaluated | S2 134 % S4 140 % S6 63 % | c0001 | 0/6 | 6.23 | underpower / overvoltage / ripple |
| 15 | 2 | uct-044 | new_topology | 206fd7634879 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | c27685c13b1a | screen_failed | S2 -613312 % S4 -901929 % S6 -180386 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | b449ee006b2a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 677529228f2f | screen_failed | S2 -19 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 371de1aedd1b | screen_failed | S2 -21 % S4 -31 % S6 -55 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 5a68592b182f | screen_failed | S2 -561720 % S4 -826059 % S6 -165212 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | de725b98365a | screen_failed | S2 -6001 % S4 -8826 % S6 -1765 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | e435c070758d | screen_failed | S2 -405815 % S4 -596787 % S6 -129360 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | c0917262e015 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | c5e057536b0d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 10c10bace0b4 | screen_failed | S2 -409876 % S4 -602759 % S6 -130650 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 5cceadb476b9 | screen_failed | S2 -51 % S4 -83 % S6 -22 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 7858704bbaab | screen_failed | S2 -43 % S4 -63 % S6 -13 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | af3386cd867f | screen_failed |  | - | - | - | sim_failed |
| 20 | 1 | uct-058 | new_topology | 5dc7215c1029 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | de2b3c50e363 | screen_failed | S2 -89 % S4 -153 % S6 -94 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 2c3914c1dab8 | screen_failed | S2 -33 % S4 -48 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 327e6f0f507c | screen_failed | S2 -223 % S4 -327 % S6 -125 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | dace8424b0cc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 79d7da739c63 | screen_failed | S2 -124 % S4 -182 % S6 -67 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 6da606185fdf | screen_failed | S2 -27 % S4 -39 % S6 -8 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 14560c366375 | screen_failed | S2 -151142 % S4 -222268 % S6 -48360 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 7fccb33902b3 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | b1844002db44 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 08e975b67b8e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 5e1c393cd2db | screen_failed | S2 -1574 % S4 -2315 % S6 -921 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 219df053a746 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | bdfd30f9028c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | c285ab6c7f05 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 39862d66c635 | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 6058d484d4d9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | ce61d711b600 | screen_failed | S2 -659429 % S4 -969748 % S6 -193950 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 81ac8cbd8e7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 4a0ddf51d1f5 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 8ced83fb3542 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | 6411dd74ba4e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 64d37b4f4cab | screen_failed | S2 -593988 % S4 -873513 % S6 -174698 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 6dabcc6dbf10 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 50436df7f913 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 896d08d24a2a | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | d170e8f0ebb3 | screen_failed | S2 -625 % S4 -920 % S6 -184 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | ac18a0fcbac9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 32bbabdc23ad | screen_failed | S2 -569446 % S4 -837420 % S6 -167484 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 078ac7673dcf | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 14d29880d9cc | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | f0883d185610 | screen_failed | S2 -3 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 9be49908c92b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 14200e3ed31e | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 1ec87dd576d0 | screen_failed | S2 -1 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | a90aed06443e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | bc5bd428665c | screen_failed | S2 -668270 % S4 -982750 % S6 -196551 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 40a4b354d04f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 6ea9a82c95f6 | screen_failed | S2 -59 % S4 -86 % S6 -29 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 00dae31a46ed | screen_failed |  | - | - | - | sim_failed |
| 33 | 2 | uct-098 | new_topology | 2e0b577914ed | screen_failed | S2 -839 % S4 -1247 % S6 -490 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 19115668868f | screen_failed | S2 -109598 % S4 -161173 % S6 -46227 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | fceee62ed3d4 | screen_failed | S2 -670393 % S4 -985872 % S6 -197174 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | dac7d1e2dca1 | screen_failed | S2 -638434 % S4 -938873 % S6 -187775 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 01259fc98bbe | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 96a408c5d39b | screen_failed | S2 -99 % S4 -145 % S6 -57 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 2e491529b8d5 | screen_failed | S2 -26 % S4 -36 % S6 -8 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 81619d6c3eda | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 4890f13ac916 | screen_failed | S2 -643994 % S4 -947050 % S6 -189410 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 9a5663bac270 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 8cc1a6b4a7df | screen_failed | S2 -63 % S4 -95 % S6 -39 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 0f79864b1dfc | screen_failed | S2 -3 % S4 -12 % S6 -29 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | c98650fd3e4a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 6a9a22b1cb07 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 02199d355d8b | screen_failed | S2 -30 % S4 -42 % S6 -59 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 992f277796fe | screen_failed | S2 -365 % S4 -537 % S6 -107 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 8d54c9fe367f | screen_failed | S2 -408251 % S4 -600369 % S6 -130063 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 3c8d6b09e2ff | screen_failed | S2 -14 % S4 -22 % S6 0 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 27ffd64bac9c | screen_failed | S2 -86 % S4 -126 % S6 -25 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 5180346328ac | screen_failed | S2 -47 % S4 -69 % S6 -23 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 95265a3efd07 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | a2e4491473a6 | screen_failed | S4 150 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 9385f69863a2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 23bbd7194d6f | screen_failed | S2 -58522 % S4 -86062 % S6 -20838 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | b968c31e61fe | screen_failed | S2 -22 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | bec8e44f61d1 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 0e2459bfd8eb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 7217aa9d46d3 | screen_failed | S2 -447369 % S4 -657894 % S6 -131585 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 3de6a25c77c3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | a1f6157aefca | screen_failed | S2 -56 % S4 -82 % S6 -27 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | d6eaacf7c027 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 50632729a177 | screen_failed | S2 -544941 % S4 -801383 % S6 -160277 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | cebca0e5e5e3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | db6df5d715e5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 556d0ca935b3 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | cbc700741728 | screen_failed | S2 1 % S4 1 % S6 5 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | a24fe2a82749 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 906bbef8bc75 | screen_failed | S2 -654317 % S4 -962231 % S6 -192446 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | cbc93533dfe8 | screen_failed |  | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 78959976b596 | screen_failed | S2 -534497 % S4 -786025 % S6 -157217 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | a1716cdbaf68 | screen_failed | S2 -483140 % S4 -710500 % S6 -145478 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | ff363b3334e5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 2a44a3cfe1dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 5e862968eb95 | screen_failed | S2 -0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 172d90cb60f0 | screen_failed | S2 -65 % S4 -98 % S6 -33 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 9dbbbdd2fa2d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 1d847b81f584 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 3d5b0bcb9b72 | screen_failed | S2 -440 % S4 -647 % S6 -253 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 94eb0ffdf76a | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 0b5667682a15 | screen_failed | S2 -592527 % S4 -871364 % S6 -174275 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 84c5de9b9482 | screen_failed | S2 -29 % S4 -43 % S6 -11 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 80d93cab7c86 | screen_failed | S2 -57 % S4 -84 % S6 -19 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | c513e0470900 | screen_failed | S2 -18 % S4 -27 % S6 18 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | e250f68ae671 | evaluated | S2 144 % S4 160 % S6 70 % | c0050 | 0/6 | 10.16 | underpower / overvoltage / ripple |
| 51 | 2 | uct-152 | new_topology | 1b34f4ae3998 | screen_failed | S2 -65805 % S4 -96771 % S6 -20710 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | e1cd89255e1c | screen_failed | S2 -426 % S4 -663 % S6 -244 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 92cbf04b645f | screen_failed | S2 -49206 % S4 -72362 % S6 -31264 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | ba8435114793 | screen_failed | S6 -7 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 221833a23f1c | screen_failed | S2 -47 % S4 -70 % S6 -22 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | d6d208a2910b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 8afbe687f920 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 04b8fb3d2050 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | cdd4499b4334 | screen_failed | S2 -314140 % S4 -461970 % S6 -98138 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | ebe6ee9b4532 | screen_failed | S2 -30 % S4 -44 % S6 -12 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | 67751c4be774 | screen_failed | S2 -320553 % S4 -471401 % S6 -100130 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | e5cf22ece64c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 8ec38750e460 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | a1fee4a2f425 | screen_failed | S2 -21 % S4 -31 % S6 -8 % | - | - | - | underpower |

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
| 50 | 1 | 0 | - |
| 51 | 1 | 0 | - |
| 52 | 1 | 0 | - |
| 53 | 1 | 0 | - |
| 54 | 1 | 0 | - |
| 55 | 1 | 0 | - |
| 56 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-043 | 48 | 6.23 | 7.89 | c0049 | 0/6 |
| c0050 | uct-151 | 40 | 10.16 | 10.21 | c0077 | 0/6 |

91 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

## Selected design

**c0077**: uct-151 (origin size, topology e250f68ae671)

```
R1 R 0 pzp 275
D1 D pzn out DZ33
L1 L n1 pzn 5.33e-05
C1 C 0 n1 6.25e-09
D2 D 0 n1 DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.43 | 3.56 | 3.56e+03 | 0.00755 | 11.9 | 15.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.45 | 3.6 | 3.6e+03 | 0.0151 | 5.92 | 7.94 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 2.74 | 5.95 | 5.95e+03 | 0.00353 | 2.64 | 4.13 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.26 | 3.06 | 3.06e+03 | 0.0158 | 2.97 | 4.22 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.1 | 2.8 | 2.8e+03 | 0.004 | 15.9 | 22.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.07 | 2.89 | 2.89e+03 | 0.00772 | 11.9 | 21.6 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.35 | 3.3 | 3.3e+03 | 0.0103 | 7.32 | 12.4 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.67 | 4.18 | 4.18e+03 | 0.00487 | 24.5 | 31.5 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 3.28 | 7.15 | 7.15e+03 | 0.00346 | 1.78 | 3.4 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.13 | 2.88 | 2.88e+03 | 0.0131 | 5.31 | 9.32 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0077: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.43 | >= 1.8 | -0.20 |
| search | S1 | ripple | 3.56 | <= 0.05 | -70.24 |
| search | S2 | vout_min | 1.45 | >= 1.8 | -0.19 |
| search | S2 | ripple | 3.6 | <= 0.05 | -70.90 |
| search | S3 | vout_max | 5.95 | <= 3.6 | -0.65 |
| search | S3 | ripple | 5.95 | <= 0.05 | -118.07 |
| search | S4 | vout_min | 1.26 | >= 1.8 | -0.30 |
| search | S4 | ripple | 3.06 | <= 0.05 | -60.12 |
| search | S5 | vout_min | 1.1 | >= 1.8 | -0.39 |
| search | S5 | ripple | 2.8 | <= 0.05 | -54.98 |
| search | S6 | vout_min | 1.07 | >= 1.8 | -0.41 |
| search | S6 | ripple | 2.89 | <= 0.05 | -56.74 |
| heldout | H1 | vout_min | 1.35 | >= 1.8 | -0.25 |
| heldout | H1 | ripple | 3.3 | <= 0.05 | -65.02 |
| heldout | H1 | settled | 0.0314 | <= 0.02 | -0.57 |
| heldout | H2 | vout_min | 1.67 | >= 1.8 | -0.07 |
| heldout | H2 | vout_max | 4.18 | <= 3.6 | -0.16 |
| heldout | H2 | ripple | 4.18 | <= 0.05 | -82.62 |
| heldout | H3 | vout_max | 7.15 | <= 3.6 | -0.98 |
| heldout | H3 | ripple | 7.15 | <= 0.05 | -141.90 |
| heldout | H4 | vout_min | 1.13 | >= 1.8 | -0.37 |
| heldout | H4 | ripple | 2.88 | <= 0.05 | -56.52 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3766 s |
| model calls | 56 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2688 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22085 s |
| simulation wall time | 3764 s |
| screening simulations | 1974 |
| screening wall time | 2642 s |
| value sizing wall time | 960 s |
| designs proposed / invalid / duplicate | 165 / 0 / 0 |
| structures / passed the screen | 165 / 2 |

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
