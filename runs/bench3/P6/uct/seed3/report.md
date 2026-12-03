# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/uct/seed3`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | uct-001 | new_topology | 3751bce9583c | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | ef380a7b65fd | screen_failed | S2 -242649 % S4 -1135805 % S6 -549381 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | c76da0c21c10 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 3df6ef5d7cae | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | a81ce398cb97 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | ddb99146920f | screen_failed | S2 -4 % S4 -16 % S6 -9 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | 51559473af9e | screen_failed | S2 -460065 % S4 -2153495 % S6 -978861 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | bdc82c3c6a7c | screen_failed | S2 -463910 % S4 -2171491 % S6 -987042 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | 7c523acc11ed | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72c554a33575 | screen_failed | S2 -13 % S4 -57 % S6 -26 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | c183073019b8 | screen_failed | S2 -53 % S4 -249 % S6 -113 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 76fd40974576 | screen_failed | S2 -19 % S4 -90 % S6 -41 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 6051a2afefa4 | screen_failed | S2 -225 % S4 -1063 % S6 -483 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | a37f7d07b82c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | uct-015 | new_topology | 7ff0ddbe798a | screen_failed | S2 -65 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 054b81b8109f | screen_failed | S2 -421818 % S4 -1974466 % S6 -897485 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | e5e339b14bb2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | 2c6aabcbf759 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 5ab1b0a628f6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | fd53f95ce999 | screen_failed | S2 -33 % S4 -155 % S6 -99 % | - | - | - | underpower |
| 7 | 3 | uct-021 | new_topology | 0a09a7bea33f | screen_failed | S2 -281212 % S4 -1316311 % S6 -609707 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | ba9f1f34c0be | screen_failed | S2 -9 % S4 -47 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 1a74a56c96b2 | screen_failed | S2 -417957 % S4 -1956395 % S6 -889271 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | 2480c6b816e7 | screen_failed | S2 -272 % S4 -1272 % S6 -578 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | 45ba3fcf3ed3 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | db4dea55cb7c | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 29f6c9c54adb | screen_failed | S2 -184995 % S4 -865932 % S6 -405326 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | 1d35c1f94af3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 4e36eeb8e1de | screen_failed | S2 -23 % S4 -107 % S6 -49 % | - | - | - | underpower |
| 10 | 3 | uct-030 | new_topology | a60d169433eb | screen_failed | S2 -457290 % S4 -2140507 % S6 -972957 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | cb8ed883edb9 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 50c667fc98fc | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | a93545a526f1 | screen_failed | S2 -41 % S4 -192 % S6 -116 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | 29f80322d42f | screen_failed | S2 -11 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | b183105f2902 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 3614137b9d1c | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | b8292164a9ad | screen_failed | S2 -14 % S4 -60 % S6 -28 % | - | - | - | underpower |
| 13 | 2 | uct-038 | new_topology | 5675439b1465 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | 2d69b37ebede | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 1a1bb830d280 | screen_failed | S2 -12302 % S4 -57585 % S6 -26201 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 2c889bf0ac0e | screen_failed | S2 -309211 % S4 -1447368 % S6 -657895 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 375d6417f54c | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 15 | 1 | uct-043 | new_topology | 52fa60487818 | screen_failed | S2 -99 % S4 -465 % S6 -212 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | 58aba78d8703 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | 4300c7a75746 | screen_failed | S2 -3685 % S4 -17251 % S6 -7841 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | 733164242de6 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 2dd9aec3a71f | screen_failed | S2 -207130 % S4 -969567 % S6 -480646 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | c9dce9ed6420 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | e780a5a44abc | screen_failed | S2 -4 % S4 -17 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 9e7ade7a4645 | screen_failed | S2 -222971 % S4 -1043685 % S6 -488569 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | c955403e6425 | screen_failed | S2 -23 % S4 -93 % S6 -46 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | a8ef1c37c46b | screen_failed | S2 -25 % S4 -56 % S6 -50 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | 69838a387ee7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 4a7e4380b1ef | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | a7109ffccb5d | screen_failed | S2 -3 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | 58d38b3d3fed | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | e7c206d24cbf | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 7643048f67c0 | screen_failed | S2 -363516 % S4 -1701566 % S6 -773439 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | 8a8068746614 | screen_failed | S2 -78 % S4 -367 % S6 -206 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | 4ef9bd357c5e | screen_failed | S2 -12 % S4 -55 % S6 -25 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | da9e77dc7f7f | screen_failed | S2 -49 % S4 -226 % S6 -106 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | ad4f00a13c38 | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | 329100a4ebed | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | 02c9d9985742 | screen_failed | S2 -39 % S4 -181 % S6 -82 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 5d03f2e25925 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | 5195e0f453d5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 287d1c55c030 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | ee63d902632d | screen_failed | S2 -16 % S4 -73 % S6 -33 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | 133fd993e764 | screen_failed | S2 -17146 % S4 -80259 % S6 -36482 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 0721dec79003 | screen_failed | S2 -107068 % S4 -501170 % S6 -227804 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | 26e17d70490f | screen_failed | S2 -455099 % S4 -2130250 % S6 -968296 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | aa7a1d3e7f2a | screen_failed | S2 -138120 % S4 -646207 % S6 -302750 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | b04626d75b20 | screen_failed | S2 -446702 % S4 -2090942 % S6 -950428 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 4f91c513d8eb | screen_failed | S2 -36 % S4 -148 % S6 -74 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 167cd15b5878 | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | a31ec5405b7f | screen_failed | S2 -241487 % S4 -1130364 % S6 -513803 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | c5c6ade11e5a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 6a4b12156708 | screen_failed | S2 -12 % S4 -49 % S6 -26 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | d4b301238774 | screen_failed | S2 -15 % S4 -72 % S6 -33 % | - | - | - | underpower |
| 27 | 2 | uct-080 | new_topology | 2803c6daf1a8 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 27 | 3 | uct-081 | new_topology | 655f22a55b09 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 12cf29fcacc7 | screen_failed | S2 -23 % S4 -109 % S6 -49 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 3152b61b628f | screen_failed | S2 -1738 % S4 -8096 % S6 -3774 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | fba042a1b41e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | 6b48bea9e74f | screen_failed | S2 -22 % S4 -103 % S6 -48 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 626bc88bb69e | screen_failed | S2 -165449 % S4 -774439 % S6 -382895 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 0b1a7f3d5f3f | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | eb8cbf8f8ce1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 09feecc4d73a | screen_failed | S2 -22 % S4 -104 % S6 -43 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | a1086ea4542f | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 2dd2bcc92f48 | screen_failed | S2 -127104 % S4 -594957 % S6 -292997 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 1dba0c58c3f9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 94a422e1c351 | screen_failed | S2 -285492 % S4 -1336346 % S6 -619692 % | - | - | - | underpower |
| 32 | 1 | uct-094 | new_topology | e4db3dc6a941 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 4061cc43b42a | screen_failed | S2 -8717 % S4 -40803 % S6 -18547 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | a206c23641d2 | screen_failed | S2 -111 % S4 -520 % S6 -264 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 099720ba38b9 | screen_failed | S2 -277282 % S4 -1297918 % S6 -607061 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | 69c9d52d2c11 | screen_failed | S2 -230461 % S4 -1078755 % S6 -490343 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | ae732a0141a2 | screen_failed | S2 -19 % S4 -172 % S6 -41 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | c38f0dd2277c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | e81d18f98d36 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | 058e4566f196 | screen_failed | S2 -10 % S4 -52 % S6 -51 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | cb9d34e693ab | screen_failed | S2 12 % S4 -60 % S6 -9 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 839b914b74f6 | screen_failed | S2 -16 % S4 -69 % S6 -60 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | 4e86c8e70810 | screen_failed | S2 -12 % S4 -55 % S6 -56 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 819288514b4c | screen_failed | S2 -460148 % S4 -2153885 % S6 -979039 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | 420feb626aec | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | e02ccc7eadb2 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | 176f23f132a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 6b4fb4d5fdb3 | evaluated | S2 146 % S4 221 % S6 238 % | c0001 | 0/6 | -1.15 | underpower / overvoltage / ripple |
| 37 | 3 | uct-111 | new_topology | 06abcc6b07f0 | screen_failed |  | - | - | - | sim_failed |
| 38 | 1 | uct-112 | new_topology | aa9af9537bad | screen_failed | S2 -263 % S4 -1231 % S6 -560 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | a8b9fb0797a9 | screen_failed | S2 -339123 % S4 -1587384 % S6 -738454 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | 6e23265813b2 | screen_failed | S2 -260114 % S4 -1217555 % S6 -581914 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | cab80554380b | screen_failed | S2 -358912 % S4 -1680013 % S6 -763642 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 3a60f402a7c2 | screen_failed | S2 -927 % S4 -4341 % S6 -2001 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | 476bf13a6af4 | screen_failed | S2 -212 % S4 -993 % S6 -452 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 54b2ad18eb0c | screen_failed |  | - | - | - | sim_failed |
| 40 | 2 | uct-119 | new_topology | fce907665ef5 | screen_failed | S2 -645 % S4 -2716 % S6 -1410 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | b44fab577f0a | screen_failed | S2 -44 % S4 -206 % S6 -94 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | ffde79f04130 | screen_failed | S2 -135 % S4 -631 % S6 -287 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 929b2299c71b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | 39115379bf1d | screen_failed | S2 -11 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 8bf63a77b44a | screen_failed | S2 -17 % S4 -82 % S6 -38 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | f88a2238cc33 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 18eae2d24460 | screen_failed | S2 -15891 % S4 -74213 % S6 -34767 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 3c594a9983ff | screen_failed | S2 -245752 % S4 -1150329 % S6 -538174 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | e874f828ce74 | screen_failed | S2 -5499 % S4 -25728 % S6 -11925 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | 0fb553202ed2 | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | c24a32c012ec | screen_failed | S2 -127 % S4 -596 % S6 -271 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | 86d3edd45b3d | screen_failed | S2 -269227 % S4 -1260075 % S6 -609386 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 72bf73787749 | screen_failed | S2 -9 % S4 -48 % S6 -20 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | 523a0e6f8e86 | screen_failed |  | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | fe1d72e32867 | screen_failed | S2 -0 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | f8a0a5a60aae | screen_failed | S2 -387405 % S4 -1813385 % S6 -824266 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | b958216d571e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | 422c7be7a16c | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | 8bef58078f86 | screen_failed | S2 -1 % S4 -6 % S6 -31 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 1a0389d7f570 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | a7bae63b5983 | screen_failed |  | - | - | - | sim_failed |
| 47 | 3 | uct-141 | new_topology | 63e2fd7392b0 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 89cc7cc562fd | screen_failed | S2 -169 % S4 -624 % S6 -342 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | fd2073a445fd | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | 6afc47302bc5 | screen_failed | S2 -251 % S4 -1071 % S6 -547 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 32db16f01dea | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | 994e12a18612 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | 2a5e57e4b7fb | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | f47e466b0752 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | d7b3d17ee771 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 885e4df40bdf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | dc9abdc32106 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | 30eb8104500d | screen_failed | S2 -269128 % S4 -1259747 % S6 -609202 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | bb38e6037089 | screen_failed | S2 2 % S4 8 % S6 3 % | - | - | - | underpower |
| 52 | 1 | uct-154 | new_topology | 49c317e1b719 | screen_failed | S2 -269347 % S4 -1260774 % S6 -584037 % | - | - | - | underpower |
| 52 | 2 | uct-155 | new_topology | 62abe48fd2f1 | screen_failed | S2 -30 % S4 -110 % S6 -59 % | - | - | - | underpower |
| 52 | 3 | uct-156 | new_topology | 69d3cf33001d | screen_failed | S2 -445962 % S4 -2087480 % S6 -948855 % | - | - | - | underpower |
| 53 | 1 | uct-157 | new_topology | 81a1a18d23d8 | screen_failed | S2 -512 % S4 -2396 % S6 -1089 % | - | - | - | underpower |
| 53 | 2 | uct-158 | new_topology | 2b02758f0343 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 53 | 3 | uct-159 | new_topology | 53f981f925d6 | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 54 | 1 | uct-160 | new_topology | 14c7977d4f6f | screen_failed | S2 17 % S4 -49 % S6 -26 % | - | - | - | underpower |
| 54 | 2 | uct-161 | new_topology | 0ab1d2b4e223 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 3 | uct-162 | new_topology | af6066c03c85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | uct-163 | new_topology | 9aa106627005 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 55 | 2 | uct-164 | new_topology | 36aea93f4325 | screen_failed | S2 -234 % S4 -890 % S6 -520 % | - | - | - | underpower |
| 55 | 3 | uct-165 | new_topology | a070e31e996f | screen_failed | S2 -459752 % S4 -2152027 % S6 -978196 % | - | - | - | underpower |
| 56 | 1 | uct-166 | new_topology | 4dc5309c8e9f | screen_failed | S2 -75 % S4 -349 % S6 -159 % | - | - | - | underpower |
| 56 | 2 | uct-167 | new_topology | 10dcf0e4b077 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 56 | 3 | uct-168 | new_topology | 37cee2616cab | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 57 | 1 | uct-169 | new_topology | 3d103646d031 | screen_failed | S2 -797 % S4 -3535 % S6 -1740 % | - | - | - | underpower |
| 57 | 2 | uct-170 | new_topology | 1b3947a56375 | screen_failed | S2 -2 % S4 -9 % S6 -5 % | - | - | - | underpower |
| 57 | 3 | uct-171 | new_topology | 6d5ad4c2453e | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 58 | 1 | uct-172 | new_topology | 314cba98c2a7 | screen_failed | S2 -377 % S4 -1421 % S6 -819 % | - | - | - | underpower |
| 58 | 2 | uct-173 | new_topology | 87134659daa2 | screen_failed | S2 -103 % S4 -393 % S6 -201 % | - | - | - | underpower |
| 58 | 3 | uct-174 | new_topology | 165f2eecc530 | screen_failed | S2 -58 % S4 -273 % S6 -127 % | - | - | - | underpower |
| 59 | 1 | uct-175 | new_topology | 2a04ccba3892 | screen_failed | S2 -111 % S4 -522 % S6 -242 % | - | - | - | underpower |
| 59 | 2 | uct-176 | new_topology | aa2b00097b74 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 59 | 3 | uct-177 | new_topology | 6a5ab526c1b0 | screen_failed | S2 -449568 % S4 -2104366 % S6 -956525 % | - | - | - | underpower |
| 60 | 1 | uct-178 | new_topology | 4fa32872da99 | screen_failed | S2 -15 % S4 -68 % S6 -31 % | - | - | - | underpower |
| 60 | 2 | uct-179 | new_topology | 660811edf979 | screen_failed | S2 -844 % S4 -3949 % S6 -1795 % | - | - | - | underpower |
| 60 | 3 | uct-180 | new_topology | 7627b191812a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | uct-181 | new_topology | 5f7327d19e06 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 2 | uct-182 | new_topology | 469ddd8a3eb2 | evaluated | S2 85 % S4 120 % S6 122 % | c0050 | 0/6 | 5.31 | overvoltage / ripple / underpower |
| 61 | 3 | uct-183 | new_topology | 0248614903a6 | screen_failed | S2 -12 % S4 -61 % S6 -50 % | - | - | - | underpower |
| 62 | 1 | uct-184 | new_topology | 69e52fe3e391 | screen_failed | S2 -0 % S4 -9 % S6 -30 % | - | - | - | underpower |
| 62 | 2 | uct-185 | new_topology | 6e66ecd65f8a | screen_failed | S2 -97 % S4 -451 % S6 -210 % | - | - | - | underpower |
| 62 | 3 | uct-186 | new_topology | a656ee35918d | screen_failed | S2 -314734 % S4 -1473222 % S6 -688892 % | - | - | - | underpower |
| 63 | 1 | uct-187 | new_topology | 55fbae6f71c8 | screen_failed | S2 -336248 % S4 -1573929 % S6 -715422 % | - | - | - | underpower |
| 63 | 2 | uct-188 | new_topology | fb92c7b069c2 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 63 | 3 | uct-189 | new_topology | f17535152f6e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 64 | 1 | uct-190 | new_topology | 368a455e7bc5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 2 | uct-191 | new_topology | 918b2937fe9b | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 64 | 3 | uct-192 | new_topology | d1376128ae1c | screen_failed | S2 -100 % S4 -469 % S6 -213 % | - | - | - | underpower |
| 65 | 1 | uct-193 | new_topology | e731a0155721 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | uct-194 | new_topology | 53dfa557d9c4 | screen_failed | S2 -29 % S4 -136 % S6 -62 % | - | - | - | underpower |
| 65 | 3 | uct-195 | new_topology | 0cdb3a8dae14 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-110 | 48 | -1.15 | 3.36 | c0049 | 0/6 |
| c0050 | uct-182 | 40 | 5.31 | 7.04 | c0082 | 0/6 |

91 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3934 s |
| model calls | 66 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3008 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 23052 s |
| simulation wall time | 3932 s |
| screening simulations | 2298 |
| screening wall time | 2775 s |
| value sizing wall time | 962 s |
| designs proposed / invalid / duplicate | 195 / 0 / 0 |
| structures / passed the screen | 195 / 2 |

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
