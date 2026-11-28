# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P3/random/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | b466296f34ac | screen_failed | S2 -5176645 % S4 -16747971 % S6 -7838750 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -6668857 % S4 -21575712 % S6 -9807142 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | a6b341814b25 | screen_failed | S2 -4718708 % S4 -15266409 % S6 -6939277 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -360 % S4 -1166 % S6 -542 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | c641a232004f | screen_failed | S2 -6340774 % S4 -20514268 % S6 -9324667 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a47f4597007f | screen_failed | S2 -5165223 % S4 -16711012 % S6 -7595915 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 413552cb3f88 | screen_failed | S2 -121944 % S4 -394526 % S6 -179330 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | be27ee7fb590 | screen_failed | S2 -4473684 % S4 -14473684 % S6 -6578947 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5204d2b556bf | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | ef7e75da4679 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -5629 % S4 -18221 % S6 -8357 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | afe647364fb7 | screen_failed | S2 -2183428 % S4 -7063088 % S6 -3598507 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 9cf543930737 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8d291ea9ab28 | screen_failed | S2 -191 % S4 -617 % S6 -280 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3c0ffef05f15 | screen_failed | S2 -6576708 % S4 -21277585 % S6 -9671630 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d4cbb8a7975d | screen_failed | S2 -3827770 % S4 -12383962 % S6 -5897359 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 0b9187e265e0 | screen_failed | S2 -4273457 % S4 -13825889 % S6 -6473825 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | a0085d0e27a3 | screen_failed | S2 -13801 % S4 -44650 % S6 -21426 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | c9ba8c87e33d | screen_failed | S2 -6326 % S4 -20462 % S6 -9506 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 19776fe249bc | screen_failed | S2 -4628482 % S4 -14974514 % S6 -6806592 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 952f2a8970e1 | screen_failed | S2 -34 % S4 -110 % S6 -53 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 45a5b5ebf603 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6a32330a6fd1 | screen_failed | S2 -1831785 % S4 -5926015 % S6 -2693756 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 602f7970b85f | screen_failed | S2 -6289893 % S4 -20349654 % S6 -9254252 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 7d501f340bbd | screen_failed | S2 -6724733 % S4 -21756489 % S6 -9889313 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 42992e61192d | screen_failed | S2 -2119847 % S4 -6858328 % S6 -3493524 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | d7c1a9194f20 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 991c336e5073 | screen_failed | S2 -2817296 % S4 -9114781 % S6 -4629817 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 99840fe6d33e | screen_failed | S2 -6653190 % S4 -21525025 % S6 -9784109 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | cfeb44378c45 | screen_failed |  | - | - | - | sim_failed |
| 11 | 1 | random-031 | new_topology | 89f6f62750ec | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cfa39c330741 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 330687c239ac | screen_failed | S2 -4862733 % S4 -15732371 % S6 -7151078 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fc2c03147228 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3b291627c800 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 75e063d14d4d | screen_failed | S2 -223 % S4 -720 % S6 -327 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 4ed1f76e7b16 | screen_failed | S2 -873079 % S4 -2824666 % S6 -1283939 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d0b8efd34b9a | screen_failed | S2 -1678 % S4 -5428 % S6 -2467 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 26415db7df5a | screen_failed | S2 -6522132 % S4 -21101017 % S6 -9591371 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d1a0cc7f42f9 | screen_failed | S2 -4073363 % S4 -13178050 % S6 -6274587 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5a6e64d502b7 | screen_failed | S2 -10503 % S4 -33967 % S6 -16503 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | dff7809213d1 | screen_failed | S2 -5435516 % S4 -17585493 % S6 -7993496 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c60ffa90543b | screen_failed | S2 -43913 % S4 -141887 % S6 -64571 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5b4e9b835fd7 | screen_failed | S2 -283 % S4 -917 % S6 -417 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 787409c6be63 | screen_failed | S2 -17 % S4 -54 % S6 -42 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | b34ff2b616d2 | screen_failed | S2 -32 % S4 -105 % S6 -47 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 9acc9326aae6 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f9d7c2d60072 | screen_failed | S2 -509991 % S4 -1649971 % S6 -1205113 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb29a017226c | screen_failed | S2 -208 % S4 -668 % S6 -330 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 1b1fce089b21 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 82905a444399 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | c2849596426c | screen_failed | S2 -197 % S4 -637 % S6 -290 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 99375913ed3b | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | ee48376a26da | screen_failed | S2 -556575 % S4 -1800683 % S6 -1102618 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 021c19029aad | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 502184d8c88a | screen_failed | S2 -210 % S4 -681 % S6 -702 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 34078d0f619d | screen_failed | S2 -6608152 % S4 -21379314 % S6 -9717870 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c607c31468d6 | screen_failed | S2 -267 % S4 -856 % S6 -1166 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cad1e7c14b3f | screen_failed | S2 -40118 % S4 -129672 % S6 -61521 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 44cf760504c8 | screen_failed | S2 -97481 % S4 -315379 % S6 -143372 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 81058fd154c6 | screen_failed |  | - | - | - | sim_failed |
| 21 | 2 | random-062 | new_topology | 17c72aba1b26 | screen_failed | S2 -3264868 % S4 -10562807 % S6 -5389162 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 8184b63e880c | screen_failed | S2 -1124361 % S4 -3637861 % S6 -2059598 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 34aced1cde75 | screen_failed | S2 -1700 % S4 -5500 % S6 -2500 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | f50201f01224 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | d3e7d2d9b7c6 | screen_failed | S2 -5638792 % S4 -18243150 % S6 -8292341 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | e646f415f0ff | screen_failed |  | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 640086ab7c35 | screen_failed | S2 -6397655 % S4 -20698297 % S6 -9408317 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f9749907b2cc | screen_failed | S2 -41279 % S4 -133550 % S6 -60705 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 3e681d1e7673 | screen_failed | S2 -832 % S4 -2678 % S6 -569 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | cb242f70e39b | screen_failed | S2 -4572868 % S4 -14794573 % S6 -6724806 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 5e404a48e9c5 | screen_failed | S2 -4674455 % S4 -15123022 % S6 -7080426 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | b5b475c5630b | screen_failed | S2 -3178939 % S4 -10284797 % S6 -4899815 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3e21467759b4 | screen_failed | S2 -631 % S4 -2042 % S6 -946 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e8452a3cebdc | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 9c06c9161697 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 4498603ee30d | screen_failed | S2 -1892057 % S4 -6121355 % S6 -3319423 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 836ffd999714 | screen_failed | S2 -2270 % S4 -7343 % S6 -3338 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8467a548d6be | screen_failed | S2 -2067145 % S4 -6687823 % S6 -3039920 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 51a55b11b87b | screen_failed | S2 -10 % S4 -34 % S6 -16 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 43f4c775d61d | screen_failed | S2 -1125 % S4 -3631 % S6 -1654 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | f883c60fa0db | screen_failed | S2 -3146197 % S4 -10178871 % S6 -4789287 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 693bee67a745 | screen_failed | S2 -3665484 % S4 -11858918 % S6 -5553983 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | ff1ec545fd2f | screen_failed | S2 -190 % S4 -616 % S6 -281 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 82a03e57e92f | screen_failed | S2 -2353 % S4 -6816 % S6 -13030 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 57f4918ee939 | screen_failed | S2 -5917359 % S4 -19144397 % S6 -8701999 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 572b944e8741 | screen_failed | S2 -3814 % S4 -12341 % S6 -5613 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | e15077b600f3 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 3d6a1b57dd09 | screen_failed | S2 -185 % S4 -607 % S6 -274 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a75878952b82 | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 9e10a986805f | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | random-092 | new_topology | 4e3786556caa | screen_failed | S2 -19159 % S4 -61985 % S6 -28175 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 592c8c0711e5 | screen_failed | S2 -444547 % S4 -1438239 % S6 -1132842 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ddd811ccf0d8 | screen_failed | S2 -3982480 % S4 -12884455 % S6 -6135171 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 57387e15cecf | screen_failed | S2 -6528441 % S4 -21121426 % S6 -9600649 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f583561ac650 | screen_failed | S2 -514 % S4 -1666 % S6 -757 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 18aff6cef81f | screen_failed | S2 -211 % S4 -683 % S6 -702 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | ac4c75a3d819 | screen_failed | S2 -6567944 % S4 -21249231 % S6 -9658742 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 778a491420ca | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 1a55ffd0e342 | screen_failed | S2 -5260320 % S4 -17018682 % S6 -7741871 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 9aa159d629e9 | screen_failed | S2 -268 % S4 -875 % S6 -429 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 113c16110679 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | a1dd68873a47 | screen_failed | S2 -711800 % S4 -2302881 % S6 -1079261 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6342eb4e86b9 | screen_failed | S2 -1129 % S4 -3652 % S6 -1701 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | f04041af93de | screen_failed | S2 -4276870 % S4 -13836933 % S6 -6769534 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 6886a3ae23b5 | screen_failed | S2 -820 % S4 -2654 % S6 -1206 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 2aaf54208275 | screen_failed | S2 -252995 % S4 -818515 % S6 -392356 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a5fe5e1e1dc4 | screen_failed | S2 -2187 % S4 -7138 % S6 -3830 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 5a326c4553af | screen_failed | S2 -477 % S4 -1514 % S6 -1098 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9779d65588d5 | screen_failed | S2 -6580356 % S4 -21289388 % S6 -9676995 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 3eeae79f6077 | screen_failed | S2 -5546 % S4 -17942 % S6 -8156 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | e5c8f64a6bec | screen_failed | S2 -743 % S4 -2404 % S6 -1093 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | c5fdd9883036 | screen_failed | S2 -16 % S4 -51 % S6 -23 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 30761ae606ab | screen_failed | S2 -6339146 % S4 -20509001 % S6 -9322274 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 4d6c01cc295b | screen_failed | S2 -210 % S4 -678 % S6 -434 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 4d1d89e152b9 | screen_failed | S2 -6237511 % S4 -20180173 % S6 -9176650 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | a960836572f0 | screen_failed | S2 -54 % S4 -175 % S6 -471 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | c63735fafc4c | screen_failed | S2 -743558 % S4 -2405665 % S6 -1126365 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | ee4a328911b9 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 380a0735ac73 | screen_failed | S2 -1902701 % S4 -6155796 % S6 -2798089 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 8db9783576f3 | screen_failed | S2 -1694466 % S4 -5482103 % S6 -2785566 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | e1b1925014aa | screen_failed | S2 -2916913 % S4 -9437070 % S6 -4416246 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | dde0bdb702f3 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 67a12e0159b2 | screen_failed | S2 -3044865 % S4 -9851035 % S6 -4635479 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 604cf1816a29 | screen_failed | S2 -201 % S4 -632 % S6 -288 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 9ee0c4a57474 | screen_failed | S2 -1097 % S4 -3547 % S6 -1683 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30e0205803c0 | screen_failed | S2 -5262 % S4 -15490 % S6 -8154 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | bb1a87887704 | screen_failed | S2 -3569175 % S4 -11547284 % S6 -5514420 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d4df618af710 | screen_failed | S2 -33885 % S4 -109629 % S6 -49831 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 89b987cfbe25 | screen_failed | S2 -727 % S4 -2348 % S6 -1084 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 9b09914e651f | screen_failed | S2 -28 % S4 -90 % S6 -427 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | cc02e1566607 | screen_failed | S2 -24992 % S4 -80857 % S6 -38860 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 6cb43a3d4dc9 | screen_failed | S2 -2572 % S4 -8322 % S6 -3783 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | a5a39e3e2202 | screen_failed | S2 -6663009 % S4 -21556794 % S6 -9798543 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e27a21b4b19f | screen_failed | S2 -365 % S4 -1180 % S6 -536 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 9a11bbf0801d | screen_failed | S2 -227 % S4 -736 % S6 -744 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 1a35bcbc3b5d | screen_failed | S2 -6528627 % S4 -21122029 % S6 -9600923 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 1f57b304e113 | screen_failed | S2 -6583810 % S4 -21300563 % S6 -9682076 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 98f3d84ef578 | screen_failed | S2 -1059 % S4 -3428 % S6 -1581 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | f25a31afb634 | screen_failed | S2 -132 % S4 -487 % S6 -248 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 13a2d70a0cf1 | screen_failed | S2 -304 % S4 -1145 % S6 -562 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c6d2736dbf4e | screen_failed | S2 -209 % S4 -675 % S6 -666 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | ddb57b25a1e5 | screen_failed | S2 -240 % S4 -777 % S6 -738 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f4df288dc8ea | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2d61d43e32d4 | screen_failed | S2 -4079584 % S4 -13198556 % S6 -6284344 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 142908209429 | screen_failed | S2 -235 % S4 -765 % S6 -346 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | b52f6d812032 | screen_failed | S2 -5844 % S4 -18909 % S6 -8594 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ffb6b8d39032 | screen_failed | S2 -607 % S4 -1963 % S6 -1322 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 4f8a77609480 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 78d6c9c53daf | screen_failed | S2 -1231 % S4 -3982 % S6 -1860 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 76907008ff8c | screen_failed | S2 -626 % S4 -2035 % S6 -937 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b91e4a4a44d0 | screen_failed | S2 -5261548 % S4 -17022655 % S6 -7968348 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1fd22031301a | screen_failed | S2 -5874233 % S4 -19004680 % S6 -8638865 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 21b806a8ba13 | screen_failed | S2 -5564294 % S4 -18002126 % S6 -8182795 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 29fe5d348d74 | screen_failed | S2 -1339 % S4 -4322 % S6 -2039 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 93f6ee16b4f2 | screen_failed | S2 -36 % S4 -117 % S6 -71 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 9b4fccfc2fe8 | screen_failed | S2 -1943 % S4 -6283 % S6 -2853 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 6175a4a8f90d | screen_failed | S2 -458829 % S4 -1484445 % S6 -755245 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | d78c4fff4a27 | screen_failed | S2 -505891 % S4 -1636703 % S6 -743966 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 8048d0d1c534 | screen_failed | S2 -508 % S4 -1644 % S6 -765 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | aecc39d72023 | screen_failed | S2 -227 % S4 -734 % S6 -357 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0e0e26edfbe2 | screen_failed | S2 -6594979 % S4 -21336697 % S6 -9698499 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 4b64ca4e0370 | screen_failed | S2 -301081 % S4 -974086 % S6 -442766 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 6b0446f3ed97 | screen_failed | S2 -3832 % S4 -12341 % S6 -5841 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | e4b035c2e64f | screen_failed | S2 -44838 % S4 -145063 % S6 -65938 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 86fcd70444ac | screen_failed | S2 -5127 % S4 -16606 % S6 -7615 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e99bf21acb45 | screen_failed | S2 -1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | ddfce3b218fb | screen_failed | S2 -5335493 % S4 -17261889 % S6 -7846313 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 9fad1f02bbff | screen_failed | S2 -1295155 % S4 -4189959 % S6 -2282194 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 5ee63edfe693 | screen_failed | S2 -3958864 % S4 -12808090 % S6 -6046440 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 41d6def72ce4 | screen_failed | S2 -290048 % S4 -939199 % S6 -446283 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 0043dcd4279f | screen_failed | S2 -3948200 % S4 -12773587 % S6 -6082464 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 4cae86e6c49d | screen_failed | S2 -6100515 % S4 -19736960 % S6 -8971410 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 2e83c8682bb0 | screen_failed | S2 -6659020 % S4 -21543887 % S6 -9792676 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 072cc6ada6e9 | screen_failed | S2 -6661961 % S4 -21553404 % S6 -9797002 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 92a327c40c4c | screen_failed | S2 -383190 % S4 -1239805 % S6 -564657 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 28302409024c | screen_failed | S2 -54940 % S4 -177747 % S6 -80795 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 6d52cc5790fe | screen_failed | S2 -6644185 % S4 -21495894 % S6 -9770861 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | dbe46bee4537 | screen_failed | S2 -5326353 % S4 -17232322 % S6 -8066355 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 3aa281ee910d | screen_failed | S2 -175082 % S4 -566441 % S6 -257473 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 44457529640d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | d0def7ab9496 | screen_failed | S2 -1959 % S4 -6339 % S6 -2898 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | 0750f841a189 | screen_failed | S2 -579 % S4 -1872 % S6 -881 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | 4b023fcde2dc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | c8d7772348e3 | screen_failed | S2 -6653012 % S4 -21524450 % S6 -9783841 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 0ef61d2d650f | screen_failed | S2 -10027 % S4 -32440 % S6 -14760 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 3398665e9b58 | screen_failed | S2 -361 % S4 -1118 % S6 -548 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 274efbd9c293 | screen_failed | S2 -6097200 % S4 -19726234 % S6 -8966481 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | 5de8c735f9b4 | screen_failed | S2 -2316215 % S4 -7493638 % S6 -3527871 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | 368cd5ecb093 | screen_failed | S2 -22336 % S4 -72263 % S6 -33238 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 269f44fb9c53 | screen_failed | S2 -6624132 % S4 -21431015 % S6 -9741372 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | 2bb13a1d1d10 | screen_failed | S2 -193 % S4 -625 % S6 -319 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | d2e58ebb9068 | screen_failed | S2 -1752262 % S4 -5669084 % S6 -2577138 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | f4e7feb7f4f1 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | cef6f44f63b4 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | dd4dd1d4b2d6 | screen_failed | S2 -5885479 % S4 -19041189 % S6 -8658240 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | ae8c6e444e22 | screen_failed | S2 -1455 % S4 -4707 % S6 -2228 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | e97fea568c4a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | 1b2a67b3c8dd | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | cc7178c8e540 | screen_failed | S2 -6410953 % S4 -20741319 % S6 -9427893 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 12738b7790b8 | screen_failed | S2 -37 % S4 -121 % S6 -839 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 65a0d9293f64 | screen_failed |  | - | - | - | sim_failed |
| 68 | 2 | random-203 | new_topology | 774c47288bb7 | screen_failed | S2 -4191647 % S4 -13561212 % S6 -6630501 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 1596ba116844 | screen_failed | S2 -126706 % S4 -409934 % S6 -186327 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 8e84017b87bd | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | a189d4a0ef44 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 756d570d371a | screen_failed | S2 -192 % S4 -621 % S6 -299 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 72c2bde1e1ed | screen_failed | S2 -1123922 % S4 -3636227 % S6 -2059087 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 1a65172d6c41 | screen_failed | S2 -332 % S4 -1078 % S6 -493 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 0d2bde043cda | screen_failed | S2 -6659630 % S4 -21545862 % S6 -9793574 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 18d2358fcf40 | screen_failed | S2 -186 % S4 -606 % S6 -276 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | c920ec442070 | screen_failed | S2 -526 % S4 -1684 % S6 -774 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | fc84b48265d6 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 7e328cb1a21e | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | cffd860d9b50 | screen_failed | S2 -6641470 % S4 -21487109 % S6 -9766868 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 761c330e2ba2 | screen_failed | S2 -2179171 % S4 -7050258 % S6 -3591710 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 9a63328105fc | screen_failed | S2 -6183807 % S4 -20006433 % S6 -9093833 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 3647d000fdd1 | screen_failed | S2 -6425698 % S4 -20789023 % S6 -9449564 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 66ae6fd4dc4c | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 51655126bc2f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | 77a5b5db9f58 | screen_failed | S2 -717 % S4 -2328 % S6 -1119 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | e491e6aa75b2 | screen_failed | S2 -5349256 % S4 -17306418 % S6 -8100976 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 82eeb235ed12 | screen_failed | S2 -129727 % S4 -419705 % S6 -190775 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 4d52767bebad | screen_failed | S2 -20434 % S4 -66111 % S6 -30051 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | 893b24d7e4be | screen_failed | S2 -2092 % S4 -6760 % S6 -3076 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 5f7e52dd3276 | screen_failed | S2 -28 % S4 -89 % S6 -451 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 8f282e14892c | screen_failed | S2 -4830 % S4 -15609 % S6 -7495 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | a6e1b3076222 | screen_failed | S2 -5903681 % S4 -19100144 % S6 -8681884 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | 226cd4ca1425 | screen_failed | S2 -29 % S4 -83 % S6 -39 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | fd883ba49c57 | screen_failed | S2 -6442852 % S4 -20844522 % S6 -9474810 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 0c80ec6937e5 | screen_failed | S2 -4048474 % S4 -13098004 % S6 -6236576 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | 94a58638b702 | screen_failed | S2 -3138155 % S4 -10152854 % S6 -4777080 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 5693b5b99cfc | screen_failed | S2 -6477042 % S4 -20955135 % S6 -9525065 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 4d814e4e9c72 | screen_failed | S2 -4300125 % S4 -13912171 % S6 -6765736 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | c97311de0e9a | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | f947bf7436f6 | screen_failed | S2 -5947 % S4 -19185 % S6 -9449 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 76582ae646aa | screen_failed | S2 -3055505 % S4 -9885452 % S6 -4836262 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | 8e7e452a1ffd | screen_failed | S2 -7 % S4 -15 % S6 -6 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | d09d912c03e7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | 523b5fcc99e0 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | b0a5629a4c38 | screen_failed | S2 -6495490 % S4 -21014822 % S6 -9552422 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | 79faf397ccf2 | screen_failed | S2 -156593 % S4 -506624 % S6 -230283 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 112f3ed0346f | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | dc0c201a8610 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | b391b2349664 | screen_failed | S2 -5188159 % S4 -16785219 % S6 -7859121 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | 118a8f6b06e7 | screen_failed | S2 -35115 % S4 -113608 % S6 -52018 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | 661bb3b9e27d | screen_failed | S2 -6601763 % S4 -21358646 % S6 -9708475 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | 62aff0273014 | screen_failed | S2 -3560 % S4 -10340 % S6 -5952 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | ffa593652db3 | screen_failed | S2 -6525097 % S4 -21110608 % S6 -9595731 % | - | - | - | underpower |
| 84 | 1 | random-250 | new_topology | a3d4fac4f610 | screen_failed | S2 -2955312 % S4 -9561143 % S6 -4500635 % | - | - | - | underpower |
| 84 | 2 | random-251 | new_topology | 226f953ba9d3 | screen_failed | S2 -3159358 % S4 -10221453 % S6 -4809275 % | - | - | - | underpower |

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
| 78 | 1 | 0 | - |
| 79 | 1 | 0 | - |
| 80 | 1 | 0 | - |
| 81 | 1 | 0 | - |
| 82 | 1 | 0 | - |
| 83 | 1 | 0 | - |
| 84 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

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
| wall time | 3173 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18633 s |
| simulation wall time | 3171 s |
| screening simulations | 2997 |
| screening wall time | 3029 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 251 / 0 / 0 |
| structures / passed the screen | 251 / 0 |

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
