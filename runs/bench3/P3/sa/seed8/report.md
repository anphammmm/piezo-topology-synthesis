# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed8`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| S1 | search | nominal (weak) | 12 | 100 | 25 | 1e+04 | 27 |
| S2 | search | heavy load | 12 | 100 | 25 | 6.8e+03 | 27 |
| S3 | search | strong excitation, light load | 40 | 100 | 25 | 2.2e+04 | 27 |
| S4 | search | weakest excitation | 8 | 100 | 25 | 2.2e+04 | 27 |
| S5 | search | low frequency | 10 | 80 | 25 | 1e+04 | 27 |
| S6 | search | Cp +20 %, hot | 12 | 100 | 30 | 1e+04 | 60 |
| H1 | held-out | weak, mid load | 10 | 100 | 25 | 1.5e+04 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 15 | 120 | 21.2 | 6.8e+03 | 27 |
| H3 | held-out | strong excitation, open load, cold | 50 | 100 | 25 | 1e+05 | -20 |
| H4 | held-out | warm, heavy load | 12 | 100 | 25 | 6.8e+03 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -6366881 % S4 -20598735 % S6 -9363062 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 28f010b64735 | screen_failed | S2 -194 % S4 -628 % S6 -286 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c9654044ecba | screen_failed | S2 -5343163 % S4 -17286703 % S6 -8091746 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 8226aabafc7d | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 35c335fc0ce9 | screen_failed | S2 -196 % S4 -632 % S6 -288 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6555655dab81 | screen_failed | S2 -193 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | f9418a94fe63 | screen_failed | S2 -191 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 985cb5f03af4 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 65e0e140861a | screen_failed | S2 -198 % S4 -653 % S6 -302 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 91655fbdeab1 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 6110b584c029 | screen_failed | S2 -191 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | e9e8bb2612d4 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 645b19ee5f14 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 5bf33b2d55d5 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 00409ea6b85f | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 347e94576125 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 780621febf73 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | feba99fca6d2 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | b9980fd20ac1 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 506f5fd80a3f | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | b1da933ed907 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 2307d0258088 | screen_failed | S2 -190 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 3b3cc8d4bd27 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 5312e85c6549 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ef8c8b29122e | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 0e29263449d6 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 541e7d51f596 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 46b3ad82aadb | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | a8a76a1b847a | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | db4e867c44b6 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 896d3e50f3ba | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | d16d305108f4 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | b566f276292b | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 6639432896fd | screen_failed |  | - | - | - | sim_failed |
| 12 | 2 | sa-035 | new_topology | 81ff665b7098 | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 19a27430f0cd | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 908d398a1ded | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 4f37e4c5b09a | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | e5a28aa78693 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | e092b7f5e9b7 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | a1eff8ab1a6d | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 82eee3b6d81f | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | e0eb76ba60f8 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | f1d23cbf4b3e | screen_failed |  | - | - | - | sim_failed |
| 15 | 3 | sa-045 | new_topology | 2430b63f6591 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | fc4ad8dfcb99 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | c992da559ae6 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | fb3fa3cfdac1 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 61bd86d3eea4 | screen_failed | S2 -188 % S4 -610 % S6 -276 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | de6e1a5a7434 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 6e6769892eb2 | evaluated | S2 939 % S4 1657 % S6 1181 % | c0001 | 0/6 | -3.06 | underpower / overvoltage / ripple |
| 18 | 1 | sa-052 | new_topology | c3517cd74c30 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | f99ef9d6f257 | screen_failed |  | - | - | - | sim_failed |
| 18 | 3 | sa-054 | new_topology | 4ca4dc0f8f47 | screen_failed | S2 -187 % S4 -607 % S6 -277 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 3ed80ea57cac | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | e96f2e6ea492 | screen_failed | S2 361 % S4 -68 % S6 74 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | da647d3c2e8d | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 462e0952b1c7 | evaluated | S2 729 % S4 1044 % S6 835 % | c0026 | 0/6 | -3.00 | underpower / overvoltage / ripple |
| 20 | 2 | sa-059 | new_topology | b0287f74655d | evaluated | S2 945 % S4 1651 % S6 1176 % | c0027 | 0/6 | -2.93 | underpower / overvoltage / ripple |
| 20 | 3 | sa-060 | new_topology | 779fd8a29a4a | evaluated | S2 788 % S4 1150 % S6 962 % | c0028 | 0/6 | -11.05 | sim_failed / underpower / overvoltage / ripple |
| 21 | 1 | sa-061 | new_topology | ec82b43d932a | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 06a5780fe7c5 | screen_failed | S2 -193 % S4 -623 % S6 -283 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | e7eebc4e3616 | screen_failed | S2 -127 % S4 -581 % S6 -169 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 93752abc5be5 | screen_failed | S2 -182 % S4 -595 % S6 -273 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 23f7e84931d8 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | cb5c68c1c70c | evaluated | S2 986 % S4 1678 % S6 1109 % | c0045 | 0/6 | -9.75 | sim_failed / underpower / ripple |
| 23 | 1 | sa-067 | new_topology | 0ee9dfe9eaf2 | screen_failed | S2 -47 % S4 -562 % S6 23 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 89660149594e | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | b2ec51c292b8 | evaluated | S2 926 % S4 1599 % S6 1134 % | c0054 | 0/6 | -2.89 | underpower / overvoltage / ripple |
| 24 | 1 | sa-070 | new_topology | 243bebab77d2 | evaluated | S2 539 % S4 882 % S6 550 % | c0063 | 0/6 | -16.10 | underpower / overvoltage / ripple |
| 24 | 2 | sa-071 | new_topology | 30f3f7a58259 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | cf8a0a390fdc | evaluated | S2 834 % S4 1336 % S6 972 % | c0064 | 0/6 | -2.99 | underpower / overvoltage / ripple |
| 25 | 1 | sa-073 | new_topology | 043f2ed60467 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | fd33ede72c2f | evaluated | S2 1063 % S4 1943 % S6 1361 % | c0073 | 0/6 | -0.51 | underpower / overvoltage / ripple |
| 25 | 3 | sa-075 | new_topology | 880a45670851 | screen_failed | S2 -144 % S4 -557 % S6 -214 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | f0d9b80fd10d | evaluated | S2 1050 % S4 1951 % S6 1340 % | c0082 | 0/6 | -2.83 | underpower / overvoltage / ripple |
| 26 | 2 | sa-077 | new_topology | 0ac655e9a718 | screen_failed | S2 -190 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | f8756c4c3f45 | evaluated | S2 943 % S4 1652 % S6 1190 % | c0083 | 0/6 | -11.78 | sim_failed / underpower / overvoltage / ripple |
| 27 | 1 | sa-079 | new_topology | 4cc56823cda4 | screen_failed |  | - | - | - | sim_failed |
| 27 | 2 | sa-080 | new_topology | 4914e0bcd4a2 | screen_failed | S2 387 % S4 24 % S6 -99 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 2b374c95cc1f | screen_failed | S2 -181 % S4 -594 % S6 -267 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 41360a176634 | screen_failed | S2 -180 % S4 -592 % S6 -268 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 5fbab041e301 | screen_failed |  | - | - | - | sim_failed |
| 28 | 3 | sa-084 | new_topology | 3bfcb8a41abb | evaluated | S2 999 % S4 1711 % S6 1151 % | c0100 | 0/6 | -3.68 | overvoltage / ripple |
| 29 | 1 | sa-085 | new_topology | e70a8ca60617 | screen_failed | S2 13 % S4 -589 % S6 -267 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | bf4c7f59ed29 | screen_failed | S2 174 % S4 -307 % S6 -69 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 6a2e77c64d50 | evaluated | S2 1149 % S4 2086 % S6 1350 % | c0109 | 0/6 | -2.95 | underpower / overvoltage / ripple |
| 30 | 1 | sa-088 | new_topology | 5cb183006fa9 | evaluated | S2 834 % S4 1342 % S6 973 % | c0118 | 0/6 | -3.00 | underpower / overvoltage / ripple |
| 30 | 2 | sa-089 | new_topology | 68fe60d840a3 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 08a4584a1a2b | evaluated | S2 986 % S4 1741 % S6 1267 % | c0119 | 0/6 | -1.66 | underpower / overvoltage / ripple |
| 31 | 1 | sa-091 | new_topology | 568c1b9644c4 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | f20e17876939 | screen_failed |  | - | - | - | sim_failed |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-051 | 48 | -3.06 | 6.45 | c0002 | 0/6 |
| c0054 | sa-069 | 48 | -2.89 | 6.45 | c0055 | 0/6 |
| c0073 | sa-074 | 16 | -0.51 | 6.45 | c0121 | 0/6 |

128 designs evaluated on the search conditions, 15 distinct structures (excluding the reference).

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
| S1 | 0.56 | 0.566 | 11.6 | - | 0.0314 | 0.316 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.558 | 0.563 | 11.2 | - | 0.0457 | 0.329 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 2.24 | 2.26 | 35.4 | 0.329 | 0.228 | 2.63 | ok | ok | ok | ok | **FAIL** |
| S4 | 0.334 | 0.339 | 8.95 | - | 0.00508 | 0.156 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.573 | 0.581 | 15.7 | - | 0.0329 | 0.397 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.459 | 0.462 | 6.1 | - | 0.0211 | 0.924 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 0.56 | >= 1.8 | -0.69 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.558 | >= 1.8 | -0.69 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | settled | 0.0449 | <= 0.02 | -1.24 |
| search | S4 | vout_min | 0.334 | >= 1.8 | -0.81 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.573 | >= 1.8 | -0.68 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.459 | >= 1.8 | -0.75 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.447 | >= 1.8 | -0.75 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.716 | >= 1.8 | -0.60 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | settled | 0.0539 | <= 0.02 | -1.69 |
| heldout | H4 | vout_min | 0.438 | >= 1.8 | -0.76 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3839 s |
| model calls | 31 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2039 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21982 s |
| simulation wall time | 3838 s |
| screening simulations | 1107 |
| screening wall time | 1800 s |
| value sizing wall time | 1305 s |
| designs proposed / invalid / duplicate | 92 / 0 / 0 |
| structures / passed the screen | 92 / 15 |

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
