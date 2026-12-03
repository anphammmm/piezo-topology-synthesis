# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/uct/seed5`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | c28f8349fa9c | screen_failed | S2 -3353991 % S4 -10851149 % S6 -5168995 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | b7c7a143a25a | screen_failed | S2 -3829784 % S4 -12390478 % S6 -5783070 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | d4823ad36888 | screen_failed | S2 -1484 % S4 -4800 % S6 -2182 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 4a7eb48c4011 | screen_failed | S2 -2544 % S4 -7683 % S6 -3642 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b165770c52ff | screen_failed | S2 -733 % S4 -2370 % S6 -1080 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | fa0820dcca41 | screen_failed | S2 -578 % S4 -1819 % S6 -880 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 550f369c7e64 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 36a2bb07e29d | screen_failed | S2 -281 % S4 -919 % S6 -806 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | ebed281e9200 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | af927f4e7713 | screen_failed | S2 -187 % S4 -607 % S6 -275 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 7c42ab817e78 | screen_failed | S2 -5295028 % S4 -17130974 % S6 -7786923 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 0047a9970d21 | screen_failed | S2 -1018 % S4 -3295 % S6 -1494 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | c8519052da25 | screen_failed | S2 -188642 % S4 -610312 % S6 -277414 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | ca88ba083651 | screen_failed | S2 -508 % S4 -1645 % S6 -748 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | ec4c75d93a1b | screen_failed | S2 -1641 % S4 -5310 % S6 -2422 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | b9a7fb3ccf74 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | ec3c58f0b476 | screen_failed | S2 -2135 % S4 -6908 % S6 -3140 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | ddaa6642bbd9 | screen_failed | S2 -859 % S4 -2780 % S6 -1311 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 60f62b0af6ab | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 9520378e6992 | screen_failed | S2 -192 % S4 -621 % S6 -300 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 99cb6f6625fd | screen_failed | S2 -10170 % S4 -32913 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | a0412c64d8c5 | screen_failed | S2 -507856 % S4 -1643064 % S6 -746835 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 8887e00e6447 | screen_failed | S2 -3310 % S4 -10700 % S6 -5264 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 72bfc3446822 | screen_failed | S2 -5838066 % S4 -18887555 % S6 -8585387 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 0ab3cff9717e | screen_failed | S2 -2 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | b922e91cc9a0 | screen_failed | S2 -60 % S4 -393 % S6 -45 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 81826e908a2a | screen_failed | S2 -3743 % S4 -12107 % S6 -5651 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 6d9e5c95efb3 | screen_failed | S2 -6654810 % S4 -21530269 % S6 -9786486 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 06949d745c2a | screen_failed | S2 -2161 % S4 -6976 % S6 -3565 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | 798de280a62a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | 4ed03d38b05b | screen_failed | S2 -6598707 % S4 -21348757 % S6 -9703981 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | d75ec353a3a7 | screen_failed | S2 -6047469 % S4 -19565341 % S6 -8893337 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 24d8a7b5aaaa | screen_failed | S2 -5315415 % S4 -17196931 % S6 -8049799 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | d7f697f65b87 | screen_failed | S2 -347 % S4 -1124 % S6 -511 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 3c6b0f2730e9 | screen_failed | S2 -299141 % S4 -967809 % S6 -439916 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | e1eaca9069a9 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | a0cc1b0e0ef4 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 4a7ecbb57996 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 993682180580 | screen_failed |  | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 9aac4b345422 | screen_failed |  | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | eef91da022ee | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 25b3907bee13 | screen_failed | S2 -335388 % S4 -1085080 % S6 -493235 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 9551a7547107 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | cbdfa38570ed | screen_failed | S2 -6560154 % S4 -21224029 % S6 -9647286 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 15835aba8384 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 22f44de63b5d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | f9c40ccfc069 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | de59f1524bc0 | screen_failed | S2 -209 % S4 -675 % S6 -701 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | f4081ea938db | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | de660405766c | screen_failed | S2 -5351061 % S4 -17312257 % S6 -8103075 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | dc0fc94267d2 | screen_failed | S2 -6170537 % S4 -19963503 % S6 -9074319 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | ec075b617c28 | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 8ffde2ba725c | screen_failed | S2 -78830 % S4 -255040 % S6 -115927 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | de35abeb20eb | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 3a2550b7781a | screen_failed | S2 -4441 % S4 -14358 % S6 -6526 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | b1415369e561 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | 10b87e37ab99 | screen_failed | S2 -1243666 % S4 -4023579 % S6 -2224823 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 0a56068820ef | screen_failed | S2 -191 % S4 -618 % S6 -299 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | c3bf8eec85a5 | screen_failed | S2 -220 % S4 -716 % S6 -325 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | dfc76b838377 | screen_failed | S2 -35 % S4 -111 % S6 -74 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | 8f1b09428e5c | screen_failed | S2 -34 % S4 -111 % S6 -51 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | 1c62d0b1afa0 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 458f7f412d23 | screen_failed |  | - | - | - | sim_failed |
| 22 | 1 | uct-064 | new_topology | 81f521e79c05 | screen_failed | S2 -1557 % S4 -5083 % S6 -2723 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 91acfca29316 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 7d6e32d4446b | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | b2bad18cf530 | screen_failed | S2 -18454 % S4 -59688 % S6 -27540 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | 7db1eff6380f | screen_failed | S2 -737 % S4 -2384 % S6 -1077 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | f501ba1e1c5c | screen_failed | S2 -439 % S4 -1420 % S6 -663 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 05c2106a01b0 | screen_failed | S2 -2748 % S4 -8890 % S6 -4041 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | f43a458354d7 | screen_failed | S2 -194 % S4 -629 % S6 -303 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | 380dfed37170 | screen_failed | S2 -3160039 % S4 -10223656 % S6 -4810297 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | aab31d362ecd | screen_failed | S2 -1053 % S4 -3406 % S6 -1548 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 6798c8fa85ac | screen_failed | S2 -7987 % S4 -25849 % S6 -12710 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 914413f4ada4 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 0b0e43d56116 | screen_failed | S2 -192 % S4 -621 % S6 -300 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | 7f5acc62dd63 | screen_failed | S2 -3908 % S4 -12638 % S6 -5837 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 967450460778 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | cb3320ce9203 | screen_failed | S2 -228 % S4 -724 % S6 -338 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 7fdf7975961d | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 40dbb0193402 | screen_failed | S2 -1403756 % S4 -4540752 % S6 -2140978 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | fc2a261f2504 | screen_failed | S2 -42009 % S4 -135910 % S6 -61777 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 2ec67253f352 | screen_failed | S2 -3348 % S4 -10817 % S6 -5328 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | abc4d2ec72e8 | screen_failed | S2 -6637 % S4 -21488 % S6 -10436 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 25bb70f0dd6f | screen_failed | S2 -6658681 % S4 -21542791 % S6 -9792189 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 3cfefd6d8942 | screen_failed | S2 -205 % S4 -675 % S6 -307 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | f24d29877dc1 | screen_failed | S2 -6509542 % S4 -21060283 % S6 -9572856 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 49ab08727cc6 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | ce0732db9780 | screen_failed | S2 -1904502 % S4 -6161623 % S6 -3499600 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 419014c0e8de | screen_failed | S2 -3628642 % S4 -11739724 % S6 -5498263 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 3167e8e43027 | screen_failed | S2 -242 % S4 -768 % S6 -347 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 26a6ad9e2251 | screen_failed | S2 -5796240 % S4 -18752540 % S6 -8523882 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | a515c882403b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | 64edced657e8 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 167993f38927 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 45bf509d2839 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | b03922a3718d | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 118c391c6ea5 | screen_failed | S2 -1775839 % S4 -5745362 % S6 -2707692 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 5d44e51400d6 | screen_failed | S2 -3228333 % S4 -10444607 % S6 -4913545 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 17de0125bbcb | screen_failed | S2 -4082 % S4 -13249 % S6 -6025 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 7f5b9113861f | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 5fd6bc949f37 | screen_failed | S2 -859921 % S4 -2782098 % S6 -1264590 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 9f49ef02db5b | screen_failed | S2 -4473749 % S4 -14473893 % S6 -6579042 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 912e7eb80dcb | screen_failed | S2 -213 % S4 -701 % S6 -316 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | fe5c9c59743d | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 9e29df2f6d1b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | e04bfb4de0f1 | screen_failed | S2 -233 % S4 -745 % S6 -358 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | a02aae0d43d1 | screen_failed | S2 -3220054 % S4 -10417784 % S6 -4901435 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | f3e3796efaa7 | screen_failed | S2 -222 % S4 -676 % S6 -322 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 14f41fbda15d | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 543ccba7b278 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 6b8e3b41105a | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | c2f4460e0529 | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | b9b8c15d1749 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 7f77dad45b0a | screen_failed | S2 -331 % S4 -1072 % S6 -488 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | b3c5c9fa336c | screen_failed | S2 -210 % S4 -678 % S6 -700 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | b5a6ec027b15 | screen_failed |  | - | - | - | sim_failed |
| 40 | 1 | uct-118 | new_topology | 985f960910b0 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | 51930b17162e | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 69169e971113 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 89311af3f71a | screen_failed | S2 -200 % S4 -653 % S6 -295 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 4687fa67414a | screen_failed | S2 -15965 % S4 -51650 % S6 -23474 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | b16dffd3cc54 | screen_failed | S2 -275 % S4 -891 % S6 -411 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 14e4aea1c8d6 | screen_failed | S2 -2 % S4 -7 % S6 0 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 374ae6690243 | screen_failed | S2 -32 % S4 -105 % S6 -48 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | fa57cfc99af1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | a70a7462cd0f | screen_failed | S2 -1207 % S4 -3905 % S6 -2192 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | 9b16afe639a9 | screen_failed | S2 -189 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 42125c756d40 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 14e2e129f801 | screen_failed | S2 -3570026 % S4 -11550082 % S6 -5409568 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 2c740546c98c | screen_failed | S2 -40 % S4 -121 % S6 -58 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 053e2b17c472 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | b59809f4c9e3 | screen_failed | S2 -132317 % S4 -428084 % S6 -198149 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | bc1929fb4443 | screen_failed | S2 -11 % S4 -23 % S6 -12 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | 530c3a19f256 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 624c183ac508 | screen_failed | S2 -36 % S4 -117 % S6 -71 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 0c654d7a1130 | screen_failed | S2 -4468349 % S4 -14456422 % S6 -6571366 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 6ca2ba918bdc | screen_failed | S2 -191 % S4 -611 % S6 208366 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 02794e82222e | screen_failed | S2 -186 % S4 -605 % S6 -274 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 624a3f616d4c | screen_failed | S2 -5817140 % S4 -18820159 % S6 -8554975 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 2808fe1bd874 | screen_failed | S2 -190 % S4 -618 % S6 -280 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 33649c94e8c8 | screen_failed | S2 -5213583 % S4 -16867476 % S6 -7888550 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 6ff0ee6d9d34 | screen_failed | S2 -1571184 % S4 -5083244 % S6 -2310565 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | a41935346a01 | screen_failed | S2 -1057 % S4 -3400 % S6 -1599 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 4fa672a26f5e | screen_failed | S2 -9 % S4 -36 % S6 -68 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | b3f2a03e73e9 | screen_failed | S2 -38 % S4 -122 % S6 -456 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 7c4eda204b60 | screen_failed | S2 -16 % S4 -57 % S6 -36 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | e38c5f05db33 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 7663cd963164 | screen_failed | S2 -2 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 8e2f8a5f7597 | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 01b23d4a4051 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 4951d2686845 | screen_failed | S2 -3728787 % S4 -12063722 % S6 -5745233 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 7ba7d3adaa66 | screen_failed | S2 -191 % S4 -620 % S6 -299 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | d3568731b350 | screen_failed | S2 -206 % S4 -671 % S6 -332 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 57f9f0806c3d | screen_failed | S2 -13 % S4 -50 % S6 -37 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 4fae9bc1fa73 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 424430330ecf | screen_failed | S2 -26 % S4 -83 % S6 -429 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 8b25cd1d2ae6 | screen_failed | S2 -2614 % S4 -8464 % S6 -4749 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | c444e19cc1a7 | screen_failed | S2 -19 % S4 -63 % S6 -420 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 1d2e4cc165e1 | screen_failed | S2 -16 % S4 -57 % S6 -36 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 4b3ea2784392 | screen_failed | S2 -3 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | cd64ab156b0b | screen_failed | S2 -6612002 % S4 -21391770 % S6 -9723577 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 5662cf35adf8 | screen_failed | S2 -223 % S4 -739 % S6 -767 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 8d58f6a7d9d0 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | 9ec8f5fc6465 | screen_failed | S2 -775 % S4 -2506 % S6 -1139 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | e54a0406a7e2 | screen_failed | S2 -4357198 % S4 -14096818 % S6 -6407645 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | e008277fb2ad | screen_failed | S2 -196 % S4 -628 % S6 -307 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 1c4a05908742 | screen_failed | S2 -224 % S4 -725 % S6 -329 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 52792a86d804 | screen_failed | S2 -1125704 % S4 -3641977 % S6 -2062254 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 20cb1e834d42 | screen_failed |  | - | - | - | sim_failed |
| 57 | 3 | uct-171 | new_topology | 31732c5169d6 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 950ef49d014d | screen_failed | S2 -7 % S4 -22 % S6 -10 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | c9973ceac164 | screen_failed | S2 -211 % S4 -681 % S6 -705 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 439976bcc09c | screen_failed | S2 -998 % S4 -3212 % S6 -1851 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 2ea26cd16f87 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | 2b00242c3562 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 7d3861dcf776 | screen_failed | S2 -225 % S4 -726 % S6 -349 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | bc65d9d1880a | screen_failed | S2 -191 % S4 -618 % S6 -298 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | c182139a6498 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | c7f5a94f6051 | screen_failed | S2 -884 % S4 -2726 % S6 -1403 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | ba263e3ba212 | screen_failed | S2 -146 % S4 -472 % S6 -215 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 48c8a1f183f3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 3 | uct-183 | new_topology | 84b9ce80125b | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | f4ce79f4028c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 0264e869e47a | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | ffe3f1ae9176 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 69b55f79bdc6 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | 83830b7cbe28 | screen_failed | S2 -5292709 % S4 -17123470 % S6 -7783395 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | d37ab5a99fd3 | screen_failed | S2 -44 % S4 -131 % S6 -62 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | e484b84ca91f | screen_failed | S2 -21 % S4 -67 % S6 -440 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | a265379b40d1 | screen_failed | S2 -1142004 % S4 -3694721 % S6 -2093301 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | 728e5e079d66 | screen_failed | S2 -5188641 % S4 -16786784 % S6 -7653733 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | e265901a5091 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 63b831bdce5d | screen_failed | S2 -2000 % S4 -6471 % S6 -2941 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 662895aa9100 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 66 | 1 | uct-196 | new_topology | a2764dd70cbd | screen_failed | S2 -556231 % S4 -1799571 % S6 -1102175 % | - | - | - | underpower |
| 66 | 2 | uct-197 | new_topology | dd1b46fe923c | screen_failed | S2 -2887947 % S4 -9343389 % S6 -4397266 % | - | - | - | underpower |
| 66 | 3 | uct-198 | new_topology | 21979bd10efc | screen_failed | S2 -1483 % S4 -4798 % S6 -2181 % | - | - | - | underpower |
| 67 | 1 | uct-199 | new_topology | 746bc369e090 | screen_failed | S2 -158319 % S4 -512209 % S6 -232822 % | - | - | - | underpower |
| 67 | 2 | uct-200 | new_topology | 39d32f6cf0b7 | screen_failed | S2 -1205 % S4 -3893 % S6 -1769 % | - | - | - | underpower |
| 67 | 3 | uct-201 | new_topology | ecd706f8f646 | screen_failed | S2 -2516 % S4 -8243 % S6 -3810 % | - | - | - | underpower |
| 68 | 1 | uct-202 | new_topology | 6604c241ca7a | screen_failed | S2 -21415 % S4 -69283 % S6 -31492 % | - | - | - | underpower |
| 68 | 2 | uct-203 | new_topology | a195184c8e1f | screen_failed | S2 -1665 % S4 -5386 % S6 -2448 % | - | - | - | underpower |
| 68 | 3 | uct-204 | new_topology | ff489e52f913 | screen_failed | S2 -57204 % S4 -185083 % S6 -84128 % | - | - | - | underpower |
| 69 | 1 | uct-205 | new_topology | ef31d34b8a9e | screen_failed | S2 -533 % S4 -1725 % S6 -788 % | - | - | - | underpower |
| 69 | 2 | uct-206 | new_topology | 6e3567c6dff8 | screen_failed | S2 -4912435 % S4 -15893174 % S6 -7224172 % | - | - | - | underpower |
| 69 | 3 | uct-207 | new_topology | e83b2090bd12 | screen_failed | S2 -3759 % S4 -12160 % S6 -5572 % | - | - | - | underpower |
| 70 | 1 | uct-208 | new_topology | 15e7ed0c4126 | screen_failed | S2 -793 % S4 -2565 % S6 -1166 % | - | - | - | underpower |
| 70 | 2 | uct-209 | new_topology | 2fd863b91026 | screen_failed | S2 -6 % S4 -16 % S6 -5 % | - | - | - | underpower |
| 70 | 3 | uct-210 | new_topology | aa7ebde75ba9 | screen_failed | S2 -191 % S4 -619 % S6 -299 % | - | - | - | underpower |
| 71 | 1 | uct-211 | new_topology | 91fba843bded | screen_failed | S2 -2967373 % S4 -9600369 % S6 -4876416 % | - | - | - | underpower |
| 71 | 2 | uct-212 | new_topology | 826ae119fd8a | screen_failed | S2 -2 % S4 -6 % S6 -16 % | - | - | - | underpower |
| 71 | 3 | uct-213 | new_topology | 7e5da30ad0b8 | screen_failed | S2 -1878 % S4 -6074 % S6 -2757 % | - | - | - | underpower |
| 72 | 1 | uct-214 | new_topology | 4a7bce27b65b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 2 | uct-215 | new_topology | 0ecc1e6a4f24 | screen_failed | S2 -180 % S4 -589 % S6 -267 % | - | - | - | underpower |
| 72 | 3 | uct-216 | new_topology | f76d07fb56b5 | screen_failed | S2 0 % S4 -1 % S6 7 % | - | - | - | underpower |
| 73 | 1 | uct-217 | new_topology | d4857db42403 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 73 | 2 | uct-218 | new_topology | 06bcd9885234 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 73 | 3 | uct-219 | new_topology | 461bc69856cc | screen_failed | S2 -6659903 % S4 -21546746 % S6 -9793976 % | - | - | - | underpower |
| 74 | 1 | uct-220 | new_topology | a3f3fb32fb01 | screen_failed | S2 -2002 % S4 -6474 % S6 -3065 % | - | - | - | underpower |
| 74 | 2 | uct-221 | new_topology | 7883e01ad522 | screen_failed | S2 -5993 % S4 -19379 % S6 -9208 % | - | - | - | underpower |
| 74 | 3 | uct-222 | new_topology | b1dbecce9707 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 75 | 1 | uct-223 | new_topology | 60cbb4b1d957 | screen_failed | S2 -20 % S4 -64 % S6 -438 % | - | - | - | underpower |
| 75 | 2 | uct-224 | new_topology | 930e5c53e45a | screen_failed | S2 -191 % S4 -617 % S6 -294 % | - | - | - | underpower |
| 75 | 3 | uct-225 | new_topology | 865b6854376d | screen_failed | S2 -280774 % S4 -908381 % S6 -412905 % | - | - | - | underpower |
| 76 | 1 | uct-226 | new_topology | dd7bbaf13824 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 76 | 2 | uct-227 | new_topology | 9eaaede74fb3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 76 | 3 | uct-228 | new_topology | fc1b47bc6f50 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 77 | 1 | uct-229 | new_topology | b29f8be3a4ae | screen_failed | S2 -6640947 % S4 -21485417 % S6 -9766099 % | - | - | - | underpower |
| 77 | 2 | uct-230 | new_topology | c95f77e289cb | screen_failed | S2 -212 % S4 -688 % S6 -312 % | - | - | - | underpower |
| 77 | 3 | uct-231 | new_topology | 8eda2cfc1bd1 | screen_failed | S2 -213589 % S4 -691024 % S6 -331053 % | - | - | - | underpower |
| 78 | 1 | uct-232 | new_topology | 05faa67c852b | screen_failed | S2 -467 % S4 -1510 % S6 -708 % | - | - | - | underpower |
| 78 | 2 | uct-233 | new_topology | da72791e2df0 | screen_failed | S2 -466 % S4 -1506 % S6 -685 % | - | - | - | underpower |
| 78 | 3 | uct-234 | new_topology | fffd43950d05 | screen_failed | S2 -13211 % S4 -42742 % S6 -19428 % | - | - | - | underpower |
| 79 | 1 | uct-235 | new_topology | d3377782e4f2 | screen_failed | S2 -9104 % S4 -29437 % S6 -13516 % | - | - | - | underpower |
| 79 | 2 | uct-236 | new_topology | 2667fc3a0c9f | screen_failed | S2 -18 % S4 -58 % S6 -26 % | - | - | - | underpower |
| 79 | 3 | uct-237 | new_topology | b9b8d52db7bc | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 80 | 1 | uct-238 | new_topology | 070f6ac965b7 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 80 | 2 | uct-239 | new_topology | 02c276b00788 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 80 | 3 | uct-240 | new_topology | 52354030c51f | screen_failed | S2 -289 % S4 -924 % S6 -423 % | - | - | - | underpower |
| 81 | 1 | uct-241 | new_topology | 83a37341cb4c | screen_failed |  | - | - | - | underpower |
| 81 | 2 | uct-242 | new_topology | 80f610445b49 | screen_failed | S2 -23821 % S4 -77060 % S6 -35035 % | - | - | - | underpower |
| 81 | 3 | uct-243 | new_topology | 50d52eea074d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 82 | 1 | uct-244 | new_topology | 8ca40a32e78d | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 82 | 2 | uct-245 | new_topology | 5cec049c24fb | screen_failed | S2 -5675271 % S4 -18361172 % S6 -8345993 % | - | - | - | underpower |
| 82 | 3 | uct-246 | new_topology | 99f76706b45d | screen_failed | S2 -3159920 % S4 -10223341 % S6 -4810031 % | - | - | - | underpower |
| 83 | 1 | uct-247 | new_topology | 7d29f77fadf8 | screen_failed | S2 -3117 % S4 -10085 % S6 -4584 % | - | - | - | underpower |
| 83 | 2 | uct-248 | new_topology | 4cef7ff26697 | screen_failed |  | - | - | - | sim_failed |
| 83 | 3 | uct-249 | new_topology | cfe38b990110 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 84 | 1 | uct-250 | new_topology | 755a183f82e5 | screen_failed | S2 -1967 % S4 -6354 % S6 -3280 % | - | - | - | underpower |
| 84 | 2 | uct-251 | new_topology | d90055d17baf | screen_failed | S2 -5052711 % S4 -16347008 % S6 -7430458 % | - | - | - | underpower |
| 84 | 3 | uct-252 | new_topology | c7e7d27f5833 | screen_failed | S2 -758 % S4 -2463 % S6 -1129 % | - | - | - | underpower |
| 85 | 1 | uct-253 | new_topology | 31f1a9de5b00 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |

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
| 85 | 1 | 0 | - |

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
| wall time | 3459 s |
| model calls | 85 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20371 s |
| simulation wall time | 3456 s |
| screening simulations | 3003 |
| screening wall time | 3292 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 253 / 0 / 0 |
| structures / passed the screen | 253 / 0 |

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
