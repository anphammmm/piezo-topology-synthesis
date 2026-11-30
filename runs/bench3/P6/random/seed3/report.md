# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | b466296f34ac | screen_failed | S2 -379111 % S4 -1774564 % S6 -822579 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -460936 % S4 -2157571 % S6 -980714 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | a6b341814b25 | screen_failed | S2 -326145 % S4 -1526636 % S6 -693925 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -18 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | c641a232004f | screen_failed | S2 -438259 % S4 -2051424 % S6 -932465 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | a47f4597007f | screen_failed | S2 -357009 % S4 -1671103 % S6 -759592 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 413552cb3f88 | screen_failed | S2 -8425 % S4 -39436 % S6 -17925 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | be27ee7fb590 | screen_failed | S2 -309211 % S4 -1447368 % S6 -657895 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 5204d2b556bf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | ef7e75da4679 | screen_failed |  | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -251 % S4 -1173 % S6 -539 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | afe647364fb7 | screen_failed | S2 -224322 % S4 -1050018 % S6 -504809 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 9cf543930737 | screen_failed | S2 -11 % S4 -52 % S6 -23 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | 8d291ea9ab28 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | 3c0ffef05f15 | screen_failed | S2 -454567 % S4 -2127759 % S6 -967163 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d4cbb8a7975d | screen_failed | S2 -306775 % S4 -1435968 % S6 -671498 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 0b9187e265e0 | screen_failed | S2 -312751 % S4 -1463940 % S6 -678795 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | a0085d0e27a3 | screen_failed | S2 -975 % S4 -4562 % S6 -2157 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | c9ba8c87e33d | screen_failed | S2 -416 % S4 -1952 % S6 -906 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | 19776fe249bc | screen_failed | S2 -319899 % S4 -1497404 % S6 -680636 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | 952f2a8970e1 | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 45a5b5ebf603 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 6a32330a6fd1 | screen_failed | S2 -126607 % S4 -592548 % S6 -269358 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 602f7970b85f | screen_failed | S2 -434841 % S4 -2035424 % S6 -926666 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 7d501f340bbd | screen_failed | S2 -464798 % S4 -2175649 % S6 -988931 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | 42992e61192d | screen_failed | S2 -217607 % S4 -1018585 % S6 -489706 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | d7c1a9194f20 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 991c336e5073 | screen_failed | S2 -255046 % S4 -1193831 % S6 -577389 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 99840fe6d33e | screen_failed | S2 -459853 % S4 -2152503 % S6 -978411 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | cfeb44378c45 | screen_failed |  | - | - | - | sim_failed |
| 11 | 1 | random-031 | new_topology | 89f6f62750ec | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | cfa39c330741 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 330687c239ac | screen_failed | S2 -336100 % S4 -1573232 % S6 -715106 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | fc2c03147228 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 3b291627c800 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | 75e063d14d4d | screen_failed | S2 -11 % S4 -51 % S6 -23 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 4ed1f76e7b16 | screen_failed | S2 -60342 % S4 -282452 % S6 -128387 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | d0b8efd34b9a | screen_failed | S2 -91 % S4 -427 % S6 -194 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 26415db7df5a | screen_failed | S2 -450794 % S4 -2110101 % S6 -959137 % | - | - | - | underpower |
| 14 | 1 | random-040 | new_topology | d1a0cc7f42f9 | screen_failed | S2 -326746 % S4 -1529458 % S6 -715120 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 5a6e64d502b7 | screen_failed | S2 -560 % S4 -2611 % S6 -1267 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | dff7809213d1 | screen_failed | S2 -375689 % S4 -1758546 % S6 -799346 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | c60ffa90543b | screen_failed | S2 -3033 % S4 -14149 % S6 -6445 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | 5b4e9b835fd7 | evaluated | S2 167 % S4 225 % S6 291 % | c0001 | 0/6 | 2.49 | underpower / overvoltage / ripple |
| 15 | 3 | random-045 | new_topology | 787409c6be63 | screen_failed | S2 -3 % S4 -9 % S6 -7 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | b34ff2b616d2 | screen_failed | S2 -34 % S4 -144 % S6 -68 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 9acc9326aae6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | f9d7c2d60072 | screen_failed | S2 -114886 % S4 -537763 % S6 -288761 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb29a017226c | screen_failed | S2 -12 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 1b1fce089b21 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | 82905a444399 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | c2849596426c | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 99375913ed3b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | ee48376a26da | screen_failed | S2 -127108 % S4 -594971 % S6 -293004 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 021c19029aad | screen_failed |  | - | - | - | underpower |
| 19 | 2 | random-056 | new_topology | 502184d8c88a | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 34078d0f619d | screen_failed | S2 -456740 % S4 -2137931 % S6 -971787 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | c607c31468d6 | screen_failed | S2 -15 % S4 -68 % S6 -87 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | cad1e7c14b3f | screen_failed | S2 -4269 % S4 -19975 % S6 -9311 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 44cf760504c8 | screen_failed | S2 -10922 % S4 -51127 % S6 -23241 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 81058fd154c6 | screen_failed |  | - | - | - | sim_failed |
| 21 | 2 | random-062 | new_topology | 17c72aba1b26 | screen_failed | S2 -280570 % S4 -1313318 % S6 -640849 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 8184b63e880c | screen_failed | S2 -162481 % S4 -760549 % S6 -376027 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 34aced1cde75 | screen_failed | S2 -2902 % S4 -13584 % S6 -6174 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | f50201f01224 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | d3e7d2d9b7c6 | screen_failed | S2 -434699 % S4 -2034759 % S6 -924891 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | e646f415f0ff | screen_failed | S2 -866 % S4 -4054 % S6 -1921 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 640086ab7c35 | screen_failed | S2 -457307 % S4 -2140586 % S6 -972994 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | f9749907b2cc | screen_failed | S2 -1957 % S4 -9159 % S6 -4163 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | 3e681d1e7673 | screen_failed | S2 -35 % S4 -159 % S6 -40 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | cb242f70e39b | screen_failed | S2 -241807 % S4 -1131860 % S6 -514482 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 5e404a48e9c5 | screen_failed | S2 -340455 % S4 -1593536 % S6 -738856 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | b5b475c5630b | screen_failed | S2 -256182 % S4 -1199146 % S6 -560949 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | 3e21467759b4 | screen_failed | S2 -46 % S4 -213 % S6 -98 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e8452a3cebdc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 9c06c9161697 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 4498603ee30d | screen_failed | S2 -209109 % S4 -978809 % S6 -484463 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | 836ffd999714 | screen_failed | S2 -67 % S4 -314 % S6 -143 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 8467a548d6be | screen_failed | S2 -151119 % S4 -707364 % S6 -321529 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | 51a55b11b87b | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | 43f4c775d61d | screen_failed | S2 -56 % S4 -309 % S6 -129 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | f883c60fa0db | screen_failed | S2 -273358 % S4 -1279550 % S6 -592716 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | 693bee67a745 | screen_failed | S2 -276960 % S4 -1296410 % S6 -601194 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | ff1ec545fd2f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 82a03e57e92f | screen_failed | S2 -16672 % S4 -78034 % S6 -58220 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 57f4918ee939 | screen_failed | S2 -433539 % S4 -2029332 % S6 -922424 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 572b944e8741 | screen_failed | S2 -250 % S4 -1170 % S6 -532 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | e15077b600f3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 3d6a1b57dd09 | screen_failed | S2 -8 % S4 -40 % S6 -18 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | a75878952b82 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | random-091 | new_topology | 9e10a986805f | screen_failed |  | - | - | - | sim_failed |
| 31 | 2 | random-092 | new_topology | 4e3786556caa | screen_failed | S2 -1321 % S4 -6182 % S6 -2810 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 592c8c0711e5 | screen_failed | S2 -113520 % S4 -531369 % S6 -286145 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | ddd811ccf0d8 | screen_failed | S2 -318318 % S4 -1489974 % S6 -696713 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 57387e15cecf | screen_failed | S2 -449376 % S4 -2103460 % S6 -956118 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | f583561ac650 | screen_failed | S2 -24 % S4 -113 % S6 -51 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | 18aff6cef81f | screen_failed | S2 -11 % S4 -50 % S6 -51 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | ac4c75a3d819 | screen_failed | S2 -453961 % S4 -2124923 % S6 -965874 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | 778a491420ca | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | 1a55ffd0e342 | screen_failed | S2 -342926 % S4 -1605185 % S6 -746122 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | 9aa159d629e9 | evaluated | S2 174 % S4 256 % S6 301 % | c0050 | 0/6 | -10.75 | underpower / overvoltage / ripple |
| 34 | 3 | random-102 | new_topology | 113c16110679 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | a1dd68873a47 | screen_failed | S2 -47019 % S4 -220085 % S6 -102387 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 6342eb4e86b9 | screen_failed | S2 -26 % S4 -122 % S6 -56 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | f04041af93de | screen_failed | S2 -337844 % S4 -1581396 % S6 -752937 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 6886a3ae23b5 | screen_failed | S2 -70 % S4 -328 % S6 -149 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | 2aaf54208275 | screen_failed | S2 -9343 % S4 -43733 % S6 -20604 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a5fe5e1e1dc4 | screen_failed | S2 -159 % S4 -752 % S6 -400 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 5a326c4553af | screen_failed | S2 -29 % S4 -126 % S6 -90 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 9779d65588d5 | screen_failed | S2 -454559 % S4 -2127721 % S6 -967146 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 3eeae79f6077 | screen_failed | S2 -421 % S4 -1969 % S6 -895 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | e5c8f64a6bec | screen_failed | S2 -41 % S4 -191 % S6 -87 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | c5fdd9883036 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | 30761ae606ab | screen_failed | S2 -435415 % S4 -2038115 % S6 -926416 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 4d6c01cc295b | screen_failed | S2 -10 % S4 -49 % S6 -36 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 4d1d89e152b9 | screen_failed | S2 -427070 % S4 -1999050 % S6 -910853 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | a960836572f0 | screen_failed | S2 -3 % S4 -16 % S6 -35 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | c63735fafc4c | screen_failed | S2 -34496 % S4 -161509 % S6 -74780 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | ee4a328911b9 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | 380a0735ac73 | screen_failed | S2 -110250 % S4 -516063 % S6 -234574 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | 8db9783576f3 | screen_failed | S2 -174646 % S4 -817490 % S6 -393240 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | e1b1925014aa | screen_failed | S2 -265828 % S4 -1244299 % S6 -575157 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | dde0bdb702f3 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 67a12e0159b2 | screen_failed | S2 -263055 % S4 -1231323 % S6 -570423 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 604cf1816a29 | screen_failed | S2 30 % S4 10 % S6 31 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | 9ee0c4a57474 | screen_failed | S2 -113 % S4 -529 % S6 -248 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | 30e0205803c0 | screen_failed | S2 -609 % S4 -2291 % S6 -1345 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | bb1a87887704 | screen_failed | S2 -283575 % S4 -1327370 % S6 -632461 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | d4df618af710 | screen_failed | S2 -1820 % S4 -8520 % S6 -3873 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 89b987cfbe25 | screen_failed | S2 -55 % S4 -259 % S6 -119 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | 9b09914e651f | screen_failed | S2 -2 % S4 -8 % S6 -32 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | cc02e1566607 | screen_failed | S2 -1871 % S4 -8759 % S6 -4131 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 6cb43a3d4dc9 | screen_failed | S2 -103 % S4 -484 % S6 -220 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | a5a39e3e2202 | screen_failed | S2 -460531 % S4 -2155679 % S6 -979854 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e27a21b4b19f | screen_failed | S2 -18 % S4 -83 % S6 -38 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 9a11bbf0801d | screen_failed | S2 -11 % S4 -54 % S6 -54 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 1a35bcbc3b5d | screen_failed | S2 -451243 % S4 -2112202 % S6 -960092 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | 1f57b304e113 | screen_failed | S2 -455057 % S4 -2130056 % S6 -968207 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | 98f3d84ef578 | screen_failed | S2 -53 % S4 -249 % S6 -116 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | f25a31afb634 | screen_failed | S2 -3 % S4 -25 % S6 -13 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 13a2d70a0cf1 | screen_failed | S2 10 % S4 -15 % S6 23 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | c6d2736dbf4e | evaluated | S2 220 % S4 273 % S6 349 % | c0099 | 0/6 | 0.74 | underpower / overvoltage / ripple |
| 48 | 2 | random-143 | new_topology | ddb57b25a1e5 | screen_failed | S2 28 % S4 -52 % S6 15 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | f4df288dc8ea | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | 2d61d43e32d4 | screen_failed | S2 -327264 % S4 -1531831 % S6 -716249 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 142908209429 | screen_failed | S2 -10 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | b52f6d812032 | screen_failed | S4 -1509 % S6 -686 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | ffb6b8d39032 | screen_failed | S2 -19 % S4 -91 % S6 -70 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | 4f8a77609480 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 78d6c9c53daf | screen_failed | S2 -65 % S4 -306 % S6 -141 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 76907008ff8c | screen_failed | S2 -26 % S4 -122 % S6 -56 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | b91e4a4a44d0 | screen_failed | S2 -385528 % S4 -1804600 % S6 -836564 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | 1fd22031301a | screen_failed | S2 -382104 % S4 -1788482 % S6 -813867 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | 21b806a8ba13 | screen_failed | S2 -394658 % S4 -1847307 % S6 -839701 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 29fe5d348d74 | screen_failed | S2 -177 % S6 -365 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 93f6ee16b4f2 | screen_failed | S2 -2 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 9b4fccfc2fe8 | screen_failed | S2 -110 % S4 -512 % S6 -233 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 6175a4a8f90d | screen_failed | S2 -63661 % S4 -297986 % S6 -143672 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | d78c4fff4a27 | screen_failed | S2 -64298 % S4 -300969 % S6 -136805 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | 8048d0d1c534 | screen_failed | S2 -24 % S4 -112 % S6 -52 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | aecc39d72023 | screen_failed | S2 4 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 0e0e26edfbe2 | screen_failed | S2 -457572 % S4 -2141825 % S6 -973557 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 4b64ca4e0370 | screen_failed | S2 -20807 % S4 -97392 % S6 -44269 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | 6b0446f3ed97 | screen_failed | S2 -321 % S4 -1495 % S6 -701 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | e4b035c2e64f | screen_failed | S2 -5115 % S4 -23944 % S6 -10884 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 86fcd70444ac | screen_failed | S2 -386 % S4 -1809 % S6 -830 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | e99bf21acb45 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | ddfce3b218fb | screen_failed | S2 -366242 % S4 -1714326 % S6 -779239 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 9fad1f02bbff | screen_failed | S2 -141047 % S4 -660455 % S6 -327499 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 5ee63edfe693 | screen_failed | S2 -307263 % S4 -1438251 % S6 -670836 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 41d6def72ce4 | screen_failed | S2 -19820 % S4 -92987 % S6 -43376 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 0043dcd4279f | screen_failed | S2 -314612 % S4 -1472654 % S6 -688619 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 4cae86e6c49d | screen_failed | S2 -435195 % S4 -2037081 % S6 -925949 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | 2e83c8682bb0 | screen_failed | S2 -460371 % S4 -2154926 % S6 -979512 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 072cc6ada6e9 | screen_failed | S2 -460265 % S4 -2154431 % S6 -979287 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 92a327c40c4c | screen_failed | S2 -24477 % S4 -114578 % S6 -52213 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 28302409024c | screen_failed | S2 -796 % S4 -3725 % S6 -1693 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 6d52cc5790fe | screen_failed | S2 -459459 % S4 -2150661 % S6 -977573 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | random-044 | 48 | 2.49 | 5.06 | c0048 | 0/6 |
| c0050 | random-101 | 48 | -10.75 | 4.17 | c0081 | 0/6 |
| c0099 | random-142 | 48 | 0.74 | 4.06 | c0142 | 0/6 |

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 19 % |
| S2 | 31 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 19 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3743 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23565 s |
| simulation wall time | 3741 s |
| screening simulations | 2121 |
| screening wall time | 2569 s |
| value sizing wall time | 979 s |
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
