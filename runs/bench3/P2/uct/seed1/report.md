# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/uct/seed1`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | dcc4f1229e9d | screen_failed |  | - | - | - | sim_failed |
| 1 | 2 | uct-002 | new_topology | 0adfaba9f9cd | screen_failed | S2 6 % S4 4 % S6 15 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 8ef0de9671e9 | screen_failed | S2 -16513 % S4 -77542 % S6 -36652 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 456aac09a141 | screen_failed | S2 -374604 % S4 -1760637 % S6 -824157 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b61db75ba56c | screen_failed | S2 -27296 % S4 -128303 % S6 -58924 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 9c7800a08902 | screen_failed | S2 -977048 % S4 -4592125 % S6 -2149505 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e1d4d569a3a1 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 00bb9326cdcd | screen_failed | S2 -20 % S4 -87 % S6 -42 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | be0c0f948603 | screen_failed | S2 -4844 % S4 -22765 % S6 -10690 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 3a62a1ce4d92 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | edf89474ee2f | screen_failed | S2 -6868 % S4 -32279 % S6 -15109 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 92c7af0383d7 | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 3856652ee6a2 | screen_failed | S2 -6391 % S4 -30030 % S6 -14052 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 9aa81905e564 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | ca40e6a8f16d | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 02342230fd48 | screen_failed | S2 -942743 % S4 -4430890 % S6 -2074034 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 1edabf2c8eea | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | ffb5877e8ba3 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 511924f4214d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | b8dd5efa4c88 | screen_failed | S2 -1 % S4 -5 % S6 5 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 2f3d533d6a46 | screen_failed | S2 -2677 % S4 -12581 % S6 -5889 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 8f08e3fefecf | screen_failed | S2 -914698 % S4 -4299080 % S6 -2012335 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | a2fa10ff4982 | screen_failed | S2 -331 % S4 -962 % S6 -708 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | f87351a8aad5 | screen_failed | S2 -730169 % S4 -3431795 % S6 -1627237 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | af42040a5b14 | screen_failed | S2 -12 % S4 -59 % S6 -28 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 931334f7e30c | screen_failed | S2 -191 % S4 -903 % S6 -440 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | bc795579138a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 13b9ec45d813 | screen_failed | S2 -831159 % S4 -3906446 % S6 -1850058 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 6f5765fe034b | screen_failed | S2 -191973 % S4 -902272 % S6 -411524 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 650640c79783 | screen_failed | S2 -13 % S4 -61 % S6 -29 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 6f8476dc582b | screen_failed | S2 -812446 % S4 -3818495 % S6 -1810372 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 1838bd7fb9f7 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | cda1801e007a | screen_failed | S2 -777282 % S4 -3653226 % S6 -1732104 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 24a6c343bd0f | screen_failed | S2 -976562 % S4 -4589843 % S6 -2148437 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 3c6dab940560 | screen_failed | S2 -362 % S4 -1703 % S6 -813 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | a3c740ba46d6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | fa5266f7e1f1 | screen_failed |  | - | - | - | sim_failed |
| 13 | 2 | uct-038 | new_topology | c9cb5fc46f15 | screen_failed | S2 -16 % S4 -76 % S6 -37 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | b3ae3212a5b5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | fbe58e196c4d | screen_failed | S2 -302 % S4 -1418 % S6 -660 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 5edaaecadc12 | screen_failed | S2 -2357 % S4 -11079 % S6 -5131 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 6eac43e4e32f | screen_failed | S2 -979033 % S4 -4601452 % S6 -2153874 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 02fa29dfc376 | screen_failed | S2 -258 % S4 -1212 % S6 -567 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 3fb16920d4e2 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 27cc3e479fe1 | screen_failed | S2 -13 % S4 -59 % S6 -64 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 245e7e6c4dbf | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | d6a2b38b7c51 | screen_failed | S2 -11 % S4 -12 % S6 -13 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | a9a5d269a694 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | e8013b514073 | screen_failed | S2 -2412 % S4 -11335 % S6 -5307 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | b074c622aa54 | screen_failed | S2 -2 % S4 -10 % S6 -76 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | f17f68fd1700 | screen_failed |  | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | a99e5eb680f6 | screen_failed | S2 -678612 % S4 -3189478 % S6 -1504733 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 41de20bf6ec3 | screen_failed | S2 -6076 % S4 -28560 % S6 -13378 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 9db3b9f300e9 | screen_failed | S2 -443 % S4 -1436 % S6 -1128 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | dbd8a5b97b0a | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 89f7b9b62be4 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 0e198cac13b3 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | c539d488e518 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | bedfd939814d | screen_failed | S2 -783014 % S4 -3680163 % S6 -1744861 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | f849253fba0f | screen_failed | S2 -708437 % S4 -3329652 % S6 -1558560 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | af26e33e178f | screen_failed | S2 -35413 % S4 -166439 % S6 -83892 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 7efa42ff73b4 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 530041214844 | screen_failed | S2 -950077 % S4 -4465360 % S6 -2090169 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 57b2ab539c2b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 678accb92020 | screen_failed | S2 -22 % S4 -105 % S6 -50 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 17d45ce5b9b5 | screen_failed | S2 -65661 % S4 -308608 % S6 -144455 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | b9f170b82e30 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 02b6e3bdc08a | screen_failed | S2 -1 % S4 -5 % S6 -29 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 12d6a3d83215 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 9acc772ff460 | screen_failed | S2 -4 % S4 -13 % S6 -7 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 309d549195ff | screen_failed | S2 -964380 % S4 -4532588 % S6 -2121637 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 146acb1bab07 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 9596d396536f | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 723ac3225c38 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 49c044d3e545 | screen_failed | S2 -722476 % S4 -3395639 % S6 -1601698 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 9d65cfff6280 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 18db69a5f6fc | screen_failed | S2 -477 % S4 -2246 % S6 -1073 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 6b6ac7a6e7b7 | screen_failed | S2 -144631 % S4 -679770 % S6 -310259 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | bc0ccbd80204 | screen_failed | S2 -1 % S4 -6 % S6 -37 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 7583ee13d87a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 959b08b077b3 | screen_failed | S2 -11 % S4 -53 % S6 -27 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | aad1aeba7f23 | screen_failed | S2 -124 % S4 -583 % S6 -273 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | c6b9d7e1febf | screen_failed | S2 -76 % S4 -356 % S6 -175 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 8d994ac0c985 | screen_failed | S2 -679 % S4 -3188 % S6 -1494 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 641fa0093038 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 55c513a72a9d | screen_failed | S2 -3749 % S4 -17623 % S6 -8250 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | fd6c33328776 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | bd1b9e51b54e | screen_failed | S2 -379 % S4 -1781 % S6 -824 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 9208ac7c6114 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | ba81d3101dda | screen_failed | S2 -582516 % S4 -2737824 % S6 -1347145 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 439d5694e699 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | fcfdc1954d08 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | e411d7355742 | screen_failed | S2 -187 % S4 -877 % S6 -410 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 36a78329ba03 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 4bb4d52ee281 | screen_failed | S2 -288 % S4 -1345 % S6 -633 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 4a26030e6474 | screen_failed | S2 -729882 % S4 -3430444 % S6 -1618098 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | f670adc8c886 | screen_failed | S2 -430 % S4 -1478 % S6 -71 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 4a8fc4e8da8c | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | d861ea7aef80 | screen_failed | S2 -642 % S4 -3016 % S6 -1414 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 451248bc596c | screen_failed | S2 -865 % S4 -4065 % S6 -1970 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | ad427b4cb243 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 799e70610408 | screen_failed | S2 -17 % S4 -78 % S6 -36 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 6112b9d84236 | screen_failed | S2 -15 % S4 -72 % S6 -33 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | ee0a665f7c4d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 7f25f6ca6d5b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 342956b33407 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 5c7baed2fbdf | screen_failed | S2 -12 % S4 -63 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | dbeff8045ac3 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | eb184da565cf | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | e8b8d008e43c | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 1afd7c3823c5 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 8f0bbf7bcc93 | screen_failed |  | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | e5e5c628e703 | screen_failed | S2 -100 % S4 -470 % S6 -218 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 00bdeaa607ec | screen_failed | S2 -258 % S4 -1214 % S6 -576 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 342325321c30 | screen_failed | S2 -31782 % S4 -149373 % S6 -75364 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | a23ad700c724 | screen_failed | S2 -298 % S4 -1399 % S6 -696 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 5ab4c26da13e | screen_failed | S2 -671491 % S4 -3156007 % S6 -1508934 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | d77b5b3273e9 | screen_failed | S2 -978579 % S4 -4599319 % S6 -2152873 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 9ffab6587b0b | screen_failed | S2 -891260 % S4 -4188939 % S6 -1960776 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | e4c7211c4f88 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | b60d335c6589 | screen_failed | S6 -28 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | a135fe901947 | screen_failed | S2 -30664 % S4 -144122 % S6 -67461 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | d7dc2175eb08 | screen_failed | S2 -31355 % S4 -147432 % S6 -69875 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 70f26d4e186f | screen_failed | S2 -696727 % S4 -3274569 % S6 -1544671 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 116cd0efb9d8 | screen_failed | S2 -818620 % S4 -3847516 % S6 -1818927 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 6ce81c120345 | screen_failed | S2 -11 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | b3964af72826 | screen_failed |  | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | b787b0269165 | screen_failed | S2 -137880 % S4 -648038 % S6 -295828 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 14f0f4a82513 | screen_failed | S2 -637 % S4 -2993 % S6 -1400 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 991bb497dbb5 | screen_failed | S2 -86 % S4 -406 % S6 -190 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 3846b23c1611 | screen_failed | S2 -776348 % S4 -3648833 % S6 -1707965 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | cb25e0f87b9c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 5d793cd93a91 | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | e15b626659b9 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 1ade13ef7c1e | screen_failed |  | - | - | - | sim_failed |
| 46 | 1 | uct-136 | new_topology | a379edfdc8cd | screen_failed | S2 -3683 % S4 -17311 % S6 -8104 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 41124979584d | screen_failed | S2 -693155 % S4 -3257827 % S6 -1536763 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | f791c08f0539 | screen_failed |  | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 2b09ef9b0bff | screen_failed | S2 -41582 % S4 -195434 % S6 -91480 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | d8006054b1bc | screen_failed | S2 -7706 % S4 -36217 % S6 -16953 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | b6ab3238294c | screen_failed | S2 1 % S4 8 % S6 -3 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 1fd8be2f5b4f | screen_failed | S2 -601 % S4 -2766 % S6 -1349 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 1631a647e899 | screen_failed | S2 -1679 % S4 -7890 % S6 -3822 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | eb99404a86f4 | screen_failed | S2 -66463 % S4 -312377 % S6 -146219 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | c08c53e90b58 | screen_failed | S2 -41540 % S4 -195238 % S6 -98589 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 08bd585e8682 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 67587453408c | screen_failed | S2 -671330 % S4 -3155253 % S6 -1508584 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 48551564b951 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 068a679c0202 | screen_failed |  | - | - | - | sim_failed |
| 50 | 3 | uct-150 | new_topology | 80b70c45e473 | screen_failed |  | - | - | - | sim_failed |
| 51 | 1 | uct-151 | new_topology | fcba045180e9 | screen_failed | S2 -738841 % S4 -3472552 % S6 -1637937 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 0fdd8b4dc517 | screen_failed |  | - | - | - | sim_failed |
| 51 | 3 | uct-153 | new_topology | 01e0a5c74eac | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 83e528388a95 | screen_failed | S2 -671330 % S4 -3155249 % S6 -1508582 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 8515e4f8f9fd | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | e806a9fd24ca | screen_failed | S2 -956371 % S4 -4494943 % S6 -2104016 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | c81b42a50f76 | screen_failed | S2 -840788 % S4 -3951703 % S6 -1868145 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | ce97ba8bb933 | screen_failed | S2 -29333 % S4 -138046 % S6 -91398 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 2d76d813f67b | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 7b992fac09fd | screen_failed | S2 -934209 % S4 -4390816 % S6 -2055258 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 105eb1fd13c7 | screen_failed | S2 -695494 % S4 -3268823 % S6 -1530089 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | c2d69724f3b1 | screen_failed | S2 -2 % S4 -10 % S6 -6 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 40e8aa61b7d6 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | e49a474916e1 | screen_failed | S2 -7 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | e3893b3fdb2b | screen_failed | S2 -13 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | dea18a5439a1 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 1e45eea85e97 | screen_failed | S2 -596743 % S4 -2804694 % S6 -1348269 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 276d601753fe | screen_failed | S2 -439 % S4 -2064 % S6 -986 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | b208a71220e3 | screen_failed | S2 -12 % S4 -64 % S6 -28 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | dfd2e301faa4 | screen_failed | S2 -7 % S4 -32 % S6 -15 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 5eff94247717 | screen_failed | S2 -978565 % S4 -4599255 % S6 -2152843 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 3ee230bdab01 | screen_failed | S2 -14 % S4 -64 % S6 -30 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 9e675b8f7406 | screen_failed | S2 -958806 % S4 -4506390 % S6 -2109374 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 069e802974e8 | screen_failed |  | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 4ce2bde59486 | screen_failed | S2 -846 % S4 -3982 % S6 -1863 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 5baad6baa03e | screen_failed | S2 -1173 % S4 -5515 % S6 -2538 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 4982839f44e1 | screen_failed | S2 -122 % S4 -509 % S6 -250 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 59e1a38894c7 | screen_failed | S2 -4 % S4 -19 % S6 -10 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 36ee95c98534 | screen_failed | S2 -3357 % S4 -15710 % S6 -7500 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 1046e1db9d4a | screen_failed | S2 -831019 % S4 -3905789 % S6 -1828242 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 3d3988ade657 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | e25d7bcdd206 | screen_failed | S2 -31 % S4 -144 % S6 -68 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 6b7a1ac8fbf5 | screen_failed | S2 -268441 % S4 -1261662 % S6 -616293 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 931c86a20d96 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 9030379a9975 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | a62465740c2c | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | df6deabc03fb | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | fd27fc36f331 | screen_failed | S2 -5 % S4 -23 % S6 -45 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 46f987b1830f | screen_failed | S2 -3531 % S4 -16604 % S6 -7825 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 8ac498041a33 | screen_failed |  | - | - | - | sim_failed |
| 64 | 2 | uct-191 | new_topology | bf18d9de346a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | d90e9f78d9d7 | screen_failed | S2 -671651 % S4 -3156760 % S6 -1496967 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 871a7e6d897c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 0b468e2b394d | screen_failed | S2 -240 % S4 -1352 % S6 -624 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 266263d7de18 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | ca0703c933a2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | a07028c694c0 | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | d53388d4079d | screen_failed | S2 10 % S4 30 % S6 21 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 16a7291bf1fc | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | aa7c0a6398a7 | screen_failed | S2 -931603 % S4 -4378528 % S6 -2049527 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | b2b98a086731 | screen_failed | S4 -3486388 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 4366c9e1935e | screen_failed | S2 -13 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 3d7b9ddde2e8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | a3c865d82888 | screen_failed | S2 -16 % S4 -76 % S6 -36 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 06ec61fb4e7e | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | f01e7c846c94 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | e7085e21fa41 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 53f6c38741d7 | screen_failed | S2 -5 % S4 -16 % S6 -13 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 5625d7913fbb | screen_failed | S2 -195 % S4 -916 % S6 -429 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | ed80b0fddd79 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | dea8179ebf11 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 9b695ae22fd3 | screen_failed | S2 -13 % S4 -69 % S6 -30 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | fae319293cd3 | screen_failed | S2 -887756 % S4 -4172452 % S6 -1972434 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 9a6fd3cf5316 | screen_failed | S2 -846095 % S4 -3976648 % S6 -1879930 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 0271e8b91c0f | screen_failed | S2 -204019 % S4 -958890 % S6 -437117 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | 5068de4e2dc2 | screen_failed | S2 -403646 % S4 -1897138 % S6 -922926 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | 162f1b0b8e36 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 0d37e8290808 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | d8a03b6f113c | screen_failed | S2 -37 % S4 -176 % S6 -84 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | a3a94c44455a | screen_failed | S2 -200162 % S4 -940762 % S6 -428880 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 146448c3f9e3 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | 3f29dc4b2be5 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | dde0c08571b6 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | ac4f53d7dc75 | screen_failed | S2 -9804 % S4 -46008 % S6 -22291 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 344b073ffd59 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | 73808a16cad5 | screen_failed | S2 -367 % S4 -1723 % S6 -808 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 31db20ff83e1 | screen_failed | S2 -979334 % S4 -4602870 % S6 -2154535 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | c8c2bc7a0b51 | screen_failed | S2 -965722 % S4 -4538895 % S6 -2124589 % | - | - | - | underpower |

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
| wall time | 3766 s |
| model calls | 76 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2891 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20678 s |
| simulation wall time | 3758 s |
| screening simulations | 2721 |
| screening wall time | 3590 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 228 / 0 / 0 |
| structures / passed the screen | 228 / 0 |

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
