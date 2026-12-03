# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 835b235dec51 | screen_failed | S2 -6099 % S4 -19732 % S6 -8969 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | eb3c5094776e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 977946b9a845 | screen_failed | S2 -3930 % S4 -12714 % S6 -5783 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | e184ed04e917 | screen_failed | S2 -190 % S4 -613 % S6 -282 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0a0eb3c00965 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 5917f6f0bf50 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 32334ca9161b | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a75bacdd4f5b | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 21768701e15b | screen_failed | S2 -190 % S4 -616 % S6 -297 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 86f32ed063d3 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | a7213c39dd1a | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 47d9731ac9cd | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | e2ae4a0addb6 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 92758c26fb2c | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 3e3c2bbd5ba2 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 95656fd63e26 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 29bb226f4758 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | dbdcb5a00d60 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | a8758e890187 | screen_failed | S2 -190 % S4 -614 % S6 -287 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | b54a3939849c | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 3032fa34d80b | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1f9382cc1eb6 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 7d60fbc02858 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 31bf5681afa5 | screen_failed | S2 -190 % S4 -616 % S6 -297 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 4e66cd8a77d1 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 64fec3d6d6ef | screen_failed | S2 -208 % S4 -672 % S6 -417 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | a4ab744a3109 | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 6173840f0c9d | screen_failed | S2 -224 % S4 -717 % S6 -335 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | aecd3c3057b5 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 952c046c0571 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | f84e6eea5d59 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 13d93d040dbd | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 9eeb55c7d901 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 21f2fa562fa0 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 2458d364ed42 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | a969d5793655 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | c8a4bdb04e8b | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | f4d333681276 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 771f6523d402 | screen_failed | S2 -208 % S4 -672 % S6 -697 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | cbc01d2cc30e | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 95af3b4de0e0 | screen_failed | S2 -695 % S4 -2248 % S6 -1072 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 86b8ba94f2c8 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 6da9f0b46d3a | screen_failed | S2 -2966874 % S4 -9598709 % S6 -4875768 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 8f787c4737c4 | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 654c95c2adb9 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 3ea2e4721a5b | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 16a5d370f7ee | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 3ec44d090bc7 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 57d58dfef73f | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 1e3d14106aa0 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 35be4bb08d2a | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | b8607600051c | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 4e0737f10c93 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 7462ce2e98b1 | screen_failed | S2 -1 % S4 -2 % S6 -19 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 12b9aa323ec2 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | b5d84fb52c9a | screen_failed | S2 -190 % S4 -614 % S6 -296 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 0268a76db66a | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 6c6ec4acfd37 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | d7a8d019243c | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | fb372a4dab20 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 5f3d5ebf9262 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | e6f0845ad1ca | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 5c24d39e15ba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | dfc887fa697f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | eceb74fc05ec | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 2cca11b0b357 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 55260ae3416e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | e06f759864bb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | c7e1e5e6d1ff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 7ac3bd32ebfa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 209f88efcacc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 0f2e7191009e | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 9926a1f6f40c | screen_failed | S2 -8 % S4 -18 % S6 2 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | fda7c5599370 | screen_failed | S2 4 % S4 9 % S6 4 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 63b2980957e6 | screen_failed | S2 -5 % S4 -11 % S6 -6 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | b7f5965a0f78 | screen_failed | S2 -186 % S4 -604 % S6 -273 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | d57f51a25602 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | a4b3fd607eda | screen_failed | S2 5 % S4 11 % S6 5 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | ff79fc945c1c | screen_failed | S2 4 % S4 9 % S6 4 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 442187ca40b4 | screen_failed | S2 2 % S4 4 % S6 4 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 3c2e6f15a381 | screen_failed | S2 1 % S4 0 % S6 3 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | bab744d05cf3 | screen_failed | S2 6 % S4 12 % S6 6 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 855cd3d7cc69 | screen_failed | S2 5 % S4 11 % S6 7 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | a092916c3bcb | screen_failed | S2 3 % S4 7 % S6 3 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | afcb60b50a3a | screen_failed | S2 4 % S4 9 % S6 4 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 16a267805e41 | screen_failed | S2 3 % S4 6 % S6 2 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 4d5217139d5b | screen_failed | S2 -186 % S4 -604 % S6 -275 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 9e0cf7d8038e | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 62f0d9f6ef0d | screen_failed | S2 3 % S4 7 % S6 3 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | f1e914f5a0a2 | screen_failed | S2 3 % S4 6 % S6 2 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 861e53f1a64d | screen_failed | S2 3 % S4 4 % S6 3 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 8a7228e0b2d5 | screen_failed | S2 8 % S4 17 % S6 8 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | f708d9f8a082 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | c370633bc08e | screen_failed | S2 8 % S4 15 % S6 8 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 3b5a5d85b8f9 | screen_failed | S2 4 % S4 9 % S6 4 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 64c7bf354a5d | screen_failed | S2 2 % S4 2 % S6 5 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 16698465d9f6 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | f73fd2343a4e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | dc01dce9aa60 | screen_failed | S2 7 % S4 15 % S6 15 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 04377cf937dc | screen_failed | S2 6 % S4 13 % S6 14 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 8529a45bc030 | screen_failed | S2 7 % S4 16 % S6 17 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | a201e4ddfe99 | screen_failed | S2 6 % S4 12 % S6 5 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | c427dd800eba | screen_failed | S2 9 % S4 20 % S6 20 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 6d668997e3e2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 3f58b7eeba75 | screen_failed | S2 8 % S4 18 % S6 15 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 6d233c5c4dce | screen_failed | S2 -190 % S4 -613 % S6 -279 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | db372de39e11 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 29fc639df387 | screen_failed | S2 2 % S4 4 % S6 14 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | fe2ef9dcc51c | screen_failed | S2 2 % S4 1 % S6 13 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 5d96856d8031 | screen_failed | S2 2 % S4 2 % S6 12 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 32eb42eab0d0 | evaluated | S2 234 % S4 304 % S6 374 % | c0001 | 0/6 | -2.07 | underpower / overvoltage / ripple |
| 38 | 1 | sa-112 | new_topology | 202cbe3006af | evaluated | S2 206 % S4 268 % S6 327 % | c0010 | 0/6 | -3.13 | underpower / overvoltage / ripple |
| 38 | 2 | sa-113 | new_topology | e5c0736b287b | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 54394b283a71 | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | fe49a0679837 | screen_failed | S2 18 % S4 -341 % S6 50 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 8b626357f280 | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 51619a4a1efe | evaluated | S2 204 % S4 265 % S6 325 % | c0019 | 0/6 | -3.14 | underpower / overvoltage / ripple |
| 40 | 1 | sa-118 | new_topology | 9a41a7feff5e | evaluated | S2 284 % S4 319 % S6 468 % | c0028 | 0/6 | -2.06 | underpower / overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | c04956b47a6b | evaluated | S2 149 % S4 199 % S6 234 % | c0029 | 0/6 | -2.06 | underpower / overvoltage / ripple |
| 40 | 3 | sa-120 | new_topology | 78f37203bff0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 1eba9f430177 | screen_failed | S2 74 % S4 30 % S6 153 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 2daa7bf46052 | screen_failed | S2 12 % S4 32 % S6 179 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 77157793d412 | evaluated | S2 137 % S4 90 % S6 215 % | c0038 | 0/6 | -3.44 | underpower / overvoltage / ripple |
| 42 | 1 | sa-124 | new_topology | 1cddb777da92 | screen_failed | S2 -1 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | f3429d2eb4a7 | evaluated | S2 316 % S4 512 % S6 481 % | c0047 | 0/6 | -1.90 | underpower / overvoltage / ripple |
| 42 | 3 | sa-126 | new_topology | 6861a6f5e8b5 | evaluated | S2 393 % S4 577 % S6 478 % | c0048 | 0/6 | -2.11 | underpower / overvoltage / ripple |
| 43 | 1 | sa-127 | new_topology | 9a65e946c4fb | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | a7377567b096 | evaluated | S2 330 % S4 502 % S6 509 % | c0057 | 0/6 | -1.97 | underpower / overvoltage / ripple |
| 43 | 3 | sa-129 | new_topology | 36fd02bf566d | evaluated | S2 321 % S4 479 % S6 496 % | c0058 | 0/6 | -1.93 | underpower / overvoltage / ripple |
| 44 | 1 | sa-130 | new_topology | 79b62b31cd01 | evaluated | S2 353 % S4 528 % S6 547 % | c0067 | 0/6 | -1.96 | underpower / overvoltage / ripple |
| 44 | 2 | sa-131 | new_topology | 3e437b845ab6 | evaluated | S2 284 % S4 465 % S6 429 % | c0068 | 0/6 | -1.90 | underpower / overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | fd015f861138 | screen_failed | S2 1 % S4 1 % S6 6 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | c0d796874afc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | b430d0297f88 | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | fa8de6cab1ca | evaluated | S2 339 % S4 611 % S6 378 % | c0077 | 0/6 | -3.00 | underpower / overvoltage / not_settled / ripple |
| 46 | 1 | sa-136 | new_topology | c79d1bcb7e97 | evaluated | S2 280 % S4 490 % S6 398 % | c0086 | 0/6 | -3.04 | underpower / overvoltage / not_settled / ripple |
| 46 | 2 | sa-137 | new_topology | 2c0f38f7a934 | screen_failed | S2 13 % S4 23 % S6 17 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | ef1ce81e53f8 | evaluated | S2 314 % S4 489 % S6 478 % | c0087 | 0/6 | -4.43 | underpower / overvoltage / ripple |
| 47 | 1 | sa-139 | new_topology | b9ebe493992f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | cb8f0b7b7bf2 | evaluated | S2 386 % S4 680 % S6 443 % | c0096 | 0/6 | -1.96 | underpower / overvoltage / ripple |
| 47 | 3 | sa-141 | new_topology | 44631113eab9 | evaluated | S2 343 % S4 542 % S6 527 % | c0097 | 0/6 | -1.90 | underpower / overvoltage / ripple |
| 48 | 1 | sa-142 | new_topology | 59a25b05cf06 | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | e90d1a9773ed | evaluated | S2 281 % S4 419 % S6 431 % | c0106 | 0/6 | -3.07 | underpower / overvoltage / not_settled / ripple |
| 48 | 3 | sa-144 | new_topology | 62825be65e51 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 811e0eb04264 | screen_failed | S2 138 % S4 33 % S6 157 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | f0b4effefcf0 | evaluated | S2 228 % S4 206 % S6 338 % | c0115 | 0/6 | -3.26 | underpower / overvoltage / ripple |
| 49 | 3 | sa-147 | new_topology | 0f9af3867ba3 | evaluated | S2 264 % S4 426 % S6 398 % | c0116 | 0/6 | -3.56 | underpower / overvoltage / not_settled / ripple |
| 50 | 1 | sa-148 | new_topology | 677624969c24 | evaluated | S2 270 % S4 434 % S6 408 % | c0125 | 0/6 | -3.12 | underpower / overvoltage / not_settled / ripple |
| 50 | 2 | sa-149 | new_topology | e5d840744240 | screen_failed | S2 -1 % S4 -5 % S6 -20 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | d7d626dfd104 | evaluated | S2 374 % S4 552 % S6 585 % | c0126 | 0/6 | -1.77 | underpower / overvoltage / ripple |
| 51 | 1 | sa-151 | new_topology | a0400f65cda8 | evaluated | S2 256 % S4 416 % S6 384 % | c0135 | 0/6 | -1.91 | underpower / overvoltage / ripple |
| 51 | 2 | sa-152 | new_topology | 7b48f58d8da7 | evaluated | S2 256 % S4 416 % S6 384 % | c0136 | 0/6 | -1.91 | underpower / overvoltage / ripple |
| 51 | 3 | sa-153 | new_topology | 4bb099745e1b | evaluated | S2 402 % S4 590 % S6 631 % | c0137 | 0/6 | -1.80 | underpower / overvoltage / ripple |
| 52 | 1 | sa-154 | new_topology | 4bbc57064ab4 | evaluated | S2 376 % S4 579 % S6 584 % | c0146 | 0/6 | -1.92 | underpower / overvoltage / ripple |
| 52 | 2 | sa-155 | new_topology | 1cbb2f6bb58d | evaluated | S2 234 % S4 355 % S6 373 % | c0147 | 0/6 | -1.94 | underpower / overvoltage / ripple |
| 52 | 3 | sa-156 | new_topology | 9734bc826667 | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 9a52f49dfa51 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 47ee5b10c31e | evaluated | S2 281 % S4 317 % S6 461 % | c0156 | 0/6 | -1.99 | underpower / overvoltage / ripple |
| 53 | 3 | sa-159 | new_topology | a1a9d8d2d75d | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | ba7b69a37bfd | screen_failed | S2 1 % S4 1 % S6 6 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 7938ae456014 | evaluated | S2 256 % S4 416 % S6 384 % | c0165 | 0/6 | -1.93 | underpower / overvoltage / ripple |
| 54 | 3 | sa-162 | new_topology | c9541e205829 | evaluated | S2 230 % S4 215 % S6 340 % | c0166 | 0/6 | -2.18 | underpower / overvoltage / ripple |
| 55 | 1 | sa-163 | new_topology | 7a194a2b8934 | evaluated | S2 369 % S4 544 % S6 575 % | c0175 | 0/6 | -1.86 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-111 | 40 | -2.07 | -2.01 | c0044 | 0/6 |
| c0047 | sa-125 | 48 | -1.90 | -1.82 | c0104 | 0/6 |
| c0068 | sa-131 | 16 | -1.90 | -1.84 | c0121 | 0/6 |
| c0126 | sa-150 | 40 | -1.77 | -0.71 | c0173 | 0/6 |

176 designs evaluated on the search conditions, 31 distinct structures (excluding the reference).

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
| wall time | 2817 s |
| model calls | 55 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3179 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18895 s |
| simulation wall time | 2814 s |
| screening simulations | 1959 |
| screening wall time | 1367 s |
| value sizing wall time | 990 s |
| designs proposed / invalid / duplicate | 163 / 0 / 0 |
| structures / passed the screen | 163 / 31 |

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
