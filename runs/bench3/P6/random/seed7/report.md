# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/random/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | random-001 | new_topology | 8462338318ec | screen_failed | S2 -256233 % S4 -1199390 % S6 -555660 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -4 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 8d85f3765471 | screen_failed | S2 -213 % S4 -995 % S6 -454 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 214de4049344 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | b339a502c4a1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -8634 % S4 -40413 % S6 -18864 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 03c46253b9ce | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -273909 % S4 -1282125 % S6 -593908 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -457073 % S4 -2139493 % S6 -972497 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 786ba8af261f | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 420a6bef848a | screen_failed | S2 -204442 % S4 -956945 % S6 -465406 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 327528228efe | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | fd784cd1bd09 | screen_failed | S2 -43 % S4 -188 % S6 -91 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c2698bdbe57f | screen_failed | S2 -385647 % S4 -1805155 % S6 -836841 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d5872bd82f78 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 3cbc93c2488d | screen_failed | S2 -422437 % S4 -1977367 % S6 -898803 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | caf87abe6073 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 40dc8e470cac | screen_failed | S2 -316868 % S4 -1483214 % S6 -693542 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | b27b966f6423 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d6b4df96882c | screen_failed | S2 -1018 % S4 -4763 % S6 -2165 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 6f3bdc0f3a12 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 51b4f4a52814 | screen_failed | S2 -425910 % S4 -1993619 % S6 -906191 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 8a80de6b8f89 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 558afad1871a | screen_failed | S2 -657 % S4 -3077 % S6 -1400 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b821393dd52f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6b04f95f26ed | screen_failed | S2 -453357 % S4 -2122098 % S6 -964590 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 9371d65e9743 | screen_failed | S2 -436165 % S4 -2041625 % S6 -928011 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 2a1a18db5676 | screen_failed | S2 -1537 % S4 -7196 % S6 -3273 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e58fa7c9b3ec | screen_failed | S2 -207149 % S4 -969632 % S6 -480686 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | fdbc8f48a7fd | screen_failed | S2 -207 % S4 -975 % S6 -498 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 3a793a389e2e | screen_failed | S2 -120 % S4 -562 % S6 -289 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 72d21c545fb4 | screen_failed | S2 -430868 % S4 -2016781 % S6 -916778 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 85d89953be01 | screen_failed | S2 -556 % S4 -2600 % S6 -1248 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 606bbee3eb13 | screen_failed | S2 -460533 % S4 -2155688 % S6 -979858 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | ba29d54b71d3 | screen_failed | S2 -12 % S4 -56 % S6 -25 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 1ab8de7f4a3b | screen_failed | S2 -432494 % S4 -2024453 % S6 -920201 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 81bf9d03bacd | screen_failed | S2 -4 % S4 -19 % S6 -11 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 75118b4f8f2c | evaluated | S2 191 % S4 543 % S6 369 % | c0001 | 0/6 | -4.64 | pinned |
| 14 | 1 | random-040 | new_topology | 35b982378b59 | screen_failed | S2 -398 % S4 -1863 % S6 -848 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 23115ed9fc01 | screen_failed | S2 -10 % S4 -48 % S6 -21 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 9f4da5bb8db5 | screen_failed | S2 -463305 % S4 -2168662 % S6 -985756 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 309b155f37af | screen_failed | S2 -298098 % S4 -1395353 % S6 -652545 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | d4581946e67f | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6956499b9d5a | evaluated | S2 178 % S4 280 % S6 323 % | c0002 | 0/6 | 7.59 | underpower / ripple |
| 16 | 1 | random-046 | new_topology | fd88ea5894e0 | screen_failed | S2 -23 % S4 -106 % S6 -49 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 713baea6a98a | screen_failed | S2 -10 % S4 -45 % S6 -22 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 3b2524aa77cd | screen_failed | S2 -1641 % S4 -7768 % S6 -3482 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb2f10fdee64 | screen_failed | S2 -457863 % S4 -2143186 % S6 -974176 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 2c64a2e74118 | screen_failed | S2 -29 % S4 -243 % S6 -57 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | ccb55099ec05 | screen_failed | S2 -12 % S4 -62 % S6 -27 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 083ae34f9b5e | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 0980be4d4eaf | screen_failed | S2 -0 % S4 -2 % S6 -9 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | f620a0743c07 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6455cb1ce49e | evaluated | S2 272 % S4 786 % S6 552 % | c0035 | 0/6 | 1.63 | overvoltage / ripple |
| 19 | 2 | random-056 | new_topology | 473c590be589 | screen_failed | S2 -239112 % S4 -1119249 % S6 -519139 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 4d9a95222fd3 | screen_failed | S2 -279968 % S4 -1310489 % S6 -607018 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | ca724e3f8af3 | screen_failed | S2 -428 % S4 -1935 % S6 -922 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 2a3c90d38ae5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 0c4229ec63f1 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 454042669f4e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | af0ccefc4a16 | screen_failed | S2 -57158 % S4 -267545 % S6 -125451 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 705fc539de57 | screen_failed | S2 -441760 % S4 -2067814 % S6 -939914 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 81f022eeb5ee | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4f6ef075cea6 | screen_failed | S2 -269206 % S4 -1260111 % S6 -609381 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 0d77ebaf7e4d | screen_failed | S2 -10 % S4 -47 % S6 -21 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 35f6f3984cba | screen_failed | S2 5 % S4 10 % S6 -18 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 269a28b1c535 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | e6e1f1d8eabf | screen_failed | S2 -414437 % S4 -1939914 % S6 -885842 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | c52fc81d248d | screen_failed | S2 -391224 % S4 -1831261 % S6 -848903 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 3e96bb9381cd | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 80b084472d5d | screen_failed | S2 -154405 % S4 -722745 % S6 -335377 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | a3bae5fe660e | screen_failed | S2 -1607 % S4 -7521 % S6 -3418 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | a8069b9637e2 | screen_failed | S2 -132281 % S4 -619186 % S6 -304606 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e12bd2c068fa | screen_failed | S2 -20753 % S4 -97141 % S6 -45230 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 77cc1371d354 | screen_failed | S2 -443574 % S4 -2076302 % S6 -943774 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 0112063cf10a | screen_failed | S2 -378042 % S4 -1769552 % S6 -814154 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | eccf8213dd67 | screen_failed | S2 -269128 % S4 -1259747 % S6 -609203 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 6b9685419210 | screen_failed | S2 -454838 % S4 -2129028 % S6 -967740 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | c2a62cfb66a9 | screen_failed | S2 -10362 % S4 -48502 % S6 -22046 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | c9b86e668ddd | screen_failed | S2 -11 % S4 -53 % S6 -81 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 3a0b9a585a15 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | decd3956f460 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 7fe0dc423e78 | screen_failed | S2 -51 % S4 -238 % S6 -109 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 92e9ae723098 | screen_failed | S2 -445578 % S4 -2085686 % S6 -948039 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1ef9713c15eb | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 52697064ce34 | screen_failed | S2 -329786 % S4 -1543681 % S6 -701673 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 2e6f340fff82 | screen_failed | S2 -100 % S4 -470 % S6 -214 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7828e66397ba | screen_failed | S2 -459442 % S4 -2150579 % S6 -977539 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 839dcd451807 | screen_failed |  | - | - | - | sim_failed |
| 31 | 1 | random-091 | new_topology | 2a1c31ca9a0f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 2a0d488873a1 | screen_failed | S2 -549 % S4 -2335 % S6 -1151 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 6954a481805f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 044f9a1fda5a | screen_failed | S2 -312780 % S4 -1464075 % S6 -665489 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 44577562670d | screen_failed | S2 -416 % S4 -1392 % S6 -871 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | bd99d5c69bc7 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d70ab0141f62 | screen_failed | S2 -51941 % S4 -243128 % S6 -114069 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | d6871ff6a58d | screen_failed | S2 -453000 % S4 -2120427 % S6 -963831 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | b22891ae7744 | screen_failed | S2 -311195 % S4 -1456659 % S6 -662118 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | e8cfef1e6b59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | d73c4f587b67 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 6c8fa1a4e6ea | screen_failed | S2 -29076 % S4 -136099 % S6 -63176 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | d44b6115c806 | screen_failed | S2 -460094 % S4 -2153632 % S6 -978923 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 07dc9e0db2fe | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 90fa7e5dd201 | screen_failed | S2 -32471 % S4 -151994 % S6 -70610 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 65f93ac4e825 | screen_failed | S2 -103075 % S4 -482477 % S6 -226105 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | caa130e95fdc | screen_failed | S2 -1084 % S4 -5057 % S6 -4170 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a06e5bce6479 | screen_failed | S2 -72 % S4 -335 % S6 -152 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 61d96e6044d5 | screen_failed | S2 -459532 % S4 -2150999 % S6 -977727 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 43b5c6761516 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 35b145eca79c | screen_failed | S2 -417947 % S4 -1956347 % S6 -890784 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | bf392b8c5c69 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d73cb78c5d7 | screen_failed | S2 -410416 % S4 -1921036 % S6 -873219 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | bed68678f3e8 | screen_failed | S2 -224493 % S4 -1050819 % S6 -505077 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 2d43cd9dc638 | screen_failed | S2 -280334 % S4 -1312204 % S6 -607812 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 9a316564430a | screen_failed | S2 -18628 % S4 -87739 % S6 -40544 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 61ad9d084263 | screen_failed | S2 -306982 % S4 -1436936 % S6 -666297 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 3609868f6755 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 83bd55191e81 | screen_failed | S2 -594 % S4 -2782 % S6 -1291 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | ebd27c1911f0 | screen_failed | S2 -3467 % S4 -16227 % S6 -7378 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d4506156255e | screen_failed | S2 -29 % S4 -134 % S6 -90 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | b92ea4bd50a5 | screen_failed | S2 -320883 % S4 -1502007 % S6 -696950 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 91679ffd6681 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1b150d7f4a78 | screen_failed | S2 -460277 % S4 -2154489 % S6 -979313 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f10062c6f55 | screen_failed | S2 -295649 % S4 -1383887 % S6 -647190 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cfa49f1401f5 | screen_failed | S2 -93883 % S4 -439445 % S6 -225010 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e4f27fff6153 | screen_failed | S2 -3727 % S4 -17446 % S6 -7931 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 3151491cfedb | screen_failed | S2 -429057 % S4 -2008352 % S6 -912888 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | bedbaf50c3ee | screen_failed | S2 -3 % S4 -16 % S6 -38 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 66f1d31acdc2 | screen_failed | S2 -11 % S4 -50 % S6 -52 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | f4c1df6cddcd | screen_failed | S2 -303435 % S4 -1420332 % S6 -645608 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | c9d5af31f6d4 | screen_failed | S2 -453271 % S4 -2121694 % S6 -964406 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 4b185646fc59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2363d45a3ed8 | screen_failed | S2 -167 % S4 -538 % S6 -380 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e482e4928c2c | screen_failed | S2 -8426 % S4 -39434 % S6 -17926 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 5b26158bf95c | screen_failed | S2 -222294 % S4 -1040521 % S6 -486878 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3bba7011633e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | f3466d82be27 | screen_failed | S2 -6142 % S4 -28746 % S6 -13098 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b84154e8c6ae | screen_failed | S2 -23 % S4 -102 % S6 -83 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 97c57d5c9334 | screen_failed | S2 -341286 % S4 -1597501 % S6 -739753 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 8c610ce4555d | screen_failed | S2 -155469 % S4 -727729 % S6 -359837 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 06b4fdff03be | screen_failed | S2 -408889 % S4 -1913950 % S6 -869977 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | fc8230818e68 | screen_failed | S2 -430181 % S4 -2013615 % S6 -916648 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | a9f4b3154d3c | screen_failed | S2 -460466 % S4 -2155373 % S6 -979715 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | d263b72ffd7d | screen_failed | S2 -57226 % S4 -267873 % S6 -121772 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 746e5615a9a2 | screen_failed | S2 -436725 % S4 -2044244 % S6 -929202 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | df27b7366a5e | screen_failed | S2 -113515 % S4 -531349 % S6 -286102 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 4af7b5ca79c2 | screen_failed | S2 -10 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | e920eb51e63c | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 13dc4457efdc | screen_failed | S2 -446166 % S4 -2088447 % S6 -949289 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 1ed1a27044b3 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 9d1cfd359878 | screen_failed | S2 -272963 % S4 -1277700 % S6 -591863 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | da7d7cad75fe | screen_failed | S2 -313703 % S4 -1468396 % S6 -686321 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | c5771c9a4808 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 78601a12303c | screen_failed | S2 -4674 % S4 -21879 % S6 -9946 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 181710ca94f5 | screen_failed | S2 -295280 % S4 -1382160 % S6 -641554 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 63ca768a45d6 | screen_failed | S2 -20748 % S4 -97117 % S6 -44173 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 43a18cd3a809 | screen_failed | S2 -271279 % S4 -1269818 % S6 -613287 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 3b88ae109ce6 | screen_failed | S2 -448560 % S4 -2099644 % S6 -954384 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | a9acb8450b90 | screen_failed | S2 -401629 % S4 -1879964 % S6 -854532 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 08cab94f404d | screen_failed | S2 -270221 % S4 -1264864 % S6 -591405 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 2c2257f2df48 | screen_failed | S2 -551 % S4 -2347 % S6 -1388 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 408fde53be79 | screen_failed | S2 49 % S4 -44 % S6 45 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | ae83971cc63b | screen_failed | S2 -5530 % S4 -25884 % S6 -11766 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | a3c85bc4e8e8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 89b6cb4bef56 | screen_failed | S2 -22 % S4 -41 % S6 -365 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | ab2557bc0d3a | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cb7254aa4e74 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 5a22d581c2c2 | screen_failed | S2 -216 % S4 -583 % S6 -426 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 66d6b47a6e6a | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 8f26054a6b21 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 28c7e6a3c2af | screen_failed | S2 -91 % S4 -425 % S6 -193 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 3109b3c6c137 | screen_failed | S2 -179 % S4 -837 % S6 -381 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | fe17b20f9192 | screen_failed | S2 -385028 % S4 -1802260 % S6 -835421 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 652177949b4d | screen_failed | S2 -319896 % S4 -1497385 % S6 -700159 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 6a3d9f5266e1 | screen_failed | S2 -104 % S4 -485 % S6 -220 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 88c73cc6bab5 | screen_failed | S2 -332943 % S4 -1558458 % S6 -741556 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 38b565ecad96 | screen_failed | S2 -19266 % S4 -90183 % S6 -40992 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 49e85b241062 | screen_failed | S2 -314467 % S4 -1471974 % S6 -688297 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 7f40c7d98148 | screen_failed | S2 -5 % S4 -38 % S6 -12 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 02cca8618ec2 | screen_failed | S2 -452325 % S4 -2117265 % S6 -962393 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | e1bf9400a798 | screen_failed | S2 -338192 % S4 -1583027 % S6 -736725 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | ea56ddfcc130 | screen_failed | S2 -457692 % S4 -2142388 % S6 -973813 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | efc1b924543c | screen_failed | S2 -261019 % S4 -1221791 % S6 -555360 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 9775fbf73900 | screen_failed | S2 -1459 % S4 -6828 % S6 -3104 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 7eefd1e703b7 | screen_failed | S2 -280492 % S4 -1312939 % S6 -608150 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 23bc35376b8e | screen_failed | S2 -29 % S4 -137 % S6 -63 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 8860fefd181a | screen_failed | S2 -73373 % S4 -343450 % S6 -156113 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | e94188a44e88 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | f1ec1d8aa774 | screen_failed | S2 -156365 % S4 -731922 % S6 -387827 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 8b299f5e8f17 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | cec02c8c1a5a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 25db2e5a7431 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | d94b33bd2803 | screen_failed | S2 -460523 % S4 -2155639 % S6 -979836 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | b85c2f311423 | screen_failed | S2 -340871 % S4 -1595655 % S6 -725263 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 56dc9a36c854 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 694a9b42c595 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 5f3ac42c3452 | screen_failed | S2 -310 % S4 -1426 % S6 -665 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | c14d32148cd2 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 0913cf7a1e19 | screen_failed | S2 -860 % S4 -4028 % S6 -1831 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | random-045 | 48 | 7.59 | 7.59 | c0011 | 0/6 |
| c0035 | random-055 | 48 | 1.63 | 6.86 | c0085 | 0/6 |

100 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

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
| S1 | 12 % |
| S2 | 12 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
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
| wall time | 2544 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 17446 s |
| simulation wall time | 2542 s |
| screening simulations | 2403 |
| screening wall time | 1587 s |
| value sizing wall time | 725 s |
| designs proposed / invalid / duplicate | 200 / 0 / 0 |
| structures / passed the screen | 200 / 3 |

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
