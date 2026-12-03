# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed8`. Stop reason: **sim_budget**. Selected design: **c0179** (ga-155).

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
| 1 | 1 | ga-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -140446 % S4 -936306 % S6 -308981 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 28f010b64735 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | c9654044ecba | screen_failed | S2 -117864 % S4 -785759 % S6 -267028 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | cc1cb042405f | screen_failed | S2 -2 % S4 -12 % S6 -18 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | a8bf84bd355a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 9002e77b3583 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 7e2e26488c7e | screen_failed | S2 -133026 % S4 -886839 % S6 -292657 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 25b79cbdd44c | screen_failed | S2 -1037 % S4 -6913 % S6 -2294 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 5f872fa62620 | screen_failed | S2 -103128 % S4 -687505 % S6 -233685 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 0970af61af98 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 2f89cd032a7f | screen_failed | S2 -9 % S4 -61 % S6 -22 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | f819f753dbeb | screen_failed | S2 -64314 % S4 -428760 % S6 -141491 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 9733bdb53446 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | caafcc2a6378 | screen_failed | S2 -240 % S4 -1602 % S6 -529 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | d1e34d663088 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | d451e6eb62be | screen_failed | S2 -118222 % S4 -788144 % S6 -267842 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 9c5d3b7145f4 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | e3f9cb61afa2 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 0a60435797e1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | e992f72da282 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 711eece7bf75 | screen_failed | S2 -128522 % S4 -856814 % S6 -282749 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 4caaa2c1b2b5 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 44e7d3994e21 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 6eb14e7e7c59 | screen_failed | S2 -122287 % S4 -815244 % S6 -269031 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 61e41ee75a8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 9be91eed3d0c | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | e685f984fbc8 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b20b9bc5b1ae | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 036ebfec8ba1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 6d24717c9c25 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 6610dad1531f | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | dd963b48af8b | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 529b9e9ca019 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 56907c28dcba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 47ebfe8759ca | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 33b70edcf223 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 92b6f8a4304e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | e9aff6d9ce98 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 6664b9bfece0 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | a3f56d6ebe34 | screen_failed | S2 -89700 % S4 -597997 % S6 -206715 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | d78a0b601140 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | f9b52e3c9857 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 2ad87c311645 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 7ebc1676f980 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | e2ce4f987415 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 9d4aaa83d631 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | ddef89853042 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 23009f3390fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 0ca434af5b9d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | b3a9af31f494 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 58d5e34507c0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 3885f5311e8f | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | c2e78f1e8940 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 50e025b38f83 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | c8342073a4ca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 476776983609 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 161ca9b426ff | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 300f20de3dc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | a0d49a02ddea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 18461b0d551f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 53804d44ced5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | ad5fab2ef861 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | ddd325564d82 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | d6407017ea17 | screen_failed | S2 -70866 % S4 -472440 % S6 -161372 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 8137e6b741a8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | e1f6ad42e966 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 0fd37038421e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 51d08f4cd063 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | c83a72948ff1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 7e027311a92e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 3917046f93bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 40b183e3513e | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | ccdad078a9af | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 3598780190d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 104b83503946 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | ca5022ef733b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 74758cb1d2ec | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | b82b9096a74b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | c4d2b9d9e467 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | f7229b9e9e1e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 09f4a61ec2ee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 01d353099dc3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 5aeadeafba1f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | d53676a27700 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | adb51a05dfa9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 0c0058ef420b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 33d7b1ce4156 | screen_failed | S2 -120178 % S4 -801189 % S6 -264392 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | cca50b851a42 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 63cb119bffd3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | f44b7943a539 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 53bafeced25e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 05ac1b0958f0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 6ac4377fc8d8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 98359e571b2c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 1317a41a9324 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 4191237cd7f6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 7ef0d37bf989 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | bf5105042410 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | cc8010d0e63e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 086719adb58a | evaluated | S2 76 % S4 161 % S6 151 % | c0001 | 0/6 | 6.92 | underpower / overvoltage / ripple |
| 34 | 2 | ga-101 | new_topology | d66cbf907632 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 41056a8a3078 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | c5dac8a88b5b | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 919d1a8ce91f | evaluated | S2 76 % S4 163 % S6 152 % | c0010 | 0/6 | 6.92 | underpower / overvoltage / ripple |
| 35 | 3 | ga-105 | new_topology | 7de068269f39 | screen_failed | S2 -89899 % S4 -599329 % S6 -207175 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 8bfc8e8365b2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | da9bbb36aa25 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 6b278718a6b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 3c6d8bd0ba76 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 5e34786052e5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 7b4a97c6d63c | evaluated | S2 76 % S4 161 % S6 151 % | c0027 | 0/6 | 6.92 | underpower / overvoltage / ripple |
| 38 | 1 | ga-112 | new_topology | abd3911cd4f1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 904c815b53c6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | bd9164c66b46 | evaluated | S2 72 % S4 133 % S6 142 % | c0036 | 0/6 | 6.67 | underpower / overvoltage / ripple |
| 39 | 1 | ga-115 | new_topology | d2c07c89eccc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 20025fea566c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | e45521307296 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 1e793a6b6b92 | evaluated | S2 73 % S4 135 % S6 145 % | c0053 | 0/6 | 6.68 | underpower / overvoltage / ripple |
| 40 | 2 | ga-119 | new_topology | f1c4734fb3bb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | 0a2e19acdd54 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 7089a79c0e0c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | cc927435792e | evaluated | S2 77 % S4 163 % S6 153 % | c0062 | 0/6 | 6.92 | underpower / overvoltage / ripple |
| 41 | 3 | ga-123 | new_topology | ebcb07524363 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 68061322b3fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | fe37a8e9787a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | ab03bc28ba56 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 9ec1cb6fb32a | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | b30dcaf2c72c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 7141552f745c | evaluated | S2 78 % S4 169 % S6 155 % | c0079 | 0/6 | 6.96 | underpower / overvoltage / ripple |
| 44 | 1 | ga-130 | new_topology | ddbba2ef12b5 | evaluated | S2 77 % S4 165 % S6 153 % | c0088 | 0/6 | 6.93 | underpower / overvoltage / ripple |
| 44 | 2 | ga-131 | new_topology | 068444958da9 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 8d10f5e32873 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 3c1acd4d2799 | evaluated | S2 77 % S4 165 % S6 153 % | c0097 | 0/6 | 6.93 | underpower / overvoltage / ripple |
| 45 | 2 | ga-134 | new_topology | dd9da3408b34 | evaluated | S2 76 % S4 159 % S6 151 % | c0098 | 0/6 | 6.90 | underpower / overvoltage / ripple |
| 45 | 3 | ga-135 | new_topology | 691d5610c3ef | evaluated | S2 76 % S4 162 % S6 152 % | c0099 | 0/6 | 6.93 | underpower / overvoltage / ripple |
| 46 | 1 | ga-136 | new_topology | b000c4dd77eb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | e717a8c81053 | evaluated | S2 82 % S4 197 % S6 167 % | c0108 | 0/6 | 8.07 | underpower / overvoltage / ripple |
| 46 | 3 | ga-138 | new_topology | 15df0287e357 | evaluated | S2 77 % S4 163 % S6 153 % | c0109 | 0/6 | 6.92 | underpower / overvoltage / ripple |
| 47 | 1 | ga-139 | new_topology | 1dbd182991ef | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 8327f66e787f | evaluated | S2 77 % S4 164 % S6 153 % | c0118 | 0/6 | 6.94 | underpower / overvoltage / ripple |
| 47 | 3 | ga-141 | new_topology | 6e8a6405730a | screen_failed | S2 25 % S4 40 % S6 41 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 5b3019dc2b2c | evaluated | S2 77 % S4 163 % S6 153 % | c0127 | 0/6 | 6.93 | underpower / overvoltage / ripple |
| 48 | 2 | ga-143 | new_topology | fc6321ed0793 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | b87031f7e6a7 | evaluated | S2 78 % S4 169 % S6 155 % | c0128 | 0/6 | 6.95 | underpower / overvoltage / ripple |
| 49 | 1 | ga-145 | new_topology | f74fda1b2c78 | evaluated | S2 77 % S4 164 % S6 153 % | c0137 | 0/6 | 6.92 | underpower / overvoltage / ripple |
| 49 | 2 | ga-146 | new_topology | a3b6b9b2991a | evaluated | S2 81 % S4 195 % S6 166 % | c0138 | 0/6 | 8.07 | underpower / overvoltage / ripple |
| 49 | 3 | ga-147 | new_topology | 62b9b212170d | evaluated | S2 76 % S4 163 % S6 152 % | c0139 | 0/6 | 6.93 | underpower / overvoltage / ripple |
| 50 | 1 | ga-148 | new_topology | c2a7be61fdcf | evaluated | S2 77 % S4 166 % S6 154 % | c0148 | 0/6 | 6.93 | underpower / overvoltage / ripple |
| 50 | 2 | ga-149 | new_topology | 242c5f72328f | evaluated | S2 72 % S4 133 % S6 142 % | c0149 | 0/6 | 6.67 | underpower / overvoltage / ripple |
| 50 | 3 | ga-150 | new_topology | 0dbb38134117 | evaluated | S2 77 % S4 166 % S6 154 % | c0150 | 0/6 | 6.93 | underpower / overvoltage / ripple |
| 51 | 1 | ga-151 | new_topology | 4519e524414a | evaluated | S2 73 % S4 138 % S6 145 % | c0159 | 0/6 | 6.68 | underpower / overvoltage / ripple |
| 51 | 2 | ga-152 | new_topology | 4f98985bd7ed | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | b2ad0a614a06 | evaluated | S2 63 % S4 75 % S6 120 % | c0160 | 0/6 | 7.49 | underpower / overvoltage / ripple |
| 52 | 1 | ga-154 | new_topology | ed84b36b3c70 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | ff2257c6260e | evaluated | S2 86 % S4 226 % S6 171 % | c0169 | 0/6 | 9.08 | underpower / overvoltage / ripple |
| 52 | 3 | ga-156 | new_topology | fd242b458c10 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 3d8f408c3d9a | evaluated | S2 75 % S4 156 % S6 149 % | c0178 | 0/6 | 6.90 | underpower / overvoltage / ripple |
| 53 | 2 | ga-158 | new_topology | ae8e6c42e790 | screen_failed | S2 -6404 % S4 -43029 % S6 -14104 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 3cb3e7f541dd | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-100 | 48 | 6.92 | 7.90 | c0045 | 0/6 |
| c0027 | ga-111 | 24 | 6.92 | 6.93 | c0074 | 0/6 |
| c0079 | ga-129 | 24 | 6.96 | 6.96 | c0102 | 0/6 |
| c0108 | ga-137 | 48 | 8.07 | 8.08 | c0154 | 0/6 |
| c0169 | ga-155 | 16 | 9.08 | 9.10 | c0179 | 0/6 |

187 designs evaluated on the search conditions, 26 distinct structures (excluding the reference).

## Selected design

**c0179**: ga-155 (origin size, topology ff2257c6260e)

```
D1 D 0 pzn DSI
C1 C pzp pzn 5.37e-10
C2 C 0 pzp 7.34e-06
D2 D pzn out DZ33
D3 D 0 pzn DSI
C3 C 0 pzp 3.04e-06
D4 D pzn out DSI
C4 C pzp pzn 1e-10
C5 C 0 pzp 2.62e-06
D5 D pzn out DSCH
C6 C 0 n1 6.7e-07
D6 D n1 pzp DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.85 | 4.49 | 4.52e+03 | 0.0071 | 19.4 | 22.8 | ok | **FAIL** | **FAIL** | ok | ok |
| S2 | 1.34 | 3.54 | 3.55e+03 | 0.00721 | 24.5 | 29.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 5.37 | 11.4 | 1.16e+04 | 0.00638 | 21.3 | 25.1 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.33 | 3.05 | 3.12e+03 | 0.00782 | 3.13 | 3.93 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.93 | 4.62 | 4.66e+03 | 0.00886 | 14.6 | 17.2 | ok | **FAIL** | **FAIL** | ok | ok |
| S6 | 1.63 | 3.96 | 4.2e+03 | 0.00724 | 15.5 | 17.8 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.38 | 3.29 | 3.32e+03 | 0.0076 | 7.42 | 9.1 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.92 | 4.8 | 4.82e+03 | 0.00579 | 32.3 | 37.7 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 6.72 | 14.1 | 1.43e+04 | 0.00631 | 7.16 | 11.5 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.56 | 4.02 | 4.28e+03 | 0.00703 | 25.1 | 28.3 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0179: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_max | 4.49 | <= 3.6 | -0.25 |
| search | S1 | ripple | 4.52 | <= 0.02 | -224.78 |
| search | S2 | vout_min | 1.34 | >= 1.8 | -0.25 |
| search | S2 | ripple | 3.55 | <= 0.02 | -176.64 |
| search | S3 | vout_max | 11.4 | <= 3.6 | -2.18 |
| search | S3 | ripple | 11.6 | <= 0.02 | -579.52 |
| search | S4 | vout_min | 1.33 | >= 1.8 | -0.26 |
| search | S4 | ripple | 3.12 | <= 0.02 | -154.84 |
| search | S5 | vout_max | 4.62 | <= 3.6 | -0.28 |
| search | S5 | ripple | 4.66 | <= 0.02 | -231.80 |
| search | S6 | vout_min | 1.63 | >= 1.8 | -0.09 |
| search | S6 | vout_max | 3.96 | <= 3.6 | -0.10 |
| search | S6 | ripple | 4.2 | <= 0.02 | -208.92 |
| heldout | H1 | vout_min | 1.38 | >= 1.8 | -0.24 |
| heldout | H1 | ripple | 3.32 | <= 0.02 | -164.92 |
| heldout | H2 | vout_max | 4.8 | <= 3.6 | -0.33 |
| heldout | H2 | ripple | 4.82 | <= 0.02 | -240.16 |
| heldout | H3 | vout_max | 14.1 | <= 3.6 | -2.91 |
| heldout | H3 | ripple | 14.3 | <= 0.02 | -712.35 |
| heldout | H4 | vout_min | 1.56 | >= 1.8 | -0.13 |
| heldout | H4 | vout_max | 4.02 | <= 3.6 | -0.12 |
| heldout | H4 | ripple | 4.28 | <= 0.02 | -212.82 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2427 s |
| model calls | 54 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3201 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16316 s |
| simulation wall time | 2425 s |
| screening simulations | 1911 |
| screening wall time | 968 s |
| value sizing wall time | 1045 s |
| designs proposed / invalid / duplicate | 159 / 0 / 0 |
| structures / passed the screen | 159 / 26 |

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
