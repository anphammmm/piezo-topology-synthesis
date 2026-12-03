# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed3`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | b466296f34ac | screen_failed | S2 -5176645 % S4 -16747971 % S6 -7838750 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6a21316d4d48 | screen_failed | S2 -6668857 % S4 -21575712 % S6 -9807142 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | a6b341814b25 | screen_failed | S2 -4718708 % S4 -15266409 % S6 -6939277 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 25be12f6cbcb | screen_failed | S2 -360 % S4 -1166 % S6 -542 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | c641a232004f | screen_failed | S2 -6340774 % S4 -20514268 % S6 -9324667 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a47f4597007f | screen_failed | S2 -5165223 % S4 -16711012 % S6 -7595915 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 413552cb3f88 | screen_failed | S2 -121944 % S4 -394526 % S6 -179330 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | be27ee7fb590 | screen_failed | S2 -4473684 % S4 -14473684 % S6 -6578947 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5204d2b556bf | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | ef7e75da4679 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | fdb7513c29e8 | screen_failed | S2 -5629 % S4 -18221 % S6 -8357 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | afe647364fb7 | screen_failed | S2 -2183428 % S4 -7063088 % S6 -3598507 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0c6a4901b771 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 8bf51b9acace | screen_failed | S2 -5021 % S4 -16235 % S6 -7511 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 1970c64f312a | screen_failed | S2 -190 % S4 -616 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 910e6e66ff63 | screen_failed | S2 -445 % S4 -1434 % S6 -671 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 58c6c58be0b3 | screen_failed | S2 -318 % S4 -1026 % S6 -503 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | c522b794dabe | screen_failed |  | - | - | - | sim_failed |
| 7 | 1 | ga-019 | new_topology | 45ae0ba7c0ad | screen_failed | S2 -603 % S4 -1952 % S6 -922 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 5097bebbd392 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | cd9dfb9a0a92 | screen_failed | S2 -4784764 % S4 -15480127 % S6 -7036454 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 9e41dcd9a21e | screen_failed |  | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 129abdbe2ece | screen_failed | S2 -5120201 % S4 -16565358 % S6 -7529712 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 05bad8de08cf | screen_failed | S2 -4544 % S4 -14715 % S6 -7270 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 0f542dbf7292 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 4b40903b9eb8 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | e31d9c152168 | screen_failed | S2 -5067192 % S4 -16393938 % S6 -7674248 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 81c96d7bc6c0 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | d5f6c43ba6f5 | screen_failed | S2 -13657 % S4 -44185 % S6 -21280 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 8992c8329816 | screen_failed |  | - | - | - | sim_failed |
| 11 | 1 | ga-031 | new_topology | fb419cdbb8f2 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 74eec725cf86 | screen_failed | S2 30 % S4 64 % S6 45 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 5a266c0a38c5 | screen_failed | S2 -12803 % S4 -41422 % S6 -19380 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 66da46de4979 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 4e2f7b68a02b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 7783f828ea32 | screen_failed | S2 -1875 % S4 -6090 % S6 -4304 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 55c57bd4a52e | screen_failed | S2 -209 % S4 -676 % S6 -699 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | a593eea00546 | screen_failed | S2 -663 % S4 -2144 % S6 -1393 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 444077d59e29 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 62100592ad7f | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 97c7fc7531be | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 7dbd2dbf6042 | screen_failed | S2 -14149 % S4 -45721 % S6 -21830 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 776e0cd3a343 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | ef8132b7c073 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | ebdc00449407 | screen_failed | S2 -25737 % S4 -83267 % S6 -37849 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 5bf58932dc05 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 66c7074c70b5 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 1af4b54e87a5 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 17f2d1376e0f | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | eeab2b772020 | screen_failed | S2 18 % S4 37 % S6 26 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 40b96ca8563c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 6996e8875b54 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 94d882cada68 | screen_failed | S2 -20 % S4 -66 % S6 -421 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 450e4b04ab2e | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 25df3746c7f8 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 87bc9433120b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 3f8defbfeb94 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 4a9c9fc206f8 | screen_failed | S2 -42170 % S4 -136434 % S6 -62015 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 86247773e1e0 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | b12f3d019ba5 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 782df70b0e65 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | b44683490895 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 32edcf11e5bc | screen_failed | S2 -20 % S4 -94 % S6 -235 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 90e7d179416f | screen_failed | S2 -9952 % S4 -32197 % S6 -14635 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 9213acf6fa9b | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 39d1d6a92877 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 72fb99464706 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | bd48d48bbfa0 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 3fd902b8712b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | afbf4ebaa1b7 | screen_failed | S2 17 % S4 36 % S6 25 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | bbcd8723b4bd | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | d86347bafce2 | screen_failed | S2 9 % S4 19 % S6 14 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 23021becc057 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 9b4d3cff9f66 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | d9ee08f880ff | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | c665d16c9616 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 990bf7ebac0f | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 0aad04e4e6fb | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 65452f61db3a | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | bfb104941ab2 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | d7c05ebc6b99 | screen_failed | S2 17 % S4 35 % S6 25 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 5109ec59f222 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | b7be97b0b12b | screen_failed | S2 30 % S4 64 % S6 45 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 7ba3c2f04fff | screen_failed | S2 30 % S4 63 % S6 43 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | d41917545c7b | screen_failed | S2 31 % S4 66 % S6 46 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | db8aad1b1429 | screen_failed | S2 31 % S4 66 % S6 46 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 7310bb7e4abc | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 0b7e194b4c05 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 40909b536dfe | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 245982faf985 | screen_failed | S2 -1 % S4 -3 % S6 5 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | dd56e38768e7 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 94e8ec9af622 | screen_failed | S2 17 % S4 36 % S6 25 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 769211c3076e | screen_failed | S2 -1112 % S4 -3597 % S6 -1635 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 707d115ecdfe | screen_failed | S2 11 % S4 21 % S6 14 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 20ff4495043e | screen_failed | S2 17 % S4 36 % S6 25 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | b301d42585ac | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | cf3695e73136 | screen_failed | S2 -20 % S4 -65 % S6 -421 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 80371648414d | screen_failed | S2 23 % S4 46 % S6 35 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 12be12df83c0 | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 113a8434f060 | screen_failed | S2 31 % S4 65 % S6 45 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 9acc2b30355b | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 504b025a4913 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 5bc650cbd102 | screen_failed | S2 8 % S4 16 % S6 12 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 82e1d7ec9693 | screen_failed | S2 31 % S4 64 % S6 46 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 73883d785226 | screen_failed | S2 19 % S4 41 % S6 29 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | b17696eec77c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 89aa61801372 | screen_failed | S2 24 % S4 50 % S6 35 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | ca5b39c9f2fb | screen_failed | S2 9 % S4 19 % S6 14 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 653b20d05fe1 | screen_failed | S2 -18050 % S4 -58396 % S6 -26544 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 9edbc11403b2 | screen_failed | S2 31 % S4 66 % S6 46 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | e9d4cd427d85 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 7dbb67f62edb | screen_failed | S2 10 % S4 21 % S6 15 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | fc7290ea51c4 | screen_failed | S2 19 % S4 43 % S6 30 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 77a5d4770936 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 6810f8c46b28 | screen_failed | S2 -8812 % S4 -28509 % S6 -12959 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 1600fa24dbd5 | screen_failed | S2 -167 % S4 -567 % S6 -243 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 711840d09801 | screen_failed | S2 28 % S4 60 % S6 42 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 408dc8f0eb5b | screen_failed | S2 -10154 % S4 -32866 % S6 -14932 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | cef522134773 | screen_failed | S2 12 % S4 16 % S6 17 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 9b3fb75b5c38 | screen_failed | S2 19 % S4 40 % S6 28 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 460a9cb5827c | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | eac09f1223bd | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | c1967faa4bef | screen_failed | S2 24 % S4 50 % S6 35 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 5a65900212ff | screen_failed | S2 30 % S4 63 % S6 44 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 553e8e71a032 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 69615056ded8 | screen_failed | S2 32 % S4 67 % S6 47 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | f20e6f7e187c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | a7361dff2039 | screen_failed | S2 -3 % S4 -10 % S6 2 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 5b2714d4822c | screen_failed | S2 21 % S4 44 % S6 31 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 1fd425f42a84 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 9177a2cc04ef | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 2a4318bee5db | screen_failed | S2 29 % S4 61 % S6 42 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 225a5e404a77 | screen_failed | S2 29 % S4 61 % S6 42 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 5c9d02f4c0ea | screen_failed | S2 17 % S4 36 % S6 26 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 50cf7e3290b6 | screen_failed | S2 15 % S4 31 % S6 22 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | af355729659b | screen_failed | S2 13 % S4 27 % S6 19 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | c307b0ec162c | screen_failed | S2 -50433 % S4 -163165 % S6 -77611 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | e4e6d27c9192 | screen_failed | S2 15 % S4 32 % S6 22 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 1f46f05147c8 | screen_failed | S2 27 % S4 57 % S6 40 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | f2186c5fde2e | screen_failed | S2 15 % S4 32 % S6 22 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | e61020477e82 | screen_failed | S2 -21 % S4 -104 % S6 -32 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 29254f29bd0a | screen_failed | S2 43 % S4 72 % S6 62 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 9e62977c0aa7 | screen_failed | S2 18 % S4 37 % S6 26 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | f4aeeee3436b | screen_failed | S2 31 % S4 67 % S6 46 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 583263718faf | screen_failed | S2 -12013 % S4 -38875 % S6 -17666 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 3a41a68f004c | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | efd0f9588d7a | screen_failed | S2 -45163 % S4 -146115 % S6 -66416 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | e27d584bf257 | screen_failed | S2 26 % S4 56 % S6 39 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 56189f906384 | screen_failed | S2 -9469 % S4 -30636 % S6 -13925 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 298f06b2b0f2 | screen_failed | S2 32 % S4 68 % S6 47 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | fd95b4685cf1 | screen_failed | S2 32 % S4 68 % S6 47 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 8d7fb10a5e32 | screen_failed | S2 26 % S4 54 % S6 38 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 4c48886cf59c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | ae385388d21d | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | c947f5c3a047 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 5fa8d1b67da7 | screen_failed | S2 30 % S4 63 % S6 44 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | ed457ee7d8fc | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 40dbdeba36a7 | screen_failed | S2 17 % S4 36 % S6 25 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 823f27551c5d | screen_failed | S2 18 % S4 39 % S6 27 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 10d6fbd147d0 | screen_failed | S2 42 % S4 68 % S6 63 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 4261948dc053 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 830e0589c6da | screen_failed | S2 23 % S4 49 % S6 34 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 601d547720f9 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | ab17a0443ceb | screen_failed | S2 33 % S4 56 % S6 48 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 2fdf57f10385 | screen_failed | S2 -5002395 % S4 -16184222 % S6 -7356463 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 68c172be99f0 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 849e33176260 | screen_failed | S2 40 % S4 66 % S6 56 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 3a8d84c1d3d6 | screen_failed | S2 -8100 % S4 -26224 % S6 -11912 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 3325de6f907f | screen_failed | S2 -4852895 % S4 -15700544 % S6 -7136833 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | d659f966312d | screen_failed | S2 26 % S4 54 % S6 38 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 89198e55e123 | screen_failed | S2 23 % S4 40 % S6 31 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 24a435f61bbb | screen_failed | S2 26 % S4 41 % S6 42 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 1759237aa82a | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | a7807f953e19 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | b478dd99c33f | screen_failed | S2 44 % S4 74 % S6 64 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 969962469d1a | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 297efa05eee8 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 8eabed03ea11 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 686ab1a6fa89 | screen_failed | S2 32 % S4 68 % S6 47 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 047e56902d05 | screen_failed | S2 -34 % S4 -110 % S6 -51 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 9fe9e0f2a11a | screen_failed | S2 -5008 % S4 -16203 % S6 -7591 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | bc99e299d632 | screen_failed | S2 34 % S4 47 % S6 51 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 1448482a3b97 | screen_failed | S2 43 % S4 70 % S6 61 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 6de79435fc4d | screen_failed | S2 -4 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 7e2be368a830 | screen_failed | S2 32 % S4 66 % S6 47 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 47ac7475c75d | screen_failed | S2 21 % S4 34 % S6 30 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 53bf05954cb5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 566d5a5a1e8c | screen_failed | S2 31 % S4 65 % S6 45 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 5615be33a613 | screen_failed | S2 23 % S4 49 % S6 34 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 4839eb0049a2 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 3906b4fbcf25 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 8ff822c8e09b | screen_failed | S2 50 % S4 98 % S6 77 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 6254a6b50998 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 7e8a6bd9f3b0 | screen_failed | S2 19 % S4 26 % S6 43 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 4fe4ee666360 | evaluated | S2 51 % S4 101 % S6 79 % | c0001 | 0/6 | 4.42 | pinned / underpower |
| 66 | 1 | ga-196 | new_topology | 97299cf34c6b | screen_failed | S2 22 % S4 33 % S6 32 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 6af54377d2d1 | screen_failed | S2 -209003 % S4 -676188 % S6 -307358 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 6a08f5ceeaa8 | screen_failed | S2 12 % S4 24 % S6 17 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 7d2ffbe71c09 | screen_failed | S2 27 % S4 59 % S6 40 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 0229e7da2e35 | screen_failed | S2 32 % S4 67 % S6 47 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 9ab0488847b7 | screen_failed | S2 28 % S4 58 % S6 41 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 1c63e15b16a8 | screen_failed | S2 -3 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 9c73d1b8cd99 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | c6d0ed136fea | evaluated | S2 54 % S4 108 % S6 82 % | c0002 | 0/6 | 4.42 | pinned / underpower |
| 69 | 1 | ga-205 | new_topology | dc6babea707d | screen_failed | S2 -9009 % S4 -29194 % S6 -13247 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 222db2ae074e | screen_failed | S2 -3 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | b8c54d9adf56 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 88ef3ad5a687 | screen_failed | S2 47 % S4 91 % S6 73 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 5a68577a8c77 | screen_failed | S2 -10 % S4 -29 % S6 -14 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 5983e628f84d | screen_failed | S2 43 % S4 70 % S6 62 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | a36f4dc19f50 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | ce1a9b3e1e80 | screen_failed | S2 31 % S4 66 % S6 46 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 7e3874e14937 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 1bb0155e5eb3 | screen_failed | S2 -12022 % S4 -38884 % S6 -17679 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 714071380b91 | screen_failed | S2 41 % S4 69 % S6 60 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 9a35b16571f1 | screen_failed | S2 41 % S4 66 % S6 63 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 86da6d0d2bcd | screen_failed | S2 19 % S4 41 % S6 29 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | bc378c92e010 | evaluated | S2 56 % S4 118 % S6 79 % | c0003 | 0/6 | 4.41 | pinned / underpower |
| 73 | 3 | ga-219 | new_topology | 2d687ce26188 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 96b2bcca3ae8 | screen_failed | S2 45 % S4 78 % S6 66 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | a90fc60f45d4 | screen_failed | S2 45 % S4 93 % S6 65 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 4c461a664b8c | screen_failed | S2 39 % S4 92 % S6 60 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | d786f052967e | screen_failed | S2 28 % S4 60 % S6 41 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | 3a0e284d9bee | screen_failed | S2 -286 % S4 -987 % S6 -420 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | cddd53524484 | screen_failed | S2 -191 % S4 -617 % S6 -281 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 0b105b338ca1 | evaluated | S2 53 % S4 107 % S6 64 % | c0004 | 0/6 | 4.49 | pinned / underpower |
| 76 | 2 | ga-227 | new_topology | be8a95e566d9 | screen_failed | S2 41 % S4 68 % S6 60 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | e7ba850195c5 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | d08c142dce20 | screen_failed | S2 41 % S4 69 % S6 60 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | 51a19278966d | evaluated | S2 56 % S4 118 % S6 79 % | c0005 | 0/6 | 2.92 | pinned / underpower |
| 77 | 3 | ga-231 | new_topology | b65efce6d9a7 | screen_failed | S2 45 % S4 87 % S6 70 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | f9b194aa0cac | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | fa7f874d287b | evaluated | S2 53 % S4 106 % S6 83 % | c0006 | 0/6 | 4.42 | pinned / underpower |
| 78 | 3 | ga-234 | new_topology | e5d7a5ee0268 | evaluated | S2 53 % S4 107 % S6 64 % | c0007 | 0/6 | 4.49 | pinned / underpower |
| 79 | 1 | ga-235 | new_topology | ef642514db05 | evaluated | S2 53 % S4 104 % S6 82 % | c0008 | 0/6 | 4.42 | pinned / underpower |
| 79 | 2 | ga-236 | new_topology | 3b58ae6ef62b | screen_failed | S2 -8263 % S4 -26794 % S6 -12184 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 6b48be0a27e1 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 4f664898508f | screen_failed | S2 49 % S4 97 % S6 76 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 5c0e47af212d | screen_failed | S2 31 % S4 66 % S6 28 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 811ddc8b109e | evaluated | S2 53 % S4 106 % S6 82 % | c0009 | 0/6 | 6.45 | pinned / underpower |
| 81 | 1 | ga-241 | new_topology | b72d25e89e7b | evaluated | S2 52 % S4 108 % S6 74 % | c0010 | 0/6 | 3.27 | pinned / underpower |
| 81 | 2 | ga-242 | new_topology | 62523dba053b | screen_failed | S2 45 % S4 77 % S6 66 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 1633797cd73b | screen_failed | S2 -3 % S4 -10 % S6 -22 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | b777b56e9f40 | evaluated | S2 53 % S4 106 % S6 82 % | c0011 | 0/6 | 6.45 | pinned / underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

12 designs evaluated on the search conditions, 11 distinct structures (excluding the reference).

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
| wall time | 2173 s |
| model calls | 82 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13680 s |
| simulation wall time | 2171 s |
| screening simulations | 2931 |
| screening wall time | 1900 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 244 / 0 / 0 |
| structures / passed the screen | 244 / 11 |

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
