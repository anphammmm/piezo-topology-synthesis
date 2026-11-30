# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/random/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 8462338318ec | screen_failed | S2 -2958116 % S4 -9570374 % S6 -4503793 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -60 % S4 -194 % S6 -89 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 8d85f3765471 | screen_failed | S2 -3739 % S4 -12091 % S6 -5490 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 214de4049344 | screen_failed | S2 -192 % S4 -621 % S6 -297 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | b339a502c4a1 | screen_failed | S2 -190 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -120343 % S4 -389343 % S6 -183919 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 03c46253b9ce | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -3158641 % S4 -10219131 % S6 -4808202 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -6612980 % S4 -21394934 % S6 -9724970 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 786ba8af261f | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 420a6bef848a | screen_failed | S2 -2347653 % S4 -7595160 % S6 -3801394 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 327528228efe | screen_failed | S2 -34 % S4 -112 % S6 -51 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | fd784cd1bd09 | screen_failed | S2 -825 % S4 -2637 % S6 -1212 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c2698bdbe57f | screen_failed | S2 -5263044 % S4 -17027495 % S6 -7970746 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d5872bd82f78 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 3cbc93c2488d | screen_failed | S2 -5696207 % S4 -18428907 % S6 -8376775 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | caf87abe6073 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 40dc8e470cac | screen_failed | S2 -3952982 % S4 -12789059 % S6 -6089588 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | b27b966f6423 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d6b4df96882c | screen_failed | S2 -14775 % S4 -47801 % S6 -21728 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 6f3bdc0f3a12 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 51b4f4a52814 | screen_failed | S2 -6162100 % S4 -19936207 % S6 -9061912 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 8a80de6b8f89 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 558afad1871a | screen_failed | S2 -10050 % S4 -32448 % S6 -14748 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b821393dd52f | screen_failed | S2 -2 % S4 -8 % S6 -4 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6b04f95f26ed | screen_failed | S2 -6559211 % S4 -21220976 % S6 -9645900 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 9371d65e9743 | screen_failed | S2 -6310482 % S4 -20416265 % S6 -9280120 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 2a1a18db5676 | screen_failed | S2 -31886 % S4 -103154 % S6 -46927 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e58fa7c9b3ec | screen_failed | S2 -1827784 % S4 -5913420 % S6 -3233518 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | fdbc8f48a7fd | screen_failed | S2 -3070 % S4 -9956 % S6 -5034 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 3a793a389e2e | screen_failed | S2 -2075 % S4 -6725 % S6 -3535 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 72d21c545fb4 | screen_failed | S2 -6233518 % S4 -20167141 % S6 -9167190 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 85d89953be01 | screen_failed | S2 -6516 % S4 -20994 % S6 -10555 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 606bbee3eb13 | screen_failed | S2 -6663037 % S4 -21556886 % S6 -9798584 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | ba29d54b71d3 | screen_failed | S2 -248 % S4 -804 % S6 -365 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 1ab8de7f4a3b | screen_failed | S2 -6257444 % S4 -20244701 % S6 -9202127 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 81bf9d03bacd | screen_failed | S2 -60 % S4 -194 % S6 -123 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 75118b4f8f2c | evaluated | S2 409 % S4 507 % S6 590 % | c0001 | 0/6 | 5.22 | pinned |
| 14 | 1 | random-040 | new_topology | 35b982378b59 | screen_failed | S2 -7061 % S4 -22835 % S6 -10398 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 23115ed9fc01 | screen_failed | S2 -195 % S4 -625 % S6 -288 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 9f4da5bb8db5 | screen_failed | S2 -6703192 % S4 -21686798 % S6 -9857642 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 309b155f37af | screen_failed | S2 -3721077 % S4 -12038779 % S6 -5733415 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | d4581946e67f | screen_failed | S2 -4 % S4 -13 % S6 -23 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6956499b9d5a | screen_failed | S2 -2 % S4 -7 % S6 -20 % | - | - | - | underpower |
| 16 | 1 | random-046 | new_topology | fd88ea5894e0 | screen_failed | S2 -344 % S4 -1112 % S6 -518 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 713baea6a98a | screen_failed | S2 -193 % S4 -622 % S6 -301 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 3b2524aa77cd | screen_failed | S2 -8727 % S4 -28234 % S6 -13225 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb2f10fdee64 | screen_failed | S2 -6587232 % S4 -21311632 % S6 -9687107 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 2c64a2e74118 | screen_failed | S2 -1405 % S4 -4546 % S6 -2454 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | ccb55099ec05 | screen_failed | S2 -301 % S4 -1020 % S6 -453 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 083ae34f9b5e | screen_failed | S2 -191 % S4 -616 % S6 -280 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 0980be4d4eaf | screen_failed | S2 -10 % S4 -43 % S6 -58 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | f620a0743c07 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6455cb1ce49e | evaluated | S2 599 % S4 687 % S6 605 % | c0002 | 0/6 | -3.85 | underpower / overvoltage / ripple |
| 19 | 2 | random-056 | new_topology | 473c590be589 | screen_failed | S2 -3272585 % S4 -10587778 % S6 -4959709 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 4d9a95222fd3 | screen_failed | S2 -3226151 % S4 -10437545 % S6 -4910633 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | ca724e3f8af3 | screen_failed | S2 -3712 % S4 -11640 % S6 -5659 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 2a3c90d38ae5 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 0c4229ec63f1 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 454042669f4e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | af0ccefc4a16 | screen_failed | S2 -1431803 % S4 -4632302 % S6 -2217020 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 705fc539de57 | screen_failed | S2 -6391434 % S4 -20678170 % S6 -9399196 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 81f022eeb5ee | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4f6ef075cea6 | screen_failed | S2 -2968198 % S4 -9603111 % S6 -4877614 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 0d77ebaf7e4d | screen_failed | S2 -200 % S4 -647 % S6 -295 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 35f6f3984cba | screen_failed | S2 -20 % S4 -101 % S6 -421 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 269a28b1c535 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | e6e1f1d8eabf | screen_failed | S2 -5383302 % S4 -17416567 % S6 -7987695 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | c52fc81d248d | screen_failed | S2 -5375780 % S4 -17392230 % S6 -8140981 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 3e96bb9381cd | screen_failed | S2 -19 % S4 -60 % S6 -419 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 80b084472d5d | screen_failed | S2 -3045087 % S4 -9851751 % S6 -4615164 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | a3bae5fe660e | screen_failed | S2 -35795 % S4 -115803 % S6 -52653 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | a8069b9637e2 | screen_failed | S2 -736827 % S4 -2383854 % S6 -1356031 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e12bd2c068fa | screen_failed | S2 -567103 % S4 -1834744 % S6 -867344 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 77cc1371d354 | screen_failed | S2 -6403635 % S4 -20717644 % S6 -9417111 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 0112063cf10a | screen_failed | S2 -5313090 % S4 -17189379 % S6 -7946979 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | eccf8213dd67 | screen_failed | S2 -2966875 % S4 -9598712 % S6 -4875786 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 6b9685419210 | screen_failed | S2 -6443564 % S4 -20846826 % S6 -9475830 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | c2a62cfb66a9 | screen_failed | S2 -191729 % S4 -620381 % S6 -282002 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | c9b86e668ddd | screen_failed | S2 -228 % S4 -737 % S6 -1119 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 3a0b9a585a15 | screen_failed | S2 -207 % S4 -672 % S6 -696 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | decd3956f460 | screen_failed | S2 -2 % S4 -7 % S6 -3 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 7fe0dc423e78 | screen_failed | S2 -1356 % S4 -4377 % S6 -1995 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 92e9ae723098 | screen_failed | S2 -6560055 % S4 -21223707 % S6 -9647140 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1ef9713c15eb | screen_failed | S2 -191 % S4 -618 % S6 -297 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 52697064ce34 | screen_failed | S2 -4925845 % S4 -15936558 % S6 -7243893 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 2e6f340fff82 | screen_failed | S2 -2105 % S4 -6815 % S6 -3099 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7828e66397ba | screen_failed | S2 -6652068 % S4 -21521397 % S6 -9782475 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 839dcd451807 | screen_failed |  | - | - | - | sim_failed |
| 31 | 1 | random-091 | new_topology | 2a1c31ca9a0f | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 2a0d488873a1 | screen_failed | S2 -13956 % S4 -44445 % S6 -21101 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 6954a481805f | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 044f9a1fda5a | screen_failed | S2 -4525342 % S4 -14640812 % S6 -6654920 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 44577562670d | screen_failed | S2 -1024 % S4 -3314 % S6 -1506 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | bd99d5c69bc7 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d70ab0141f62 | screen_failed | S2 -747445 % S4 -2418204 % S6 -1155676 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | d6871ff6a58d | screen_failed | S2 -6554050 % S4 -21204279 % S6 -9638309 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | b22891ae7744 | screen_failed | S2 -4534941 % S4 -14671868 % S6 -6669031 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | e8cfef1e6b59 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | d73c4f587b67 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 6c8fa1a4e6ea | screen_failed | S2 -420961 % S4 -1361935 % S6 -638573 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | d44b6115c806 | screen_failed | S2 -6656680 % S4 -21536318 % S6 -9789236 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 07dc9e0db2fe | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 90fa7e5dd201 | screen_failed | S2 -458373 % S4 -1482970 % S6 -700385 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 65f93ac4e825 | screen_failed | S2 -1468953 % S4 -4752494 % S6 -2268304 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | caa130e95fdc | screen_failed | S2 -11790 % S4 -38048 % S6 -40354 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a06e5bce6479 | screen_failed | S2 -741 % S4 -2398 % S6 -1090 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 61d96e6044d5 | screen_failed | S2 -6648544 % S4 -21509994 % S6 -9777270 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 43b5c6761516 | screen_failed | S2 -192 % S4 -620 % S6 -287 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 35b145eca79c | screen_failed | S2 -6148740 % S4 -19892984 % S6 -9047327 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | bf392b8c5c69 | screen_failed | S2 -201 % S4 -656 % S6 -299 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d73cb78c5d7 | screen_failed | S2 -6198789 % S4 -20054905 % S6 -9115866 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | bed68678f3e8 | screen_failed | S2 -2192487 % S4 -7093341 % S6 -3608856 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 2d43cd9dc638 | screen_failed | S2 -3231329 % S4 -10454301 % S6 -4918531 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 9a316564430a | screen_failed | S2 -323209 % S4 -1045702 % S6 -489427 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 61ad9d084263 | screen_failed | S2 -3628761 % S4 -11740106 % S6 -5498546 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 3609868f6755 | screen_failed | S2 -44 % S4 -127 % S6 -63 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 83bd55191e81 | screen_failed | S2 -15973 % S4 -51677 % S6 -24344 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | ebd27c1911f0 | screen_failed | S2 -78002 % S4 -252351 % S6 -114722 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d4506156255e | screen_failed | S2 -283 % S4 -898 % S6 -818 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | b92ea4bd50a5 | screen_failed | S2 -3902600 % S4 -12626059 % S6 -5918442 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 91679ffd6681 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1b150d7f4a78 | screen_failed | S2 -6659330 % S4 -21544892 % S6 -9793133 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f10062c6f55 | screen_failed | S2 -3820583 % S4 -12360710 % S6 -5886311 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cfa49f1401f5 | screen_failed | S2 -864723 % S4 -2797719 % S6 -1426859 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e4f27fff6153 | screen_failed | S2 -24907 % S4 -80584 % S6 -36649 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 3151491cfedb | screen_failed | S2 -6484881 % S4 -20980499 % S6 -9536590 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | bedbaf50c3ee | screen_failed | S2 -55 % S4 -179 % S6 -508 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 66f1d31acdc2 | screen_failed | S2 -211 % S4 -684 % S6 -720 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | f4c1df6cddcd | screen_failed | S2 -4390119 % S4 -14203326 % S6 -6456079 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | c9d5af31f6d4 | screen_failed | S2 -6374808 % S4 -20624380 % S6 -9374718 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 4b185646fc59 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2363d45a3ed8 | screen_failed | S2 -247 % S4 -791 % S6 -396 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e482e4928c2c | screen_failed | S2 -309844 % S4 -1002421 % S6 -455668 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 5b26158bf95c | screen_failed | S2 -2786820 % S4 -9016181 % S6 -4296710 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3bba7011633e | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | f3466d82be27 | screen_failed | S2 -104838 % S4 -339162 % S6 -154999 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b84154e8c6ae | screen_failed | S2 -328 % S4 -1025 % S6 -908 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 97c57d5c9334 | screen_failed | S2 -5526778 % S4 -17880752 % S6 -8128284 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 8c610ce4555d | screen_failed | S2 -1086912 % S4 -3516479 % S6 -1990152 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 06b4fdff03be | screen_failed | S2 -5301158 % S4 -17150807 % S6 -7795821 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | fc8230818e68 | screen_failed | S2 -5801164 % S4 -18768472 % S6 -8630670 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | a9f4b3154d3c | screen_failed | S2 -6658077 % S4 -21540837 % S6 -9791290 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | d263b72ffd7d | screen_failed | S2 -473076 % S4 -1530527 % S6 -695921 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 746e5615a9a2 | screen_failed | S2 -6318573 % S4 -20442441 % S6 -9292020 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | df27b7366a5e | screen_failed | S2 -446489 % S4 -1444521 % S6 -1135063 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 4af7b5ca79c2 | screen_failed | S2 -190 % S4 -615 % S6 -280 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | e920eb51e63c | screen_failed | S2 -210 % S4 -680 % S6 -700 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 13dc4457efdc | screen_failed | S2 -6455244 % S4 -20884660 % S6 -9493009 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 1ed1a27044b3 | screen_failed | S2 -201 % S4 -649 % S6 -285 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 9d1cfd359878 | screen_failed | S2 -3152709 % S4 -10199941 % S6 -4799204 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | da7d7cad75fe | screen_failed | S2 -4034131 % S4 -13051601 % S6 -6207106 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | c5771c9a4808 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 78601a12303c | screen_failed | S2 -94565 % S4 -305934 % S6 -139082 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 181710ca94f5 | screen_failed | S2 -3456083 % S4 -11181445 % S6 -5275474 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 63ca768a45d6 | screen_failed | S2 -119162 % S4 -385530 % S6 -175634 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 43a18cd3a809 | screen_failed | S2 -3081626 % S4 -9969968 % S6 -5012252 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 3b88ae109ce6 | screen_failed | S2 -6504490 % S4 -21043938 % S6 -9565427 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | a9acb8450b90 | screen_failed | S2 -5795184 % S4 -18749126 % S6 -8522341 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 08cab94f404d | screen_failed | S2 -3150926 % S4 -10194173 % S6 -4834114 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 2c2257f2df48 | screen_failed | S2 -5335 % S4 -15811 % S6 -9329 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 408fde53be79 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | ae83971cc63b | screen_failed | S2 -66794 % S4 -216098 % S6 -98226 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | a3c85bc4e8e8 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 89b6cb4bef56 | screen_failed | S2 -2061 % S4 -6631 % S6 -11188 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | ab2557bc0d3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cb7254aa4e74 | screen_failed | S2 -189 % S4 -641 % S6 -278 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 5a22d581c2c2 | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 66d6b47a6e6a | screen_failed | S2 -191 % S4 -619 % S6 -282 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 8f26054a6b21 | screen_failed | S2 -192 % S4 -621 % S6 -282 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 28c7e6a3c2af | screen_failed | S2 -3503 % S4 -11334 % S6 -5148 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 3109b3c6c137 | screen_failed | S2 -3119 % S4 -10090 % S6 -4592 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | fe17b20f9192 | screen_failed | S2 -5225057 % S4 -16904595 % S6 -7913106 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 652177949b4d | screen_failed | S2 -3969196 % S4 -12841490 % S6 -6114735 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 6a3d9f5266e1 | screen_failed | S2 -1895 % S4 -6146 % S6 -2787 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 88c73cc6bab5 | screen_failed | S2 -4192220 % S4 -13563065 % S6 -6631841 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 38b565ecad96 | screen_failed | S2 -191293 % S4 -618890 % S6 -281314 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 49e85b241062 | screen_failed | S2 -3726875 % S4 -12057539 % S6 -5742156 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 7f40c7d98148 | screen_failed | S2 -190 % S4 -613 % S6 -283 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 02cca8618ec2 | screen_failed | S2 -6422404 % S4 -20778367 % S6 -9444713 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | e1bf9400a798 | screen_failed | S2 -4552944 % S4 -14730114 % S6 -6849264 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | ea56ddfcc130 | screen_failed | S2 -6621927 % S4 -21423883 % S6 -9738128 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | efc1b924543c | screen_failed | S2 -3776462 % S4 -12217972 % S6 -5553623 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 9775fbf73900 | screen_failed | S2 -61417 % S4 -198703 % S6 -90320 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 7eefd1e703b7 | screen_failed | S2 -3225799 % S4 -10436409 % S6 -4910100 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 23bc35376b8e | screen_failed | S2 -436 % S4 -1412 % S6 -642 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 8860fefd181a | screen_failed | S2 -1402728 % S4 -4538239 % S6 -2062836 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | e94188a44e88 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | f1ec1d8aa774 | screen_failed | S2 -1128098 % S4 -3649730 % S6 -2333567 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 8b299f5e8f17 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | cec02c8c1a5a | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 25db2e5a7431 | screen_failed | S2 -191 % S4 -617 % S6 -298 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | d94b33bd2803 | screen_failed | S2 -6656779 % S4 -21536638 % S6 -9789381 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | b85c2f311423 | screen_failed | S2 -6009495 % S4 -19442482 % S6 -8837492 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 56dc9a36c854 | screen_failed | S2 -192 % S4 -622 % S6 -283 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 694a9b42c595 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 5f3ac42c3452 | screen_failed | S2 -2862 % S4 -8882 % S6 -4407 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | c14d32148cd2 | screen_failed | S2 -188 % S4 -609 % S6 -277 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 0913cf7a1e19 | screen_failed | S2 -24124 % S4 -78061 % S6 -35479 % | - | - | - | underpower |
| 67 | 3 | random-201 | new_topology | 47345ee1bfb4 | screen_failed | S2 -10659 % S4 -34484 % S6 -15674 % | - | - | - | underpower |
| 68 | 1 | random-202 | new_topology | 8775bf3f2528 | screen_failed | S2 -191 % S4 -619 % S6 -281 % | - | - | - | underpower |
| 68 | 2 | random-203 | new_topology | 751b2618afbb | screen_failed | S2 -6638560 % S4 -21477730 % S6 -9762590 % | - | - | - | underpower |
| 68 | 3 | random-204 | new_topology | 78a7d809f41a | screen_failed | S2 -338 % S4 -1123 % S6 -499 % | - | - | - | underpower |
| 69 | 1 | random-205 | new_topology | 509512bc7994 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 69 | 2 | random-206 | new_topology | cbab30124cb8 | screen_failed | S2 -312 % S4 -982 % S6 -457 % | - | - | - | underpower |
| 69 | 3 | random-207 | new_topology | 0b3667c0da82 | screen_failed | S2 -6550693 % S4 -21193419 % S6 -9633375 % | - | - | - | underpower |
| 70 | 1 | random-208 | new_topology | 412e22c3bab3 | screen_failed | S2 -4073400 % S4 -13178646 % S6 -6274891 % | - | - | - | underpower |
| 70 | 2 | random-209 | new_topology | 79cd7e893d10 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 70 | 3 | random-210 | new_topology | 9fca5255815a | screen_failed | S2 -209 % S4 -676 % S6 -717 % | - | - | - | underpower |
| 71 | 1 | random-211 | new_topology | 72eef8fc65f7 | screen_failed | S2 -190 % S4 -614 % S6 -279 % | - | - | - | underpower |
| 71 | 2 | random-212 | new_topology | 59128ed68802 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 71 | 3 | random-213 | new_topology | 8b08042d7ca9 | screen_failed | S2 -3649 % S4 -11806 % S6 -5516 % | - | - | - | underpower |
| 72 | 1 | random-214 | new_topology | 4915eed67cfd | screen_failed | S2 -199 % S4 -644 % S6 -293 % | - | - | - | underpower |
| 72 | 2 | random-215 | new_topology | 9b76f2ca641a | screen_failed | S2 -190 % S4 -613 % S6 -280 % | - | - | - | underpower |
| 72 | 3 | random-216 | new_topology | 2c2d0614b7af | screen_failed | S2 -6247861 % S4 -20213779 % S6 -9188081 % | - | - | - | underpower |
| 73 | 1 | random-217 | new_topology | 332bbb06d900 | screen_failed | S2 -6174750 % S4 -19977131 % S6 -9080523 % | - | - | - | underpower |
| 73 | 2 | random-218 | new_topology | 36b2255b61b7 | screen_failed | S2 -11361 % S4 -36757 % S6 -16712 % | - | - | - | underpower |
| 73 | 3 | random-219 | new_topology | 3cf8556bb0c5 | screen_failed | S2 -3441 % S4 -11132 % S6 -5210 % | - | - | - | underpower |
| 74 | 1 | random-220 | new_topology | 56fbade554fc | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 74 | 2 | random-221 | new_topology | fafbf4e509f6 | screen_failed | S2 -48967 % S4 -158408 % S6 -73289 % | - | - | - | underpower |
| 74 | 3 | random-222 | new_topology | f555d831c354 | screen_failed | S2 -3554 % S4 -11500 % S6 -5249 % | - | - | - | underpower |
| 75 | 1 | random-223 | new_topology | 3e53040f9539 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 75 | 2 | random-224 | new_topology | 44092f23f54e | screen_failed | S2 -194 % S4 -655 % S6 -290 % | - | - | - | underpower |
| 75 | 3 | random-225 | new_topology | c41923b423af | screen_failed | S2 -6383410 % S4 -20652209 % S6 -9387368 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | random-055 | 48 | -3.85 | -2.10 | c0035 | 0/6 |

51 designs evaluated on the search conditions, 2 distinct structures (excluding the reference).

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
| wall time | 2727 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18123 s |
| simulation wall time | 2726 s |
| screening simulations | 2703 |
| screening wall time | 1539 s |
| value sizing wall time | 989 s |
| designs proposed / invalid / duplicate | 225 / 0 / 0 |
| structures / passed the screen | 225 / 2 |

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
