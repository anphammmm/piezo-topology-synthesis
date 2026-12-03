# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed10`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 526a96f97e82 | screen_failed | S2 -203367 % S4 -656451 % S6 -308252 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | a8ea649415ba | screen_failed | S2 -3992145 % S4 -12915763 % S6 -6312341 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 0f96626eab80 | screen_failed | S2 -1292688 % S4 -4182359 % S6 -2081194 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b4c941d14ef0 | screen_failed | S2 -7402 % S4 -23947 % S6 -10888 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78924b7e5f57 | screen_failed | S2 -9388 % S4 -30372 % S6 -14197 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | a93d2e70cbcf | screen_failed | S2 -214 % S4 -706 % S6 -353 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 70b8bb7da8b9 | screen_failed | S2 -6381799 % S4 -20646993 % S6 -9384999 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 5cf0f9c0290c | screen_failed | S2 -62 % S4 -203 % S6 -470 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e34acff509fa | screen_failed | S2 -482 % S4 -1559 % S6 -708 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | b83984dceef8 | screen_failed | S2 -422533 % S4 -1367016 % S6 -1051380 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 5630656b8c77 | screen_failed | S2 -8670 % S4 -28030 % S6 -12752 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | af881071232c | screen_failed | S2 -1216 % S4 -3935 % S6 -1844 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 60764f387a88 | screen_failed | S2 -3217092 % S4 -10408237 % S6 -4896927 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | b2ab1c083c0b | screen_failed | S2 -6537 % S4 -21045 % S6 -9637 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 7686cc29588d | screen_failed | S2 -6326723 % S4 -20468809 % S6 -9304005 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 0468aa199a4b | screen_failed | S2 -214 % S4 -708 % S6 -372 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | c176bb210037 | screen_failed | S2 -911 % S4 -2951 % S6 -1336 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 2229f32a622c | screen_failed | S2 -127070 % S4 -411101 % S6 -439775 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | f90224146b56 | screen_failed |  | - | - | - | sim_failed |
| 7 | 2 | ga-020 | new_topology | 3804aec3bae8 | screen_failed | S2 -9378 % S4 -30341 % S6 -14184 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 01f814f94f23 | screen_failed | S2 -496 % S4 -1606 % S6 -1118 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | c107179a3030 | screen_failed | S2 -550 % S4 -1788 % S6 -1199 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 2772c89158fa | screen_failed | S2 -238 % S4 -756 % S6 -351 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | fbd65f684070 | screen_failed | S2 -386 % S4 -1251 % S6 -576 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | c4ccffa21253 | screen_failed | S2 -107271 % S4 -346669 % S6 -176191 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 0d214ab0c1c7 | screen_failed | S2 -194 % S4 -637 % S6 -292 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 3ac68b6eb184 | screen_failed | S2 -231 % S4 -739 % S6 -355 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 35e3f0d6c9e2 | screen_failed | S2 -214 % S4 -705 % S6 -352 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 5790d35c10e9 | screen_failed | S2 -59 % S4 -192 % S6 -469 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 9e4fb891ef8a | screen_failed | S2 -212 % S4 -700 % S6 -349 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | cee2dde886d9 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 448dd8014700 | screen_failed | S2 -37 % S4 -124 % S6 -61 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 977560199837 | screen_failed | S2 -192 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 608b0ae1c213 | screen_failed | S2 -3169579 % S4 -10254519 % S6 -4824774 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | f263d3a103bc | screen_failed | S2 -56 % S4 -168 % S6 -471 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 3259ca96713c | screen_failed | S2 -192 % S4 -620 % S6 -282 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 59bb7149208c | screen_failed | S2 -3 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 752961d1c11f | screen_failed | S2 -190 % S4 -618 % S6 -278 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | c61ad3f9a805 | screen_failed | S2 -215 % S4 -707 % S6 -353 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | e7d27592bbde | screen_failed | S2 -61 % S4 -193 % S6 -464 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | fce915c969da | screen_failed | S2 -38 % S4 -120 % S6 -62 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 22f7c1ea6363 | screen_failed | S2 -570 % S4 -1689 % S6 -1643 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | e4d37617d0a5 | screen_failed | S2 -197 % S4 -634 % S6 -283 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 7433bdfe9dc1 | screen_failed | S2 -1 % S4 -2 % S6 1 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | f5c605dc98a1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 3ce83e6c5115 | screen_failed | S2 -37 % S4 -108 % S6 -53 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 3a268902f5a1 | screen_failed | S2 -200712 % S4 -649363 % S6 -305662 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 0cb1c1b8d314 | screen_failed | S2 -2 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 7313e7ebffc9 | screen_failed | S2 -41 % S4 -115 % S6 -58 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | e07ef2079ef2 | screen_failed | S2 -2179170 % S4 -7050256 % S6 -3591710 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 27e9cfeffced | screen_failed | S2 -31 % S4 -105 % S6 -79 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | fa6e41bbae47 | screen_failed | S2 -13682 % S4 -44265 % S6 -20138 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 7645a39c2ffd | screen_failed | S2 -20 % S4 -64 % S6 -67 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 50f6af423b1b | screen_failed | S2 -20 % S4 -64 % S6 -70 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | e6406ac4e645 | screen_failed | S2 -17 % S4 -58 % S6 -46 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 0ccc8cee18f8 | screen_failed | S2 -18 % S4 -60 % S6 -54 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | c8b0c7b3c7b7 | screen_failed | S2 -3 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 8081985cd630 | screen_failed | S2 -3 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 713a561eb987 | screen_failed | S2 -3628639 % S4 -11739714 % S6 -5498258 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | c941caccbe2f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | e22eaeb8ed36 | screen_failed | S2 -1 % S4 -9 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 288890f36ee4 | screen_failed | S2 -5570168 % S4 -18021132 % S6 -8191425 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 4188b01471a8 | screen_failed | S2 -19 % S4 -61 % S6 -55 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 7ec0cbee744d | screen_failed | S2 -2 % S4 -17 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 4f099c0f1c08 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 9ff0c80b1bef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | a59e4d4ea385 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | ab497e53adc0 | screen_failed | S2 -2413 % S4 -7480 % S6 -3619 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 18b63fab463c | screen_failed | S2 -19 % S4 -61 % S6 -53 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | f2d1947716f6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 13852d36665e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 4aac72595c29 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 0ed8377d3de6 | screen_failed | S2 -36 % S4 -117 % S6 -51 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 32fdb279a1da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 22b6e80f1832 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 7c3d85c358ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | eaf8019dfc71 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 207346d74f1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 94d469742db7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | c5c82dd5daff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | bec0da82ce36 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | f9d562cf1812 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | c3a8f019221d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | b40e6ba30343 | screen_failed | S2 -5521425 % S4 -17863435 % S6 -8119743 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | a2187f4e9d49 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 715444126eaf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 9f8269fd9a8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | a080ef2e5b04 | screen_failed | S2 -6228256 % S4 -20150241 % S6 -9159201 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 42b0da35ce9c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 383448a3cec7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 01c46f93d3bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 4c770acc35f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 1eca033a1352 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 4ad3d8a7376b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 82cabc8e7aef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 5b204c12ed42 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 7eadfd1c78f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 3e943733301e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 64cf6e7063f5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 375253af2868 | screen_failed | S2 -4 % S4 -13 % S6 -58 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 9aef2c7c4f76 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 1a95f1739d34 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 69cf3f6bb24f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | a8d8d46e64e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 01b6105e12e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | b8c35321efa0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 7b50f7a4e15d | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | f0fe364eedb0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | fdea75404886 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 51f28ca28004 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 33168ee27528 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | b30ac6b1ce4e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 7cc869ecb7dd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 57d8a92d5a91 | screen_failed | S2 -6611266 % S4 -21389390 % S6 -9722450 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 4eff8c92bddb | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 9b38033daa31 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 003b798e8523 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 4a8d17d2d7ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 7e4478fd3714 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 0506ea87ed4f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 8957a8317cc0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 862c00304907 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | fc290f8d7eca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 34888015ca8a | screen_failed | S2 -3 % S4 -8 % S6 -39 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | db3a4eb7bc0c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 4ed6e023a06b | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 70b3fad3ccba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 26d32ccaf7e6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | f5b0babec7ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | f3d12f40fea4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | c4c059e0103a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 4e29a3149b60 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | ccdbb0c80e57 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 9cfa8ae4ad20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | c7e3089ca67b | screen_failed | S2 -556231 % S4 -1799572 % S6 -1102178 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | d762d1554cd5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 1e729729c27b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | b8004139459a | screen_failed | S2 -6660402 % S4 -21548359 % S6 -9794709 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | f91e8d17c70d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 36d666044c0f | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 3e5d826b04e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | f88e50d81b71 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 93f1b0108309 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 37795b1a7ecc | screen_failed | S2 4 % S4 10 % S6 5 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | d31b0e23ff5c | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 4a86400c1bb1 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | c01fdb6cc82e | screen_failed | S2 -400353 % S4 -1295261 % S6 -588755 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | f649926504f7 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 881cf90ac072 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 9b825ba9c39c | screen_failed | S2 -10 % S4 -37 % S6 -7 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | eca020930669 | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 2b56afc28da1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | a767c9566d9f | screen_failed | S2 -5759417 % S4 -18633408 % S6 -8469729 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 6ae6d140e75a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 8fbb20069f60 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | efb6bbcc4251 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 04a5709f46d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | d37b8de1e7fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 298ba7001620 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 8e68c018c911 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 95963a3df0d9 | screen_failed | S2 3 % S4 3 % S6 11 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | b0391b3d5f77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | b8743eefd188 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 5a95689bca17 | screen_failed | S2 -5302 % S4 -17153 % S6 -7797 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | c03a8d709279 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | c46166560d12 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | d55352fd3684 | screen_failed | S2 -193 % S4 -658 % S6 -268 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 6e4224bf351b | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | b1b3b138b104 | screen_failed | S2 -7954 % S4 -25741 % S6 -11688 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | e594e0f68908 | screen_failed | S2 0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 8f85cc33e1d4 | screen_failed | S2 2 % S4 2 % S6 4 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 1f549fcb4737 | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 43575922c469 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | b400e405c778 | screen_failed | S2 -2820541 % S4 -9125159 % S6 -4294941 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 6d62f6a00db9 | screen_failed | S2 5 % S4 12 % S6 -10 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | d0117916c2f4 | screen_failed | S2 -5 % S4 -20 % S6 -3 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | d64addc6a01a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | a3c218d7108b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | a3c5e99f31bb | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | b946acd3c469 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | a41ddbee384e | screen_failed | S2 -7 % S4 -22 % S6 -9 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 1946d03a49b2 | screen_failed | S2 0 % S4 -1 % S6 4 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 80768d12d07d | screen_failed | S2 4 % S4 4 % S6 12 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | e97938c9872e | screen_failed | S2 -185 % S4 -601 % S6 -273 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | c376dd5570ab | screen_failed | S2 4 % S4 10 % S6 5 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 2e1065f3ea9f | screen_failed | S2 -3228315 % S4 -10444549 % S6 -4913921 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 9d375fe2c8e6 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | e103190c208e | screen_failed | S2 5 % S4 14 % S6 7 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 25357e11343a | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | a48e17b987c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | a0331175c6ec | screen_failed | S2 4 % S4 10 % S6 5 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 6d243aa5e6d2 | screen_failed | S2 4 % S4 10 % S6 5 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 569bef0d5afe | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | f586d78640a3 | screen_failed | S2 0 % S4 -1 % S6 4 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | d47959ed68b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 386ea71fc3ae | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | b2767aaf69cc | screen_failed | S2 -184 % S4 -598 % S6 -272 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | e78d37dee9b1 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 0dfda7fbd35a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 2040c2384af4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 505159ab76f8 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 8a7dc274a719 | screen_failed | S2 5 % S4 12 % S6 21 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | c115e1338836 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | ef72cab846e5 | screen_failed | S2 -5528136 % S4 -17885146 % S6 -8129610 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | bd697300225e | screen_failed | S2 3 % S4 11 % S6 5 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | d2834e5c6d7f | screen_failed | S2 -15 % S4 -50 % S6 -45 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 35597f586646 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | eca694415c73 | screen_failed | S2 5 % S4 14 % S6 7 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | def6f569768d | screen_failed | S2 14 % S4 18 % S6 39 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 8f54401eac30 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 8ab2b7075ee6 | screen_failed | S2 14 % S4 19 % S6 27 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | a22b8d32eab5 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 668bad0bc43a | screen_failed | S2 5 % S4 14 % S6 7 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | f6abb0e16b90 | screen_failed | S2 14 % S4 21 % S6 20 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 108a5466238b | screen_failed | S2 -2313 % S4 -7408 % S6 -3728 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 7b52ddcb1634 | screen_failed | S2 24 % S4 44 % S6 4 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 40c189c5f029 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 5c05683062a2 | screen_failed | S2 18 % S4 33 % S6 27 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 324dabf22f61 | screen_failed | S2 14 % S4 19 % S6 22 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 870b18653ab7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | cb72bc69c304 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 94101b40fd0a | screen_failed | S2 -3 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | aefe5a09e9c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | f1b38d1f0f23 | screen_failed | S2 15 % S4 29 % S6 23 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 8585d01b1995 | screen_failed | S2 10 % S4 18 % S6 30 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 3522f8a49a94 | screen_failed | S2 3 % S4 8 % S6 4 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 1bdbaa05a81a | screen_failed | S2 -33 % S4 -108 % S6 -66 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 8982027ab43f | screen_failed | S2 18 % S4 36 % S6 24 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 88cd57914aad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | ebb520563d5e | screen_failed | S2 7 % S4 11 % S6 12 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | 14d1c5f573a7 | screen_failed | S2 13 % S4 37 % S6 17 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | a907f05a669d | screen_failed | S2 16 % S4 19 % S6 18 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 1505cdb60d7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 95f736ddd16f | screen_failed | S2 -46 % S4 -128 % S6 -79 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | e55205b2609d | screen_failed | S2 14 % S4 19 % S6 38 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 74994cbb313d | screen_failed | S2 10 % S4 13 % S6 25 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 4cf77b0ad1cc | screen_failed | S2 3 % S4 5 % S6 21 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 10023acf0ba7 | screen_failed | S2 -11 % S4 -44 % S6 1 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | dbfa6bd7bf22 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 7a7062b55a98 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 74f69635823f | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 3264331fac5f | screen_failed | S2 9 % S4 16 % S6 30 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 82a3d2baa07c | screen_failed | S2 15 % S4 20 % S6 36 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | b37b992c0d02 | screen_failed | S2 17 % S4 36 % S6 24 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 598163e97c08 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | f4ab37bef04a | screen_failed | S2 -11 % S4 -47 % S6 -390 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 3c7605b94a59 | screen_failed | S2 -57 % S4 -144 % S6 -47 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 64dec5bb79fa | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | 1215035d44ca | screen_failed | S2 7 % S4 12 % S6 39 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 105772703d29 | screen_failed | S2 14 % S4 18 % S6 38 % | - | - | - | underpower |
| 84 | 2 | ga-251 | new_topology | bb40290739c1 | screen_failed | S2 4 % S4 6 % S6 29 % | - | - | - | underpower |
| 84 | 3 | ga-252 | new_topology | 19aee6c50e8d | screen_failed | S2 18 % S4 33 % S6 27 % | - | - | - | underpower |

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
| wall time | 2223 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3170 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13915 s |
| simulation wall time | 2220 s |
| screening simulations | 3000 |
| screening wall time | 2031 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 252 / 0 / 0 |
| structures / passed the screen | 252 / 0 |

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
