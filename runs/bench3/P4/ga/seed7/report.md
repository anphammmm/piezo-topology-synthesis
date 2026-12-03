# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 8462338318ec | screen_failed | S2 -295812 % S4 -435017 % S6 -92440 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 8d85f3765471 | screen_failed | S2 -203 % S4 -296 % S6 -111 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 214de4049344 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | b339a502c4a1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -12035 % S4 -17698 % S6 -3848 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 03c46253b9ce | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -315849 % S4 -464484 % S6 -98678 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -661298 % S4 -972497 % S6 -194499 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 786ba8af261f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 420a6bef848a | screen_failed | S2 -234795 % S4 -345286 % S6 -81646 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | b7bff2ee5db8 | screen_failed | S2 -13 % S4 -19 % S6 -6 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 3a50c7926ced | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 5f724d44e391 | screen_failed | S2 -233508 % S4 -343394 % S6 -82902 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 1324c886f2a4 | screen_failed | S2 -12 % S4 -17 % S6 -4 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 1491e9f364ef | screen_failed | S2 -26 % S4 -38 % S6 -10 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 0e44348a7b5a | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 64b0f558a540 | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 467a52c837ad | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | f058d0f803d6 | screen_failed | S2 -5 % S4 -8 % S6 -2 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 5c802bdaba35 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | ffcd677d4b4c | screen_failed | S2 -5 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 4422b8b6b661 | screen_failed | S2 -7 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 2b55eba9f3b4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 1a1364b25735 | screen_failed | S2 -5 % S4 -8 % S6 -5 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | c1b3e444444f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 1aef352f7adc | screen_failed | S2 -7 % S4 -10 % S6 -2 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | b6e47ee6614d | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 38bde96a4186 | screen_failed | S2 -11 % S4 -17 % S6 -3 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | a5c8590dc50a | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 72744ce82728 | screen_failed | S2 -6 % S4 -8 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 474d983b3233 | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | dc6fe6d4f644 | screen_failed | S2 -5 % S4 -8 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 94c0fd7e8bd8 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 5cdfc8c5d85b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 507b9778cfe1 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 5995fe9aa3be | screen_failed | S2 -664240 % S4 -976823 % S6 -195365 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 4c0c1e75aa0b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 291d08cf68e4 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | dd39f2bbfa22 | screen_failed | S2 -6 % S4 -8 % S6 -2 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 2f1faaa4ae1b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 8f076bbe0e68 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 4bc589f0aa67 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 2d2aaff1899a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 813c07c08c59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | e03354d04b7e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 393acefc2a1f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | f9ae4f5d2fe1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | ef944a3a707d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | a8482cfedb71 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 9450c2b13821 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 99a770623acd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 929f526ca774 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 317ad26ad438 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 2be57dd909bc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | ff3d95a1fe9c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 248288c022a3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | dcbf71c0b3f2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 1bf1c8c7501f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | c4ca7c0718ce | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 3c17e70a3769 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | f79f40751228 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | ea26f3115a80 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 66ce659455b9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | de053a38654d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | a23f89a7239b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 0ff680ec5066 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 4151a1111934 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 6118adff55e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 63d3dd31024c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 279493132b1d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 22f9c6da4f79 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 2960bdea50c1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 9108034298eb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 32b70c9645c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | cc643d38446e | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 327241c7547f | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 7a809fabcf54 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | b9804a5f7860 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 1becda67895f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 7a6ece2009b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 71106e343423 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | dc383c67ebc5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 99acb73865b7 | screen_failed | S2 -0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 5fc2c4f5e50d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 1bea37c53c27 | screen_failed | S2 -382804 % S4 -562947 % S6 -122053 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 76a9aa643a70 | screen_failed | S2 -6174 % S4 -9079 % S6 -3626 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 88ebedfefbb1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 2a270b683aed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 638b3c1126c6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | d5e846326536 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | ba3982359a09 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | c6ee47a266ad | screen_failed | S2 -247 % S4 -363 % S6 -73 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | bc40a44c86c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 074d263aacf1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | c0c3dd8d730a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | adab681f7b31 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | aaa821bfc286 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 858879f7b44f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 1cded892c642 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 79b3bd1f5f16 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 52c41df837b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | f72d3e167334 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 46f0ef51ea63 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | aec8a309635f | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 187414b77d20 | screen_failed | S2 -55083 % S4 -81005 % S6 -26228 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 472c0fa041b7 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 95c2b6afb096 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | fbf9d6ceb082 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | a846b34f684c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | ecf6e971aeba | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 398e23eead60 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 674ee3d5543e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 37b474936c87 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | da19274cc7f3 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 04b81e8c8730 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | e28697f90482 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | fe38557ff6ed | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 1a5f4557bd93 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 3334dec1a837 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 8f904d1f8965 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | fae5f333572f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 50359341b651 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 23ed0f182065 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | afc08b9d9221 | screen_failed | S2 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 16bcdf3f7e34 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | b2684ab80b43 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 9bc1403d8ffe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 8a492fd058b9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 8afd5fe05e24 | screen_failed | S2 -7 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | cfdb698da4ea | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 19ad6803de55 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | e599a7693f3a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 12bb7e0ef16d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | e81d18f98d36 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 959e8bf9d4a5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 621f229325d3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 28e319e1ead2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 076f08044bb9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 506ec9af4356 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 669bf24e95fd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 2d09eb161ee2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | f55c07d7ca87 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 53ca3cc7851d | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 3e3b7478cbbe | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | b357b2f9b0cb | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | b108d74e859f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 9c7a4dde2ff7 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 93057ec80174 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 0170c1eb302c | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 9b4a5d9bf5eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 8be2fe9df664 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | d8325cfc885c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | d1bcf77e731f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 42a2fa06629f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | ea2f6661f96d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 4ac3d14c80d7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 68d419c59274 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 7c6861217ff5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 492161e15a91 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | d9f5f24ebea2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 9328ced9278b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | c79b1294b896 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | b24ac6fefc2f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | cc9755ecd0a5 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | c9b1a9da9043 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 7c19d3f533b2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | b7513de28e33 | screen_failed | S2 0 % S4 0 % S6 2 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | d9dcb5b685c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | ee4f168bf4f7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 9aabcfbc91d3 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 3ba213334a1e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 7eb52de2b203 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | dd7c8569d5a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 98d8f32e0ff1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | bcefb6f6868b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | a9b26be94119 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 8f916359eedd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 86d8a94d53d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 18c3f04c2302 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | e8ea33089cf2 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 8e3a0dac99c4 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 9c2087cc374c | screen_failed | S2 -5 % S4 -6 % S6 -0 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 92dd18e4e377 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 79f53e7131ea | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | f4a72dd381e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 9676f4318c6f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | cd1f32feb819 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 95b2387d1520 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 8a98a05aca35 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | ce0d258fd1a9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 65e885db2554 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | a34f2d9eb0a3 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 2831af86ed31 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 39f93034b29b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 77270b966c84 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | d0292ff83fd3 | screen_failed | S2 0 % S4 0 % S6 2 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | e70fcc93dc23 | screen_failed | S2 0 % S4 1 % S6 3 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 5209f763b3dd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | e85325c9d1ad | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 9f51eff82059 | screen_failed | S2 1 % S4 1 % S6 3 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | bed49cf622a6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 6f86b784067b | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 647b342d8bb3 | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 8a6bf1e56599 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 776f3eb7628f | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | f12737c193fa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | b39532fd7d76 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | a83d134bdb5c | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 62a005b229e4 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 2c95623a73bb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | bb73c657be03 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | a52d7f72cbe8 | evaluated | S2 176 % S4 258 % S6 363 % | c0001 | 0/6 | -0.34 | pinned |
| 72 | 2 | ga-215 | new_topology | 88ee28e19df4 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | a4e78c3b90ae | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 0305dd4ea249 | screen_failed | S2 -5 % S4 -7 % S6 8 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 9a60d2407d03 | screen_failed | S2 -745 % S4 -1095 % S6 -6 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 27e3a784f642 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 55d4a0ab2935 | screen_failed | S2 -0 % S4 -0 % S6 2 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 72518069407b | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | 4af4da922ae4 | screen_failed | S2 1 % S4 1 % S6 4 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 8d09dce512ad | screen_failed | S2 -19 % S4 -27 % S6 -3 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | cd544afedc53 | screen_failed | S2 4 % S4 4 % S6 1 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 7691bcec4127 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 7e3633d2aac3 | screen_failed | S2 0 % S4 0 % S6 2 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | f2d96b96e8ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 976d93ba635c | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | c0d94cded11a | screen_failed | S2 -1 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | f0301f97314d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | 1a6276239d9a | screen_failed | S2 0 % S4 0 % S6 2 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | d1a3a2ea4a5b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 2bd17a256ab4 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 3ea758a34dec | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | e9fd32139e46 | screen_failed | S2 0 % S4 0 % S6 -2 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 4ca0be7b239a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 54b6079853ef | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | f2517c411ff0 | screen_failed | S2 5 % S4 6 % S6 1 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | d2d77d38e08c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | e491c72c19fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 8d4b5c9ec8fe | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | a8569afeac1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 36a7a384827e | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | d2398e6b4d39 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 14401a4aca96 | screen_failed | S2 -3 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | a48522d93b7b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 336bf630636d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | c9b0c0381fb6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | cfefd2d816f5 | screen_failed | S2 -1 % S4 -1 % S6 1 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 3c086d18467e | screen_failed | S2 -14 % S4 -22 % S6 -4 % | - | - | - | underpower |
| 84 | 2 | ga-251 | new_topology | 98620db21fe2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

2 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 56 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 6 % |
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
| wall time | 2125 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13683 s |
| simulation wall time | 2123 s |
| screening simulations | 2997 |
| screening wall time | 1931 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 251 / 0 / 0 |
| structures / passed the screen | 251 / 1 |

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
