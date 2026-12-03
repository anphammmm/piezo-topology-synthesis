# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed4`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 66f19d207c3d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | f8203a1aade9 | screen_failed | S2 -5 % S4 -18 % S6 -11 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 9b4a5d9bf5eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | a3b9822786a3 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | 8fc4d046407c | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 5791ae02a6a1 | screen_failed | S2 -12 % S4 -57 % S6 -27 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 3d69ee3dc74a | screen_failed | S2 -20 % S4 -92 % S6 -42 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 261b78e221bc | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | d66626be72e0 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | d94a55c0640b | screen_failed | S2 -16 % S4 -73 % S6 -33 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 07185d807083 | screen_failed | S2 -348675 % S4 -1632098 % S6 -741863 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | f682ab2e11bc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 8f70dc0175fe | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | c0131258d355 | screen_failed | S2 -459818 % S4 -2152340 % S6 -978337 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | a7ad64e7d387 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 2a8288e42eb6 | screen_failed | S4 -44 % S6 -21 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | 48dd1d830555 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | b273768da33f | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 677a5d4f4d74 | screen_failed | S2 -11363 % S4 -53190 % S6 -25020 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 17cfa900614e | screen_failed |  | - | - | - | sim_failed |
| 7 | 3 | uct-021 | new_topology | cd3322718dbd | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | 0b0588e71704 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 549444e1e756 | screen_failed |  | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | ab31b2b62f2e | screen_failed | S2 -1 % S4 -5 % S6 -32 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 6d641522639b | screen_failed |  | - | - | - | sim_failed |
| 9 | 2 | uct-026 | new_topology | bb53236bcdf6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 2b7dfc122036 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 8815daa6b6f0 | screen_failed | S2 -5 % S4 -19 % S6 -10 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 82c7a004c738 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | c43d58c5b3c6 | screen_failed | S2 -49891 % S4 -233531 % S6 -132445 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 0e56c58ded2d | screen_failed | S2 -227 % S4 -1055 % S6 -491 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 89119df8b0c7 | screen_failed | S2 -219061 % S4 -1025390 % S6 -466086 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 47faa6c3ce66 | screen_failed | S2 -2044 % S4 -9209 % S6 -4453 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | de8292a2485c | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 29fac2c74a99 | screen_failed | S2 -90 % S4 -420 % S6 -205 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 32ece6ca8a66 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 92b98b33b0dd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 8fc86836bfcd | screen_failed | S2 -460439 % S4 -2155248 % S6 -979658 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | f60bf65b37ca | screen_failed | S2 -559 % S4 -2615 % S6 -1189 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | beec4fe1f296 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 6a7543a5d31b | screen_failed | S2 -59 % S4 -269 % S6 -127 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | ed1adf6c9f15 | screen_failed | S2 -281504 % S4 -1317651 % S6 -616279 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 8b77ecf6734e | screen_failed | S2 -385955 % S4 -1806596 % S6 -821180 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | f3868331a5fe | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | fa144ccc445f | screen_failed | S2 -4 % S4 -15 % S6 -9 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 535bf3b52534 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | ded96aac9d23 | screen_failed | S2 -6 % S4 -33 % S6 -15 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | 9b0608084472 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | 6e92e54e54d0 | screen_failed | S2 -28 % S4 -133 % S6 -62 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 32b8b64bda5e | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 9b8f5d52d78d | screen_failed | S2 -115 % S4 -539 % S6 -268 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | 9a1d02ff7f7f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | c418b1f3511d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | f33c9cf382ac | screen_failed | S2 0 % S4 3 % S6 1 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 565375553711 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | be87b08548b2 | screen_failed | S2 -15 % S4 -58 % S6 -29 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | a508c53c9b28 | screen_failed | S2 -611 % S4 -2857 % S6 -1324 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | f3413c1711cc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 6cc4a37420d8 | screen_failed | S2 -17 % S4 -216 % S6 -85 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 18db96ec690c | screen_failed |  | - | - | - | sim_failed |
| 21 | 1 | uct-061 | new_topology | 2aea4392ca3b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | b8e326ed9b0c | screen_failed | S2 -314589 % S4 -1472546 % S6 -688570 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 6cb6e21560fe | screen_failed | S2 -712 % S4 -3332 % S6 -1612 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 1e4ab2d0af42 | screen_failed | S2 -243 % S4 -1067 % S6 -516 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | abefbeac219f | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 9ba8e20a37cc | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 87db5b9f69ec | screen_failed | S2 -406367 % S4 -1902143 % S6 -864610 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | c6137725ef93 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 020d6ea33100 | screen_failed | S2 -259 % S4 -1212 % S6 -551 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | e7473953cb09 | screen_failed | S2 -317436 % S4 -1485872 % S6 -690423 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 05325ab21f5b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | cd7fa11898ac | screen_failed | S2 -0 % S4 -4 % S6 -59 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 9f2f1b68c6d7 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | ad26e2acf4cc | screen_failed | S2 -250951 % S4 -1174663 % S6 -566538 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | cc8717e3d13a | screen_failed | S2 -309211 % S4 -1447369 % S6 -657895 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 0e89931efd0b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 5a2c2b2417ba | screen_failed | S2 -5 % S4 -18 % S6 -10 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | ab7693764bbb | screen_failed | S2 -465 % S4 -2177 % S6 -1015 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | afded8180bf5 | screen_failed | S2 -162003 % S4 -758310 % S6 -374933 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 27ccf70068b6 | screen_failed | S2 -298567 % S4 -1397547 % S6 -648418 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | f3ab1b00335f | screen_failed | S2 75 % S4 47 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 8f9784bb6965 | screen_failed | S2 -569 % S4 -2139 % S6 -1322 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 6fad988364d7 | screen_failed | S2 -4 % S4 -40 % S6 -22 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | 03a3fc3176fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 7813d6787d17 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 44d1f5004b46 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 7d7f56d1632f | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 03509e55ff78 | screen_failed | S2 -1 % S4 -4 % S6 -27 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 7e4aa94ddf13 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 3a56c926dab5 | screen_failed | S2 -167675 % S4 -784862 % S6 -399075 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 5bd1357c92c1 | screen_failed | S2 -2134 % S4 -9988 % S6 -4540 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | b5d6147a45c5 | screen_failed | S2 -458919 % S4 -2148130 % S6 -976423 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 18770279b130 | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 4e81f68dd392 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 195ea08e2830 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 4742aa3df2a2 | screen_failed | S2 -25 % S4 -117 % S6 -54 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 080611a2df1b | screen_failed | S2 -1770 % S4 -8285 % S6 -3861 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | c23c4eb175de | screen_failed | S2 -80 % S4 -372 % S6 -170 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 8a0b9444cefc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 704cc230eef7 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | a603a243230e | screen_failed | S2 -20 % S4 -94 % S6 -43 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | b70f7fc52b1a | screen_failed | S2 -370646 % S4 -1734936 % S6 -788607 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 9164fd7eddd7 | screen_failed | S2 -466 % S4 -2181 % S6 -992 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 5caa725c9981 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 8b48766497ee | screen_failed | S2 -4656 % S4 -21796 % S6 -9907 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 5fde01d191ac | screen_failed | S4 -48 % S6 -50 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 638f2210842f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 62ee3d84c9ae | screen_failed | S2 -11 % S4 -53 % S6 -80 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | ea27799933fe | screen_failed | S2 -23 % S4 -118 % S6 -50 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 9a3469c69fef | screen_failed | S2 -12 % S4 -56 % S6 -27 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 411cb1cc0356 | screen_failed |  | - | - | - | sim_failed |
| 38 | 1 | uct-112 | new_topology | 576ae7f19bcb | screen_failed | S2 -19 % S4 -87 % S6 -40 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | 10d3b96d6ded | screen_failed | S2 -1334 % S4 -6242 % S6 -2837 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | e59b1573db1d | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | beb8965daf48 | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 019c427b57ca | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 85a86bd7043f | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 129099e85ec7 | screen_failed | S2 -5960 % S4 -27464 % S6 -13047 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 96a18ebc6ac9 | screen_failed | S2 -17597 % S4 -82367 % S6 -37440 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 0cca70e30171 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | ce8d70e656d2 | screen_failed | S2 -5 % S4 -21 % S6 -12 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | aeb4c4464e4f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | cb10f752c247 | evaluated | S2 153 % S4 166 % S6 280 % | c0001 | 0/6 | 2.30 | underpower / overvoltage / ripple |
| 42 | 1 | uct-124 | new_topology | 4775f23b30d3 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | e6f755f47285 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 9acd5b8dd5ef | screen_failed | S2 0 % S4 1 % S6 11 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | bc696299ce82 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 0046edeb0bb6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | f734f48f0d4a | screen_failed | S2 -268 % S4 -706 % S6 -578 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 55bf2313216d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | b651ca246b54 | screen_failed | S2 -58 % S4 -272 % S6 -124 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 5913891d947f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 558205cc769e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | b713474d7540 | screen_failed | S2 -554 % S4 -2033 % S6 -1179 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | f15da5c4d810 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 7f9f6a5127ba | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | d66581ede39a | screen_failed | S2 -194 % S4 -535 % S6 -396 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | da187581623b | screen_failed | S2 -115 % S4 -538 % S6 -243 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | b3dadaade9f4 | screen_failed | S2 1 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | b053230e0370 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | eb6879991538 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 981bd7a3bb1e | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 271297faa25a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 757c06346aa3 | screen_failed |  | - | - | - | sim_failed |
| 49 | 1 | uct-145 | new_topology | cc99c9ba44b7 | screen_failed | S2 -460329 % S4 -2154732 % S6 -979424 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 748bfb44a378 | screen_failed | S2 -166376 % S4 -778426 % S6 -353956 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 8baa9837d280 | screen_failed | S2 -1415 % S4 -6621 % S6 -3040 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | a7d3dd534e22 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 2bee17d75dcc | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | d689022f45f6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | c468c6877c29 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | b0f549081eaf | screen_failed | S2 -9 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 27f52705c732 | screen_failed | S2 0 % S4 1 % S6 -1 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 834445c26629 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | a691e7d4dce0 | screen_failed | S2 -16 % S4 -76 % S6 -44 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 82c570c1cbc2 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 49931383dc51 | screen_failed | S2 -0 % S4 -0 % S6 -3 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | ee3581a9d889 | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 72baefdbefec | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 7fbdd60535b9 | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | fdf1afe39cd6 | screen_failed | S2 -15 % S4 -64 % S6 -32 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | f433c616e21d | screen_failed | S2 -248582 % S4 -1163575 % S6 -539658 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 1115fb68411c | screen_failed | S2 -5221 % S4 -24437 % S6 -11137 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | d63412d52945 | screen_failed | S2 -234450 % S4 -1097426 % S6 -509182 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | a1b534d32bde | screen_failed | S2 -437323 % S4 -2047042 % S6 -930474 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 9c44e1f65b9a | screen_failed | S2 -112 % S4 -525 % S6 -253 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 1b64aadf6302 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 03d85d88e62d | screen_failed | S2 -12 % S4 -55 % S6 -82 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | ef7c75f0a6c0 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | f5ee0c0dbdc8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 687e727ab7f7 | screen_failed | S2 -419 % S4 -1961 % S6 -920 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | dfe081f44b7f | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 1226d9630d28 | screen_failed | S2 65 % S4 -249 % S6 87 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 71a0206cc0cb | screen_failed | S2 -314721 % S4 -1473163 % S6 -669620 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 3571e8b1ad62 | evaluated | S2 189 % S4 330 % S6 335 % | c0002 | 0/6 | 7.68 | underpower / ripple |
| 59 | 2 | uct-176 | new_topology | 3777502b9d11 | evaluated | S2 165 % S4 226 % S6 231 % | c0003 | 0/6 | 3.72 | underpower / overvoltage / ripple |
| 59 | 3 | uct-177 | new_topology | 54e9fa728a8e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 16679d0288fd | screen_failed | S2 -11 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | ce03b952e770 | screen_failed | S2 -346204 % S4 -1620446 % S6 -736660 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 683deba76f54 | screen_failed | S2 -454124 % S4 -2125691 % S6 -966222 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 4a996d157265 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 6e946b7f601e | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | ef7fb42085fd | screen_failed | S2 -449642 % S4 -2104705 % S6 -956685 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 6c13d8e02aae | screen_failed | S2 -0 % S4 -3 % S6 -29 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | ade46c238e30 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | e67d803b88ef | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 0acde19ff657 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 52d0712040d3 | screen_failed | S2 -393967 % S4 -1844093 % S6 -854849 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | 6d5b2f1e144a | screen_failed | S2 -309211 % S4 -1447369 % S6 -657895 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 5b122a4883e9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 96f302ac7ee1 | screen_failed | S2 -14 % S4 -64 % S6 -29 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 09a751faf261 | screen_failed | S2 -173953 % S4 -814247 % S6 -370112 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | 0c40ff929023 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 92b979814757 | screen_failed |  | - | - | - | sim_failed |
| 65 | 3 | uct-195 | new_topology | 80af7695f600 | screen_failed | S2 -21 % S4 -96 % S6 -44 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | 27cfddf551fe | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | 8a09fb9a026d | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | a1f019dfb16f | screen_failed |  | - | - | - | sim_failed |
| 67 | 1 | uct-199 | new_topology | 4d0a30921d79 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | a3552d5bcfcf | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | b2e66b91946e | screen_failed | S2 -17 % S4 -78 % S6 -35 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 3e282784d0cd | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | 972fc7f36325 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | 7bb38a12a037 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | 30d7ad5584af | screen_failed | S2 -13 % S4 -55 % S6 -27 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 4810e29c43c2 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | 869c0cf2475c | screen_failed | S2 -135 % S4 -419 % S6 -283 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | f4482a974d3f | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 35d1955188f7 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | a6bb81f1437e | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | uct-175 | 48 | 7.68 | 7.68 | c0004 | 0/6 |
| c0003 | uct-176 | 48 | 3.72 | 3.73 | c0057 | 0/6 |

100 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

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
| S1 | 6 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 6 % |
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
| wall time | 3131 s |
| model calls | 71 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3206 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19254 s |
| simulation wall time | 3129 s |
| screening simulations | 2442 |
| screening wall time | 2416 s |
| value sizing wall time | 529 s |
| designs proposed / invalid / duplicate | 210 / 0 / 0 |
| structures / passed the screen | 210 / 3 |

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
