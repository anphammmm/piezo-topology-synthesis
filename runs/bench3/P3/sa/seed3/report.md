# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | b466296f34ac | screen_failed | S2 -5176645 % S4 -16747971 % S6 -7838750 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -6668857 % S4 -21575712 % S6 -9807142 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | a6b341814b25 | screen_failed | S2 -4718708 % S4 -15266409 % S6 -6939277 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 8daa4f0a7748 | screen_failed | S2 -6469720 % S4 -20931448 % S6 -9514311 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | e6a6a4b21617 | screen_failed | S2 -6330777 % S4 -20481925 % S6 -9310110 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 09d953e0e42c | screen_failed | S2 -5167808 % S4 -16719380 % S6 -7825737 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | bf0c7dbef59f | screen_failed | S2 -6469722 % S4 -20931453 % S6 -9514313 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | f3c2e6876b65 | screen_failed | S2 -6469720 % S4 -20931448 % S6 -9514311 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 5f9bd27ee312 | screen_failed | S2 -6469720 % S4 -20931445 % S6 -9514298 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 6eebe3fe86ac | screen_failed | S2 -6381640 % S4 -20646482 % S6 -9384801 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 3c811a096e65 | screen_failed | S2 -6379592 % S4 -20639858 % S6 -9381760 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 59db15f3bda7 | screen_failed | S2 -6421737 % S4 -20776209 % S6 -9443763 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 1516b56a8074 | screen_failed | S2 -6469736 % S4 -20931497 % S6 -9514351 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 934aa3c596ea | screen_failed | S2 -6690200 % S4 -21644766 % S6 -9838532 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 7ad6786f40a7 | screen_failed | S2 -6469722 % S4 -20931454 % S6 -9514320 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 7ce1ae6b6989 | screen_failed | S2 -6430428 % S4 -20804327 % S6 -9456552 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 4b89d860db20 | screen_failed | S2 -6433091 % S4 -20812942 % S6 -9460449 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | e3c8cc579a5f | screen_failed | S2 -440491 % S4 -1425119 % S6 -648147 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 707a5c96d4ce | screen_failed | S2 -440491 % S4 -1425119 % S6 -648147 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 07711a4633b8 | screen_failed | S2 -440480 % S4 -1425095 % S6 -648111 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 73b84688a04f | screen_failed | S2 -264246 % S4 -854915 % S6 -388974 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 0d89a5c9e0c8 | screen_failed | S2 -206880 % S4 -669316 % S6 -304995 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | f87524c91ecc | screen_failed | S2 -5301634 % S4 -17152344 % S6 -8028748 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 05ad179b8e45 | screen_failed | S2 -440491 % S4 -1425119 % S6 -648147 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 9ad52075d055 | screen_failed | S2 -438217 % S4 -1417761 % S6 -645170 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 9b8fa4ee327c | screen_failed | S2 -281604 % S4 -911071 % S6 -414874 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | c8511bf18e6c | screen_failed | S2 -461821 % S4 -1494127 % S6 -679879 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 7814865464d1 | screen_failed | S2 -6229139 % S4 -20153097 % S6 -9160585 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 7861274ec7f9 | screen_failed | S2 -439994 % S4 -1423512 % S6 -647783 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 47da604bc5c7 | screen_failed | S2 -6396677 % S4 -20695132 % S6 -9406923 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | f992843a7626 | screen_failed | S2 -440041 % S4 -1423662 % S6 -648217 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 6f83647ff1be | screen_failed | S2 -283138 % S4 -916034 % S6 -417130 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 9d016f134e80 | screen_failed | S2 -347119 % S4 -1123032 % S6 -511212 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 00311014b55b | screen_failed | S2 -263234 % S4 -851639 % S6 -387862 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 6ba0ce729344 | screen_failed | S2 -6132534 % S4 -19840552 % S6 -9018519 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 24b7523df40c | screen_failed | S2 -296212 % S4 -958331 % S6 -436354 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 3062a1ed202d | screen_failed | S2 -439994 % S4 -1423512 % S6 -647783 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | dad5f1fd129d | screen_failed | S2 -1008 % S4 -3263 % S6 -1875 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 1d9a664504ef | screen_failed | S2 -5260451 % S4 -17019108 % S6 -7965936 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | ef983b0b0292 | screen_failed | S2 -6144961 % S4 -19880757 % S6 -9036759 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | d64bfd1fefd2 | screen_failed | S2 -1008 % S4 -3263 % S6 -1875 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 42a1f459f0cb | screen_failed | S2 -503 % S4 -1629 % S6 -1132 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | abfe8b653144 | screen_failed | S2 -35136 % S4 -113670 % S6 -53448 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 1712f7a56013 | screen_failed | S2 -6606529 % S4 -21374064 % S6 -9715494 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 24ba7f6ec411 | screen_failed | S2 -790 % S4 -2555 % S6 -1553 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 3cb5e7c5b3b5 | screen_failed | S2 -855 % S4 -2765 % S6 -1649 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 8e558b7e30c3 | screen_failed | S2 -681 % S4 -2205 % S6 -1394 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | b08ff8168866 | screen_failed | S2 -1008 % S4 -3263 % S6 -1875 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | fa2fe52c3e66 | screen_failed | S2 -695 % S4 -2249 % S6 -1414 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 6b65ef4d8f18 | screen_failed | S2 -943 % S4 -3049 % S6 -1386 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | c25cb96e515a | screen_failed | S2 -903 % S4 -2922 % S6 -1346 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 335711e91a80 | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 8824dba70f1e | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 4970daee9bbb | screen_failed | S2 -944 % S4 -3053 % S6 -1780 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 822fa5ba5fa7 | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | dfbba5729b0b | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | e430868def74 | screen_failed | S2 -542 % S4 -1755 % S6 -1190 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 550416d2468d | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 23856fdfa997 | screen_failed | S2 -5255711 % S4 -17003772 % S6 -7959596 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | c7489ca6e494 | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 670102ab55d3 | screen_failed | S2 -492 % S4 -1592 % S6 -1115 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | d5bee40df748 | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 07a16b912634 | screen_failed | S2 -921 % S4 -2980 % S6 -1764 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 33ac6abd77ab | screen_failed | S2 -713 % S4 -2306 % S6 -1439 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 6a16a6e5c519 | screen_failed | S2 -150461 % S4 -486787 % S6 -221649 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 9774b7cae130 | screen_failed | S2 -1009 % S4 -3266 % S6 -1876 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 98c2d2b2b3f6 | screen_failed | S2 -509 % S4 -1647 % S6 -1141 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | d799d3bfd3ca | screen_failed | S2 -491 % S4 -1587 % S6 -1113 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 926b553643f3 | screen_failed | S2 -578 % S4 -1870 % S6 -1241 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 2ad5522cebd1 | screen_failed | S2 -753 % S4 -2438 % S6 -1498 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 9a7bf9e04f42 | screen_failed | S2 -522 % S4 -1688 % S6 -1159 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | f1c63a296015 | screen_failed | S2 -533 % S4 -1726 % S6 -1176 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 2367d5f876ec | screen_failed | S2 -839 % S4 -2714 % S6 -1628 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | f0e87b9e74dc | screen_failed | S2 -1009 % S4 -3264 % S6 -1875 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 9b9ce8449842 | screen_failed | S2 -1009 % S4 -3265 % S6 -1876 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 0cb9aac1ac11 | screen_failed | S2 -519 % S4 -1679 % S6 -1157 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | cdf6f76492e3 | screen_failed | S2 -517 % S4 -1673 % S6 -1152 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 2c7e13cd53c9 | screen_failed | S2 -628 % S4 -2032 % S6 -1315 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 47b5811a0ccb | screen_failed | S2 -1042 % S4 -3371 % S6 -1924 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 7c2d43b4f64b | screen_failed | S2 -994 % S4 -3215 % S6 -1853 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | fc1f343c5c93 | screen_failed | S2 -549 % S4 -1775 % S6 -1198 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | e64cd7bccd98 | screen_failed | S2 -1042 % S4 -3372 % S6 -1924 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 552c86f0fe08 | screen_failed | S2 -601 % S4 -1942 % S6 -1279 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 4f84d3799041 | screen_failed | S2 -783 % S4 -2534 % S6 -1560 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | e085875e6aec | screen_failed | S2 -512 % S4 -1654 % S6 -756 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | f8d530675ecc | screen_failed | S2 -1040 % S4 -3363 % S6 -1924 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 84fe951b1469 | screen_failed | S2 -558 % S4 -1805 % S6 -1212 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 1d478b4ba28a | screen_failed | S2 -2361 % S4 -7246 % S6 -3229 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 6c5211a86475 | screen_failed | S2 -1024 % S4 -3331 % S6 -2788 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 3fe0b7fec964 | screen_failed | S2 -1021 % S4 -3305 % S6 -1524 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | f5ed8d141f5c | screen_failed | S2 -510 % S4 -1650 % S6 -754 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 675ed4f3cce4 | screen_failed | S2 -1141967 % S4 -3694598 % S6 -2093271 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 45fd86e73ea6 | screen_failed | S2 -1018 % S4 -3294 % S6 -1502 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | b15597eb3ae9 | screen_failed | S2 -84035 % S4 -271860 % S6 -357537 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 9057aeeb5cff | screen_failed | S2 -3687 % S4 -11980 % S6 -6172 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 12cf899fc5a4 | screen_failed | S2 -507 % S4 -1641 % S6 -750 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | b31216bf80ef | screen_failed | S2 -667 % S4 -2147 % S6 -969 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 2bf7db313ca6 | screen_failed | S2 -945158 % S4 -3057863 % S6 -2057645 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 8c55f19fecd1 | screen_failed | S2 -719 % S4 -2326 % S6 -1062 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 6f7bde41c36b | screen_failed | S2 -613883 % S4 -1986088 % S6 -1073475 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 85d1fcb97c27 | screen_failed | S2 -1055 % S4 -3379 % S6 -1530 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | a9d035e30660 | screen_failed | S2 -878 % S4 -2802 % S6 -1278 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 480a0d673702 | screen_failed | S2 -802 % S4 -2605 % S6 -1155 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | c80c6c271a8d | screen_failed | S2 -893 % S4 -2898 % S6 -1311 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | ce6cd9841345 | screen_failed | S2 -581 % S4 -1845 % S6 -824 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 74b131875090 | screen_failed | S2 -1096 % S4 -3471 % S6 -1547 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 178e7c83bdef | screen_failed | S2 -621 % S4 -1980 % S6 -889 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 761ccbfdb450 | screen_failed | S2 -847 % S4 -2705 % S6 -1204 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | decf499d8c01 | screen_failed | S2 -941 % S4 -3011 % S6 -1338 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 5df99b48b2d2 | screen_failed | S2 -222 % S4 -718 % S6 -327 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 261f0d92f7f2 | screen_failed | S2 -710 % S4 -2263 % S6 -1004 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | dce7730e612d | screen_failed | S2 -223 % S4 -722 % S6 -328 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | a457279230bd | screen_failed | S2 -222 % S4 -718 % S6 -327 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 114c9f12066a | screen_failed | S2 -83753 % S4 -270950 % S6 -357209 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | ce8cea893d46 | screen_failed | S2 -223 % S4 -720 % S6 -328 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | ef901f33842c | screen_failed | S2 -239 % S4 -745 % S6 -421 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 36092141b887 | screen_failed | S2 -224 % S4 -725 % S6 -329 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 3a8e1f285cbc | screen_failed | S2 -234 % S4 -742 % S6 -343 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 37dfc705c6fa | screen_failed | S2 -223 % S4 -720 % S6 -328 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | b036f366f22f | screen_failed | S2 -734 % S4 -2373 % S6 -663 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 22f0a94a62a5 | screen_failed | S2 -220 % S4 -713 % S6 -324 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | a83aba618b78 | screen_failed | S2 -223 % S4 -720 % S6 -328 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 8685f62f258f | screen_failed | S2 -298568 % S4 -965953 % S6 -932535 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 5658ae646e4b | screen_failed | S2 -220 % S4 -713 % S6 -324 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 58398e8f865d | screen_failed | S2 -221 % S4 -715 % S6 -325 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | a0db18b8b9b7 | screen_failed | S2 -251 % S4 -786 % S6 -358 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 88a632d39aff | screen_failed | S2 -220 % S4 -713 % S6 -324 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | b6b312b7dd6e | screen_failed | S2 -220 % S4 -712 % S6 -318 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 4183a78ed0a7 | screen_failed | S2 -220 % S4 -712 % S6 -324 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 619cf62bee99 | screen_failed | S2 -3280 % S4 -10586 % S6 -4845 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 47b8f4b35fb9 | screen_failed | S2 -222 % S4 -717 % S6 -316 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 4556d7051d6f | screen_failed | S2 -220 % S4 -712 % S6 -319 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | e8059c0463cb | screen_failed | S2 -140 % S4 -579 % S6 -261 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | b3b7353c7961 | screen_failed | S2 -1700 % S4 -5473 % S6 -2522 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 095d35ce17ff | screen_failed | S2 -219 % S4 -710 % S6 -310 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 49aabe6e3d96 | screen_failed | S2 -2164 % S4 -6947 % S6 -3232 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | d4c1c3b979e1 | screen_failed | S2 -178 % S4 -641 % S6 -307 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 478efb6320fc | screen_failed | S2 -208 % S4 -726 % S6 -354 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 886c3170bb4c | screen_failed | S2 -150 % S4 -603 % S6 -210 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 8af94ecb8946 | screen_failed | S2 -180 % S4 -637 % S6 -291 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 7cb5deb4d3d8 | screen_failed | S2 -186 % S4 -608 % S6 -310 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 7ff2b992aa92 | screen_failed | S2 -190 % S4 -668 % S6 -301 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 581b4f6d089f | screen_failed | S2 -237 % S4 -753 % S6 -378 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 4b9cfdd8a75e | screen_failed | S2 -32 % S4 -355 % S6 -47 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 78625747cdc3 | screen_failed | S2 -239 % S4 -752 % S6 -374 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 9598c5405195 | screen_failed | S2 -145 % S4 -575 % S6 -254 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 562d3bfda6a2 | screen_failed | S2 -79 % S4 -442 % S6 -99 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 53ba726962dd | screen_failed | S2 -176 % S4 -631 % S6 -271 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 8875619f2062 | screen_failed | S2 -241 % S4 -780 % S6 -747 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 5054d939e1ce | screen_failed | S2 -52 % S4 -394 % S6 -70 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 005f283548c6 | screen_failed | S2 -102 % S4 -493 % S6 -166 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 65bb06cc8999 | screen_failed | S2 -84 % S4 -456 % S6 -150 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 85cf975f785e | screen_failed | S2 -66 % S4 -418 % S6 -90 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 34cfdaf3be31 | screen_failed | S2 -225 % S4 -729 % S6 -366 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | ab646fb8444a | screen_failed | S2 -207 % S4 -691 % S6 -331 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 01bb6543ae90 | screen_failed | S2 -184 % S4 -649 % S6 -301 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 0c2b8007e54b | screen_failed | S2 -224 % S4 -724 % S6 -366 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 51ff166754c1 | screen_failed | S2 -153 % S4 -679 % S6 -155 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 726ab427125a | screen_failed | S2 -121 % S4 -526 % S6 -194 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 12b9ddaa6ead | screen_failed | S2 -199 % S4 -698 % S6 -299 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 89bca3a4c784 | screen_failed | S2 -54 % S4 -397 % S6 -82 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 4996bde9df24 | screen_failed | S2 -155 % S4 -594 % S6 -253 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 3b6614c335de | screen_failed | S2 -242 % S4 -782 % S6 -747 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 0c9ebf932b46 | screen_failed | S2 -73 % S4 -434 % S6 -115 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 66e0471b14ad | screen_failed | S2 -224 % S4 -724 % S6 -365 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 24accd1cd832 | screen_failed | S2 -125 % S4 -535 % S6 -203 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 133aa8dfe360 | screen_failed | S2 -141 % S4 -564 % S6 -227 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | fae402a7efe2 | screen_failed | S2 -157 % S4 -689 % S6 -152 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 876df9a2a6fe | screen_failed | S2 -201 % S4 -701 % S6 -318 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 30ba66a57b26 | screen_failed | S2 -68 % S4 -425 % S6 -107 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | eb58b66f1557 | screen_failed | S2 -2966892 % S4 -9598769 % S6 -4875797 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 8e2b3cd51b9d | evaluated | S2 340 % S4 621 % S6 853 % | c0001 | 0/6 | 6.44 | pinned |
| 58 | 2 | sa-173 | new_topology | 126f18dc95ac | evaluated | S2 809 % S4 1242 % S6 1325 % | c0002 | 0/6 | 4.41 | pinned |
| 58 | 3 | sa-174 | new_topology | 386b416484de | screen_failed | S2 -173 % S4 -625 % S6 -303 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | fa5b2c87ee41 | screen_failed | S2 -236 % S4 -751 % S6 -397 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 48c47872ae3e | evaluated | S2 499 % S4 814 % S6 979 % | c0003 | 0/6 | -5.54 | pinned |
| 59 | 3 | sa-177 | new_topology | b03114179d03 | evaluated | S2 267 % S4 534 % S6 753 % | c0004 | 0/6 | 6.44 | pinned |
| 60 | 1 | sa-178 | new_topology | b677da7aa392 | evaluated | S2 523 % S4 888 % S6 894 % | c0005 | 0/6 | 6.43 | pinned |
| 60 | 2 | sa-179 | new_topology | 90988a99d4ed | screen_failed | S2 -225 % S4 -729 % S6 -349 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | af15726129fb | evaluated | S2 576 % S4 1040 % S6 928 % | c0006 | 0/6 | 4.38 | pinned |
| 61 | 1 | sa-181 | new_topology | 9fb5e3723559 | screen_failed | S2 -236 % S4 -750 % S6 -377 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 395d4593794c | evaluated | S2 151 % S4 143 % S6 1024 % | c0007 | 0/6 | 5.05 | pinned |
| 61 | 3 | sa-183 | new_topology | 1aa5be054f5b | evaluated | S2 507 % S4 1234 % S6 1109 % | c0008 | 0/6 | 5.07 | pinned |
| 62 | 1 | sa-184 | new_topology | 4ff55796b594 | screen_failed | S2 -240 % S4 -775 % S6 -695 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 52f25304d9bb | screen_failed | S2 278 % S4 -370 % S6 1016 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | a30e6141f7f3 | evaluated | S2 145 % S4 277 % S6 527 % | c0009 | 0/6 | 5.02 | pinned |
| 63 | 1 | sa-187 | new_topology | 6987c436af53 | evaluated | S2 122 % S4 109 % S6 360 % | c0010 | 0/6 | 5.15 | pinned |
| 63 | 2 | sa-188 | new_topology | 72e13561cb3c | evaluated | S2 516 % S4 888 % S6 1000 % | c0011 | 0/6 | 4.38 | pinned |
| 63 | 3 | sa-189 | new_topology | a5489f564b6c | evaluated | S2 123 % S4 284 % S6 510 % | c0012 | 0/6 | 4.81 | pinned |
| 64 | 1 | sa-190 | new_topology | bae0b9b3fa58 | evaluated | S2 304 % S4 604 % S6 828 % | c0013 | 0/6 | 4.70 | pinned |
| 64 | 2 | sa-191 | new_topology | fcbf5601bdc9 | screen_failed | S2 -368 % S4 -1345 % S6 -394 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 715a328b0f17 | evaluated | S2 332 % S4 613 % S6 834 % | c0014 | 0/6 | 6.43 | pinned |
| 65 | 1 | sa-193 | new_topology | f088323bb0dd | evaluated | S2 423 % S4 754 % S6 938 % | c0015 | 0/6 | -5.70 | pinned |
| 65 | 2 | sa-194 | new_topology | 2b74c4663c29 | evaluated | S2 375 % S4 707 % S6 904 % | c0016 | 0/6 | 6.44 | pinned |
| 65 | 3 | sa-195 | new_topology | 5f5f69be6496 | evaluated | S2 114 % S4 252 % S6 453 % | c0017 | 0/6 | 4.82 | pinned |
| 66 | 1 | sa-196 | new_topology | f6f69419147d | screen_failed | S2 262 % S4 -464 % S6 979 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 947468d1c687 | evaluated | S2 561 % S4 944 % S6 1083 % | c0018 | 0/6 | 4.40 | pinned |
| 66 | 3 | sa-198 | new_topology | a8f2bbc201e7 | evaluated | S2 122 % S4 283 % S6 511 % | c0019 | 0/6 | 4.81 | pinned |
| 67 | 1 | sa-199 | new_topology | abd7c386f95e | screen_failed | S2 -240 % S4 -776 % S6 -709 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | da82c970ed25 | evaluated | S2 209 % S4 471 % S6 672 % | c0020 | 0/6 | 4.36 | pinned |
| 67 | 3 | sa-201 | new_topology | 1bf42a70c0ae | evaluated | S2 225 % S4 468 % S6 528 % | c0021 | 0/6 | 5.39 | pinned |
| 68 | 1 | sa-202 | new_topology | 9517c9a95c3c | evaluated | S2 543 % S4 915 % S6 1061 % | c0022 | 0/6 | 4.41 | pinned |
| 68 | 2 | sa-203 | new_topology | 997415a09538 | screen_failed | S2 -243 % S4 -787 % S6 -767 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 5ff084327ba2 | evaluated | S2 337 % S4 644 % S6 694 % | c0023 | 0/6 | 4.45 | pinned |
| 69 | 1 | sa-205 | new_topology | a9865a4086da | evaluated | S2 123 % S4 284 % S6 512 % | c0024 | 0/6 | 4.81 | pinned |
| 69 | 2 | sa-206 | new_topology | 2250b5027974 | screen_failed | S2 -240 % S4 -777 % S6 -715 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | cb8f6bbe8693 | screen_failed | S2 230 % S4 -568 % S6 1113 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 591a585d6a9d | evaluated | S2 471 % S4 749 % S6 1061 % | c0025 | 0/6 | 4.41 | pinned |
| 70 | 2 | sa-209 | new_topology | f675295e65f1 | screen_failed | S2 -242 % S4 -785 % S6 -766 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 74b2e6f9986b | evaluated | S2 523 % S4 894 % S6 1046 % | c0026 | 0/6 | -5.70 | pinned |
| 71 | 1 | sa-211 | new_topology | dccfc1657806 | screen_failed | S2 -26 % S4 -238 % S6 -69 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 3872f364f8b8 | screen_failed | S2 -218 % S4 -702 % S6 -328 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 99cd2ac030fb | screen_failed | S2 296 % S4 -443 % S6 1199 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 2d9972795fb1 | evaluated | S2 453 % S4 714 % S6 848 % | c0027 | 0/6 | 5.31 | pinned |
| 72 | 2 | sa-215 | new_topology | d6c286bb8864 | evaluated | S2 470 % S4 783 % S6 955 % | c0028 | 0/6 | 5.01 | pinned |
| 72 | 3 | sa-216 | new_topology | 6a6c8fc7a4e4 | evaluated | S2 475 % S4 832 % S6 1000 % | c0029 | 0/6 | 6.43 | pinned |
| 73 | 1 | sa-217 | new_topology | 1c3bf6c8bcd2 | evaluated | S2 288 % S4 582 % S6 797 % | c0030 | 0/6 | 5.25 | pinned |
| 73 | 2 | sa-218 | new_topology | c1c23cccc208 | evaluated | S2 504 % S4 815 % S6 966 % | c0031 | 0/6 | 6.44 | pinned |
| 73 | 3 | sa-219 | new_topology | d452f9b3c297 | evaluated | S2 103 % S4 220 % S6 425 % | c0032 | 0/6 | 4.82 | pinned |
| 74 | 1 | sa-220 | new_topology | d9b4d9b73ec9 | evaluated | S2 473 % S4 828 % S6 999 % | c0033 | 0/6 | 4.41 | pinned |
| 74 | 2 | sa-221 | new_topology | 9e26e1838372 | evaluated | S2 467 % S4 791 % S6 969 % | c0034 | 0/6 | 4.38 | pinned |
| 74 | 3 | sa-222 | new_topology | f097a9c1524a | evaluated | S2 518 % S4 877 % S6 1048 % | c0035 | 0/6 | 5.03 | pinned |
| 75 | 1 | sa-223 | new_topology | fd48a54d4eda | evaluated | S2 504 % S4 861 % S6 1018 % | c0036 | 0/6 | 4.38 | pinned |
| 75 | 2 | sa-224 | new_topology | 11bbf72fa5da | screen_failed | S2 -222 % S4 -722 % S6 -345 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | 2fa2b40e3e54 | evaluated | S2 166 % S4 357 % S6 573 % | c0037 | 0/6 | 6.44 | pinned |
| 76 | 1 | sa-226 | new_topology | 4ac64993366e | screen_failed | S2 -5629137 % S4 -18211941 % S6 -8278177 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 2cc65123a1b6 | screen_failed | S2 -222 % S4 -720 % S6 -344 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | a1dc60baa5aa | evaluated | S2 486 % S4 861 % S6 997 % | c0038 | 0/6 | 4.42 | pinned |
| 77 | 1 | sa-229 | new_topology | 24905a22253b | screen_failed | S2 -243 % S4 -786 % S6 -767 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | fca541c367cd | screen_failed | S2 -223 % S4 -722 % S6 -347 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | f9ff41b6fee3 | evaluated | S2 537 % S4 911 % S6 1056 % | c0039 | 0/6 | 4.34 | pinned |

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
| 57 | 1 | 0 | - |
| 58 | 1 | 0 | - |
| 59 | 1 | 0 | - |
| 60 | 1 | 0 | - |
| 61 | 1 | 0 | - |
| 62 | 1 | 0 | - |
| 63 | 1 | 0 | - |
| 64 | 1 | 0 | - |
| 65 | 1 | 0 | - |
| 66 | 1 | 0 | - |
| 67 | 1 | 0 | - |
| 68 | 1 | 0 | - |
| 69 | 1 | 0 | - |
| 70 | 1 | 0 | - |
| 71 | 1 | 0 | - |
| 72 | 1 | 0 | - |
| 73 | 1 | 0 | - |
| 74 | 1 | 0 | - |
| 75 | 1 | 0 | - |
| 76 | 1 | 0 | - |
| 77 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

40 designs evaluated on the search conditions, 39 distinct structures (excluding the reference).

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

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2277 s |
| model calls | 77 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3179 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13878 s |
| simulation wall time | 2272 s |
| screening simulations | 2775 |
| screening wall time | 1757 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 231 / 0 / 0 |
| structures / passed the screen | 231 / 39 |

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
