# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed10`. Stop reason: **time_budget**. Selected design: **c0037** (sa-059).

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
| 1 | 1 | sa-001 | new_topology | 526a96f97e82 | screen_failed | S2 -165039 % S4 -775682 % S6 -372783 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | a8ea649415ba | screen_failed | S2 -785797 % S4 -3693246 % S6 -1760575 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 0f96626eab80 | screen_failed | S2 -501348 % S4 -2356337 % S6 -1141404 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 04d1a049af22 | screen_failed | S2 -138934 % S4 -652990 % S6 -315033 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | fbc841242ba7 | screen_failed | S2 -24005 % S4 -112807 % S6 -66222 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 366ae7e96093 | screen_failed | S2 -149886 % S4 -704466 % S6 -339237 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 494b84910746 | screen_failed | S2 -10705 % S4 -50297 % S6 -36618 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 67f4620eca2b | screen_failed | S2 -32777 % S4 -154032 % S6 -85671 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 8f35e6de73c6 | screen_failed | S2 -34668 % S4 -162925 % S6 -89440 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 8bc93edaa9a4 | screen_failed | S2 -413532 % S4 -1943379 % S6 -934873 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 8bce12d5984f | screen_failed | S2 -651584 % S4 -3062445 % S6 -1464288 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 6c551ab0e79f | screen_failed | S2 -10296 % S4 -48376 % S6 -34445 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | f1ac72d90e06 | screen_failed | S2 -7710 % S4 -36215 % S6 -28666 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 924484b3f25d | screen_failed | S2 -979523 % S4 -4603756 % S6 -2154950 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 5205049cc839 | screen_failed | S2 -10302 % S4 -48395 % S6 -34459 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | db30fc690907 | screen_failed | S2 -43 % S4 -201 % S6 -134 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 64a0d0fa0470 | screen_failed | S2 -7710 % S4 -36215 % S6 -28666 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 99a5dde8b250 | screen_failed | S2 -927 % S4 -4040 % S6 -4766 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | a4d189f948b9 | screen_failed | S2 -223 % S4 -1044 % S6 -565 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 2f5cf038ce4c | screen_failed | S2 -2670 % S4 -12546 % S6 -5956 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 2db82b9d30fe | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 95737b008449 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 65e51d09ade9 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 72fbde6f4321 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 864d011129b9 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 1378c572b073 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 6586736a103a | screen_failed | S2 -428 % S4 -1715 % S6 -957 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 98dd2338ca7b | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 1cbd9951d652 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 815429b98916 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 2339aa883006 | screen_failed | S2 -9 % S4 -44 % S6 -22 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 0dbfb54311ae | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 389165915e83 | screen_failed | S2 -412701 % S4 -1939695 % S6 -931797 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | d34d4907e1e2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | f1b458417670 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 57fdb8531b9e | screen_failed | S2 -58 % S4 -196 % S6 -116 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | c2c02e531479 | screen_failed | S2 -12 % S4 -54 % S6 -26 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 763b3f2c3f01 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | b55b2f1b5924 | screen_failed | S2 -11 % S4 -51 % S6 -23 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | a9ba414a56a3 | screen_failed | S2 -12 % S4 -52 % S6 -28 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 50fc01439634 | screen_failed | S2 -3 % S4 -17 % S6 -11 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 74718a41337c | screen_failed | S2 -4120 % S4 -19342 % S6 -9895 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 029cdf98deae | screen_failed | S2 -5 % S4 -26 % S6 -13 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | bbcc9e6bb210 | screen_failed | S2 -3 % S4 -17 % S6 -11 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 5d2c5bc8cd4f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | ae62ac414568 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | cf22eb784326 | screen_failed | S2 -2 % S4 -10 % S6 -24 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 2af99c45203f | screen_failed | S2 -10 % S4 -46 % S6 -23 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | de050483be87 | screen_failed | S2 -5 % S4 -24 % S6 -24 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 03bec391fa65 | screen_failed | S2 -2 % S4 -10 % S6 -24 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 164d3b4a0296 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | dc9deef4b0f0 | screen_failed | S2 -2 % S4 -10 % S6 -24 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 26e417c0d998 | screen_failed | S2 -11 % S4 -52 % S6 -60 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | ec92f4f3366e | screen_failed | S2 -12 % S4 -57 % S6 -24 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 046da73d5056 | screen_failed | S2 -10 % S4 -45 % S6 -24 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 45760f50f8cc | screen_failed | S2 -9 % S4 -44 % S6 -24 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | df4887ec32dc | screen_failed | S2 -2 % S4 -12 % S6 -24 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | e4b25b0f90bd | screen_failed | S2 -2 % S4 -14 % S6 -24 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 4b453f3a9b6e | evaluated | S2 116 % S4 332 % S6 214 % | c0001 | 0/6 | -9.60 | overvoltage / not_settled / ripple |
| 20 | 3 | sa-060 | new_topology | 1fe51182171b | evaluated | S2 177 % S4 520 % S6 347 % | c0002 | 0/6 | -14.44 | underpower / overvoltage / ripple |
| 21 | 1 | sa-061 | new_topology | 80a3d4c2d16e | screen_failed | S2 -3 % S4 -16 % S6 -24 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 36f025c2bcc3 | screen_failed | S2 -2 % S4 -14 % S6 -24 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 1af7300023df | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 84a9e31d5a8f | screen_failed | S2 -10 % S4 -49 % S6 -24 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | d4a98d13d7e3 | evaluated | S2 113 % S4 325 % S6 211 % | c0019 | 0/6 | -9.61 | overvoltage / not_settled / ripple |
| 22 | 3 | sa-066 | new_topology | 3bd9d8ad9153 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 587a3c89ac99 | screen_failed | S2 -7 % S4 -32 % S6 -22 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 3daf2177e9fd | screen_failed | S2 -8 % S4 -38 % S6 -23 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 67499e76b5f9 | screen_failed | S2 -8 % S4 -39 % S6 -24 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 3ed1165aa69e | screen_failed | S2 -5 % S4 -22 % S6 -19 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 18e15d822693 | screen_failed | S2 -5 % S4 -21 % S6 -19 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 45f4060a3d38 | screen_failed | S2 -7 % S4 -34 % S6 -23 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 06230fcd9e73 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 8226db489bae | evaluated | S2 56 % S4 154 % S6 93 % | c0044 | 0/6 | -11.27 | underpower / overvoltage / ripple |
| 25 | 3 | sa-075 | new_topology | 465811995dec | screen_failed | S2 -9 % S4 -40 % S6 -24 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | b1bbe13aa40a | evaluated | S2 139 % S4 413 % S6 231 % | c0053 | 0/6 | -14.63 | underpower / overvoltage / ripple |
| 26 | 2 | sa-077 | new_topology | 82049b0c7ea1 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | ffc41c2b2c9f | screen_failed | S2 -18626 % S4 -87544 % S6 -41011 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 3d0861607fd4 | screen_failed | S2 -13 % S4 -60 % S6 -62 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | afd35f2929a4 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 5fa7fe7aca1f | evaluated | S2 195 % S4 585 % S6 342 % | c0062 | 0/6 | -14.47 | underpower / overvoltage / ripple |
| 28 | 1 | sa-082 | new_topology | 2ebffe23bab5 | screen_failed | S2 -6 % S4 -24 % S6 -21 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | b8659afc5f56 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 6fdb3728ebd5 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | bd6887b71ed6 | screen_failed | S2 -9 % S4 -42 % S6 -24 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | ca2811acfe58 | screen_failed | S2 -8 % S4 -36 % S6 -24 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 20021980f550 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | bf1146e7e717 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 457e78e1e465 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 0629af00863a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 2a00522d80d4 | screen_failed | S2 -10 % S4 -46 % S6 -24 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 4cc3b6662c7c | evaluated | S2 214 % S4 645 % S6 391 % | c0095 | 0/6 | -12.36 | underpower / overvoltage / ripple |
| 31 | 3 | sa-093 | new_topology | 4a0cf9f41d6d | screen_failed | S2 -13 % S4 -60 % S6 -62 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-059 | 48 | -9.60 | 6.67 | c0037 | 0/6 |
| c0019 | sa-065 | 48 | -9.61 | 1.40 | c0097 | 0/6 |

104 designs evaluated on the search conditions, 7 distinct structures (excluding the reference).

## Selected design

**c0037**: sa-059 (origin size, topology 4b453f3a9b6e)

```
C1 C pzn 0 4.08e-08
D1 D pzn pzp DSI
C2 C out pzp 2.33e-10
C3 C pzn pzp 6.27e-09
S1 S pzp n1 ctrl=G1
D2 D pzn pzp DSCH
C4 C out pzp 4.7e-05
D3 D n1 pzp DSCH
D4 D 0 n1 DSCH
L1 L pzn n1 0.00483
D5 D pzn pzp DSCH
G1 SYNC ton=5.16e-05s phase=0.00951 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 5.72 | 9.41 | 5.79e+03 | 0.00441 | 16.4 | 54.8 | ok | **FAIL** | **FAIL** | ok | ok |
| S2 | 3.96 | 7.26 | 5.54e+03 | 0.00392 | 18.5 | 52.9 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S3 | 18 | 26.4 | 1.26e+04 | 0.00347 | 34.1 | 228 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 3.7 | 6.36 | 4.06e+03 | 0.0541 | 3.28 | 25.3 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S5 | 6.2 | 10.1 | 6.06e+03 | 0.0159 | 12.8 | 47.8 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 4.5 | 7.5 | 4.86e+03 | 0.0132 | 10.2 | 45.6 | ok | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 4.23 | 7.14 | 4.48e+03 | 0.0237 | 6.07 | 31.6 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H2 | 5.57 | 9.55 | 6.26e+03 | 0.003 | 23.4 | 69.6 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 11.7 | 21.9 | 1.54e+04 | 0.0127 | 7.35 | 316 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.54 | 3.83 | 4.28e+03 | - | 2.47 | 39.7 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0037: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_max | 9.41 | <= 5.5 | -0.71 |
| search | S1 | ripple | 5.79 | <= 0.05 | -114.77 |
| search | S2 | vout_min | 3.96 | >= 4.5 | -0.12 |
| search | S2 | vout_max | 7.26 | <= 5.5 | -0.32 |
| search | S2 | ripple | 5.54 | <= 0.05 | -109.90 |
| search | S3 | vout_max | 26.4 | <= 5.5 | -3.81 |
| search | S3 | ripple | 12.6 | <= 0.05 | -250.13 |
| search | S4 | vout_min | 3.7 | >= 4.5 | -0.18 |
| search | S4 | vout_max | 6.36 | <= 5.5 | -0.16 |
| search | S4 | ripple | 4.06 | <= 0.05 | -80.19 |
| search | S5 | vout_max | 10.1 | <= 5.5 | -0.84 |
| search | S5 | ripple | 6.06 | <= 0.05 | -120.23 |
| search | S6 | vout_max | 7.5 | <= 5.5 | -0.36 |
| search | S6 | ripple | 4.86 | <= 0.05 | -96.20 |
| heldout | H1 | vout_min | 4.23 | >= 4.5 | -0.06 |
| heldout | H1 | vout_max | 7.14 | <= 5.5 | -0.30 |
| heldout | H1 | ripple | 4.48 | <= 0.05 | -88.62 |
| heldout | H2 | vout_max | 9.55 | <= 5.5 | -0.74 |
| heldout | H2 | ripple | 6.26 | <= 0.05 | -124.18 |
| heldout | H3 | vout_max | 21.9 | <= 5.5 | -2.99 |
| heldout | H3 | ripple | 15.4 | <= 0.05 | -307.92 |
| heldout | H4 | vout_min | 1.54 | >= 4.5 | -0.66 |
| heldout | H4 | ripple | 4.28 | <= 0.05 | -84.67 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 4049 s |
| model calls | 32 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 1911 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 28774 s |
| simulation wall time | 4048 s |
| screening simulations | 1119 |
| screening wall time | 810 s |
| value sizing wall time | 2945 s |
| designs proposed / invalid / duplicate | 93 / 0 / 0 |
| structures / passed the screen | 93 / 7 |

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
