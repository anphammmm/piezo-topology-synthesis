# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed6`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 835b235dec51 | screen_failed | S2 -255 % S4 -1192 % S6 -542 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | eb3c5094776e | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 977946b9a845 | screen_failed | S2 -221 % S4 -1035 % S6 -471 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -78200 % S4 -366040 % S6 -166392 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | eec1254b9e8d | screen_failed | S2 -447 % S4 -1977 % S6 -1052 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -224106 % S4 -1049005 % S6 -504304 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -481 % S4 -2254 % S6 -1135 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 19ef87fe298f | screen_failed | S2 -11 % S4 -49 % S6 -51 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | f5390652b735 | screen_failed | S2 -2 % S4 -9 % S6 -61 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 8990a4f265a9 | screen_failed | S2 -4 % S4 -40 % S6 -24 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -297459 % S4 -1392363 % S6 -645125 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 38c135e92712 | screen_failed | S2 -295 % S4 -1154 % S6 -617 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | f714574ab336 | screen_failed | S2 -49 % S4 -232 % S6 -134 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 4f59153820d8 | screen_failed | S2 -435720 % S4 -2039542 % S6 -927065 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | f872834c71a3 | screen_failed | S2 -392572 % S4 -1837570 % S6 -852360 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ca9be18235a8 | screen_failed | S2 -72 % S4 -334 % S6 -150 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | a157ae740891 | screen_failed | S2 -3216 % S4 -15056 % S6 -6974 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | f9f43968505e | screen_failed | S2 -747 % S4 -3482 % S6 -1605 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 31b32e642e37 | screen_failed | S2 -10 % S4 -48 % S6 -50 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | a3cbaa47bf1f | screen_failed | S2 -115 % S4 -540 % S6 -275 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 73edb2abc7c4 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | e3979f99aa76 | screen_failed | S2 -388609 % S4 -1819022 % S6 -843237 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 97387adceb66 | screen_failed | S2 -10 % S4 -49 % S6 -52 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | aefb4e62e080 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 64be49076f63 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | b407eef9c962 | screen_failed | S2 -315118 % S4 -1475019 % S6 -689720 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 72a259df764e | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 0d0790421b6d | screen_failed | S2 -18 % S4 -87 % S6 -59 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 8cbadcd3a4d9 | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | c56ad6e0bd05 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 419e0067386c | screen_failed | S2 -375057 % S4 -1755584 % S6 -813863 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 1e7c5a77bda7 | screen_failed | S2 -414672 % S4 -1941017 % S6 -882281 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 7bdfcaf7ab2f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 2d59fa520576 | screen_failed | S2 -10 % S4 -49 % S6 -22 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | a8068c7691a5 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 954f89f08304 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 22ac600c6659 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 799d5076a040 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 4638af39fd70 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 3484b7d12403 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 0d738bd780d6 | screen_failed | S2 -9 % S4 -49 % S6 -20 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 9cd513d474c8 | screen_failed | S2 -14 % S4 -63 % S6 -30 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 14aa7cd75a23 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | caa171c722cf | screen_failed | S2 -446112 % S4 -2088182 % S6 -949174 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 104ab7c36afc | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 97c5b4dd8584 | screen_failed | S2 -61 % S4 -288 % S6 -134 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 432b441f5d4f | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | c850eea8720b | screen_failed | S2 -15 % S4 -72 % S6 -49 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | af3aff4256ba | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 88229283cfda | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 1be786ff3169 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | b4ff3d50228e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 4b6614696940 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 8fb2eeb36745 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 466a25a6f506 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | e49875324716 | screen_failed | S2 -8 % S4 -50 % S6 -1 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 499d2571e452 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 54031790a63d | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 2f46f54b74b4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 4c89d664b36f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 530c9e381306 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | a6d00d39ccc7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 730b31f47480 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 1be38e0af13a | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 62d567a90fe8 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | c21846e35bee | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 7351bb1b5bb7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | a1e01840e4d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 5901f5eae9a2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | ee28120dee25 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | b2ec8656dbbe | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | fb1ca1ef529d | screen_failed | S2 1 % S4 5 % S6 3 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | c46387c8d62a | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | fe4613609562 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 89b9dd914c3d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | c43b4f3600cd | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 75d8799fe8ef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 01e33abeac9b | screen_failed | S2 2 % S4 -1 % S6 1 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | acef9f25dde7 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | b8979a73e6ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 1d42f6c59299 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 33131e26d74c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 813e752b5906 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | a125d2212eb7 | screen_failed | S2 8 % S4 23 % S6 14 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 61a0d3823260 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 660064ab27d4 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 8ad209bac067 | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 08569863fd5f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 4d2a58316bd9 | screen_failed | S2 1 % S4 2 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | e99323ca4eaa | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | a5b86a0d90b0 | screen_failed | S2 -27 % S4 -132 % S6 -59 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 620be403713c | screen_failed | S2 10 % S4 30 % S6 18 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | bffed30ae0c2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 5de41ed48a0a | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 5ab9c17765bb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 8bbac9e1fd88 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | f918113ae651 | screen_failed | S2 -131 % S4 -616 % S6 -279 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | a48f057d87e3 | screen_failed | S2 21 % S4 64 % S6 38 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | ff2ecfc6b908 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 78f4eb31fe9f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 746d2e41fbac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 649f1075d15e | screen_failed | S2 7 % S4 21 % S6 13 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 5b4ed2da0705 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | b9c026421e15 | screen_failed | S2 46 % S4 31 % S6 70 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 62533476fec6 | screen_failed | S2 12 % S4 -5 % S6 4 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 42badd38c96f | screen_failed | S2 5 % S4 16 % S6 10 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 4ac5e2911303 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 66c15d7acb29 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | a080e6afe2da | screen_failed | S2 11 % S4 33 % S6 19 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 52932c54de32 | screen_failed | S2 31 % S4 19 % S6 46 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | f859c24f60cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 3492ed869198 | screen_failed | S2 2 % S4 8 % S6 5 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | d3960cf3e2d3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 45ea3b843809 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 36736bf417de | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 7b7526e606c5 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 94902ddf6966 | screen_failed | S2 8 % S4 6 % S6 17 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 1418b3111b97 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | ce781341ddcd | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 32a1686e6731 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 448d8a0f066e | evaluated | S2 74 % S4 53 % S6 117 % | c0001 | 0/6 | 5.49 | underpower / overvoltage / ripple |
| 41 | 3 | ga-123 | new_topology | 6b01055fcb7a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | bcd0db818b42 | screen_failed | S2 22 % S4 65 % S6 35 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 86820a7d51cc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | af450aed8f8a | screen_failed | S2 2 % S4 7 % S6 5 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 1be81e97e725 | screen_failed | S2 22 % S4 65 % S6 34 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 44d360106f1f | screen_failed | S2 26 % S4 4 % S6 37 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 2bfff4c9762f | evaluated | S2 87 % S4 114 % S6 139 % | c0018 | 0/6 | 2.95 | underpower / overvoltage / ripple |
| 44 | 1 | ga-130 | new_topology | 6bf6709c427a | screen_failed | S2 -5 % S4 -18 % S6 -9 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 34bc4116480c | screen_failed | S2 -1 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | f48f11a31a48 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 7ef0663ae817 | evaluated | S2 63 % S4 87 % S6 95 % | c0035 | 0/6 | 5.08 | underpower / overvoltage / ripple |
| 45 | 2 | ga-134 | new_topology | 5d3211fe6a7d | screen_failed | S2 11 % S4 -2 % S6 1 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 0d29053395e6 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 285f09277c36 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | 70b21c7afd37 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 1f98b2d57220 | screen_failed | S2 0 % S4 -13 % S6 -6 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | 244f90b1ca9b | screen_failed | S2 -0 % S4 -2 % S6 -6 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 125cdb078104 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 4da0dd372060 | screen_failed | S2 55 % S4 45 % S6 85 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | bf850da492d3 | evaluated | S2 70 % S4 75 % S6 110 % | c0060 | 0/6 | 5.32 | underpower / overvoltage / ripple |
| 48 | 2 | ga-143 | new_topology | e22fdb5c07bc | evaluated | S2 135 % S4 97 % S6 241 % | c0061 | 0/6 | 3.33 | underpower / overvoltage / ripple |
| 48 | 3 | ga-144 | new_topology | da5d41e1f564 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 6736c49c1914 | screen_failed | S2 -0 % S4 -2 % S6 -3 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 5c76b8f9735f | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 8b5bdaafd22b | screen_failed | S2 15 % S4 44 % S6 27 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | c30e07bf1cf6 | evaluated | S2 78 % S4 75 % S6 125 % | c0078 | 0/6 | 5.34 | underpower / overvoltage / ripple |
| 50 | 2 | ga-149 | new_topology | b5552b1f61ab | screen_failed | S2 37 % S4 51 % S6 53 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | a0eb9b51797e | screen_failed | S2 34 % S4 16 % S6 51 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 2e48695ae1d2 | evaluated | S2 153 % S4 170 % S6 279 % | c0087 | 0/6 | 7.87 | underpower / ripple |
| 51 | 2 | ga-152 | new_topology | c72bf3ec116b | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | d4aadb0ef8a8 | evaluated | S2 113 % S4 171 % S6 184 % | c0088 | 0/6 | 2.70 | underpower / overvoltage / ripple |
| 52 | 1 | ga-154 | new_topology | 230ae3870b37 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 070af982bd93 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 13caa91bc07d | screen_failed | S2 1 % S4 6 % S6 3 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 382c030b4f4d | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 61495cb3ba54 | evaluated | S2 54 % S4 74 % S6 81 % | c0105 | 0/6 | 5.11 | underpower / overvoltage / ripple |
| 53 | 3 | ga-159 | new_topology | 0f9bfb087663 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 4d94b41e9564 | screen_failed | S2 8 % S4 26 % S6 15 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | 20ebaf297886 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | eef9c8264e41 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 666d95ede4b1 | screen_failed | S2 34 % S4 27 % S6 51 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 6b523e99d094 | screen_failed | S2 -0 % S4 -1 % S6 -4 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | accd54b39c8c | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | f78ec7ade7e8 | screen_failed | S2 -277451 % S4 -1298711 % S6 -601571 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | 79f06c7bc101 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 14e998f6ab87 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 45919c59b530 | evaluated | S2 98 % S4 140 % S6 158 % | c0138 | 0/6 | 2.87 | underpower / overvoltage / ripple |
| 57 | 2 | ga-170 | new_topology | 061c6f4db602 | evaluated | S2 140 % S4 103 % S6 256 % | c0139 | 0/6 | 7.83 | underpower / ripple |
| 57 | 3 | ga-171 | new_topology | f05bfcbed951 | screen_failed | S2 -0 % S4 -1 % S6 -3 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 7fa078b1a35f | screen_failed | S2 -1 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | 884c32897d0c | screen_failed | S2 -1 % S4 -5 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 4cbb868b587d | evaluated | S2 191 % S4 343 % S6 358 % | c0148 | 0/6 | 8.00 | underpower / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-122 | 48 | 5.49 | 6.67 | c0011 | 0/6 |
| c0035 | ga-133 | 8 | 5.08 | 5.15 | c0056 | 0/6 |
| c0060 | ga-142 | 48 | 5.32 | 8.37 | c0110 | 0/6 |
| c0087 | ga-151 | 40 | 7.87 | 8.02 | c0151 | 0/6 |

157 designs evaluated on the search conditions, 12 distinct structures (excluding the reference).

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
| wall time | 2670 s |
| model calls | 59 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3197 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18329 s |
| simulation wall time | 2668 s |
| screening simulations | 2091 |
| screening wall time | 1470 s |
| value sizing wall time | 927 s |
| designs proposed / invalid / duplicate | 174 / 0 / 0 |
| structures / passed the screen | 174 / 12 |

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
