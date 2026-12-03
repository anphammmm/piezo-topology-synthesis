# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed9`. Stop reason: **sim_budget**. Selected design: **c0022** (sa-020).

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
| 1 | 1 | sa-001 | new_topology | fb5f2c3638af | screen_failed | S2 -438 % S4 -885 % S6 -255 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -534534 % S4 -786079 % S6 -163083 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -478 % S4 -692 % S6 -217 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 55b4446f4ca3 | screen_failed | S2 -22892 % S4 -33659 % S6 -13959 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 03d2f817851c | screen_failed | S2 -159 % S4 -179 % S6 -70 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 9e3603964f45 | screen_failed | S2 -343 % S4 -483 % S6 -166 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 1cbdeb518942 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 727b59b91267 | screen_failed | S2 -133483 % S4 -196254 % S6 -39294 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a1c94d61aebd | screen_failed | S2 -216 % S4 -279 % S6 -129 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | a23bf90e1628 | screen_failed | S2 -664843 % S4 -977711 % S6 -195542 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 66b15e871f8d | screen_failed | S2 -2 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 21c9d63d7d25 | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 778dd1da34e5 | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 0caeb2c2122c | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | ef7ca3bbaa51 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 31be17a9026b | screen_failed | S2 -526548 % S4 -774335 % S6 -154867 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | d2e08e7055cd | screen_failed | S2 -5 % S4 -8 % S6 -1 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | e5ab3a454fee | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 4acd301b2017 | screen_failed | S2 -2 % S4 -3 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 6b5ce37ee72e | evaluated | S2 176 % S4 203 % S6 87 % | c0001 | 0/6 | -10.68 | underpower / slow_start / not_settled / ripple |
| 7 | 3 | sa-021 | new_topology | 38e843323faf | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | e6cd95fd5bbe | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | b2c05502007b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 4c903ab4c313 | screen_failed | S2 3 % S4 4 % S6 1 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 947735a9d108 | screen_failed | S2 -2 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | a3e9ee856be3 | screen_failed | S2 5 % S4 6 % S6 1 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 1a270f7c40db | screen_failed | S2 2 % S4 4 % S6 1 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | c4bdd59caa4f | screen_failed | S2 5 % S4 6 % S6 1 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | c365b080f5c3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f5617d603a85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | ea94ed318d8f | screen_failed | S2 5 % S4 3 % S6 2 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 6ea818dff554 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | fa39de625950 | screen_failed | S2 -5 % S4 -6 % S6 -1 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | d70300e59ff1 | screen_failed | S2 -664686 % S4 -977479 % S6 -195496 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 7eae8586b513 | screen_failed | S2 1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 5381f6a79b88 | screen_failed | S2 5 % S4 4 % S6 2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | e4b4969fec7a | screen_failed | S2 5 % S4 4 % S6 1 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | d9aafe282f8c | screen_failed | S2 5 % S4 3 % S6 1 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 091142df4b90 | screen_failed | S2 5 % S4 4 % S6 2 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 7178178eddd6 | screen_failed | S2 2 % S4 -0 % S6 1 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 6a977d074db2 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 5eaa3f3350a6 | screen_failed | S2 -2 % S4 -2 % S6 -5 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 7bd2e1efafe5 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 6e9d8cb4fc84 | screen_failed | S2 -0 % S4 -0 % S6 2 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 683ea462c96e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 978deaf744a9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 0a0d9134d3fb | screen_failed | S2 -657289 % S4 -966602 % S6 -193320 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | b99249c870ff | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | e5b30545d720 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 405436bac43b | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | b27d4c4c1c9a | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | f8169ab4c1b9 | screen_failed | S2 -527566 % S4 -775832 % S6 -163327 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 3caa5a7ed97d | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 7ff5272f0f6c | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 3378897ef399 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 2d1f656f4424 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | c88548f238d6 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 482c3df49305 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 23b2331d42c2 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 4872167a78df | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 06b324ff34c7 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 67381acc05e4 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | b1704c386bfa | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 7f0d6b52860f | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 9d50ddd2e37a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 4bca94e6af23 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 095eb576b41e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 505a61b53f78 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 889506f3a8aa | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | ce5076da57a6 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 56e1c420b9d1 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | e542398f26a7 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | ae0bab6078e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | b9e4e26ff449 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 8fc310d81d14 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | f47bfda931cc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 7c85c476bd33 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 4095ff276e9d | screen_failed | S2 -1 % S4 -2 % S6 -4 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 8869e82cb7a3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | df4ce24c73c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 9a3d56ba8cdc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 94e59d1f549b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 2ca04005cf2f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | c3a7cc4cdd6a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 13c77927e119 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 50c6aef280e3 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | c07906f84b60 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | e7c89e9e8f2d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | f31266c9f9a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | ab270edcce3c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | eb8b32db3dfe | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 54e85fc7a4d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | a07ef577db28 | screen_failed | S2 -273932 % S4 -402841 % S6 -87453 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | e2a98601ea2a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 751cda03f939 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | c6df3b53c64f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | ffc844e27b6f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 6936c7237b89 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 7ef7a002dfc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 35f460223af1 | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | a0bfa891061e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | c10dc4a178e0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | bc84083eaca2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 28d07e5d037a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 8aee40a7bb4a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | ab7e8428135b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | e197b36e19d1 | screen_failed | S2 -12 % S4 -18 % S6 -4 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 828ae93313c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | e882ad09de1f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 369f59ff7dd5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 85199cface15 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 4ddfc8850cda | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 10a5d2bac86d | screen_failed | S2 0 % S4 0 % S6 -2 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | acdab96c6850 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 807d6a167eba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 83c8f6730bae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 694a712081a5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | cbec3bfaca5a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 4a9c877b8c0c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | c2d2c0ce861d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 332e76f66593 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | ae5360880160 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | f00546619799 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 33052606b422 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 8403ec9786d3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | ff41b1a9b543 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | b6f61cc1495a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 92da529ead09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 38edabdf63af | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 56c444b6d2e0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 9bcf247e0096 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | a306ea05a74d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | d60301a83577 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 4a559ddb71b1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 7c4870a7bf3c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 7c1e02d35db0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | aaaa8c0f8992 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 4e9cf0d91d5b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | cd27b642b35c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 16b96517ab6c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 5619ef81b439 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | f54bc0441fd2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 39a5767a880e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 30521896e093 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 52e55a9aed5a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | c2150197a4af | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 0b0876f8d576 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 7be30a273210 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 81fef59b14fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | ec3629c92335 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 8592dabcd09a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 4984d9704144 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 323799dbc8d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | c2b2d7e56bd9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 47b82b0d7790 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 970ecc3eefdc | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | b6538d0fe437 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | b307a84aa70e | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 844d6976d9ab | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 80fec2cc9b7a | screen_failed | S2 -1 % S4 0 % S6 -1 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | f546ff6d815c | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | c5cdf03ff4f2 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 673901cf90df | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 82be977c59d5 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | d0bb6e1b5b03 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 44af9798eef7 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 79b3305ff3e2 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 502f10ca1e7f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 7e1cabc620a5 | screen_failed | S2 1 % S4 2 % S6 7 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 2300f0794a15 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | b1deb7892a5c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 11c716026b0f | screen_failed | S2 1 % S4 2 % S6 7 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | b99446b88cc9 | screen_failed | S2 1 % S4 2 % S6 6 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 051c634d99d4 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | b9e6b268b48f | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 50157256ff62 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 372340f22cbc | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | dda38ea2efb5 | screen_failed | S2 5 % S4 5 % S6 2 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 7da25ea1f425 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 652ee66825cf | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 4889f77afc9b | screen_failed | S2 4 % S4 4 % S6 1 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 75c2545ebf9b | screen_failed | S2 4 % S4 5 % S6 2 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | e0c095627eef | screen_failed | S2 5 % S4 5 % S6 2 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 107773c97353 | screen_failed | S2 4 % S4 5 % S6 2 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | c80e6f3198f9 | screen_failed | S2 5 % S4 5 % S6 13 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 40e507d04669 | screen_failed | S2 5 % S4 5 % S6 2 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 7c24de4e3b80 | screen_failed | S2 5 % S4 5 % S6 15 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 9a3a25719871 | screen_failed | S2 1 % S4 2 % S6 12 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | cfb8d7abc993 | screen_failed | S2 5 % S4 5 % S6 15 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | c9d583b87f56 | screen_failed | S2 5 % S4 6 % S6 32 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 86361dcdc526 | screen_failed | S2 1 % S4 2 % S6 12 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 7058428aa87f | screen_failed | S2 5 % S4 5 % S6 9 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 69a5118b0918 | screen_failed | S2 5 % S4 6 % S6 8 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 45d3d0e500dd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 9daf038fdd93 | screen_failed | S2 4 % S4 4 % S6 3 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 6cae9558e298 | screen_failed | S2 5 % S4 6 % S6 13 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 162477e10ab1 | screen_failed | S2 5 % S4 6 % S6 8 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 548535af56fe | screen_failed | S2 1 % S4 2 % S6 12 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | a100b89ef4a2 | screen_failed | S2 5 % S4 6 % S6 13 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 4577893c93cb | screen_failed | S2 4 % S4 4 % S6 1 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 36e41ac56c78 | screen_failed | S2 5 % S4 6 % S6 14 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 3c34af680722 | screen_failed | S2 5 % S4 6 % S6 33 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | b194a6330ca7 | screen_failed | S2 1 % S4 2 % S6 13 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 1663d583323d | screen_failed | S2 5 % S4 6 % S6 12 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 23d075dfc9e5 | screen_failed | S2 5 % S4 6 % S6 31 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 937c793255d3 | screen_failed | S2 5 % S4 6 % S6 32 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 98ff760dca8f | screen_failed | S2 5 % S4 6 % S6 32 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | e3baa9844144 | screen_failed | S2 5 % S4 6 % S6 32 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | d094ef2e8f2c | screen_failed | S2 5 % S4 6 % S6 31 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 83cccfda2112 | screen_failed | S2 5 % S4 6 % S6 32 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 3699c75ea5fd | screen_failed | S2 1 % S4 2 % S6 21 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | f50cc480d5cf | screen_failed | S2 4 % S4 5 % S6 30 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 5bab2488288e | screen_failed | S2 5 % S4 5 % S6 21 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 0b0b00e6cf12 | screen_failed | S2 5 % S4 6 % S6 15 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | c50f57760153 | screen_failed | S2 5 % S4 6 % S6 31 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | f8a90f8040d7 | screen_failed | S2 6 % S4 6 % S6 33 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 89d8ea1987a6 | screen_failed | S2 6 % S4 6 % S6 29 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | f40b0bbe3b68 | screen_failed | S2 5 % S4 6 % S6 33 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 7d2c41627d60 | screen_failed | S2 5 % S4 5 % S6 30 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 81b9d2e72179 | screen_failed | S2 6 % S4 6 % S6 30 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 3978cd364148 | screen_failed | S2 42 % S4 6 % S6 26 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | db4a7ef1a0fd | screen_failed | S2 6 % S4 6 % S6 31 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 1a0324f2a240 | screen_failed | S2 5 % S4 6 % S6 31 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 27f07ddfc5bb | screen_failed | S2 6 % S4 6 % S6 33 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | 0d61750d922d | screen_failed | S2 1 % S4 2 % S6 21 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-020 | 48 | -10.68 | 16.54 | c0022 | 1/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

## Selected design

**c0022**: sa-020 (origin size, topology 6b5ce37ee72e)

```
C1 C out 0 1.41e-06
R1 R out pzn 4.1e+04
D1 D 0 n1 DZ33
D2 D pzn out DSCH
R2 R n1 pzp 47.3
D3 D n1 out DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.15 | 2.19 | 83.3 | 0.399 | 14.1 | 30.8 | ok | ok | **FAIL** | ok | **FAIL** |
| S2 | 1.89 | 1.97 | 141 | 0.676 | 5.26 | 15.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 3.3 | 3.32 | 48.1 | 0.124 | 2.31 | 84.7 | ok | ok | ok | ok | ok |
| S4 | 1.81 | 1.88 | 131 | 0.737 | 3.28 | 11.7 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.49 | 1.5 | 29.7 | - | 14.7 | 37.7 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.56 | 1.58 | 56.2 | - | 12.1 | 34 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2 | 2.06 | 108 | 0.533 | 8.55 | 22.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.46 | 2.49 | 65.1 | 0.239 | 27.5 | 58.7 | ok | ok | **FAIL** | ok | **FAIL** |
| H3 | 3.21 | 3.24 | 65.9 | 0.0993 | 1.03 | 127 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.66 | 1.71 | 96.9 | - | 5.9 | 16.5 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0022: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 38 % |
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
| search | S1 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S1 | settled | 0.0605 | <= 0.02 | -2.03 |
| search | S2 | ripple | 0.141 | <= 0.05 | -1.81 |
| search | S2 | startup | 0.676 | <= 0.4 | -0.69 |
| search | S2 | settled | 0.126 | <= 0.02 | -5.29 |
| search | S4 | ripple | 0.131 | <= 0.05 | -1.62 |
| search | S4 | startup | 0.737 | <= 0.4 | -0.84 |
| search | S4 | settled | 0.125 | <= 0.02 | -5.24 |
| search | S5 | vout_min | 1.49 | >= 1.8 | -0.17 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.56 | >= 1.8 | -0.14 |
| search | S6 | ripple | 0.0562 | <= 0.05 | -0.12 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.0215 | <= 0.02 | -0.08 |
| heldout | H1 | ripple | 0.108 | <= 0.05 | -1.16 |
| heldout | H1 | startup | 0.533 | <= 0.4 | -0.33 |
| heldout | H1 | settled | 0.0848 | <= 0.02 | -3.24 |
| heldout | H2 | ripple | 0.0651 | <= 0.05 | -0.30 |
| heldout | H2 | settled | 0.0345 | <= 0.02 | -0.73 |
| heldout | H3 | ripple | 0.0659 | <= 0.05 | -0.32 |
| heldout | H4 | vout_min | 1.66 | >= 1.8 | -0.08 |
| heldout | H4 | ripple | 0.0969 | <= 0.05 | -0.94 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0775 | <= 0.02 | -2.88 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3553 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16999 s |
| simulation wall time | 3550 s |
| screening simulations | 2703 |
| screening wall time | 3103 s |
| value sizing wall time | 271 s |
| designs proposed / invalid / duplicate | 225 / 0 / 0 |
| structures / passed the screen | 225 / 1 |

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
