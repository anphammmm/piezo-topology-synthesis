# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/uct/seed1`. Stop reason: **sim_budget**. Selected design: **c0193** (uct-093).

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
| 1 | 1 | uct-001 | new_topology | dcc4f1229e9d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 1 | 2 | uct-002 | new_topology | 0adfaba9f9cd | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 1 | 3 | uct-003 | new_topology | 8ef0de9671e9 | screen_failed | S2 -2178 % S4 -14480 % S6 -4920 % | - | - | - | underpower |
| 2 | 1 | uct-004 | new_topology | 456aac09a141 | screen_failed | S2 -56192 % S4 -374614 % S6 -123627 % | - | - | - | underpower |
| 2 | 2 | uct-005 | new_topology | b61db75ba56c | screen_failed | S2 -3 % S4 -31 % S6 -8 % | - | - | - | underpower |
| 2 | 3 | uct-006 | new_topology | 9c7800a08902 | screen_failed | S2 -146557 % S4 -977048 % S6 -322426 % | - | - | - | underpower |
| 3 | 1 | uct-007 | new_topology | e1d4d569a3a1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | uct-008 | new_topology | 28bee71a5f3c | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 3 | 3 | uct-009 | new_topology | c26590e38ded | screen_failed | S2 -4 % S4 -26 % S6 -1 % | - | - | - | underpower |
| 4 | 1 | uct-010 | new_topology | 72f1fe225ed6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 2 | uct-011 | new_topology | 6405dd8edc1f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 3 | uct-012 | new_topology | 43add12aa2ce | screen_failed | S2 -1143 % S4 -7619 % S6 -2514 % | - | - | - | underpower |
| 5 | 1 | uct-013 | new_topology | 40dbc2f0b0fd | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | uct-014 | new_topology | 4ca53fd08f20 | evaluated | S2 60 % S4 123 % S6 109 % | c0001 | 0/6 | 8.34 | underpower / overvoltage / ripple |
| 5 | 3 | uct-015 | new_topology | de27500fe7e1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | uct-016 | new_topology | 4fb9c9c2fcff | screen_failed | S2 -9330 % S4 -62199 % S6 -20538 % | - | - | - | underpower |
| 6 | 2 | uct-017 | new_topology | fa94fcc0c693 | screen_failed | S2 -83 % S4 -551 % S6 -182 % | - | - | - | underpower |
| 6 | 3 | uct-018 | new_topology | b8b0c121421c | screen_failed | S2 -20 % S4 -192 % S6 -45 % | - | - | - | underpower |
| 7 | 1 | uct-019 | new_topology | 6dec581ef3d7 | screen_failed | S2 -6 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 7 | 2 | uct-020 | new_topology | 796c0ec45fe1 | screen_failed |  | - | - | - | sim_failed |
| 7 | 3 | uct-021 | new_topology | de3d5fa3b3ea | screen_failed | S2 -59 % S4 -393 % S6 -135 % | - | - | - | underpower |
| 8 | 1 | uct-022 | new_topology | d98f7376a9a1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | uct-023 | new_topology | 1b62cf16e488 | screen_failed | S2 -47555 % S4 -317010 % S6 -116855 % | - | - | - | underpower |
| 8 | 3 | uct-024 | new_topology | b4b5606d7d36 | screen_failed | S2 -5 % S4 -32 % S6 -23 % | - | - | - | underpower |
| 9 | 1 | uct-025 | new_topology | c9219a09d9b7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | uct-026 | new_topology | 74a24f031fa0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 3 | uct-027 | new_topology | 595f334853c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | uct-028 | new_topology | da417b5d51e1 | screen_failed | S2 -98686 % S4 -657904 % S6 -217108 % | - | - | - | underpower |
| 10 | 2 | uct-029 | new_topology | 4ed997fc6d4f | evaluated | S2 81 % S4 187 % S6 156 % | c0042 | 0/6 | 8.02 | underpower / overvoltage / ripple |
| 10 | 3 | uct-030 | new_topology | 0ce68eabde41 | screen_failed | S2 -20 % S4 -136 % S6 -45 % | - | - | - | underpower |
| 11 | 1 | uct-031 | new_topology | beb29ebec7f2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | uct-032 | new_topology | 082d040d6703 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | uct-033 | new_topology | 5097a51d8a17 | screen_failed | S2 -1 % S4 -8 % S6 -16 % | - | - | - | underpower |
| 12 | 1 | uct-034 | new_topology | da45f4deed1d | screen_failed | S2 -1 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 12 | 2 | uct-035 | new_topology | 8554f5b2ca29 | screen_failed | S2 -48 % S4 -316 % S6 -120 % | - | - | - | underpower |
| 12 | 3 | uct-036 | new_topology | 0a4284b75203 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 13 | 1 | uct-037 | new_topology | 307611fafc00 | screen_failed |  | - | - | - | sim_failed |
| 13 | 2 | uct-038 | new_topology | 14d43828a406 | screen_failed | S2 -146442 % S4 -976283 % S6 -322173 % | - | - | - | underpower |
| 13 | 3 | uct-039 | new_topology | a61443989bd9 | screen_failed | S2 -5124 % S4 -34169 % S6 -11274 % | - | - | - | underpower |
| 14 | 1 | uct-040 | new_topology | 5be8e1a487e7 | screen_failed | S2 -16 % S4 -109 % S6 -36 % | - | - | - | underpower |
| 14 | 2 | uct-041 | new_topology | 7d63df858f68 | screen_failed | S2 -136 % S4 -906 % S6 -299 % | - | - | - | underpower |
| 14 | 3 | uct-042 | new_topology | 6df1ec8c7457 | evaluated | S2 80 % S4 189 % S6 164 % | c0075 | 0/6 | -13.39 | underpower / slow_start / not_settled / ripple |
| 15 | 1 | uct-043 | new_topology | 33fe12ec2f3b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 2 | uct-044 | new_topology | cc744a46463e | screen_failed | S2 0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 15 | 3 | uct-045 | new_topology | f8c694133621 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 1 | uct-046 | new_topology | c0ec21582a12 | screen_failed | S2 -4007 % S4 -26713 % S6 -8816 % | - | - | - | underpower |
| 16 | 2 | uct-047 | new_topology | 2e16a33abe2a | screen_failed | S2 -26080 % S4 -173866 % S6 -57376 % | - | - | - | underpower |
| 16 | 3 | uct-048 | new_topology | d7ea5e7ce332 | screen_failed | S2 -220 % S4 -1467 % S6 -484 % | - | - | - | underpower |
| 17 | 1 | uct-049 | new_topology | e9a6ec814448 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 17 | 2 | uct-050 | new_topology | 3912a9a05070 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | uct-051 | new_topology | 7a12e8d972ba | screen_failed | S2 -64995 % S4 -433301 % S6 -148041 % | - | - | - | underpower |
| 18 | 1 | uct-052 | new_topology | e135885c05a7 | screen_failed | S2 -135449 % S4 -902991 % S6 -297987 % | - | - | - | underpower |
| 18 | 2 | uct-053 | new_topology | cff5e4a4bfa9 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 18 | 3 | uct-054 | new_topology | 0397f013f523 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 19 | 1 | uct-055 | new_topology | 385325e472fc | screen_failed | S2 -89833 % S4 -598887 % S6 -207022 % | - | - | - | underpower |
| 19 | 2 | uct-056 | new_topology | f1c82c9f3844 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 19 | 3 | uct-057 | new_topology | fd693e02e6f2 | screen_failed | S2 -75 % S4 -498 % S6 -181 % | - | - | - | underpower |
| 20 | 1 | uct-058 | new_topology | 4b645d290667 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 20 | 2 | uct-059 | new_topology | ee8e3496db4c | screen_failed | S2 -226 % S4 -1507 % S6 -497 % | - | - | - | underpower |
| 20 | 3 | uct-060 | new_topology | c7c064e90919 | screen_failed | S2 -87055 % S4 -580365 % S6 -200636 % | - | - | - | underpower |
| 21 | 1 | uct-061 | new_topology | ff1b95caef77 | screen_failed | S2 -115110 % S4 -767412 % S6 -260798 % | - | - | - | underpower |
| 21 | 2 | uct-062 | new_topology | f3ff5bc9803f | screen_failed | S2 -82818 % S4 -552118 % S6 -187646 % | - | - | - | underpower |
| 21 | 3 | uct-063 | new_topology | b8dfc866fb31 | screen_failed | S2 0 % S4 1 % S6 4 % | - | - | - | underpower |
| 22 | 1 | uct-064 | new_topology | e34bfa270e33 | screen_failed | S2 -1547 % S4 -10313 % S6 -3415 % | - | - | - | underpower |
| 22 | 2 | uct-065 | new_topology | 0856796066ed | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | uct-066 | new_topology | d582ba8d31f3 | screen_failed | S2 -325 % S4 -2144 % S6 -808 % | - | - | - | underpower |
| 23 | 1 | uct-067 | new_topology | 6027727e04b3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 2 | uct-068 | new_topology | ae7eac190d97 | screen_failed | S2 -84481 % S4 -563210 % S6 -194699 % | - | - | - | underpower |
| 23 | 3 | uct-069 | new_topology | ef39b5deba03 | screen_failed | S2 -2712 % S4 -18082 % S6 -5967 % | - | - | - | underpower |
| 24 | 1 | uct-070 | new_topology | 70d3e15dd303 | screen_failed | S2 -202 % S4 -1347 % S6 -444 % | - | - | - | underpower |
| 24 | 2 | uct-071 | new_topology | b1a468bc6bf6 | screen_failed | S2 -2 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 24 | 3 | uct-072 | new_topology | c93d3ece766f | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 25 | 1 | uct-073 | new_topology | 8d458dd25c10 | screen_failed | S2 -11 % S4 -73 % S6 -24 % | - | - | - | underpower |
| 25 | 2 | uct-074 | new_topology | 346e1c7adf50 | screen_failed | S2 -6 % S4 -43 % S6 -14 % | - | - | - | underpower |
| 25 | 3 | uct-075 | new_topology | 802bbc6203b6 | screen_failed | S2 -9 % S4 -58 % S6 -19 % | - | - | - | underpower |
| 26 | 1 | uct-076 | new_topology | 3ae44fdfcd98 | screen_failed | S2 -145613 % S4 -970751 % S6 -320348 % | - | - | - | underpower |
| 26 | 2 | uct-077 | new_topology | a6ed01c4562a | screen_failed | S2 -234 % S4 -1563 % S6 -549 % | - | - | - | underpower |
| 26 | 3 | uct-078 | new_topology | 0c47079e4318 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | uct-079 | new_topology | f61a22582e67 | screen_failed |  | - | - | - | sim_failed |
| 27 | 2 | uct-080 | new_topology | 0a3e8ecaeb5f | screen_failed |  | - | - | - | sim_failed |
| 27 | 3 | uct-081 | new_topology | b5b76a31b148 | screen_failed | S2 -714 % S4 -5042 % S6 -1604 % | - | - | - | underpower |
| 28 | 1 | uct-082 | new_topology | 0b0121e47408 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | uct-083 | new_topology | 5aa923de969e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 3 | uct-084 | new_topology | e1c42faa84a1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 29 | 1 | uct-085 | new_topology | a7dd7f27e996 | screen_failed | S2 -10130 % S4 -67534 % S6 -22290 % | - | - | - | underpower |
| 29 | 2 | uct-086 | new_topology | 3545e70d4377 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 29 | 3 | uct-087 | new_topology | 929c274286a0 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 30 | 1 | uct-088 | new_topology | 1a4c058aee1d | screen_failed | S2 -36 % S4 -241 % S6 -80 % | - | - | - | underpower |
| 30 | 2 | uct-089 | new_topology | 50bbf526cfc2 | screen_failed | S2 -143010 % S4 -953398 % S6 -314621 % | - | - | - | underpower |
| 30 | 3 | uct-090 | new_topology | 15241a06b001 | screen_failed | S2 -3986 % S4 -26575 % S6 -8770 % | - | - | - | underpower |
| 31 | 1 | uct-091 | new_topology | 12c87c821e19 | screen_failed | S2 -22 % S4 -148 % S6 -49 % | - | - | - | underpower |
| 31 | 2 | uct-092 | new_topology | 3584246bef4f | screen_failed | S2 -5 % S4 -33 % S6 -37 % | - | - | - | underpower |
| 31 | 3 | uct-093 | new_topology | 70be3759a1c3 | evaluated | S2 81 % S4 187 % S6 156 % | c0148 | 0/6 | -0.10 | underpower / not_settled / ripple |
| 32 | 1 | uct-094 | new_topology | 2cabbf78368e | screen_failed | S2 -4 % S4 -22 % S6 -8 % | - | - | - | underpower |
| 32 | 2 | uct-095 | new_topology | 39b7583cce3e | screen_failed | S2 -61 % S4 -407 % S6 -136 % | - | - | - | underpower |
| 32 | 3 | uct-096 | new_topology | 5e3940e43ebe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | uct-097 | new_topology | 3dd89466294e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 33 | 2 | uct-098 | new_topology | a527c88b590d | screen_failed | S2 -5 % S4 -31 % S6 -9 % | - | - | - | underpower |
| 33 | 3 | uct-099 | new_topology | 61b3ff7a2af8 | screen_failed | S2 -3 % S4 -21 % S6 -8 % | - | - | - | underpower |
| 34 | 1 | uct-100 | new_topology | 85f876c2934b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 2 | uct-101 | new_topology | 5b594b7046a9 | screen_failed | S2 -98045 % S4 -653637 % S6 -215700 % | - | - | - | underpower |
| 34 | 3 | uct-102 | new_topology | f5fbb40fc576 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 35 | 1 | uct-103 | new_topology | 462cf551da98 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | uct-104 | new_topology | 69ea427af0d4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | uct-105 | new_topology | be9e202b172e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 1 | uct-106 | new_topology | 4da7c7d10eaa | screen_failed | S2 -1 % S4 -5 % S6 -28 % | - | - | - | underpower |
| 36 | 2 | uct-107 | new_topology | bdc5e4651e88 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 36 | 3 | uct-108 | new_topology | 902b639109d6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 1 | uct-109 | new_topology | ca53707699d9 | screen_failed | S2 -18705 % S4 -124702 % S6 -41152 % | - | - | - | underpower |
| 37 | 2 | uct-110 | new_topology | 09d63a040968 | screen_failed | S2 -135339 % S4 -902259 % S6 -297746 % | - | - | - | underpower |
| 37 | 3 | uct-111 | new_topology | 474331b09094 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | uct-112 | new_topology | 85e8e6838c96 | screen_failed | S2 -303 % S4 -2020 % S6 -667 % | - | - | - | underpower |
| 38 | 2 | uct-113 | new_topology | fa74a9dbef8c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 38 | 3 | uct-114 | new_topology | dcd02ce727c0 | screen_failed | S2 -8443 % S4 -56283 % S6 -18586 % | - | - | - | underpower |
| 39 | 1 | uct-115 | new_topology | 6f75e7858b2d | screen_failed | S2 -33 % S4 -220 % S6 -73 % | - | - | - | underpower |
| 39 | 2 | uct-116 | new_topology | 26bd4e52043f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 3 | uct-117 | new_topology | b2b619a86f94 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 1 | uct-118 | new_topology | 77a774bba847 | screen_failed | S2 -0 % S4 -0 % S6 6 % | - | - | - | underpower |
| 40 | 2 | uct-119 | new_topology | f2fa3b7095f6 | screen_failed | S4 -28 % | - | - | - | underpower |
| 40 | 3 | uct-120 | new_topology | 565a12d3b9ee | screen_failed | S2 -153 % S4 -1032 % S6 -352 % | - | - | - | underpower |
| 41 | 1 | uct-121 | new_topology | 57702f487e83 | screen_failed | S2 -49287 % S4 -328585 % S6 -108433 % | - | - | - | underpower |
| 41 | 2 | uct-122 | new_topology | 8aaac72fc589 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 3 | uct-123 | new_topology | b912a74f5d4e | screen_failed | S2 -218 % S4 -1464 % S6 -499 % | - | - | - | underpower |
| 42 | 1 | uct-124 | new_topology | 69e2a7f5e145 | screen_failed | S2 -47855 % S4 -319032 % S6 -109096 % | - | - | - | underpower |
| 42 | 2 | uct-125 | new_topology | 6100c62b1fde | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 42 | 3 | uct-126 | new_topology | 178222ba6b4e | screen_failed | S2 -438 % S4 -2918 % S6 -963 % | - | - | - | underpower |
| 43 | 1 | uct-127 | new_topology | 2e75c5892470 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 2 | uct-128 | new_topology | f1a6112e2308 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 3 | uct-129 | new_topology | e13c17cb5e2a | screen_failed | S2 12 % S4 -18 % S6 16 % | - | - | - | underpower |
| 44 | 1 | uct-130 | new_topology | 2aa8f5ad2ffd | screen_failed | S2 -86440 % S4 -576267 % S6 -190168 % | - | - | - | underpower |
| 44 | 2 | uct-131 | new_topology | f8926eafd8b7 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | uct-132 | new_topology | 8d9994893538 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 45 | 1 | uct-133 | new_topology | d4285e61adef | screen_failed | S2 -6 % S4 -38 % S6 -13 % | - | - | - | underpower |
| 45 | 2 | uct-134 | new_topology | 5282ed9d8d90 | screen_failed | S2 -70991 % S4 -473270 % S6 -161557 % | - | - | - | underpower |
| 45 | 3 | uct-135 | new_topology | f1a8b8faa684 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | uct-136 | new_topology | 0fff8ef8b4cd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | uct-137 | new_topology | d0914f4a22eb | screen_failed | S2 -48070 % S4 -320466 % S6 -118528 % | - | - | - | underpower |
| 46 | 3 | uct-138 | new_topology | ad06913270ee | screen_failed | S2 -146824 % S4 -978830 % S6 -323014 % | - | - | - | underpower |
| 47 | 1 | uct-139 | new_topology | 01d0ebabda1d | screen_failed | S2 -0 % S4 -2 % S6 -14 % | - | - | - | underpower |
| 47 | 2 | uct-140 | new_topology | 46c024e2c542 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 47 | 3 | uct-141 | new_topology | 3fc43bae10fd | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | uct-142 | new_topology | 9d618cfba520 | screen_failed | S2 -146323 % S4 -975485 % S6 -321910 % | - | - | - | underpower |
| 48 | 2 | uct-143 | new_topology | 6024876bf451 | screen_failed | S2 -118099 % S4 -787329 % S6 -266029 % | - | - | - | underpower |
| 48 | 3 | uct-144 | new_topology | e44fe59d24dc | screen_failed | S2 -89244 % S4 -594959 % S6 -205668 % | - | - | - | underpower |
| 49 | 1 | uct-145 | new_topology | 1ac20d1ca7b5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 49 | 2 | uct-146 | new_topology | c0d6203ab17d | screen_failed | S2 -3094 % S4 -20628 % S6 -7192 % | - | - | - | underpower |
| 49 | 3 | uct-147 | new_topology | dc9b8962d083 | screen_failed | S2 -129271 % S4 -861821 % S6 -284398 % | - | - | - | underpower |
| 50 | 1 | uct-148 | new_topology | 33eee0e44032 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 50 | 2 | uct-149 | new_topology | 3e02a097ee62 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 50 | 3 | uct-150 | new_topology | 911444bd3c0f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | uct-151 | new_topology | 6d8d4699c15f | screen_failed | S2 -102 % S4 -458 % S6 -240 % | - | - | - | underpower |
| 51 | 2 | uct-152 | new_topology | b391d3cff9e7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 51 | 3 | uct-153 | new_topology | 3b57814b4da6 | screen_failed | S2 -145252 % S4 -968348 % S6 -319555 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | uct-014 | 48 | 8.34 | 9.12 | c0050 | 0/6 |
| c0042 | uct-029 | 48 | 8.02 | 8.02 | c0081 | 0/6 |
| c0075 | uct-042 | 48 | -13.39 | 15.14 | c0146 | 0/6 |
| c0148 | uct-093 | 48 | -0.10 | 17.19 | c0193 | 0/6 |

197 designs evaluated on the search conditions, 4 distinct structures (excluding the reference).

## Selected design

**c0193**: uct-093 (origin size, topology 70be3759a1c3)

```
L1 L out pzn 0.000268
R1 R n1 out 3.55e+07
D1 D pzp pzn DZ33
C1 C 0 n2 6.62e-08
C2 C 0 n1 1.39e-05
D2 D 0 pzp DSCH
C3 C n2 pzn 7.38e-08
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.27 | 2.93 | 1.35e+03 | 0.00869 | 16.1 | 22.4 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.35 | 2.13 | 1.52e+03 | 0.00905 | 13.8 | 21.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 3.19 | 3.32 | 330 | 0.00719 | 4.63 | 90.8 | ok | ok | **FAIL** | ok | ok |
| S4 | 2.07 | 2.3 | 482 | 0.0195 | 4.31 | 6.31 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.44 | 3.07 | 1.3e+03 | 0.0108 | 13 | 17.8 | ok | ok | **FAIL** | ok | ok |
| S6 | 1.99 | 2.62 | 1.3e+03 | 0.00907 | 12.5 | 18 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.82 | 2.22 | 810 | 0.0189 | 7.22 | 10.7 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.18 | 2.93 | 1.54e+03 | 0.00706 | 22.6 | 31.5 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.19 | 3.23 | 84.8 | 0.007 | 1.02 | 118 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.42 | 2.32 | 1.83e+03 | 0.00909 | 11.9 | 19.4 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0193: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 1.35 | <= 0.02 | -66.28 |
| search | S2 | vout_min | 1.35 | >= 1.8 | -0.25 |
| search | S2 | ripple | 1.52 | <= 0.02 | -75.12 |
| search | S3 | ripple | 0.33 | <= 0.02 | -15.51 |
| search | S4 | ripple | 0.482 | <= 0.02 | -23.08 |
| search | S5 | ripple | 1.3 | <= 0.02 | -64.06 |
| search | S6 | ripple | 1.3 | <= 0.02 | -63.96 |
| heldout | H1 | ripple | 0.81 | <= 0.02 | -39.51 |
| heldout | H2 | ripple | 1.54 | <= 0.02 | -75.87 |
| heldout | H3 | ripple | 0.0848 | <= 0.02 | -3.24 |
| heldout | H4 | vout_min | 1.42 | >= 1.8 | -0.21 |
| heldout | H4 | ripple | 1.83 | <= 0.02 | -90.50 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2895 s |
| model calls | 51 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20092 s |
| simulation wall time | 2892 s |
| screening simulations | 1821 |
| screening wall time | 1468 s |
| value sizing wall time | 1206 s |
| designs proposed / invalid / duplicate | 153 / 0 / 0 |
| structures / passed the screen | 153 / 4 |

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
