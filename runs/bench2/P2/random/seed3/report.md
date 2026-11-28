# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P2/random/seed3`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 4.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 5.5 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 4.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 100 | 25 | 2.2e+03 | 27 |
| S2 | search | heavy load | 60 | 100 | 25 | 1e+03 | 27 |
| S3 | search | strong excitation, light load | 120 | 100 | 25 | 1e+04 | 27 |
| S4 | search | weak excitation | 40 | 100 | 25 | 4.7e+03 | 27 |
| S5 | search | low frequency | 50 | 80 | 25 | 3.3e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 100 | 30 | 2.2e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 45 | 100 | 25 | 3.3e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 120 | 21.2 | 1.5e+03 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 100 | 25 | 2.2e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 100 | 25 | 1.5e+03 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | random-001 | new_topology | b466296f34ac | screen_failed | S2 -861067 % S4 -4047014 % S6 -1913098 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -980714 % S4 -4609355 % S6 -2157571 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | a6b341814b25 | screen_failed | S2 -693923 % S4 -3261436 % S6 -1526630 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -45 % S4 -211 % S6 -100 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | c641a232004f | screen_failed | S2 -932466 % S4 -4382588 % S6 -2051424 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a47f4597007f | screen_failed | S2 -759592 % S4 -3570082 % S6 -1671102 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 413552cb3f88 | screen_failed | S2 -17917 % S4 -84208 % S6 -39416 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | be27ee7fb590 | screen_failed | S2 -657895 % S4 -3092105 % S6 -1447368 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | ef7e75da4679 | screen_failed |  | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -824 % S4 -3870 % S6 -1820 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | afe647364fb7 | screen_failed | S2 -671883 % S4 -3157852 % S6 -1509868 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 9cf543930737 | screen_failed | S2 -74264 % S4 -349039 % S6 -177732 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8d291ea9ab28 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3c0ffef05f15 | screen_failed | S2 -967163 % S4 -4545666 % S6 -2127759 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d4cbb8a7975d | screen_failed | S2 -761036 % S4 -3576867 % S6 -1695941 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 0b9187e265e0 | screen_failed | S2 -709782 % S4 -3335977 % S6 -1577236 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | a0085d0e27a3 | screen_failed | S2 -2133 % S4 -10028 % S6 -4791 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | c9ba8c87e33d | screen_failed | S2 -914 % S4 -4287 % S6 -2081 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 19776fe249bc | screen_failed | S2 -680652 % S4 -3199068 % S6 -1497434 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 952f2a8970e1 | screen_failed | S2 -5 % S4 -25 % S6 -12 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 45a5b5ebf603 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6a32330a6fd1 | screen_failed | S2 -269440 % S4 -1266217 % S6 -592749 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 602f7970b85f | screen_failed | S2 -932277 % S4 -4381702 % S6 -2063365 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 7d501f340bbd | screen_failed | S2 -988931 % S4 -4647977 % S6 -2175649 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 42992e61192d | screen_failed | S2 -651173 % S4 -3060511 % S6 -1463359 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | d7c1a9194f20 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 991c336e5073 | screen_failed | S2 -702262 % S4 -3300632 % S6 -1585691 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 99840fe6d33e | screen_failed | S2 -978410 % S4 -4598528 % S6 -2152503 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | cfeb44378c45 | screen_failed |  | - | - | - | sim_failed |
| 11 | 1 | random-031 | new_topology | 89f6f62750ec | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cfa39c330741 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 330687c239ac | screen_failed | S2 -715103 % S4 -3360984 % S6 -1573227 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fc2c03147228 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3b291627c800 | screen_failed | S2 -38 % S4 -180 % S6 -83 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 75e063d14d4d | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 4ed1f76e7b16 | screen_failed | S2 -128379 % S4 -603383 % S6 -282435 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d0b8efd34b9a | screen_failed | S6 -8061 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 26415db7df5a | screen_failed | S2 -959136 % S4 -4507941 % S6 -2110100 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d1a0cc7f42f9 | screen_failed | S2 -811235 % S4 -3812809 % S6 -1807675 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5a6e64d502b7 | screen_failed | S2 -2048 % S4 -9612 % S6 -4656 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | dff7809213d1 | screen_failed | S2 -799337 % S4 -3756883 % S6 -1758549 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c60ffa90543b | screen_failed | S2 -6474 % S4 -30335 % S6 -14226 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5b4e9b835fd7 | screen_failed | S2 103 % S4 -119 % S6 99 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 787409c6be63 | screen_failed | S2 -8 % S4 -30 % S6 -18 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | b34ff2b616d2 | screen_failed | S2 -89 % S4 -398 % S6 -197 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 9acc9326aae6 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f9d7c2d60072 | screen_failed | S2 -520629 % S4 -2446956 % S6 -1199227 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb29a017226c | screen_failed | S2 -15 % S4 -67 % S6 -34 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 1b1fce089b21 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 82905a444399 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | c2849596426c | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 99375913ed3b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | ee48376a26da | screen_failed | S2 -534397 % S4 -2511666 % S6 -1200699 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 021c19029aad | screen_failed |  | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 502184d8c88a | screen_failed | S6 -63 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 34078d0f619d | screen_failed | S2 -971787 % S4 -4567397 % S6 -2137930 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c607c31468d6 | screen_failed | S2 -198362 % S4 -932232 % S6 -425061 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cad1e7c14b3f | screen_failed | S2 -7540 % S4 -35416 % S6 -16941 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 44cf760504c8 | screen_failed | S2 -14319 % S4 -67299 % S6 -31503 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 81058fd154c6 | screen_failed | S2 -189931 % S4 -892673 % S6 -407035 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | 17c72aba1b26 | screen_failed | S2 -753222 % S4 -3540143 % S6 -1708208 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 8184b63e880c | screen_failed | S2 -585324 % S4 -2751021 % S6 -1322533 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 34aced1cde75 | screen_failed | S2 -233 % S4 -1097 % S6 -513 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | f50201f01224 | screen_failed |  | - | - | - | sim_failed |
| 22 | 3 | random-066 | new_topology | d3e7d2d9b7c6 | screen_failed | S2 -829231 % S4 -3897388 % S6 -1824309 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | e646f415f0ff | screen_failed | S2 -2372 % S4 -11148 % S6 -5261 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 640086ab7c35 | screen_failed | S2 -940831 % S4 -4421904 % S6 -2069828 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f9749907b2cc | screen_failed | S2 -6054 % S4 -28454 % S6 -13319 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 3e681d1e7673 | screen_failed | S2 -81 % S4 -376 % S6 -91 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | cb242f70e39b | screen_failed | S2 -672475 % S4 -3160633 % S6 -1479445 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 5e404a48e9c5 | screen_failed | S2 -777254 % S4 -3653001 % S6 -1727106 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | b5b475c5630b | screen_failed | S2 -628737 % S4 -2955062 % S6 -1401422 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3e21467759b4 | screen_failed | S2 -76 % S4 -358 % S6 -169 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e8452a3cebdc | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 9c06c9161697 | screen_failed | S2 -37180 % S4 -174746 % S6 -88039 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 4498603ee30d | screen_failed | S2 -668145 % S4 -3140282 % S6 -1515978 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 836ffd999714 | screen_failed | S2 -334 % S4 -1569 % S6 -734 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8467a548d6be | screen_failed | S2 -303992 % S4 -1428762 % S6 -668782 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 51a55b11b87b | screen_failed | S2 -1 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 43f4c775d61d | screen_failed |  | - | - | - | sim_failed |
| 28 | 1 | random-082 | new_topology | f883c60fa0db | screen_failed | S2 -721236 % S4 -3389809 % S6 -1598952 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 693bee67a745 | screen_failed | S2 -607678 % S4 -2856087 % S6 -1350481 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | ff1ec545fd2f | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 82a03e57e92f | screen_failed | S2 -341989 % S4 -1607348 % S6 -789241 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 57f4918ee939 | screen_failed | S2 -870198 % S4 -4089929 % S6 -1914435 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 572b944e8741 | screen_failed | S2 -544 % S4 -2560 % S6 -1198 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | e15077b600f3 | screen_failed | S2 -14 % S4 -64 % S6 -66 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 3d6a1b57dd09 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a75878952b82 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 9e10a986805f | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | random-092 | new_topology | 4e3786556caa | screen_failed | S2 -2801 % S4 -13164 % S6 -6162 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 592c8c0711e5 | screen_failed | S2 -519806 % S4 -2443088 % S6 -1197497 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ddd811ccf0d8 | screen_failed | S2 -792700 % S4 -3725660 % S6 -1766421 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 57387e15cecf | screen_failed | S2 -960065 % S4 -4512305 % S6 -2112143 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f583561ac650 | screen_failed | S2 -59 % S4 -277 % S6 -129 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 18aff6cef81f | screen_failed | S2 -13 % S4 -60 % S6 -63 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | ac4c75a3d819 | screen_failed | S2 -965874 % S4 -4539606 % S6 -2124922 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 778a491420ca | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 1a55ffd0e342 | screen_failed | S2 -827334 % S4 -3888468 % S6 -1841689 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 9aa159d629e9 | screen_failed | S2 -374 % S4 -1758 % S6 -991 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 113c16110679 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | a1dd68873a47 | screen_failed | S2 -114427 % S4 -537810 % S6 -254547 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6342eb4e86b9 | screen_failed | S2 -1394 % S4 -6549 % S6 -3041 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | f04041af93de | screen_failed | S2 -828540 % S4 -3894136 % S6 -1863103 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 6886a3ae23b5 | screen_failed | S2 -104 % S4 -489 % S6 -229 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 2aaf54208275 | screen_failed | S2 -46782 % S4 -219877 % S6 -104604 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a5fe5e1e1dc4 | screen_failed | S2 -200133 % S4 -940626 % S6 -428888 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 5a326c4553af | screen_failed |  | - | - | - | sim_failed |
| 37 | 2 | random-110 | new_topology | 9779d65588d5 | screen_failed | S2 -967699 % S4 -4548188 % S6 -2128939 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 3eeae79f6077 | screen_failed | S2 -816 % S4 -3833 % S6 -1794 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | e5c8f64a6bec | screen_failed | S2 -93 % S4 -435 % S6 -204 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | c5fdd9883036 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 30761ae606ab | screen_failed | S2 -932227 % S4 -4381468 % S6 -2050900 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 4d6c01cc295b | screen_failed | S2 -14 % S4 -66 % S6 -62 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 4d1d89e152b9 | screen_failed | S2 -921675 % S4 -4331876 % S6 -2032353 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | a960836572f0 | screen_failed | S2 -6 % S4 -30 % S6 -48 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | c63735fafc4c | screen_failed | S2 -119980 % S4 -563916 % S6 -266706 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | ee4a328911b9 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 380a0735ac73 | screen_failed | S2 -279809 % S4 -1315102 % S6 -615580 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 8db9783576f3 | screen_failed | S2 -504616 % S4 -2371694 % S6 -1134262 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | e1b1925014aa | screen_failed | S2 -614200 % S4 -2886740 % S6 -1360902 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | dde0bdb702f3 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 67a12e0159b2 | screen_failed | S2 -697294 % S4 -3277282 % S6 -1545930 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 604cf1816a29 | screen_failed | S2 -9 % S4 -58 % S6 -56 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 9ee0c4a57474 | screen_failed | S2 -181 % S4 -851 % S6 -405 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30e0205803c0 | screen_failed | S2 -134740 % S4 -633279 % S6 -305661 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | bb1a87887704 | screen_failed | S2 -751826 % S4 -3533580 % S6 -1694772 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d4df618af710 | screen_failed | S2 -4967 % S4 -23343 % S6 -10926 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 89b987cfbe25 | screen_failed | S2 -137541 % S4 -646443 % S6 -311919 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 9b09914e651f | screen_failed | S2 -2 % S4 -10 % S6 -39 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | cc02e1566607 | screen_failed | S2 -4356 % S4 -20473 % S6 -9760 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 6cb43a3d4dc9 | screen_failed | S2 -362 % S4 -1700 % S6 -796 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | a5a39e3e2202 | screen_failed | S2 -979854 % S4 -4605314 % S6 -2155679 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e27a21b4b19f | screen_failed | S2 -37 % S4 -174 % S6 -81 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 9a11bbf0801d | screen_failed | S2 -15 % S4 -71 % S6 -69 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 1a35bcbc3b5d | screen_failed | S2 -960091 % S4 -4512430 % S6 -2112201 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 1f57b304e113 | screen_failed | S2 -968207 % S4 -4550573 % S6 -2130056 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 98f3d84ef578 | screen_failed | S2 -155 % S4 -727 % S6 -351 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | f25a31afb634 | screen_failed | S2 6 % S4 -0 % S6 2 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 13a2d70a0cf1 | screen_failed | S2 3 % S4 -55 % S6 16 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c6d2736dbf4e | screen_failed | S2 89 % S4 -58 % S6 -0 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | ddb57b25a1e5 | screen_failed | S2 -17 % S4 -79 % S6 -71 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f4df288dc8ea | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2d61d43e32d4 | screen_failed | S2 -812504 % S4 -3818729 % S6 -1810498 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 142908209429 | screen_failed | S2 -17 % S4 -83 % S6 -39 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | b52f6d812032 | screen_failed | S2 -962 % S4 -4521 % S6 -2116 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ffb6b8d39032 | screen_failed | S2 -78 % S4 -365 % S6 -209 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 4f8a77609480 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 78d6c9c53daf | screen_failed | S2 -244 % S4 -1149 % S6 -541 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 76907008ff8c | screen_failed | S2 -78 % S4 -368 % S6 -173 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b91e4a4a44d0 | screen_failed | S2 -876042 % S4 -4117400 % S6 -1946452 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1fd22031301a | screen_failed | S2 -865545 % S4 -4068005 % S6 -1906995 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 21b806a8ba13 | screen_failed | S2 -818293 % S4 -3845937 % S6 -1800248 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 29fe5d348d74 | screen_failed |  | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 93f6ee16b4f2 | screen_failed | S2 -5 % S4 -24 % S6 -15 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 9b4fccfc2fe8 | screen_failed | S2 -269 % S4 -1262 % S6 -591 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 6175a4a8f90d | screen_failed | S2 -126155 % S4 -592927 % S6 -284551 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | d78c4fff4a27 | screen_failed | S2 -74396 % S4 -349660 % S6 -163672 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 8048d0d1c534 | screen_failed | S2 -58 % S4 -271 % S6 -130 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | aecc39d72023 | screen_failed | S2 -16 % S4 -79 % S6 -37 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0e0e26edfbe2 | screen_failed | S2 -969849 % S4 -4558292 % S6 -2133669 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 4b64ca4e0370 | screen_failed | S2 -45904 % S4 -215528 % S6 -105469 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 6b0446f3ed97 | screen_failed | S2 -735 % S4 -3436 % S6 -1637 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | e4b035c2e64f | screen_failed | S2 -6577 % S4 -30913 % S6 -14470 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 86fcd70444ac | screen_failed | S2 -738 % S4 -3470 % S6 -1641 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e99bf21acb45 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | ddfce3b218fb | screen_failed | S2 -784628 % S4 -3687750 % S6 -1726181 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 9fad1f02bbff | screen_failed | S2 -447343 % S4 -2102776 % S6 -1016531 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 5ee63edfe693 | screen_failed | S2 -698989 % S4 -3285246 % S6 -1556439 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 41d6def72ce4 | screen_failed | S2 -58758 % S4 -276474 % S6 -131031 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 0043dcd4279f | screen_failed | S2 -785670 % S4 -3692651 % S6 -1750775 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 4cae86e6c49d | screen_failed | S2 -897133 % S4 -4216523 % S6 -1973698 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 2e83c8682bb0 | screen_failed | S2 -979267 % S4 -4602556 % S6 -2154388 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 072cc6ada6e9 | screen_failed | S2 -979700 % S4 -4604589 % S6 -2155340 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 92a327c40c4c | screen_failed | S2 -56893 % S4 -267399 % S6 -125277 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 28302409024c | screen_failed | S2 -8063 % S4 -37896 % S6 -17737 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 6d52cc5790fe | screen_failed | S2 -977086 % S4 -4592303 % S6 -2149588 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | dbe46bee4537 | screen_failed | S2 -886991 % S4 -4168857 % S6 -1970738 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 3aa281ee910d | screen_failed | S2 -25731 % S4 -120937 % S6 -56608 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 44457529640d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | d0def7ab9496 | screen_failed | S2 -269 % S4 -1273 % S6 -595 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 0750f841a189 | screen_failed | S2 -137478 % S4 -646148 % S6 -311780 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 4b023fcde2dc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | c8d7772348e3 | screen_failed | S2 -978384 % S4 -4598404 % S6 -2152444 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 0ef61d2d650f | screen_failed | S2 -1458 % S4 -6852 % S6 -3210 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 3398665e9b58 | screen_failed | S2 -108 % S4 -486 % S6 -245 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 274efbd9c293 | screen_failed | S2 -896647 % S4 -4214241 % S6 -1972624 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 5de8c735f9b4 | screen_failed | S2 -524085 % S4 -2463189 % S6 -1162265 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 368cd5ecb093 | screen_failed | S2 -3266 % S4 -15352 % S6 -7221 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 269f44fb9c53 | screen_failed | S2 -974137 % S4 -4578442 % S6 -2143101 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 2bb13a1d1d10 | screen_failed | S2 -12 % S4 -54 % S6 -29 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | d2e58ebb9068 | screen_failed | S2 -257672 % S4 -1211059 % S6 -566903 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | f4e7feb7f4f1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | cef6f44f63b4 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | dd4dd1d4b2d6 | screen_failed | S2 -870497 % S4 -4091316 % S6 -1925022 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | ae8c6e444e22 | screen_failed | S2 -263 % S4 -1237 % S6 -588 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | e97fea568c4a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 1b2a67b3c8dd | screen_failed | S2 -164470 % S4 -773009 % S6 -352654 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | cc7178c8e540 | screen_failed | S2 -942787 % S4 -4431100 % S6 -2074134 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 12738b7790b8 | screen_failed | S2 -2 % S4 -10 % S6 -74 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 65a0d9293f64 | screen_failed |  | - | - | - | sim_failed |
| 68 | 2 | random-203 | new_topology | 774c47288bb7 | screen_failed | S2 -821073 % S4 -3859045 % S6 -1844932 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 1596ba116844 | screen_failed | S2 -18616 % S4 -87494 % S6 -40953 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 8e84017b87bd | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | a189d4a0ef44 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 756d570d371a | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 72c2bde1e1ed | screen_failed | S2 -584047 % S4 -2745022 % S6 -1319515 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 1a65172d6c41 | screen_failed | S2 -33 % S4 -154 % S6 -72 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 0d2bde043cda | screen_failed | S2 -979357 % S4 -4602978 % S6 -2154586 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 18d2358fcf40 | screen_failed | S2 -10 % S4 -51 % S6 -25 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | c920ec442070 | screen_failed |  | - | - | - | sim_failed |
| 71 | 3 | random-213 | new_topology | fc84b48265d6 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 7e328cb1a21e | screen_failed | S2 -39 % S4 -58 % S6 -61 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | cffd860d9b50 | screen_failed | S2 -976687 % S4 -4590428 % S6 -2148711 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 761c330e2ba2 | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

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
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3741 s |
| model calls | 72 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2747 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20691 s |
| simulation wall time | 3740 s |
| screening simulations | 2577 |
| screening wall time | 3595 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 216 / 0 / 0 |
| structures / passed the screen | 216 / 0 |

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
