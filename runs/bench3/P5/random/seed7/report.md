# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/random/seed7`. Stop reason: **sim_budget**. Selected design: **c0027** (random-045).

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
| 1 | 1 | random-001 | new_topology | 8462338318ec | screen_failed | S2 -65253 % S4 -435017 % S6 -148625 % | - | - | - | underpower |
| 1 | 2 | random-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 1 | 3 | random-003 | new_topology | 8d85f3765471 | screen_failed | S2 -83 % S4 -550 % S6 -182 % | - | - | - | underpower |
| 2 | 1 | random-004 | new_topology | 214de4049344 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 2 | 2 | random-005 | new_topology | b339a502c4a1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 3 | random-006 | new_topology | bb5f2c1277c5 | screen_failed | S2 -2655 % S4 -17698 % S6 -6070 % | - | - | - | underpower |
| 3 | 1 | random-007 | new_topology | 26bea3e0b612 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 3 | 2 | random-008 | new_topology | 03c46253b9ce | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 3 | random-009 | new_topology | 1b5a96f02230 | screen_failed | S2 -69676 % S4 -464506 % S6 -158671 % | - | - | - | underpower |
| 4 | 1 | random-010 | new_topology | 1e12d7c8d863 | screen_failed | S2 -145875 % S4 -972497 % S6 -320924 % | - | - | - | underpower |
| 4 | 2 | random-011 | new_topology | 786ba8af261f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 3 | random-012 | new_topology | 420a6bef848a | screen_failed | S2 -51810 % S4 -345307 % S6 -125460 % | - | - | - | underpower |
| 5 | 1 | random-013 | new_topology | 327528228efe | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 5 | 2 | random-014 | new_topology | fd784cd1bd09 | screen_failed | S2 -20 % S4 -128 % S6 -44 % | - | - | - | underpower |
| 5 | 3 | random-015 | new_topology | c2698bdbe57f | screen_failed | S2 -116097 % S4 -773977 % S6 -263035 % | - | - | - | underpower |
| 6 | 1 | random-016 | new_topology | d5872bd82f78 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | random-017 | new_topology | 3cbc93c2488d | screen_failed | S2 -125652 % S4 -837678 % S6 -276434 % | - | - | - | underpower |
| 6 | 3 | random-018 | new_topology | caf87abe6073 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 1 | random-019 | new_topology | 40dc8e470cac | screen_failed | S2 -87198 % S4 -581321 % S6 -200956 % | - | - | - | underpower |
| 7 | 2 | random-020 | new_topology | b27b966f6423 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | random-021 | new_topology | d6b4df96882c | screen_failed | S2 -326 % S4 -2173 % S6 -717 % | - | - | - | underpower |
| 8 | 1 | random-022 | new_topology | 6f3bdc0f3a12 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 8 | 2 | random-023 | new_topology | 51b4f4a52814 | screen_failed | S2 -135929 % S4 -906191 % S6 -299043 % | - | - | - | underpower |
| 8 | 3 | random-024 | new_topology | 8a80de6b8f89 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | random-025 | new_topology | 558afad1871a | screen_failed | S2 -223 % S4 -1486 % S6 -491 % | - | - | - | underpower |
| 9 | 2 | random-026 | new_topology | b821393dd52f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | random-027 | new_topology | 6b04f95f26ed | screen_failed | S2 -144688 % S4 -964590 % S6 -318315 % | - | - | - | underpower |
| 10 | 1 | random-028 | new_topology | 9371d65e9743 | screen_failed | S2 -139202 % S4 -928012 % S6 -306244 % | - | - | - | underpower |
| 10 | 2 | random-029 | new_topology | 2a1a18db5676 | screen_failed | S2 -703 % S4 -4687 % S6 -1546 % | - | - | - | underpower |
| 10 | 3 | random-030 | new_topology | e58fa7c9b3ec | screen_failed | S2 -40319 % S4 -268792 % S6 -106706 % | - | - | - | underpower |
| 11 | 1 | random-031 | new_topology | fdbc8f48a7fd | screen_failed | S2 -67 % S4 -448 % S6 -163 % | - | - | - | underpower |
| 11 | 2 | random-032 | new_topology | 3a793a389e2e | screen_failed | S2 -45 % S4 -303 % S6 -116 % | - | - | - | underpower |
| 11 | 3 | random-033 | new_topology | 72d21c545fb4 | screen_failed | S2 -137512 % S4 -916720 % S6 -302531 % | - | - | - | underpower |
| 12 | 1 | random-034 | new_topology | 85d89953be01 | screen_failed | S2 -144 % S4 -960 % S6 -350 % | - | - | - | underpower |
| 12 | 2 | random-035 | new_topology | 606bbee3eb13 | screen_failed | S2 -146979 % S4 -979858 % S6 -323353 % | - | - | - | underpower |
| 12 | 3 | random-036 | new_topology | ba29d54b71d3 | screen_failed | S2 -5 % S4 -37 % S6 -12 % | - | - | - | underpower |
| 13 | 1 | random-037 | new_topology | 1ab8de7f4a3b | screen_failed | S2 -138030 % S4 -920206 % S6 -303666 % | - | - | - | underpower |
| 13 | 2 | random-038 | new_topology | 81bf9d03bacd | screen_failed | S2 -1 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 13 | 3 | random-039 | new_topology | 75118b4f8f2c | evaluated | S2 76 % S4 265 % S6 154 % | c0001 | 0/6 | -11.47 | pinned / underpower |
| 14 | 1 | random-040 | new_topology | 35b982378b59 | screen_failed | S2 -156 % S4 -1038 % S6 -343 % | - | - | - | underpower |
| 14 | 2 | random-041 | new_topology | 23115ed9fc01 | screen_failed | S2 -5 % S4 -31 % S6 -10 % | - | - | - | underpower |
| 14 | 3 | random-042 | new_topology | 9f4da5bb8db5 | screen_failed | S2 -147865 % S4 -985764 % S6 -325302 % | - | - | - | underpower |
| 15 | 1 | random-043 | new_topology | 309b155f37af | screen_failed | S2 -82083 % S4 -547217 % S6 -189203 % | - | - | - | underpower |
| 15 | 2 | random-044 | new_topology | d4581946e67f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 15 | 3 | random-045 | new_topology | 6956499b9d5a | evaluated | S2 77 % S4 160 % S6 152 % | c0002 | 0/6 | 10.44 | underpower / ripple |
| 16 | 1 | random-046 | new_topology | fd88ea5894e0 | screen_failed | S2 -8 % S4 -53 % S6 -18 % | - | - | - | underpower |
| 16 | 2 | random-047 | new_topology | 713baea6a98a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 3 | random-048 | new_topology | 3b2524aa77cd | screen_failed | S2 -500 % S4 -3492 % S6 -1085 % | - | - | - | underpower |
| 17 | 1 | random-049 | new_topology | fb2f10fdee64 | screen_failed | S2 -146126 % S4 -974176 % S6 -321478 % | - | - | - | underpower |
| 17 | 2 | random-050 | new_topology | 2c64a2e74118 | screen_failed | S2 7 % S4 -110 % S6 17 % | - | - | - | underpower |
| 17 | 3 | random-051 | new_topology | ccb55099ec05 | screen_failed | S2 -5 % S4 -39 % S6 -12 % | - | - | - | underpower |
| 18 | 1 | random-052 | new_topology | 083ae34f9b5e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 18 | 2 | random-053 | new_topology | 0980be4d4eaf | screen_failed | S2 -0 % S4 -1 % S6 -4 % | - | - | - | underpower |
| 18 | 3 | random-054 | new_topology | f620a0743c07 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 1 | random-055 | new_topology | 6455cb1ce49e | evaluated | S2 105 % S4 377 % S6 223 % | c0035 | 0/6 | 6.69 | underpower / overvoltage / ripple |
| 19 | 2 | random-056 | new_topology | 473c590be589 | screen_failed | S2 -72189 % S4 -481262 % S6 -163670 % | - | - | - | underpower |
| 19 | 3 | random-057 | new_topology | 4d9a95222fd3 | screen_failed | S2 -71188 % S4 -474584 % S6 -162102 % | - | - | - | underpower |
| 20 | 1 | random-058 | new_topology | ca724e3f8af3 | screen_failed | S2 -133 % S4 -826 % S6 -297 % | - | - | - | underpower |
| 20 | 2 | random-059 | new_topology | 2a3c90d38ae5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | random-060 | new_topology | 0c4229ec63f1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 1 | random-061 | new_topology | 454042669f4e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | random-062 | new_topology | af0ccefc4a16 | screen_failed | S2 -15835 % S4 -105562 % S6 -36602 % | - | - | - | underpower |
| 21 | 3 | random-063 | new_topology | 705fc539de57 | screen_failed | S2 -140987 % S4 -939917 % S6 -310173 % | - | - | - | underpower |
| 22 | 1 | random-064 | new_topology | 81f022eeb5ee | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 2 | random-065 | new_topology | 4f6ef075cea6 | screen_failed | S2 -65473 % S4 -436514 % S6 -160954 % | - | - | - | underpower |
| 22 | 3 | random-066 | new_topology | 0d77ebaf7e4d | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 23 | 1 | random-067 | new_topology | 35f6f3984cba | screen_failed | S2 2 % S4 4 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | random-068 | new_topology | 269a28b1c535 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | random-069 | new_topology | e6e1f1d8eabf | screen_failed | S2 -131699 % S4 -877992 % S6 -290665 % | - | - | - | underpower |
| 24 | 1 | random-070 | new_topology | c52fc81d248d | screen_failed | S2 -117774 % S4 -785157 % S6 -266821 % | - | - | - | underpower |
| 24 | 2 | random-071 | new_topology | 3e96bb9381cd | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 24 | 3 | random-072 | new_topology | 80b084472d5d | screen_failed | S2 -46729 % S4 -311528 % S6 -106005 % | - | - | - | underpower |
| 25 | 1 | random-073 | new_topology | a3bae5fe660e | screen_failed | S2 -854 % S4 -5692 % S6 -1878 % | - | - | - | underpower |
| 25 | 2 | random-074 | new_topology | a8069b9637e2 | screen_failed | S2 -16375 % S4 -109165 % S6 -45002 % | - | - | - | underpower |
| 25 | 3 | random-075 | new_topology | e12bd2c068fa | screen_failed | S2 -5502 % S4 -36680 % S6 -12615 % | - | - | - | underpower |
| 26 | 1 | random-076 | new_topology | 77cc1371d354 | screen_failed | S2 -141566 % S4 -943774 % S6 -311445 % | - | - | - | underpower |
| 26 | 2 | random-077 | new_topology | 0112063cf10a | screen_failed | S2 -117200 % S4 -781332 % S6 -262250 % | - | - | - | underpower |
| 26 | 3 | random-078 | new_topology | eccf8213dd67 | screen_failed | S2 -65446 % S4 -436305 % S6 -160901 % | - | - | - | underpower |
| 27 | 1 | random-079 | new_topology | 6b9685419210 | screen_failed | S2 -145161 % S4 -967740 % S6 -319354 % | - | - | - | underpower |
| 27 | 2 | random-080 | new_topology | c2a62cfb66a9 | screen_failed | S2 -4229 % S4 -28198 % S6 -9305 % | - | - | - | underpower |
| 27 | 3 | random-081 | new_topology | c9b86e668ddd | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 28 | 1 | random-082 | new_topology | 3a0b9a585a15 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 28 | 2 | random-083 | new_topology | decd3956f460 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | random-084 | new_topology | 7fe0dc423e78 | screen_failed | S2 -26 % S4 -175 % S6 -58 % | - | - | - | underpower |
| 29 | 1 | random-085 | new_topology | 92e9ae723098 | screen_failed | S2 -142206 % S4 -948039 % S6 -312853 % | - | - | - | underpower |
| 29 | 2 | random-086 | new_topology | 1ef9713c15eb | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 29 | 3 | random-087 | new_topology | 52697064ce34 | screen_failed | S2 -105251 % S4 -701675 % S6 -231553 % | - | - | - | underpower |
| 30 | 1 | random-088 | new_topology | 2e6f340fff82 | screen_failed | S2 -52 % S4 -350 % S6 -116 % | - | - | - | underpower |
| 30 | 2 | random-089 | new_topology | 7828e66397ba | screen_failed | S2 -146630 % S4 -977536 % S6 -322588 % | - | - | - | underpower |
| 30 | 3 | random-090 | new_topology | 839dcd451807 | screen_failed |  | - | - | - | sim_failed |
| 31 | 1 | random-091 | new_topology | 2a1c31ca9a0f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 2 | random-092 | new_topology | 2a0d488873a1 | screen_failed | S2 -268 % S4 -1581 % S6 -588 % | - | - | - | underpower |
| 31 | 3 | random-093 | new_topology | 6954a481805f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | random-094 | new_topology | 044f9a1fda5a | screen_failed | S2 -99824 % S4 -665491 % S6 -219612 % | - | - | - | underpower |
| 32 | 2 | random-095 | new_topology | 44577562670d | screen_failed | S2 -133 % S4 -537 % S6 -281 % | - | - | - | underpower |
| 32 | 3 | random-096 | new_topology | bd99d5c69bc7 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 33 | 1 | random-097 | new_topology | d70ab0141f62 | screen_failed | S2 -14657 % S4 -97716 % S6 -33912 % | - | - | - | underpower |
| 33 | 2 | random-098 | new_topology | d6871ff6a58d | screen_failed | S2 -144575 % S4 -963831 % S6 -318064 % | - | - | - | underpower |
| 33 | 3 | random-099 | new_topology | b22891ae7744 | screen_failed | S2 -99318 % S4 -662121 % S6 -218500 % | - | - | - | underpower |
| 34 | 1 | random-100 | new_topology | e8cfef1e6b59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | random-101 | new_topology | d73c4f587b67 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | random-102 | new_topology | 6c8fa1a4e6ea | screen_failed | S2 -8666 % S4 -57776 % S6 -19686 % | - | - | - | underpower |
| 35 | 1 | random-103 | new_topology | d44b6115c806 | screen_failed | S2 -146839 % S4 -978924 % S6 -323045 % | - | - | - | underpower |
| 35 | 2 | random-104 | new_topology | 07dc9e0db2fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | random-105 | new_topology | 90fa7e5dd201 | screen_failed | S2 -9257 % S4 -61713 % S6 -21097 % | - | - | - | underpower |
| 36 | 1 | random-106 | new_topology | 65f93ac4e825 | screen_failed | S2 -28817 % S4 -192116 % S6 -66588 % | - | - | - | underpower |
| 36 | 2 | random-107 | new_topology | caa130e95fdc | screen_failed | S2 -127 % S4 -844 % S6 -593 % | - | - | - | underpower |
| 36 | 3 | random-108 | new_topology | a06e5bce6479 | screen_failed | S2 -23 % S4 -152 % S6 -50 % | - | - | - | underpower |
| 37 | 1 | random-109 | new_topology | 61d96e6044d5 | screen_failed | S2 -146659 % S4 -977727 % S6 -322650 % | - | - | - | underpower |
| 37 | 2 | random-110 | new_topology | 43b5c6761516 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 37 | 3 | random-111 | new_topology | 35b145eca79c | screen_failed | S2 -133228 % S4 -888189 % S6 -293443 % | - | - | - | underpower |
| 38 | 1 | random-112 | new_topology | bf392b8c5c69 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 2 | random-113 | new_topology | 0d73cb78c5d7 | screen_failed | S2 -130985 % S4 -873189 % S6 -288163 % | - | - | - | underpower |
| 38 | 3 | random-114 | new_topology | bed68678f3e8 | screen_failed | S2 -48322 % S4 -322148 % S6 -119026 % | - | - | - | underpower |
| 39 | 1 | random-115 | new_topology | 2d43cd9dc638 | screen_failed | S2 -71279 % S4 -475195 % S6 -162311 % | - | - | - | underpower |
| 39 | 2 | random-116 | new_topology | 9a316564430a | screen_failed | S2 -7035 % S4 -47240 % S6 -15958 % | - | - | - | underpower |
| 39 | 3 | random-117 | new_topology | 61ad9d084263 | screen_failed | S2 -92539 % S4 -616926 % S6 -209729 % | - | - | - | underpower |
| 40 | 1 | random-118 | new_topology | 3609868f6755 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 40 | 2 | random-119 | new_topology | 83bd55191e81 | screen_failed | S2 -252 % S4 -1682 % S6 -576 % | - | - | - | underpower |
| 40 | 3 | random-120 | new_topology | ebd27c1911f0 | screen_failed | S2 -1843 % S4 -12288 % S6 -4056 % | - | - | - | underpower |
| 41 | 1 | random-121 | new_topology | d4506156255e | screen_failed | S2 -9 % S4 -60 % S6 -33 % | - | - | - | underpower |
| 41 | 2 | random-122 | new_topology | b92ea4bd50a5 | screen_failed | S2 -97092 % S4 -647277 % S6 -220239 % | - | - | - | underpower |
| 41 | 3 | random-123 | new_topology | 91679ffd6681 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | random-124 | new_topology | 1b150d7f4a78 | screen_failed | S2 -146897 % S4 -979313 % S6 -323173 % | - | - | - | underpower |
| 42 | 2 | random-125 | new_topology | 2f10062c6f55 | screen_failed | S2 -81420 % S4 -542799 % S6 -187677 % | - | - | - | underpower |
| 42 | 3 | random-126 | new_topology | cfa49f1401f5 | screen_failed | S2 -22882 % S4 -152548 % S6 -56256 % | - | - | - | underpower |
| 43 | 1 | random-127 | new_topology | e4f27fff6153 | screen_failed | S2 -1193 % S4 -7953 % S6 -2625 % | - | - | - | underpower |
| 43 | 2 | random-128 | new_topology | 3151491cfedb | screen_failed | S2 -136933 % S4 -912889 % S6 -301253 % | - | - | - | underpower |
| 43 | 3 | random-129 | new_topology | bedbaf50c3ee | screen_failed | S2 -1 % S4 -8 % S6 -17 % | - | - | - | underpower |
| 44 | 1 | random-130 | new_topology | 66f1d31acdc2 | screen_failed | S2 -5 % S4 -31 % S6 -24 % | - | - | - | underpower |
| 44 | 2 | random-131 | new_topology | f4c1df6cddcd | screen_failed | S2 -96841 % S4 -645606 % S6 -213051 % | - | - | - | underpower |
| 44 | 3 | random-132 | new_topology | c9d5af31f6d4 | screen_failed | S2 -144661 % S4 -964406 % S6 -318254 % | - | - | - | underpower |
| 45 | 1 | random-133 | new_topology | 4b185646fc59 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 45 | 2 | random-134 | new_topology | 2363d45a3ed8 | screen_failed | S2 -52 % S4 -151 % S6 -108 % | - | - | - | underpower |
| 45 | 3 | random-135 | new_topology | e482e4928c2c | screen_failed | S2 -4480 % S4 -29862 % S6 -9856 % | - | - | - | underpower |
| 46 | 1 | random-136 | new_topology | 5b26158bf95c | screen_failed | S2 -61474 % S4 -409827 % S6 -141792 % | - | - | - | underpower |
| 46 | 2 | random-137 | new_topology | 3bba7011633e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 46 | 3 | random-138 | new_topology | f3466d82be27 | screen_failed | S2 -3151 % S4 -20998 % S6 -6947 % | - | - | - | underpower |
| 47 | 1 | random-139 | new_topology | b84154e8c6ae | screen_failed | S2 -9 % S4 -54 % S6 -33 % | - | - | - | underpower |
| 47 | 2 | random-140 | new_topology | 97c57d5c9334 | screen_failed | S2 -106353 % S4 -709018 % S6 -235251 % | - | - | - | underpower |
| 47 | 3 | random-141 | new_topology | 8c610ce4555d | screen_failed | S2 -23868 % S4 -159119 % S6 -65372 % | - | - | - | underpower |
| 48 | 1 | random-142 | new_topology | 06b4fdff03be | screen_failed | S2 -130497 % S4 -869977 % S6 -287092 % | - | - | - | underpower |
| 48 | 2 | random-143 | new_topology | fc8230818e68 | screen_failed | S2 -137260 % S4 -915068 % S6 -302089 % | - | - | - | underpower |
| 48 | 3 | random-144 | new_topology | a9f4b3154d3c | screen_failed | S2 -146957 % S4 -979715 % S6 -323306 % | - | - | - | underpower |
| 49 | 1 | random-145 | new_topology | d263b72ffd7d | screen_failed | S2 -18307 % S4 -122057 % S6 -40286 % | - | - | - | underpower |
| 49 | 2 | random-146 | new_topology | 746e5615a9a2 | screen_failed | S2 -139380 % S4 -929202 % S6 -306637 % | - | - | - | underpower |
| 49 | 3 | random-147 | new_topology | df27b7366a5e | screen_failed | S2 -9839 % S4 -65591 % S6 -37436 % | - | - | - | underpower |
| 50 | 1 | random-148 | new_topology | 4af7b5ca79c2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 2 | random-149 | new_topology | e920eb51e63c | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 50 | 3 | random-150 | new_topology | 13dc4457efdc | screen_failed | S2 -142394 % S4 -949295 % S6 -313266 % | - | - | - | underpower |
| 51 | 1 | random-151 | new_topology | 1ed1a27044b3 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 51 | 2 | random-152 | new_topology | 9d1cfd359878 | screen_failed | S2 -69437 % S4 -462914 % S6 -158129 % | - | - | - | underpower |
| 51 | 3 | random-153 | new_topology | da7d7cad75fe | screen_failed | S2 -86965 % S4 -579769 % S6 -200106 % | - | - | - | underpower |
| 52 | 1 | random-154 | new_topology | c5771c9a4808 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | random-155 | new_topology | 78601a12303c | screen_failed | S2 -2485 % S4 -16569 % S6 -5468 % | - | - | - | underpower |
| 52 | 3 | random-156 | new_topology | 181710ca94f5 | screen_failed | S2 -76375 % S4 -509164 % S6 -174406 % | - | - | - | underpower |
| 53 | 1 | random-157 | new_topology | 63ca768a45d6 | screen_failed | S2 -6623 % S4 -44152 % S6 -14583 % | - | - | - | underpower |
| 53 | 2 | random-158 | new_topology | 43a18cd3a809 | screen_failed | S2 -66901 % S4 -446004 % S6 -163588 % | - | - | - | underpower |
| 53 | 3 | random-159 | new_topology | 3b88ae109ce6 | screen_failed | S2 -143158 % S4 -954384 % S6 -314947 % | - | - | - | underpower |
| 54 | 1 | random-160 | new_topology | a9acb8450b90 | screen_failed | S2 -128201 % S4 -854672 % S6 -282043 % | - | - | - | underpower |
| 54 | 2 | random-161 | new_topology | 08cab94f404d | screen_failed | S2 -75081 % S4 -500543 % S6 -172886 % | - | - | - | underpower |
| 54 | 3 | random-162 | new_topology | 2c2257f2df48 | screen_failed | S2 -189 % S4 -1001 % S6 -488 % | - | - | - | underpower |
| 55 | 1 | random-163 | new_topology | 408fde53be79 | screen_failed | S2 42 % S4 16 % S6 76 % | - | - | - | underpower |
| 55 | 2 | random-164 | new_topology | ae83971cc63b | screen_failed | S2 -1765 % S4 -11766 % S6 -3883 % | - | - | - | underpower |
| 55 | 3 | random-165 | new_topology | a3c85bc4e8e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 1 | random-166 | new_topology | 89b6cb4bef56 | screen_failed | S2 8 % S4 61 % S6 -51 % | - | - | - | underpower |
| 56 | 2 | random-167 | new_topology | ab2557bc0d3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | random-168 | new_topology | cb7254aa4e74 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 57 | 1 | random-169 | new_topology | 5a22d581c2c2 | screen_failed | S2 -76 % S4 -203 % S6 -152 % | - | - | - | underpower |
| 57 | 2 | random-170 | new_topology | 66d6b47a6e6a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 57 | 3 | random-171 | new_topology | 8f26054a6b21 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 58 | 1 | random-172 | new_topology | 28c7e6a3c2af | screen_failed | S2 -47 % S4 -316 % S6 -104 % | - | - | - | underpower |
| 58 | 2 | random-173 | new_topology | 3109b3c6c137 | screen_failed | S2 -65 % S4 -435 % S6 -144 % | - | - | - | underpower |
| 58 | 3 | random-174 | new_topology | fe17b20f9192 | screen_failed | S2 -115985 % S4 -773234 % S6 -262716 % | - | - | - | underpower |
| 59 | 1 | random-175 | new_topology | 652177949b4d | screen_failed | S2 -87992 % S4 -586615 % S6 -202790 % | - | - | - | underpower |
| 59 | 2 | random-176 | new_topology | 6a3d9f5266e1 | screen_failed | S2 -42 % S4 -280 % S6 -92 % | - | - | - | underpower |
| 59 | 3 | random-177 | new_topology | 88c73cc6bab5 | screen_failed | S2 -92475 % S4 -616503 % S6 -218851 % | - | - | - | underpower |
| 60 | 1 | random-178 | new_topology | 38b565ecad96 | screen_failed | S2 -6150 % S4 -41000 % S6 -13530 % | - | - | - | underpower |
| 60 | 2 | random-179 | new_topology | 49e85b241062 | screen_failed | S2 -86531 % S4 -576874 % S6 -199426 % | - | - | - | underpower |
| 60 | 3 | random-180 | new_topology | 7f40c7d98148 | screen_failed | S2 -2 % S4 -23 % S6 -5 % | - | - | - | underpower |
| 61 | 1 | random-181 | new_topology | 02cca8618ec2 | screen_failed | S2 -144359 % S4 -962393 % S6 -317590 % | - | - | - | underpower |
| 61 | 2 | random-182 | new_topology | e1bf9400a798 | screen_failed | S2 -100433 % S4 -669551 % S6 -226026 % | - | - | - | underpower |
| 61 | 3 | random-183 | new_topology | ea56ddfcc130 | screen_failed | S2 -146072 % S4 -973813 % S6 -321358 % | - | - | - | underpower |
| 62 | 1 | random-184 | new_topology | efc1b924543c | screen_failed | S2 -83304 % S4 -555361 % S6 -183270 % | - | - | - | underpower |
| 62 | 2 | random-185 | new_topology | 9775fbf73900 | screen_failed | S2 -469 % S4 -3128 % S6 -1032 % | - | - | - | underpower |
| 62 | 3 | random-186 | new_topology | 7eefd1e703b7 | screen_failed | S2 -71318 % S4 -475455 % S6 -162399 % | - | - | - | underpower |
| 63 | 1 | random-187 | new_topology | 23bc35376b8e | screen_failed | S2 -11 % S4 -70 % S6 -23 % | - | - | - | underpower |
| 63 | 2 | random-188 | new_topology | 8860fefd181a | screen_failed | S2 -23418 % S4 -156120 % S6 -51520 % | - | - | - | underpower |
| 63 | 3 | random-189 | new_topology | e94188a44e88 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 1 | random-190 | new_topology | f1ec1d8aa774 | screen_failed | S2 -23355 % S4 -155701 % S6 -73973 % | - | - | - | underpower |
| 64 | 2 | random-191 | new_topology | 8b299f5e8f17 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 64 | 3 | random-192 | new_topology | cec02c8c1a5a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 1 | random-193 | new_topology | 25db2e5a7431 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 65 | 2 | random-194 | new_topology | d94b33bd2803 | screen_failed | S2 -146975 % S4 -979836 % S6 -323346 % | - | - | - | underpower |
| 65 | 3 | random-195 | new_topology | b85c2f311423 | screen_failed | S2 -108783 % S4 -725286 % S6 -239324 % | - | - | - | underpower |
| 66 | 1 | random-196 | new_topology | 56dc9a36c854 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 2 | random-197 | new_topology | 694a9b42c595 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 66 | 3 | random-198 | new_topology | 5f3ac42c3452 | screen_failed | S2 -98 % S4 -637 % S6 -218 % | - | - | - | underpower |
| 67 | 1 | random-199 | new_topology | c14d32148cd2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 67 | 2 | random-200 | new_topology | 0913cf7a1e19 | screen_failed | S2 -457 % S4 -3045 % S6 -1005 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | random-045 | 48 | 10.44 | 10.44 | c0003 | 0/6 |
| c0035 | random-055 | 48 | 6.69 | 9.99 | c0099 | 0/6 |

100 designs evaluated on the search conditions, 3 distinct structures (excluding the reference).

## Selected design

**c0027**: random-045 (origin size, topology 6956499b9d5a)

```
R1 R pzn out 5.76e+06
L1 L out pzn 1e-05
D1 D pzp out DZ33
D2 D 0 pzp DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.23 | 3.02 | 3.02e+03 | 0.00733 | 9.41 | 28.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.1 | 2.97 | 2.97e+03 | 0.00743 | 17.5 | 31 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.44 | 3.13 | 3.17e+03 | 0.00651 | 1.86 | 91.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.08 | 2.71 | 2.71e+03 | 0.0082 | 2.26 | 3.46 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.25 | 3.03 | 3.04e+03 | 0.00913 | 6.75 | 22.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.26 | 3.11 | 3.13e+03 | 0.00752 | 9.58 | 21.4 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.15 | 2.96 | 2.97e+03 | 0.00792 | 5.63 | 8.63 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.22 | 3.01 | 3.01e+03 | 0.00595 | 14.2 | 41.7 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.4 | 3.04 | 3.18e+03 | 0.00642 | 0.39 | 118 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.25 | 3.16 | 3.2e+03 | 0.00725 | 16.2 | 30.5 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0027: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.23 | >= 1.8 | -0.32 |
| search | S1 | ripple | 3.02 | <= 0.02 | -150.25 |
| search | S2 | vout_min | 1.1 | >= 1.8 | -0.39 |
| search | S2 | ripple | 2.97 | <= 0.02 | -147.67 |
| search | S3 | vout_min | 1.44 | >= 1.8 | -0.20 |
| search | S3 | ripple | 3.17 | <= 0.02 | -157.32 |
| search | S4 | vout_min | 1.08 | >= 1.8 | -0.40 |
| search | S4 | ripple | 2.71 | <= 0.02 | -134.63 |
| search | S5 | vout_min | 1.25 | >= 1.8 | -0.30 |
| search | S5 | ripple | 3.04 | <= 0.02 | -150.84 |
| search | S6 | vout_min | 1.26 | >= 1.8 | -0.30 |
| search | S6 | ripple | 3.13 | <= 0.02 | -155.28 |
| heldout | H1 | vout_min | 1.15 | >= 1.8 | -0.36 |
| heldout | H1 | ripple | 2.97 | <= 0.02 | -147.40 |
| heldout | H2 | vout_min | 1.22 | >= 1.8 | -0.32 |
| heldout | H2 | ripple | 3.01 | <= 0.02 | -149.58 |
| heldout | H3 | vout_min | 1.4 | >= 1.8 | -0.22 |
| heldout | H3 | ripple | 3.18 | <= 0.02 | -158.10 |
| heldout | H4 | vout_min | 1.25 | >= 1.8 | -0.31 |
| heldout | H4 | ripple | 3.2 | <= 0.02 | -158.86 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2035 s |
| model calls | 67 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12991 s |
| simulation wall time | 2034 s |
| screening simulations | 2403 |
| screening wall time | 1250 s |
| value sizing wall time | 617 s |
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
