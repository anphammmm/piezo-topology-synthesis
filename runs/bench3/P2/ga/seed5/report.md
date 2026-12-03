# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed5`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 34fcd91db293 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | ga-003 | new_topology | 98d67c240a14 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -975844 % S4 -4586466 % S6 -2146856 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78e2ca178685 | screen_failed | S2 -17 % S4 -81 % S6 -39 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 7148b414314b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 824325c3b451 | screen_failed | S2 -806180 % S4 -3789046 % S6 -1796346 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -487498 % S4 -2291240 % S6 -1117250 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e85a777185e8 | screen_failed | S2 -822421 % S4 -3865281 % S6 -1809340 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -4059 % S4 -19079 % S6 -8932 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 40c719b638d7 | screen_failed | S2 -953902 % S4 -4483338 % S6 -2098586 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | b295e6407191 | screen_failed | S2 -40735 % S4 -191452 % S6 -95913 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 6c3fe2695275 | screen_failed | S2 -294422 % S4 -1383784 % S6 -647754 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 0167a5954e88 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 296d05e330ca | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | cf637b10f47f | screen_failed | S2 -4082 % S4 -19185 % S6 -8980 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 23d616473133 | screen_failed | S2 -9 % S4 -56 % S6 -59 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 40d0ab454c03 | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | b5d1732700d2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | dfcad35407f7 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 85690eee4d40 | screen_failed | S2 -2066 % S4 -9713 % S6 -4546 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | eec8c5432d38 | screen_failed | S2 -161980 % S4 -761307 % S6 -347335 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 5b44c14c032a | screen_failed | S2 -21932 % S4 -103081 % S6 -48250 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 6450ea3abd96 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 91ec7de61915 | screen_failed | S2 -416 % S4 -1953 % S6 -915 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 36349bcbaea5 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 327d06b34e49 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 1fa552326b27 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 5e9e8d2c6d61 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | b1f4d5e2788a | screen_failed | S2 -63030 % S4 -296229 % S6 -138109 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | cc6c700b7f89 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | c6998145ee60 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 7ae0a7dfc490 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 261db6d22ef6 | screen_failed | S2 -13 % S4 -61 % S6 -28 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 9ef33fd684fa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | e98baaf88d09 | screen_failed | S2 -137884 % S4 -648055 % S6 -295836 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 73d4feefd5ee | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | f4fcacbcae79 | screen_failed | S2 -13 % S4 -68 % S6 -30 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 651b652c8d6c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 890025d91d05 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 80f7a0ecf8e0 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | a8fbe016a383 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | ba8e3183d54f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | a425ddd84a9f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 83a059b96a44 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 56ff6fbbd6fc | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 45032bfe171a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 2a12bc8ac96d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 7a4b2cdf6113 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | d3718083aa93 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | f1cd47c1a3a0 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 83b0f1ebb11a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 353fac6da9d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 6e88eb9f8e10 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 75984c2d5521 | screen_failed | S2 -187869 % S4 -882984 % S6 -402634 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 458094493c3a | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 99d2b30e388d | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | e5b9b4253081 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 50a05fdcc6d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 24712eb5346a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | a4df1b27e532 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | aad9682061b5 | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 54c11b42fe9f | screen_failed | S2 -919517 % S4 -4321731 % S6 -2022938 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 778b702350de | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 093083f2bef2 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | d19f1db61a67 | screen_failed | S2 -10 % S4 -49 % S6 -23 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 5dc38b4c5c1b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | c70efddc9d68 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | f70701d608fc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | c98b624d2669 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | db317b4d5a22 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 52f435295093 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | c86c76af10f0 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 165a4cbde1ba | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 6f71ca78e365 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 1e51041152da | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | c8292d00a1a6 | screen_failed | S2 2 % S4 7 % S6 5 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 9eb03d4399e7 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | becbb0bc2077 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | c67229e9347b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 7bc6d3f351ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 35183231aee3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 55feddb7a769 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | f557fc0279a6 | screen_failed | S2 3 % S4 6 % S6 22 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 21386674a350 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 82b567ef4afd | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 8d0ea1a7d53e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | a086ccbaa6b5 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 98e1c68f89d1 | screen_failed | S2 0 % S4 1 % S6 7 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 079e5c919d69 | screen_failed | S2 -200115 % S4 -940543 % S6 -428781 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 847a503a1bf3 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 47a8c7fdd0e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 5d941c21d1f0 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 9fbe08d3f0a5 | screen_failed | S2 -50 % S4 -233 % S6 -109 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | b59be475e2b5 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | f0b4475ba86c | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 410bc9c2c135 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 0612dd92b38b | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | b7ed93785d18 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | d788d5133af1 | screen_failed | S2 2 % S4 8 % S6 5 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 643bd7cdd535 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 4c2107a05961 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 4a96aaa57739 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 2d87a1b6b331 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 935b66ebdd24 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 85793917777c | screen_failed | S2 -215 % S4 -1012 % S6 -474 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | d48dc8d48d26 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 640574cdc8f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 1b7e91b07a33 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 821950bda2d8 | screen_failed | S2 0 % S4 1 % S6 10 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 085929e7e6e4 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 434d72e6c338 | screen_failed | S2 -49 % S4 -225 % S6 -106 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 78a3c4de4074 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 09ed958f67ac | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 657a08e778fa | screen_failed | S2 -16 % S4 -76 % S6 -19 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 39f96040f6b3 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 0e308002e2a5 | screen_failed | S2 -3 % S4 -10 % S6 -6 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | e408f181cbe5 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | f57a109da7e0 | screen_failed | S2 3 % S4 5 % S6 6 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 4a9b2b926b5a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | c0765744e8ef | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 5e25fc45a977 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | e4e93e64f44e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | acdaa9b2eb18 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 2a3b762a9fb6 | screen_failed | S2 3 % S4 8 % S6 6 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 9410e0e0ac49 | screen_failed | S2 2 % S4 8 % S6 5 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 0d837023f605 | screen_failed | S2 -1178 % S4 -5536 % S6 -2644 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 1cb567db588a | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 44ea266a824b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | e809fc1f55e4 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | c6c17b0dba3b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | f63bbe555e83 | screen_failed | S2 1 % S4 3 % S6 17 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 7a8b4fcd91fd | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 4250fb98ba7a | screen_failed | S2 1 % S4 -2 % S6 6 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 615d4c078929 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 89c1ec17f7f4 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | c15c754a3da4 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 81cd61097ae8 | screen_failed | S2 -1 % S4 -3 % S6 -4 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | b209f665d3af | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | dca6085ec3f9 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 7f5efdde2ccf | screen_failed | S2 -70919 % S4 -333319 % S6 -152870 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | e93ddb3b1fdd | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 2715c7290762 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | f34b1ec9989a | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | e29da8a2eb7c | screen_failed | S2 -5 % S4 -24 % S6 -12 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 86f4826ed009 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 226963f8d962 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | b78b48aa9e92 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | ec913d790935 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 786b22511db1 | screen_failed | S2 -3 % S4 -8 % S6 -5 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 220a48a85150 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | be0637f15891 | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 2de893708f72 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | b43c6c096213 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | bd6f9d963ce8 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | d49af0cfcc8c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 3075a8a4ad2c | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 6dcb58b0623a | screen_failed | S2 -5161 % S4 -24266 % S6 -11356 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 8d347354f70a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | e2e5638977d4 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | a2fffe387b4a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 172a119a95da | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 3adf90c9f3d0 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 0a9c2216ddda | screen_failed | S2 -7 % S4 -40 % S6 -17 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 3284db26277f | screen_failed | S2 -46 % S4 -220 % S6 -102 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 3a62bd9a7d7c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 2f993fe9b6c2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 62e818e412b3 | screen_failed | S2 -4 % S4 -12 % S6 -6 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | f5794b15daa2 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 6c0c25186cdc | screen_failed | S2 1 % S4 1 % S6 3 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | cd11845f84de | screen_failed | S2 -1 % S4 -4 % S6 -13 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 37d2d63a31dc | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 692b3b1bf912 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 6505c3461ac0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 20288dda6529 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | bdbdf7cdcfd8 | screen_failed | S2 -4 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 29805750c038 | screen_failed | S2 -1 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 81342a464f9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | e20e5978b3b2 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 6dbb2e2d3197 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 64a6a39465fb | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 943d3cc6d6b4 | screen_failed | S2 -3 % S4 -17 % S6 -7 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | a5d4731496e3 | screen_failed | S2 -34 % S4 -159 % S6 -76 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 1586bbee105e | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 63127152e343 | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | f07c5fd69f16 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 415bb398e545 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | b9c70ece0ef6 | screen_failed | S2 -3 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | aae574f076b5 | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 9f6262c76505 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | cdc148a20d4d | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 73e6b7ca5159 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | b694ea3473cb | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 0bd4dbf9ac04 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | b51edb0944f4 | screen_failed | S2 -3 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 46b8096c775b | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | eec6a6219e3f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 225e86021a14 | screen_failed | S2 -1 % S4 -4 % S6 -5 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | fe95e8e207b1 | screen_failed | S2 3 % S4 6 % S6 7 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 4534182c413c | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 2549ffe884d6 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 6bec830a2cc8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 0aae94576efd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 6726e29b6d57 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | c861efeaf1d6 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 94f3700000f9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 96f3370ddb80 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | e8fe356c5d72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 3c65ac040a6f | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 7e6fed3525bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 7510aa657cff | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | c406d57c007b | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | eddaa03f646c | screen_failed | S2 1 % S4 3 % S6 -4 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 360e48f96d36 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 61dc9067f9e7 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 15b79b06b549 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | c1fcabd68c55 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 2f3008c3b275 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | ab87ffa96eeb | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | afbd1e34710f | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 685400df4ef2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | a25ae8379db5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 877eab4fb48c | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | f3a301df4c32 | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 535375ff8269 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | c9379dd0e36c | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | fd0d70f8820e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | f884a29dd787 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | abd43fdcedbf | screen_failed | S2 1 % S4 -2 % S6 6 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | a361203234b2 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | a449b4f2a508 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | e9fbb8271b96 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 7500670ad923 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 480017be5a14 | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 33326fb93c9f | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | e6dee090d266 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 0f1fce9e308a | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | f457c321c461 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 7be1cf0ef98c | screen_failed | S2 -4 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | 633f81bf1841 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | d9c11bcc3595 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | fadfc063d63a | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | d333e192d1a4 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | 49c4a1725ab6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 781529c03e12 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | b5560aae95a7 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 5ae60a01065e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 57366d5eabe6 | screen_failed | S2 -3 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | 087fc3db5973 | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 3386aa9e55f1 | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |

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

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2193 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14384 s |
| simulation wall time | 2191 s |
| screening simulations | 3003 |
| screening wall time | 2010 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 0 |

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
