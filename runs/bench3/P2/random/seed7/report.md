# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/random/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 8462338318ec | screen_failed | S2 -676818 % S4 -3181046 % S6 -1500583 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -9 % S4 -41 % S6 -20 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 8d85f3765471 | screen_failed | S2 -533 % S4 -2506 % S6 -1172 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 214de4049344 | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | b339a502c4a1 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -19188 % S4 -90184 % S6 -42803 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 03c46253b9ce | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -724181 % S4 -3403651 % S6 -1605475 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -972497 % S4 -4570734 % S6 -2139492 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 786ba8af261f | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 420a6bef848a | screen_failed | S2 -610319 % S4 -2868501 % S6 -1408413 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 327528228efe | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | fd784cd1bd09 | screen_failed | S2 -108 % S4 -499 % S6 -240 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c2698bdbe57f | screen_failed | S2 -876341 % S4 -4118803 % S6 -1947400 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d5872bd82f78 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 3cbc93c2488d | screen_failed | S2 -898867 % S4 -4224676 % S6 -1977508 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | caf87abe6073 | screen_failed | S2 -50 % S4 -236 % S6 -119 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 40dc8e470cac | screen_failed | S2 -786281 % S4 -3695519 % S6 -1752132 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | b27b966f6423 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d6b4df96882c | screen_failed | S2 -204143 % S4 -959473 % S6 -437402 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 6f3bdc0f3a12 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 51b4f4a52814 | screen_failed | S2 -906190 % S4 -4259091 % S6 -1993617 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 8a80de6b8f89 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 558afad1871a | screen_failed | S2 -1469 % S4 -6902 % S6 -3232 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b821393dd52f | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6b04f95f26ed | screen_failed | S2 -964590 % S4 -4533572 % S6 -2122099 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 9371d65e9743 | screen_failed | S2 -928011 % S4 -4361651 % S6 -2041624 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 2a1a18db5676 | screen_failed | S2 -4672 % S4 -21963 % S6 -10278 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e58fa7c9b3ec | screen_failed | S2 -664189 % S4 -3121688 % S6 -1507923 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | fdbc8f48a7fd | screen_failed | S2 -6997 % S4 -32911 % S6 -15505 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 3a793a389e2e | screen_failed | S2 -317 % S4 -1495 % S6 -740 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 72d21c545fb4 | screen_failed | S2 -916774 % S4 -4308817 % S6 -2018138 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 85d89953be01 | screen_failed | S2 -1791 % S4 -8420 % S6 -4045 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 606bbee3eb13 | screen_failed | S2 -979858 % S4 -4605333 % S6 -2155688 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | ba29d54b71d3 | screen_failed | S2 -20 % S4 -93 % S6 -44 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 1ab8de7f4a3b | screen_failed | S2 -920207 % S4 -4324986 % S6 -2024456 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 81bf9d03bacd | screen_failed | S2 -9 % S4 -41 % S6 -22 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 75118b4f8f2c | evaluated | S2 253 % S4 726 % S6 512 % | c0001 | 0/6 | -5.03 | pinned |
| 14 | 1 | random-040 | new_topology | 35b982378b59 | screen_failed | S2 -1022 % S4 -4801 % S6 -2249 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 23115ed9fc01 | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 9f4da5bb8db5 | screen_failed | S2 -985763 % S4 -4633088 % S6 -2168680 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 309b155f37af | screen_failed | S2 -739234 % S4 -3474401 % S6 -1647416 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | d4581946e67f | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6956499b9d5a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | fd88ea5894e0 | screen_failed | S2 -39 % S4 -183 % S6 -87 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 713baea6a98a | screen_failed | S2 -4846 % S4 -22777 % S6 -11157 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 3b2524aa77cd | screen_failed | S2 -1438 % S4 -6764 % S6 -3221 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb2f10fdee64 | screen_failed | S2 -968711 % S4 -4552940 % S6 -2131166 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 2c64a2e74118 | screen_failed | S2 -258 % S4 -1261 % S6 -589 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | ccb55099ec05 | screen_failed | S2 -27 % S4 -131 % S6 -60 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 083ae34f9b5e | screen_failed | S2 -12 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 0980be4d4eaf | screen_failed | S2 -765 % S4 -3596 % S6 -4638 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | f620a0743c07 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6455cb1ce49e | evaluated | S2 263 % S4 641 % S6 520 % | c0002 | 0/6 | -3.54 | underpower / ripple |
| 19 | 2 | random-056 | new_topology | 473c590be589 | screen_failed | S2 -541804 % S4 -2546479 % S6 -1204229 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 4d9a95222fd3 | screen_failed | S2 -740334 % S4 -3479571 % S6 -1641244 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | ca724e3f8af3 | screen_failed | S2 -673 % S4 -3072 % S6 -1485 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 2a3c90d38ae5 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 0c4229ec63f1 | screen_failed | S2 -15 % S4 -72 % S6 -34 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 454042669f4e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | af0ccefc4a16 | screen_failed | S2 -294275 % S4 -1383091 % S6 -656877 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 705fc539de57 | screen_failed | S2 -939916 % S4 -4417604 % S6 -2067817 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 81f022eeb5ee | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4f6ef075cea6 | screen_failed | S2 -742279 % S4 -3488691 % S6 -1675849 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 0d77ebaf7e4d | screen_failed | S2 -13 % S4 -62 % S6 -29 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 35f6f3984cba | screen_failed | S2 4 % S4 1 % S6 -27 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 269a28b1c535 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | e6e1f1d8eabf | screen_failed | S2 -874696 % S4 -4111060 % S6 -1932046 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | c52fc81d248d | screen_failed | S2 -895251 % S4 -4207682 % S6 -1989074 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 3e96bb9381cd | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 80b084472d5d | screen_failed | S2 -281751 % S4 -1324232 % S6 -626462 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | a3bae5fe660e | screen_failed | S2 -8670 % S4 -40747 % S6 -19066 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | a8069b9637e2 | screen_failed | S2 -538830 % S4 -2532499 % S6 -1211010 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e12bd2c068fa | screen_failed | S2 -77457 % S4 -364049 % S6 -172130 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 77cc1371d354 | screen_failed | S2 -942965 % S4 -4431936 % S6 -2074523 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 0112063cf10a | screen_failed | S2 -834249 % S4 -3920969 % S6 -1847085 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | eccf8213dd67 | screen_failed | S2 -742144 % S4 -3488079 % S6 -1675588 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 6b9685419210 | screen_failed | S2 -946832 % S4 -4450111 % S6 -2083031 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | c2a62cfb66a9 | screen_failed | S2 -28181 % S4 -132454 % S6 -61997 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | c9b86e668ddd | screen_failed | S2 -14 % S4 -64 % S6 -99 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 3a0b9a585a15 | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | decd3956f460 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 7fe0dc423e78 | screen_failed | S2 -188 % S4 -882 % S6 -414 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 92e9ae723098 | screen_failed | S2 -958488 % S4 -4504895 % S6 -2108674 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1ef9713c15eb | screen_failed | S2 -13 % S4 -60 % S6 -29 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 52697064ce34 | screen_failed | S2 -549912 % S4 -2584587 % S6 -1210457 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 2e6f340fff82 | screen_failed | S2 -273 % S4 -1282 % S6 -600 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7828e66397ba | screen_failed | S2 -976703 % S4 -4590504 % S6 -2148770 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 839dcd451807 | screen_failed |  | - | - | - | sim_failed |
| 31 | 1 | random-091 | new_topology | 2a1c31ca9a0f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 2a0d488873a1 | screen_failed | S2 -3225 % S4 -14928 % S6 -7500 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 6954a481805f | screen_failed | S2 -200101 % S4 -940476 % S6 -428750 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 044f9a1fda5a | screen_failed | S2 -657899 % S4 -3092123 % S6 -1447377 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 44577562670d | screen_failed | S2 -66271 % S4 -311470 % S6 -158524 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | bd99d5c69bc7 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d70ab0141f62 | screen_failed | S2 -101800 % S4 -478458 % S6 -227364 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | d6871ff6a58d | screen_failed | S2 -963830 % S4 -4530002 % S6 -2120427 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | b22891ae7744 | screen_failed | S2 -666898 % S4 -3134418 % S6 -1467175 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | e8cfef1e6b59 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | d73c4f587b67 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 6c8fa1a4e6ea | screen_failed | S2 -73130 % S4 -343713 % S6 -162360 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | d44b6115c806 | screen_failed | S2 -978904 % S4 -4600848 % S6 -2153588 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 07dc9e0db2fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 90fa7e5dd201 | screen_failed | S2 -208468 % S4 -979800 % S6 -448908 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 65f93ac4e825 | screen_failed | S2 -157079 % S4 -738271 % S6 -350692 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | caa130e95fdc | screen_failed | S2 -16362 % S4 -76863 % S6 -37670 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a06e5bce6479 | screen_failed | S2 -127 % S4 -597 % S6 -280 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 61d96e6044d5 | screen_failed | S2 -976895 % S4 -4591408 % S6 -2149170 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 43b5c6761516 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 35b145eca79c | screen_failed | S2 -907266 % S4 -4264151 % S6 -1998313 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | bf392b8c5c69 | screen_failed | S2 -12 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d73cb78c5d7 | screen_failed | S2 -869131 % S4 -4084834 % S6 -1912080 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | bed68678f3e8 | screen_failed | S2 -671670 % S4 -3156848 % S6 -1509306 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 2d43cd9dc638 | screen_failed | S2 -740213 % S4 -3479001 % S6 -1640978 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 9a316564430a | screen_failed | S2 -52935 % S4 -249443 % S6 -117751 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 61ad9d084263 | screen_failed | S2 -635895 % S4 -2988705 % S6 -1413162 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 3609868f6755 | screen_failed | S2 -9 % S4 -35 % S6 -18 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 83bd55191e81 | screen_failed | S2 -1338 % S4 -6288 % S6 -2970 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | ebd27c1911f0 | screen_failed | S2 -18611 % S4 -87469 % S6 -40821 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d4506156255e | screen_failed | S2 -48 % S4 -226 % S6 -141 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | b92ea4bd50a5 | screen_failed | S2 -757996 % S4 -3562580 % S6 -1685052 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 91679ffd6681 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1b150d7f4a78 | screen_failed | S2 -979313 % S4 -4602771 % S6 -2154488 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f10062c6f55 | screen_failed | S2 -759566 % S4 -3569962 % S6 -1692670 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cfa49f1401f5 | screen_failed | S2 -407077 % S4 -1913266 % S6 -937222 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e4f27fff6153 | screen_failed | S2 -7936 % S4 -37301 % S6 -17462 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 3151491cfedb | screen_failed | S2 -953658 % S4 -4482194 % S6 -2098048 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | bedbaf50c3ee | screen_failed | S2 -6 % S4 -30 % S6 -51 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 66f1d31acdc2 | screen_failed | S2 -13 % S4 -60 % S6 -64 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | f4c1df6cddcd | screen_failed | S2 -561210 % S4 -2637680 % S6 -1234760 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | c9d5af31f6d4 | screen_failed | S2 -950281 % S4 -4466322 % S6 -2090619 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 4b185646fc59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2363d45a3ed8 | screen_failed | S2 -156614 % S4 -735942 % S6 -342530 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e482e4928c2c | screen_failed | S2 -54162 % S4 -254553 % S6 -119156 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 5b26158bf95c | screen_failed | S2 -549148 % S4 -2580990 % S6 -1224209 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3bba7011633e | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | f3466d82be27 | screen_failed | S2 -13016 % S4 -61164 % S6 -28656 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b84154e8c6ae | screen_failed | S2 -32 % S4 -141 % S6 -112 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 97c57d5c9334 | screen_failed | S2 -802586 % S4 -3772142 % S6 -1782759 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 8c610ce4555d | screen_failed | S2 -568144 % S4 -2670279 % S6 -1283812 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 06b4fdff03be | screen_failed | S2 -817746 % S4 -3843406 % S6 -1799041 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | fc8230818e68 | screen_failed | S2 -913293 % S4 -4292476 % S6 -2025487 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | a9f4b3154d3c | screen_failed | S2 -978742 % S4 -4600086 % S6 -2153232 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | d263b72ffd7d | screen_failed | S2 -152557 % S4 -717018 % S6 -345726 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 746e5615a9a2 | screen_failed | S2 -934192 % S4 -4390703 % S6 -2055223 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | df27b7366a5e | screen_failed | S2 -519815 % S4 -2443131 % S6 -1197466 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 4af7b5ca79c2 | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | e920eb51e63c | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 13dc4457efdc | screen_failed | S2 -916919 % S4 -4309531 % S6 -2017220 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 1ed1a27044b3 | screen_failed | S2 -12 % S4 -57 % S6 -26 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 9d1cfd359878 | screen_failed | S2 -722934 % S4 -3397789 % S6 -1602713 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | da7d7cad75fe | screen_failed | S2 -798382 % S4 -3752394 % S6 -1778882 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | c5771c9a4808 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 78601a12303c | screen_failed | S2 -12062 % S4 -56687 % S6 -26538 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 181710ca94f5 | screen_failed | S2 -767154 % S4 -3605622 % S6 -1702484 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 63ca768a45d6 | screen_failed | S2 -32720 % S4 -153783 % S6 -72023 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 43a18cd3a809 | screen_failed | S2 -745948 % S4 -3505954 % S6 -1683298 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 3b88ae109ce6 | screen_failed | S2 -965975 % S4 -4540084 % S6 -2125146 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | a9acb8450b90 | screen_failed | S2 -863958 % S4 -4060603 % S6 -1900706 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 08cab94f404d | screen_failed | S2 -704986 % S4 -3313435 % S6 -1570827 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 2c2257f2df48 | screen_failed | S2 -1071 % S4 -4809 % S6 -2697 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 408fde53be79 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | ae83971cc63b | screen_failed | S2 -7139 % S4 -33554 % S6 -15706 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | a3c85bc4e8e8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 89b6cb4bef56 | screen_failed | S2 -137668 % S4 -647039 % S6 -312235 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | ab2557bc0d3a | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cb7254aa4e74 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 5a22d581c2c2 | screen_failed | S2 -8148 % S4 -38267 % S6 -30953 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 66d6b47a6e6a | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 8f26054a6b21 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 28c7e6a3c2af | screen_failed | S2 -254 % S4 -1192 % S6 -559 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 3109b3c6c137 | screen_failed | S2 -442 % S4 -2077 % S6 -973 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | fe17b20f9192 | screen_failed | S2 -884629 % S4 -4157757 % S6 -1965492 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 652177949b4d | screen_failed | S2 -789053 % S4 -3708550 % S6 -1758305 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 6a3d9f5266e1 | screen_failed | S2 -262 % S4 -1233 % S6 -577 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 88c73cc6bab5 | screen_failed | S2 -820589 % S4 -3856768 % S6 -1844430 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 38b565ecad96 | screen_failed | S2 -40984 % S4 -192624 % S6 -90164 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 49e85b241062 | screen_failed | S2 -743437 % S4 -3494154 % S6 -1656764 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 7f40c7d98148 | screen_failed | S2 -10 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 02cca8618ec2 | screen_failed | S2 -962393 % S4 -4523247 % S6 -2117264 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | e1bf9400a798 | screen_failed | S2 -812159 % S4 -3817148 % S6 -1808417 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | ea56ddfcc130 | screen_failed | S2 -973812 % S4 -4576918 % S6 -2142387 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | efc1b924543c | screen_failed | S2 -555359 % S4 -2610184 % S6 -1221790 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 9775fbf73900 | screen_failed | S2 -204588 % S4 -961566 % S6 -438429 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 7eefd1e703b7 | screen_failed | S2 -742287 % S4 -3488749 % S6 -1645569 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 23bc35376b8e | screen_failed | S2 -45 % S4 -210 % S6 -99 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 8860fefd181a | screen_failed | S2 -228381 % S4 -1073387 % S6 -495891 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | e94188a44e88 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | f1ec1d8aa774 | screen_failed | S2 -589091 % S4 -2768727 % S6 -1361884 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 8b299f5e8f17 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | cec02c8c1a5a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 25db2e5a7431 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | d94b33bd2803 | screen_failed | S2 -979219 % S4 -4602330 % S6 -2154282 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | b85c2f311423 | screen_failed | S2 -883740 % S4 -4153605 % S6 -1944231 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 56dc9a36c854 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 694a9b42c595 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 5f3ac42c3452 | screen_failed | S2 -252 % S4 -1175 % S6 -555 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | c14d32148cd2 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 0913cf7a1e19 | screen_failed | S2 -3807 % S4 -17895 % S6 -8376 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 47345ee1bfb4 | screen_failed | S2 -1551 % S4 -7289 % S6 -3412 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 8775bf3f2528 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 751b2618afbb | screen_failed | S2 -972260 % S4 -4569640 % S6 -2138973 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 78a7d809f41a | screen_failed | S2 -28 % S4 -136 % S6 -61 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 509512bc7994 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | cbab30124cb8 | screen_failed | S2 -29 % S4 -129 % S6 -62 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 0b3667c0da82 | screen_failed | S2 -961608 % S4 -4519557 % S6 -2115537 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 412e22c3bab3 | screen_failed | S2 -808152 % S4 -3798315 % S6 -1800816 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 79cd7e893d10 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 9fca5255815a | screen_failed | S2 -12 % S4 -58 % S6 -63 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 72eef8fc65f7 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 59128ed68802 | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 8b08042d7ca9 | screen_failed | S2 -587 % S4 -2759 % S6 -1304 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 4915eed67cfd | screen_failed | S2 -23 % S4 -109 % S6 -51 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 9b76f2ca641a | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 2c2d0614b7af | screen_failed | S2 -912195 % S4 -4287325 % S6 -2006835 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 332bbb06d900 | screen_failed | S2 -913638 % S4 -4294099 % S6 -2010006 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 36b2255b61b7 | screen_failed | S2 -1654 % S4 -7776 % S6 -3639 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 3cf8556bb0c5 | screen_failed | S2 -655 % S4 -3078 % S6 -1485 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 56fbade554fc | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | fafbf4e509f6 | screen_failed | S2 -10348 % S4 -48633 % S6 -22948 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | f555d831c354 | screen_failed | S2 -507 % S4 -2381 % S6 -1115 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 3e53040f9539 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 44092f23f54e | screen_failed | S2 -11 % S4 -54 % S6 -14 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | c41923b423af | screen_failed | S2 -938736 % S4 -4412058 % S6 -2065219 % | - | - | - | underpower |
| 76 | 1 | random-226 | new_topology | 3e0fcd0c2d35 | screen_failed | S2 -8159 % S4 -38247 % S6 -18599 % | - | - | - | underpower |
| 76 | 2 | random-227 | new_topology | 10965d004fb3 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 76 | 3 | random-228 | new_topology | 971e47c49155 | screen_failed | S2 -222 % S4 -1044 % S6 -489 % | - | - | - | underpower |
| 77 | 1 | random-229 | new_topology | e5376204da3f | screen_failed | S2 -42139 % S4 -198018 % S6 -99975 % | - | - | - | underpower |
| 77 | 2 | random-230 | new_topology | b43dee628532 | screen_failed | S2 -204018 % S4 -958886 % S6 -437118 % | - | - | - | underpower |
| 77 | 3 | random-231 | new_topology | 9799e8f5d6c2 | screen_failed | S2 -964317 % S4 -4532294 % S6 -2121499 % | - | - | - | underpower |
| 78 | 1 | random-232 | new_topology | b08dfe166aad | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 78 | 2 | random-233 | new_topology | 5f411b148a08 | screen_failed | S2 -903669 % S4 -4247244 % S6 -1999368 % | - | - | - | underpower |
| 78 | 3 | random-234 | new_topology | 42f3ef70c163 | screen_failed | S2 -415914 % S4 -1954779 % S6 -915458 % | - | - | - | underpower |
| 79 | 1 | random-235 | new_topology | dfd3b6664dc8 | screen_failed | S2 -447 % S4 -2102 % S6 -984 % | - | - | - | underpower |
| 79 | 2 | random-236 | new_topology | cb987482cb0d | screen_failed | S2 -13 % S4 -62 % S6 -30 % | - | - | - | underpower |
| 79 | 3 | random-237 | new_topology | 38f31609e007 | screen_failed | S2 -619586 % S4 -2912054 % S6 -1363090 % | - | - | - | underpower |
| 80 | 1 | random-238 | new_topology | ce6e4633c02a | screen_failed | S2 -204 % S4 -960 % S6 -457 % | - | - | - | underpower |
| 80 | 2 | random-239 | new_topology | 1cbf51296646 | screen_failed | S2 -326482 % S4 -1534469 % S6 -724304 % | - | - | - | underpower |
| 80 | 3 | random-240 | new_topology | c5fc4d2c858b | screen_failed | S2 -3 % S4 -9 % S6 -5 % | - | - | - | underpower |
| 81 | 1 | random-241 | new_topology | fa659e1f0642 | screen_failed | S2 -2 % S4 -14 % S6 -6 % | - | - | - | underpower |
| 81 | 2 | random-242 | new_topology | a2e561d2c375 | screen_failed | S2 -32 % S4 -150 % S6 -70 % | - | - | - | underpower |
| 81 | 3 | random-243 | new_topology | 4ddda89ad366 | screen_failed | S2 -738747 % S4 -3472109 % S6 -1637722 % | - | - | - | underpower |
| 82 | 1 | random-244 | new_topology | 9bea317688c1 | screen_failed | S2 -206779 % S4 -971859 % S6 -444069 % | - | - | - | underpower |
| 82 | 2 | random-245 | new_topology | 62dc71ee80a2 | screen_failed | S2 -55606 % S4 -261348 % S6 -133266 % | - | - | - | underpower |
| 82 | 3 | random-246 | new_topology | a56467675236 | screen_failed | S2 -15745 % S4 -74003 % S6 -33818 % | - | - | - | underpower |
| 83 | 1 | random-247 | new_topology | f6abb77f8d37 | screen_failed | S2 -143 % S4 -674 % S6 -320 % | - | - | - | underpower |
| 83 | 2 | random-248 | new_topology | e1437610a6a9 | screen_failed | S2 -895208 % S4 -4207477 % S6 -1969457 % | - | - | - | underpower |
| 83 | 3 | random-249 | new_topology | 9f0501aab9f6 | screen_failed | S2 -48075 % S4 -225951 % S6 -105873 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

3 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| wall time | 2007 s |
| model calls | 83 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 11134 s |
| simulation wall time | 2005 s |
| screening simulations | 2991 |
| screening wall time | 1816 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 249 / 0 / 0 |
| structures / passed the screen | 249 / 2 |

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
