# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed1`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 36d6b731633b | screen_failed | S2 -459582 % S4 -2151234 % S6 -977834 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -12 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 4567f2867b9e | screen_failed | S2 -450557 % S4 -2108990 % S6 -958632 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 66a5af1c1e1c | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | b0c5fd5cc1fe | screen_failed | S2 -11 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 17037c6c8f44 | screen_failed | S2 -9 % S4 -44 % S6 -19 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 2e7f484a337b | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 1d5496b0a43d | screen_failed | S2 -10 % S4 -46 % S6 -20 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 944452729509 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | aafd09116b84 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | abfb48499612 | screen_failed | S2 -10 % S4 -46 % S6 -20 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | f62744b8f615 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 73ceaffcab19 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 8cac7ae00c7b | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 9f08d2c7b0b9 | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | ba92f6c53e3c | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | b03929614f41 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 58e264dc8820 | screen_failed |  | - | - | - | sim_failed |
| 7 | 1 | sa-019 | new_topology | d18783f240dc | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 44d9df43b3af | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 45ffaed5cc02 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 3605ad4019d7 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | cb770b1b65a2 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 34d274921216 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | c4fc0db45896 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | dcadb0aa3848 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 550bd0ea5809 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 7092e4c29e93 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | f95fefd9336b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 4338d0803155 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | ace647c67f81 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 1e520c15120e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 3244939cfe32 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 28394fd81009 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 0ffb5278a41a | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | ee8d801410ee | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 333455d10d36 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 795a32aa0b63 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 8d65af0b1d31 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 039611437f12 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 54e747a66604 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 73d6c4f8e0ee | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 1ec7dbdfc1bf | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | ae52e4b13062 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 5874e20b4d5a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | be2dfb3f66a1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 4173dae4b952 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 9079d4faee6b | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 55c77edcbe77 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 4eaea629be86 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | d7cea9163a2f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | a11dd7bc2694 | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | a529a095b116 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | e570e9971269 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | c2f9ad00b9ac | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | bf20b06a0d5a | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 5a1cd87575aa | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | dcdf226ac38a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 04474084415c | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 8eff0b0c9160 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 6b5035d2c935 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 83c05ad835ea | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 641cd6051181 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | e5498e5180e0 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 3eefb882f634 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | c563b40b8b61 | screen_failed | S2 0 % S4 1 % S6 -1 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 29fdf6949e17 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 8122706dbff2 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 4037f10dd6f6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 7157c68ad2fc | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 1de4e19d1351 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 4e8ac73c8e70 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 04497fa2fe05 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 456d4ae3cbb8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 0e94879dc29e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | cc6cce54b129 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 7e5909bf5be3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 8dd7610f5ee3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | e9cc5688b3a9 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | ee439f336c05 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 096973edbfbd | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | c62e01b15fd4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 8b521b9c9102 | screen_failed | S2 0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | b14062edb8d3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 18592cb01837 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | e6b135500fef | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 46d6b8ecc2c7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 87c98b6d7bb3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | d93b1f564a7f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | a0b17941d95d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 3f718f82c8ba | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 4c213f16917f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 73cae96282ea | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 193a82dd139f | screen_failed | S2 -9 % S4 -43 % S6 -19 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 9c94a7ff6a61 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 436ffb06b8e6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | f371f6e30ce3 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 75c29c9e4e06 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | b310b8e10d39 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 0ac3a73cebe3 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 0039617db6a4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 010b93d0fe10 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 3001b5d8b9c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | d2f2ce9a837a | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | c0c10cdae726 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 72a632f8711f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 48d51f49014b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 06e341c37c7e | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | cc4f12410d65 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 5eb374544a22 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 15a6c6184ae3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 744b0f80f51a | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 9a649e7481de | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 76fc93567919 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 5d883325e954 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | c15439d05561 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 205fded2a89c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | fc59f89c1a81 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | bb040dc5f265 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 65f95174350f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 9447800de837 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 65d45d1dee33 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | bdba973c9949 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 3b3cc2870ffa | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | ad34d1249582 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 45aea222ba3d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | c0b4f58fb933 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | e7be3ef0bbfb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 601643a0aa03 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 4dd274b4e2d6 | screen_failed | S2 -0 % S4 1 % S6 0 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 464228a1fe84 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | bf123e285719 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | bee9e4940ed6 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 0436534539c3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | d34f59240935 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 8a093ace5504 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | a1eceb13fd20 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | ac4f2af1908e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 52dc76e71726 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | dffa625ffbf1 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 21a5dad57b02 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 0b87e041d244 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 4e8491786d73 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | f288760c134a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 0926e00a4ba2 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 47aedf482ff8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 08d99baa34d0 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | a3e594009fb4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | fa2bfd03bc3c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 5675e4840d69 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 33181537e97c | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 274d66044832 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 21c96f4b1ac7 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 2342377e425f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | b381f408cd35 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | c5a07dc66e24 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | b594606b79c2 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 4923fa967e07 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 639be03601ff | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 60bc90780846 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | ec632d811a7a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 692f949c2867 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 608a05e2a626 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 8d80c569e24c | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 100cdb2fe8cf | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 41a461e0b8e6 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 5910045cd927 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 5440d85a9fa0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 1f5180ce2165 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 0eda92e832d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 27b705c545d1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 1270df2a770f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 385b76f2e1bf | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 6f892b947c72 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 0692a7c169a3 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 239bf4a4ccb4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 0286883f8aec | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 0250fc2726bd | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 78a70b4a498e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 77dc242777c2 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 5d807d358560 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 6f198d4ef34c | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 2c8d772f1ab5 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | c22ba74b8538 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | b7a306cdb75b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 893a72a55c6a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 2fa32dfe78f4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | dc370403bf19 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | fa71ec2f47ea | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | d3c0963d2219 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 2d9e6c1876ee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 9ac490266f39 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | aad99caee522 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | bb5d1bdb5062 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 52559ccde9ca | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | f743d4c9ba13 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 122e11588698 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 01825cc25fb3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | c18bf36e75b0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | f1a0044fd792 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 50b0e8b49049 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 7a3c9cf0604e | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | bd7af5cfdc35 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | ac2cfb8980bb | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 1217aaba719f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | d64f54437566 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | c0acf80da649 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 81a3345fdd45 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 173913eaaba3 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 84962fbf91dc | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | a1e13469d52e | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 0d37e39b5bde | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | f9c8ff84909f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 34925d956fba | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | d056e17ef7ce | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | d6b121f6e1ad | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 1cfcbe2f84c7 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | ba8057609649 | screen_failed | S2 -1 % S4 -3 % S6 -30 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 6ce64bcdd4ba | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | b975e44b94db | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | a733555b2c39 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 65dfa50cc888 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | cd4f1ad39d73 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | acb4f9242dd8 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | db6c50adb027 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 3dfb723e066f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | cdb28434b7c6 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 12cdcd697b75 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | 818bef1c5390 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | e9ae9733869e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 797ad12c83c7 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | a27eb66b1fbf | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | d06e815ce318 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 0d25ec7b1eaa | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 2cc8c652a639 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 0de57e53d0dc | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | c9d5f7c7fa7d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 048c0b43271b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 4ea1eca8add9 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | f125bd7b4cf6 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | f56b2f508bb8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | b480a979229b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | ac3518bb8ace | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | 40e4976e3ce6 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | 8f9666dabd6e | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 9a0474d19185 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | cda244076722 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | 9ec85c105e4f | screen_failed | S2 -3 % S4 -8 % S6 -6 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | 88fef3aeb160 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | be4b55621a3a | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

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
| S1 | 31 % |
| S2 | 25 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 31 % |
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
| wall time | 2354 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15267 s |
| simulation wall time | 2350 s |
| screening simulations | 3003 |
| screening wall time | 2167 s |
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
