# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench2/P4/random/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | b466296f34ac | screen_failed | S2 -517643 % S4 -761240 % S6 -160228 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -666886 % S4 -980714 % S6 -196143 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | a6b341814b25 | screen_failed | S2 -471871 % S4 -693928 % S6 -138786 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -28 % S4 -40 % S6 -11 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | c641a232004f | screen_failed | S2 -634077 % S4 -932465 % S6 -186493 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a47f4597007f | screen_failed | S2 -516523 % S4 -759593 % S6 -151919 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 413552cb3f88 | screen_failed | S2 -12194 % S4 -17933 % S6 -3587 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | be27ee7fb590 | screen_failed | S2 -447368 % S4 -657895 % S6 -131579 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | ef7e75da4679 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -315 % S4 -463 % S6 -168 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | afe647364fb7 | screen_failed | S2 -218170 % S4 -320874 % S6 -77903 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 9cf543930737 | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8d291ea9ab28 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3c0ffef05f15 | screen_failed | S2 -657671 % S4 -967163 % S6 -193433 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d4cbb8a7975d | screen_failed | S2 -382777 % S4 -562907 % S6 -122045 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 0b9187e265e0 | screen_failed | S2 -427346 % S4 -628449 % S6 -132368 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | a0085d0e27a3 | screen_failed | S2 -1380 % S4 -2029 % S6 -478 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | c9ba8c87e33d | screen_failed | S2 -330 % S4 -499 % S6 -188 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 19776fe249bc | screen_failed | S2 -462832 % S4 -680636 % S6 -136131 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 952f2a8970e1 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 45a5b5ebf603 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6a32330a6fd1 | screen_failed | S2 -183152 % S4 -269327 % S6 -53894 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 602f7970b85f | screen_failed | S2 -628986 % S4 -924980 % S6 -185359 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 7d501f340bbd | screen_failed | S2 -672473 % S4 -988931 % S6 -197786 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 42992e61192d | screen_failed | S2 -211985 % S4 -311742 % S6 -75611 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | d7c1a9194f20 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 991c336e5073 | screen_failed | S2 -281730 % S4 -414308 % S6 -100010 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 99840fe6d33e | screen_failed | S2 -665319 % S4 -978410 % S6 -195683 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | cfeb44378c45 | screen_failed |  | - | - | - | sim_failed |
| 11 | 1 | random-031 | new_topology | 89f6f62750ec | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cfa39c330741 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 330687c239ac | screen_failed | S2 -486273 % S4 -715108 % S6 -143022 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fc2c03147228 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3b291627c800 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 75e063d14d4d | screen_failed | S2 -21 % S4 -31 % S6 -7 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 4ed1f76e7b16 | screen_failed | S2 -87308 % S4 -128394 % S6 -25679 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d0b8efd34b9a | screen_failed | S2 -94 % S4 -138 % S6 -49 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 26415db7df5a | screen_failed | S2 -652213 % S4 -959137 % S6 -191827 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d1a0cc7f42f9 | screen_failed | S2 -407300 % S4 -598972 % S6 -129832 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5a6e64d502b7 | screen_failed | S2 -539 % S4 -823 % S6 -333 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | dff7809213d1 | screen_failed | S2 -543551 % S4 -799340 % S6 -159879 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c60ffa90543b | screen_failed | S2 -4385 % S4 -6437 % S6 -1308 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5b4e9b835fd7 | evaluated | S2 151 % S4 168 % S6 82 % | c0001 | 0/6 | 5.53 | underpower / overvoltage / ripple |
| 15 | 3 | random-045 | new_topology | 787409c6be63 | screen_failed | S2 -4 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | b34ff2b616d2 | screen_failed | S2 -19 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 9acc9326aae6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f9d7c2d60072 | screen_failed | S2 -50819 % S4 -74734 % S6 -31908 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb29a017226c | screen_failed | S2 -22 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 1b1fce089b21 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 82905a444399 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | c2849596426c | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 99375913ed3b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | ee48376a26da | screen_failed | S2 -55642 % S4 -81827 % S6 -26514 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 021c19029aad | screen_failed |  | - | - | - | sim_failed |
| 19 | 2 | random-056 | new_topology | 502184d8c88a | screen_failed | S2 -20 % S4 -30 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 34078d0f619d | screen_failed | S2 -660815 % S4 -971786 % S6 -194357 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c607c31468d6 | screen_failed | S2 26 % S4 -15 % S6 -22 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cad1e7c14b3f | screen_failed | S2 -5000 % S4 -7353 % S6 -3121 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 44cf760504c8 | screen_failed | S2 -15808 % S4 -23247 % S6 -4651 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 81058fd154c6 | screen_failed |  | - | - | - | sim_failed |
| 21 | 2 | random-062 | new_topology | 17c72aba1b26 | screen_failed | S2 -325916 % S4 -479287 % S6 -117142 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 8184b63e880c | screen_failed | S2 -112419 % S4 -165317 % S6 -47463 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 34aced1cde75 | screen_failed | S2 -95 % S4 -139 % S6 -50 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | f50201f01224 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | d3e7d2d9b7c6 | screen_failed | S2 -628926 % S4 -924891 % S6 -184978 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | e646f415f0ff | screen_failed | S6 -531 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 640086ab7c35 | screen_failed | S2 -661636 % S4 -972994 % S6 -194599 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f9749907b2cc | screen_failed | S2 -2368 % S4 -3482 % S6 -1385 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 3e681d1e7673 | screen_failed | S2 -52 % S4 -77 % S6 -10 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | cb242f70e39b | screen_failed | S2 -349850 % S4 -514486 % S6 -102897 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 5e404a48e9c5 | screen_failed | S2 -464942 % S4 -683737 % S6 -143997 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | b5b475c5630b | screen_failed | S2 -320499 % S4 -471322 % S6 -102259 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3e21467759b4 | screen_failed | S2 -71 % S4 -105 % S6 -23 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e8452a3cebdc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 9c06c9161697 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 4498603ee30d | screen_failed | S2 -186160 % S4 -273764 % S6 -74635 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 836ffd999714 | screen_failed | S2 -97 % S4 -143 % S6 -29 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8467a548d6be | screen_failed | S2 -218640 % S4 -321529 % S6 -64306 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 51a55b11b87b | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 43f4c775d61d | screen_failed | S2 -52 % S4 -90 % S6 -25 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | f883c60fa0db | screen_failed | S2 -315228 % S4 -463571 % S6 -98477 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 693bee67a745 | screen_failed | S2 -378710 % S4 -556926 % S6 -117339 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | ff1ec545fd2f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 82a03e57e92f | screen_failed | S2 -367 % S4 -534 % S6 -687 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 57f4918ee939 | screen_failed | S2 -627248 % S4 -922424 % S6 -184485 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 572b944e8741 | screen_failed | S2 -309 % S4 -455 % S6 -176 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | e15077b600f3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 3d6a1b57dd09 | screen_failed | S2 -17 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a75878952b82 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 9e10a986805f | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | random-092 | new_topology | 4e3786556caa | screen_failed | S2 -1916 % S4 -2818 % S6 -564 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 592c8c0711e5 | screen_failed | S2 -44455 % S4 -65375 % S6 -30698 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ddd811ccf0d8 | screen_failed | S2 -396958 % S4 -583760 % S6 -126553 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 57387e15cecf | screen_failed | S2 -650160 % S4 -956118 % S6 -191224 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f583561ac650 | screen_failed | S2 -36 % S4 -54 % S6 -16 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 18aff6cef81f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | ac4c75a3d819 | screen_failed | S2 -656794 % S4 -965874 % S6 -193175 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 778a491420ca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 1a55ffd0e342 | screen_failed | S2 -472930 % S4 -695485 % S6 -143017 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 9aa159d629e9 | evaluated | S2 165 % S4 194 % S6 99 % | c0050 | 0/6 | -4.30 | underpower / overvoltage / ripple |
| 34 | 3 | random-102 | new_topology | 113c16110679 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | a1dd68873a47 | screen_failed | S2 -55378 % S4 -81471 % S6 -31341 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6342eb4e86b9 | screen_failed | S2 -38 % S4 -56 % S6 -17 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | f04041af93de | screen_failed | S2 -427687 % S4 -628951 % S6 -142702 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 6886a3ae23b5 | screen_failed | S2 -92 % S4 -135 % S6 -49 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 2aaf54208275 | screen_failed | S2 -12223 % S4 -17975 % S6 -3988 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a5fe5e1e1dc4 | screen_failed | S2 -119 % S4 -203 % S6 -72 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 5a326c4553af | screen_failed | S2 -38 % S4 -57 % S6 -64 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9779d65588d5 | screen_failed | S2 -657659 % S4 -967146 % S6 -193429 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 3eeae79f6077 | screen_failed | S2 -609 % S4 -895 % S6 -179 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | e5c8f64a6bec | screen_failed | S2 -57 % S4 -83 % S6 -28 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | c5fdd9883036 | screen_failed | S2 -2 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 30761ae606ab | screen_failed | S2 -629963 % S4 -926416 % S6 -185283 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 4d6c01cc295b | screen_failed | S2 -21 % S4 -31 % S6 -12 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 4d1d89e152b9 | screen_failed | S2 -617466 % S4 -908038 % S6 -182082 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | a960836572f0 | screen_failed | S2 -5 % S4 -8 % S6 -49 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | c63735fafc4c | screen_failed | S2 -46836 % S4 -68874 % S6 -16383 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | ee4a328911b9 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 380a0735ac73 | screen_failed | S2 -159510 % S4 -234574 % S6 -46915 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 8db9783576f3 | screen_failed | S2 -171938 % S4 -252850 % S6 -61325 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | e1b1925014aa | screen_failed | S2 -324888 % S4 -477777 % S6 -100359 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | dde0bdb702f3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 67a12e0159b2 | screen_failed | S2 -303550 % S4 -446396 % S6 -94846 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 604cf1816a29 | screen_failed | S2 36 % S4 26 % S6 8 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 9ee0c4a57474 | screen_failed | S2 -130 % S4 -190 % S6 -76 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30e0205803c0 | screen_failed | S2 -501 % S4 -772 % S6 -270 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | bb1a87887704 | screen_failed | S2 -349896 % S4 -514555 % S6 -113487 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d4df618af710 | screen_failed | S2 -2202 % S4 -3238 % S6 -1290 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 89b987cfbe25 | screen_failed | S2 -75 % S4 -110 % S6 -40 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 9b09914e651f | screen_failed | S2 -3 % S4 -5 % S6 -48 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | cc02e1566607 | screen_failed | S2 -2499 % S4 -3675 % S6 -809 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 6cb43a3d4dc9 | screen_failed | S2 -155 % S4 -228 % S6 -46 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | a5a39e3e2202 | screen_failed | S2 -666301 % S4 -979854 % S6 -195971 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e27a21b4b19f | screen_failed | S2 -31 % S4 -45 % S6 -9 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 9a11bbf0801d | screen_failed | S2 -22 % S4 -33 % S6 -56 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 1a35bcbc3b5d | screen_failed | S2 -652863 % S4 -960092 % S6 -192018 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 1f57b304e113 | screen_failed | S2 -658381 % S4 -968207 % S6 -193642 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 98f3d84ef578 | screen_failed | S2 -75 % S4 -111 % S6 -33 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | f25a31afb634 | screen_failed | S2 -11 % S4 -18 % S6 -3 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 13a2d70a0cf1 | screen_failed | S2 -13 % S4 -19 % S6 -37 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c6d2736dbf4e | evaluated | S2 226 % S4 245 % S6 116 % | c0099 | 0/6 | 4.65 | overvoltage / ripple |
| 48 | 2 | random-143 | new_topology | ddb57b25a1e5 | screen_failed | S2 36 % S4 17 % S6 8 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f4df288dc8ea | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2d61d43e32d4 | screen_failed | S2 -407954 % S4 -599928 % S6 -130052 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 142908209429 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | b52f6d812032 | screen_failed | S2 -431 % S4 -633 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ffb6b8d39032 | screen_failed | S2 -31 % S4 -46 % S6 -60 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 4f8a77609480 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 78d6c9c53daf | screen_failed | S2 -83 % S4 -122 % S6 -35 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 76907008ff8c | screen_failed | S2 -39 % S4 -58 % S6 -16 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b91e4a4a44d0 | screen_failed | S2 -526154 % S4 -773757 % S6 -162894 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1fd22031301a | screen_failed | S2 -552532 % S4 -812544 % S6 -162660 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 21b806a8ba13 | screen_failed | S2 -570984 % S4 -839681 % S6 -167941 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 29fe5d348d74 | screen_failed | S2 -90 % S4 -114 % S6 -53 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 93f6ee16b4f2 | screen_failed | S2 -4 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 9b4fccfc2fe8 | screen_failed | S2 -111 % S4 -164 % S6 -57 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 6175a4a8f90d | screen_failed | S2 -65615 % S4 -96493 % S6 -23366 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | d78c4fff4a27 | screen_failed | S2 -93027 % S4 -136804 % S6 -27362 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 8048d0d1c534 | screen_failed | S2 -36 % S4 -53 % S6 -18 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | aecc39d72023 | screen_failed | S2 9 % S4 -31 % S6 17 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0e0e26edfbe2 | screen_failed | S2 -662019 % S4 -973557 % S6 -194711 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 4b64ca4e0370 | screen_failed | S2 -30108 % S4 -44277 % S6 -8855 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 6b0446f3ed97 | screen_failed | S2 -347 % S4 -508 % S6 -216 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | e4b035c2e64f | screen_failed | S2 -6175 % S4 -9081 % S6 -3626 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 86fcd70444ac | screen_failed | S2 -268 % S4 -399 % S6 -149 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e99bf21acb45 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | ddfce3b218fb | screen_failed | S2 -529884 % S4 -779241 % S6 -155848 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 9fad1f02bbff | screen_failed | S2 -128568 % S4 -189082 % S6 -51057 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 5ee63edfe693 | screen_failed | S2 -404104 % S4 -594271 % S6 -127330 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 41d6def72ce4 | screen_failed | S2 -20585 % S4 -30283 % S6 -12498 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 0043dcd4279f | screen_failed | S2 -392409 % S4 -577072 % S6 -125103 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 4cae86e6c49d | screen_failed | S2 -629644 % S4 -925947 % S6 -185194 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 2e83c8682bb0 | screen_failed | S2 -666067 % S4 -979510 % S6 -195904 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 072cc6ada6e9 | screen_failed | S2 -665915 % S4 -979287 % S6 -195857 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 92a327c40c4c | screen_failed | S2 -33030 % S4 -48568 % S6 -12877 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 28302409024c | screen_failed | S2 -969 % S4 -1424 % S6 -561 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 6d52cc5790fe | screen_failed | S2 -664750 % S4 -977573 % S6 -195515 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-044 | 48 | 5.53 | 7.85 | c0048 | 0/6 |
| c0050 | random-101 | 48 | -4.30 | 8.97 | c0082 | 0/6 |
| c0099 | random-142 | 48 | 4.65 | 8.61 | c0141 | 0/6 |

148 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 38 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3587 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23612 s |
| simulation wall time | 3585 s |
| screening simulations | 2121 |
| screening wall time | 2399 s |
| value sizing wall time | 994 s |
| designs proposed / invalid / duplicate | 178 / 0 / 0 |
| structures / passed the screen | 178 / 3 |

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
