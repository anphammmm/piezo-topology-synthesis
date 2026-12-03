# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed9`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 1.8 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.02 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.15 s | cold start: first time output reaches 1.8 V |
| settled | dv | <= 0.01 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 50 | 100 | 25 | 330 | 27 |
| S2 | search | heavy load | 50 | 100 | 25 | 150 | 27 |
| S3 | search | strong excitation, light load | 100 | 100 | 25 | 2.2e+03 | 27 |
| S4 | search | weak excitation | 30 | 100 | 25 | 1e+03 | 27 |
| S5 | search | low frequency | 40 | 80 | 25 | 470 | 27 |
| S6 | search | Cp +20 %, hot | 50 | 100 | 30 | 330 | 60 |
| H1 | held-out | weak excitation, mid load | 35 | 100 | 25 | 470 | 27 |
| H2 | held-out | high frequency, Cp −15 % | 60 | 120 | 21.2 | 220 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 120 | 100 | 25 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 50 | 100 | 25 | 200 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | fb5f2c3638af | screen_failed | S2 -189 % S4 -1136 % S6 -522 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -117912 % S4 -786082 % S6 -264898 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -148 % S4 -731 % S6 -335 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 55b4446f4ca3 | screen_failed | S2 -9958 % S4 -66151 % S6 -22535 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 03d2f817851c | screen_failed | S2 -51 % S4 -135 % S6 -92 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 9e3603964f45 | screen_failed | S2 -115 % S4 -493 % S6 -248 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 1cbdeb518942 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 727b59b91267 | screen_failed | S2 -29468 % S4 -196218 % S6 -64812 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a1c94d61aebd | screen_failed | S2 -94 % S4 -278 % S6 -195 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | a23bf90e1628 | screen_failed | S2 -146657 % S4 -977711 % S6 -322645 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 66b15e871f8d | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 21c9d63d7d25 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 6a1966c91fb5 | screen_failed | S2 -72 % S4 -395 % S6 -151 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | ef7ca3bbaa51 | screen_failed |  | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | fdbb3b50c2fa | screen_failed | S2 -126579 % S4 -843861 % S6 -278474 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | a9d043e2b449 | screen_failed | S2 -80 % S4 -536 % S6 -188 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 99ea30fc7abd | screen_failed | S2 -72 % S4 -395 % S6 -151 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 017da5103e48 | screen_failed | S2 -75 % S4 -412 % S6 -157 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 806299c703c3 | screen_failed | S2 -134 % S4 -705 % S6 -294 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 539da7240423 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | e123aa57185e | screen_failed | S2 -3 % S4 -1 % S6 -5 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 962a6c0b9ef4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 66fbce643801 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | eae654376743 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 390db7f1ba4e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | b48c80e0b02f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 0a5f2dab9d4a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | f7e99fa6e489 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | acba61ed4e0f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | cc830423095b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 8279289b7ab7 | screen_failed | S2 -71 % S4 -473 % S6 -166 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | f9c20aaec916 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 4d3836d84970 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | ac374e7abd24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | a3efe63c46ae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 4e64a5f5ec3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | c2d420de9e6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | bb1d85235299 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 67a599ec1e61 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 5a7b85064f23 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 4a7977a09af7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 774ff7d5b52b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 3f0278fae750 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 5e6cff61b408 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | cc2ecf5f57d3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 012c88717ed7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 7174dd8b110f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | c365f0120eb6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 64c3eec8db1e | screen_failed | S2 -65447 % S4 -436314 % S6 -160908 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 65533e39523e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 459aa32ff0d4 | screen_failed | S2 -117498 % S4 -783319 % S6 -266206 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 9d7643d0ffbe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | ae5d270124b0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 8f3fc50e24fa | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | b14015070a02 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 3733901a6eef | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | e56999edbe60 | screen_failed | S2 -5 % S4 -29 % S6 -11 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | b72020ca41ce | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | f03cbab8e58f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 370729ac86ab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 25717f830983 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 48a12bd1e48d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | c0e71a2a20a6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 6badcae630fe | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | c868cdf65683 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 1d6c09dc1198 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | f4b543ea870d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | a0e2132d7df9 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 41c094013e29 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 712c36a01ec0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 7b3756595b9c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 86ced9bab794 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 263f38a0024e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 65b95e86cd6e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 52bbc01ec8b3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | b46834447810 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | e4cdf9b80374 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 39c622a77c79 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 4000411e47e8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 1ebc0aaa39aa | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | ac9f4c3ccb60 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 3a62a25e4c4f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 50a5319a5c8a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 0db69f5f3421 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | a014b408b95f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 65a46ee4e569 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | f4cabe617d26 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | ddad6e43679e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 7b3c896273e9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 9d347d309455 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 0cd7ddbf75d0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 761fa3f481bc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 5b29a35ad7d7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 6d8add03ab5d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | d5ee846b423c | screen_failed |  | - | - | - | sim_failed |
| 32 | 3 | sa-096 | new_topology | 1494ae91e12e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 523518a92058 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 5d7a1014bbab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | d1ed808a17dd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | e221bb4176e5 | screen_failed | S2 -4 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | d0442d11cd08 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | fd183345c050 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 13e17d1ff797 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 5c37b12426b7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 87187ec20e28 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 87259dc33707 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 1ec578583b8e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 1392b96d444b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | cefe5a742f8e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 682a9a1a0264 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 5954bd15f6af | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 69f1ff67b8dc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 37c83de68cf8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | ce1c8342f040 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | b9b0d861e6b4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 3453ffcdd1b6 | screen_failed |  | - | - | - | sim_failed |
| 39 | 3 | sa-117 | new_topology | c907b12739cd | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 1743c8688a98 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | af36e0e7f524 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 329ca99b5ed9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 98973ff9185a | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 45c647b3ebb4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 4ec8a4adf979 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 35126a4d8166 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 16f3240c937b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 7fb0be3e11f7 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 984aaa39659c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 1d324e389b63 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 43647d73c111 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | ef777ea3322d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 5739fb4cfaff | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 5486b57b718c | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 7dd99c27cd6d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | c4419ab998db | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 029883a10bf4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 522d9a455eed | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 439c2fcc35e0 | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | dcb17f0e503c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 493455fb8dc4 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 243c21471826 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | f25a0d5fa095 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 067a7acc529a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | f32f1f228f06 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 39298f6896f2 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 9a83b25fcbe4 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 5231768d9e00 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 859755b8016d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 203e235610b5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | bb2528e93f4a | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 49c6311d4903 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 9e884a448aaa | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | c5f426409123 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | fd9187dcbe3b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 23fff49c14db | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | c7f8f33cc3af | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 0d4b5461c94c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 4305afaa20a3 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | cb4b64fce1db | screen_failed | S2 -5 % S4 -30 % S6 -23 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 592b3e66596d | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | db67130cf082 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | febfad5a8496 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 8a98eba28589 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | daf4dbd23d03 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 7e365cfd9052 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 2cd59624efba | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 56109e7b69be | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | c48584438cda | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 1fd854ea10c9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | fb35185f8b92 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | b6f4813955d4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 6eb7cb93ac08 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | d8a9d596e5dc | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 68a4b44555cd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 0feab201f0ab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 4cd4b0e7c96b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 5165bda1ac42 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 38ff3ae84995 | screen_failed | S2 -6 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | f89e7770e161 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | f5bfb3d2bdf8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 65cfbbe8a480 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 040d29ddb4dd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | e655955fb194 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | e3c8f3e106da | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | d7a9b4da2cc9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | b81412e4c5df | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | c1cfed658568 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 931d5458e502 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 3899ae338ff2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 2079b9eae70d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 2743722cc635 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 2e4a6caa4b1a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 0f315f6c2a49 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 1f4bfbab20cf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 736027954be8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | ed8c9e3f85da | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | bcbe514cc71f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | c770368201f9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 91a47eed77d3 | screen_failed | S2 -4 % S4 -28 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | e7639b3af2c8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 57993fc4ca62 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | dc79f7ebf097 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 4e5d922e6a5b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | f9661bcf3e4f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 167d6bd68657 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 35ba865fb6a1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 4fa035de55e4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 582d3e2a213d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | de1cf39c2eba | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 61943427e3e0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 3996f1b475b9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | d480af2b27cf | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 542d39302e76 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 73e33f7343b4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 5170e3b0c41f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | d84df7973650 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 6bc79b8bb9e0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 8a314f5e279e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 55d5eb8368fb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | a727f426cf98 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 6365363839da | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | ca92c497d82c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 0ea5afef3bfd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | ea596867838f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 2abc85d492e7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | d72272ddea11 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 25ea2be0ccd5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 8c66007ac891 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 4a9c9b9defa3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | c7bbc7634339 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | 62d2c3783903 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | f8d0b8b7ac90 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | bf7718b985e5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | ad3a1828dd0d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | ed680ea7ed71 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 73573df101c8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 2b70cd9f02f3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 6f493040597b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 5d3fba23f83e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 77a4398155a8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | eb112b97edd1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | 2e8d334c9df6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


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
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3777 s |
| model calls | 81 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3065 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18412 s |
| simulation wall time | 3774 s |
| screening simulations | 2895 |
| screening wall time | 3593 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 241 / 0 / 0 |
| structures / passed the screen | 241 / 0 |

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
