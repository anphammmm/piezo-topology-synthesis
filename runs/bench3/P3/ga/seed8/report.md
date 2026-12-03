# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/ga/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -6366881 % S4 -20598735 % S6 -9363062 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 28f010b64735 | screen_failed | S2 -194 % S4 -628 % S6 -286 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c9654044ecba | screen_failed | S2 -5343163 % S4 -17286703 % S6 -8091746 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | cc1cb042405f | screen_failed | S2 -60 % S4 -183 % S6 -478 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | a8bf84bd355a | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 9002e77b3583 | screen_failed | S2 -224 % S4 -725 % S6 -330 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -6030505 % S4 -19510458 % S6 -8868390 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -47008 % S4 -152084 % S6 -69518 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5f872fa62620 | screen_failed | S2 -4675004 % S4 -15125004 % S6 -7081213 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 0970af61af98 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -419 % S4 -1358 % S6 -664 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | f819f753dbeb | screen_failed | S2 -2915570 % S4 -9432726 % S6 -4287603 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 9733bdb53446 | screen_failed | S2 -223 % S4 -722 % S6 -328 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | caafcc2a6378 | screen_failed | S2 -10894 % S4 -35246 % S6 -16021 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | d1e34d663088 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | d451e6eb62be | screen_failed | S2 -5359383 % S4 -17339179 % S6 -8116429 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 9c5d3b7145f4 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | e3f9cb61afa2 | screen_failed | S2 -2 % S4 -7 % S6 -21 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 0a60435797e1 | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | e992f72da282 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 711eece7bf75 | screen_failed | S2 -5826335 % S4 -18849909 % S6 -8568140 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 4caaa2c1b2b5 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 44e7d3994e21 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 6eb14e7e7c59 | screen_failed | S2 -5543659 % S4 -17935368 % S6 -8152443 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 61e41ee75a8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 9be91eed3d0c | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | e685f984fbc8 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b20b9bc5b1ae | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 036ebfec8ba1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 6d24717c9c25 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 6610dad1531f | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | dd963b48af8b | screen_failed | S2 -2 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 529b9e9ca019 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 56907c28dcba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 47ebfe8759ca | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 33b70edcf223 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 92b6f8a4304e | screen_failed | S2 -190 % S4 -613 % S6 -296 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | e9aff6d9ce98 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 6664b9bfece0 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | a3f56d6ebe34 | screen_failed | S2 -4066381 % S4 -13155939 % S6 -6264100 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | d78a0b601140 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | f9b52e3c9857 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 2ad87c311645 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 7ebc1676f980 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | e2ce4f987415 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 9d4aaa83d631 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | ddef89853042 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 23009f3390fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 0ca434af5b9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | b3a9af31f494 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 58d5e34507c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 3885f5311e8f | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | c2e78f1e8940 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 50e025b38f83 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | c8342073a4ca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 476776983609 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 161ca9b426ff | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 300f20de3dc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | a0d49a02ddea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 18461b0d551f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 53804d44ced5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | ad5fab2ef861 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | ddd325564d82 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | d6407017ea17 | screen_failed | S2 -3212590 % S4 -10393675 % S6 -4890053 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 8137e6b741a8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | e1f6ad42e966 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 0fd37038421e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 51d08f4cd063 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | c83a72948ff1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 7e027311a92e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 3917046f93bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 40b183e3513e | screen_failed | S2 -20 % S4 -64 % S6 -421 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | ccdad078a9af | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 3598780190d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 104b83503946 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | ca5022ef733b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 74758cb1d2ec | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | b82b9096a74b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | c4d2b9d9e467 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | f7229b9e9e1e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 09f4a61ec2ee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 01d353099dc3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 5aeadeafba1f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | d53676a27700 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | adb51a05dfa9 | screen_failed | S2 -2 % S4 -6 % S6 -21 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 0c0058ef420b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 33d7b1ce4156 | screen_failed | S2 -5448084 % S4 -17626153 % S6 -8011893 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | cca50b851a42 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 63cb119bffd3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | f44b7943a539 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 53bafeced25e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 05ac1b0958f0 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 6ac4377fc8d8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 98359e571b2c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 1317a41a9324 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 4191237cd7f6 | screen_failed | S2 -189 % S4 -612 % S6 -278 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 7ef0d37bf989 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | bf5105042410 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | cc8010d0e63e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 086719adb58a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | d66cbf907632 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 41056a8a3078 | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 533d9ad9f0e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 4cd94ad9762b | screen_failed |  | - | - | - | sim_failed |
| 35 | 3 | ga-105 | new_topology | 9af740af1820 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 78eac42cdd1b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | e87faab820fa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 119f27e05c6a | screen_failed | S2 -3 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 8341dd3f6fa0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 8c52eb7cf8a7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 428143fd570f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | e740fb40b62a | screen_failed | S2 -3 % S4 -9 % S6 -22 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 1d64b4ab98aa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 04eff521105a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | b9e3b805d089 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 271a8191f4cf | screen_failed | S2 -3 % S4 -9 % S6 -22 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 8eaa987f2369 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | c1204af82b53 | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | c2ed7a61d660 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | f8032f9e6a51 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 06f319cb40de | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | e87732779ac0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 129d5e29e9f5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 3bdd0e7afeb5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 6ba8963b19d9 | screen_failed | S2 -3 % S4 -11 % S6 -22 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | ffdbc710f8c7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 211fd42673e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 985a86e9f9bf | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 78a079ab7bbb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 3a8f636b225f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 464890a8026b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 45f294092b98 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 918bdd244b75 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 51377665cbb0 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 5708e893c1f6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 33fdd67efb86 | screen_failed | S2 -3 % S4 -9 % S6 -39 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | dfa6a7b3f653 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 451a340b65dd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | fdf51c401bc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | b3e7edf4b1a8 | screen_failed | S2 -3218022 % S4 -10411247 % S6 -4898296 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 94b2ef29e55e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 2367e74d917f | screen_failed | S2 -2 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | b72d2bab8e51 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 545967a436d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | a9990ce5e85f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 9c38c0efc050 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 69a8d056cedf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 860e3be8da42 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | 5a268714d81e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 199a98d4792c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 41ef5f114255 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | bfa040df0751 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | c5e9db2378d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | e955db804c0d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | e92b4b368afb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 757a09f21d8e | screen_failed | S2 -189 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | d43162304b9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 930cfcc39731 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 6b8996852312 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | a198b2aa2f5d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 6de455f663a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | e487e6927c31 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | f28482699020 | screen_failed | S2 -6645114 % S4 -21498899 % S6 -9772227 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 62da8c00921e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | a3c6f6a6c1e6 | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 894d014311db | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | db647e96fa76 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | ad26e16d04c8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | fcc56e33d59d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | b8fd44f30d44 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 93e5773927f6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 5f72b7a57c82 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 6c82129ccab9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 3ae99b96d6f9 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | dc59d3a9986d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 139ae4bc8c50 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | 15e4eb27b0e5 | screen_failed | S2 -190 % S4 -615 % S6 -279 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | 04950cf48d79 | screen_failed | S2 -1 % S4 -3 % S6 -19 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 3349d3fc284f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | b116b0888c6e | screen_failed | S2 -2 % S4 -8 % S6 -21 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 4e2e4f511027 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | a772dfdcb6f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 1cfc6b091b18 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 557118540048 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 712279bc26c1 | screen_failed | S2 -7 % S4 -21 % S6 -10 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 5b0cfe95cb9d | screen_failed | S2 -697 % S4 -2255 % S6 -1021 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | 6e9bbb732e48 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 966e8194cd9e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 2fa0e63de80f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 9aa563298758 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | f9a9400e721d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | dd6239c80649 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | 4107ed7f956c | screen_failed | S2 -189 % S4 -613 % S6 -278 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | e7f77c45d83d | screen_failed | S2 -251594 % S4 -813977 % S6 -479795 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 0b37e152ae32 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 6dc970685e44 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 9892585ccaa1 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 609f533a4c9b | screen_failed | S2 8 % S4 25 % S6 8 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | 066dfabbec06 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 436bc0aa2bf9 | screen_failed | S2 -1 % S4 -2 % S6 367 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | fd4876cf4f1d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | 6f04aaf40c91 | screen_failed | S2 -189 % S4 -611 % S6 -278 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 22d8b27d886b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 2201396fcb88 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 80dabcaf1044 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 5c70a593e6cc | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | d496932a755e | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 234791bd087a | screen_failed | S2 7 % S4 19 % S6 9 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | 8699b185947c | screen_failed | S2 -19 % S4 -61 % S6 -419 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 519cb9f06870 | screen_failed | S2 -2 % S4 -6 % S6 -14 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 6a81e0873033 | screen_failed | S2 10 % S4 28 % S6 13 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 9cf8bb6df047 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | 22ed73fed4e8 | screen_failed | S2 3 % S4 7 % S6 6 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | 49eb43e01e0e | screen_failed | S2 4 % S4 9 % S6 9 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 0f46753b32f0 | screen_failed | S2 3 % S4 9 % S6 3 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 5185dc15ee0a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 101bc336e733 | screen_failed | S2 -188 % S4 -610 % S6 -277 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | b922bde7f643 | screen_failed | S2 2 % S4 11 % S6 6 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | caf7419a54dc | screen_failed | S2 4 % S4 11 % S6 5 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 0af64c688ac6 | screen_failed | S2 16 % S4 40 % S6 20 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | 44dd41dc5acc | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | b66f3a684df6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | 7f4b97f2fd44 | screen_failed | S2 10 % S4 29 % S6 11 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | 0181542cbc84 | screen_failed | S2 2 % S4 6 % S6 6 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | eda43eca9041 | screen_failed | S2 0 % S4 23 % S6 0 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | cb8dc0a18188 | screen_failed | S2 3 % S4 4 % S6 14 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | 8f669ed04e22 | screen_failed | S2 5 % S4 18 % S6 6 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | c3f3cf59966e | screen_failed | S2 5 % S4 16 % S6 6 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 4740d19ce5e0 | screen_failed | S2 8 % S4 26 % S6 4 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | d6e07b6cfdcf | screen_failed | S2 -12 % S4 -32 % S6 -18 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | b729870eb7c6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 40bc27ea3771 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | df476a96824b | screen_failed | S2 8 % S4 23 % S6 10 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | 26c32d9cf703 | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | 74f1c1b1458e | screen_failed | S2 11 % S4 35 % S6 13 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | bb8bb0ef9381 | screen_failed | S2 4 % S4 8 % S6 4 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | b69dca88066d | screen_failed | S2 11 % S4 33 % S6 9 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 0bb3ef001e36 | screen_failed | S2 -6413887 % S4 -20750812 % S6 -9432183 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | 6e2c8a7470de | screen_failed | S2 -2 % S4 -8 % S6 -21 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | a514ecf4f5c0 | screen_failed | S2 11 % S4 35 % S6 12 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | 3d476b7b9fe3 | screen_failed | S2 17 % S4 38 % S6 23 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 4e775c4641dd | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 993a3cca950e | screen_failed | S2 7 % S4 7 % S6 13 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | a0426b85f692 | screen_failed | S2 6 % S4 20 % S6 -12 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 0a44e9cda6d5 | screen_failed | S2 8 % S4 10 % S6 18 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | b91c7b84ff87 | screen_failed | S2 6 % S4 12 % S6 5 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | b4d5836effb1 | screen_failed | S2 -177 % S4 -574 % S6 -263 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | 634eff4b53ca | screen_failed | S2 -171 % S4 -569 % S6 -253 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | 88ead39bb5ee | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 674d6e97a5ca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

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
| wall time | 2374 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15433 s |
| simulation wall time | 2372 s |
| screening simulations | 3003 |
| screening wall time | 2196 s |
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
