# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/ga/seed1`. Stop reason: **sim_budget**. Selected design: **c0191** (ga-093).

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
| S1 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | sim failed |  |  |  |  |  | **FAIL** | **FAIL** | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | 36d6b731633b | screen_failed | S2 -146675 % S4 -977836 % S6 -322686 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 6c9e9bdbcea7 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 4567f2867b9e | screen_failed | S2 -143795 % S4 -958632 % S6 -316348 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | aa9f35c45f32 | screen_failed | S2 -299 % S4 -1988 % S6 -673 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8fc2e9b5522e | screen_failed | S2 -93930 % S4 -626199 % S6 -222348 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | bd86e4d36df0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | ec83d0f815c5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 98974729c58a | screen_failed | S2 -20 % S4 -134 % S6 -44 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 628c13f000d7 | screen_failed | S2 -88043 % S4 -586960 % S6 -202907 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 7936cf66bc14 | screen_failed | S2 -20589 % S4 -137260 % S6 -47585 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | f26ff7d62e5d | screen_failed | S2 46 % S4 50 % S6 87 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | a4140c47eb99 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 0e5cb6980898 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 1ec01c6727dd | screen_failed | S2 -71032 % S4 -473550 % S6 -161750 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | a2a746ce23a4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 66e3d9bf4d4e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 8547507643cd | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | b1ab0df4641c | screen_failed | S2 -2618 % S4 -17454 % S6 -5760 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 0eade1ed4324 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 9c6acb0c7477 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | df8ca5096828 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | e111642945c4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | 2d521e08be14 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 7c78457d84cb | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 8fc7ece9ca13 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 2393875f1393 | screen_failed | S2 0 % S4 2 % S6 0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 9e6d007e4e94 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 07804d291681 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 341a83246a3f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 7c01be331517 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | a12cb41bd4eb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | ec51345b3335 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 8e3c992cd926 | screen_failed | S2 47 % S4 55 % S6 88 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 8332c6baef12 | screen_failed | S2 -6 % S4 -34 % S6 -16 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | c7323d2d58f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 417e7158a4fa | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 79a38f4dcc8f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 1f45abdd080f | screen_failed | S2 -226 % S4 -1503 % S6 -519 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | d5fcddff5fe8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 2df2f2979874 | screen_failed | S2 -4 % S4 -31 % S6 -11 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 9818f30d65f2 | screen_failed | S2 46 % S4 64 % S6 83 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 5ac9ca23c82f | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 76fbdebc4b88 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | c2b78a0286f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 965a8ebcb61a | evaluated | S2 53 % S4 82 % S6 103 % | c0001 | 0/6 | 12.05 | underpower / overvoltage / ripple |
| 16 | 1 | ga-046 | new_topology | 107e364acb38 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | e99330e37dd2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 38f817b83d22 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | b008e0594a7f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 244e35b7d952 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 178570389ec1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 7f77f173ceb0 | screen_failed | S2 45 % S4 42 % S6 82 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 299115701536 | screen_failed | S2 -117811 % S4 -785406 % S6 -266908 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 90cb1276eae6 | evaluated | S2 65 % S4 118 % S6 130 % | c0026 | 0/6 | 6.50 | underpower / overvoltage / slow_start / not_settled / ripple |
| 19 | 1 | ga-055 | new_topology | 7363cca6e57c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 540bcb18bb2d | screen_failed | S2 49 % S4 39 % S6 95 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | cd3195ade104 | screen_failed | S2 40 % S4 60 % S6 76 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 5e092fe8c5e6 | screen_failed | S2 -4 % S4 -37 % S6 -33 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | edbfbca5b5e9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | de5c926bc12c | evaluated | S2 64 % S4 107 % S6 121 % | c0043 | 0/6 | -1.09 | underpower / overvoltage / ripple |
| 21 | 1 | ga-061 | new_topology | 99706ad71ca1 | screen_failed | S2 41 % S4 16 % S6 78 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 45513fd67643 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 37c34d55a459 | screen_failed | S2 6 % S4 -33 % S6 -8 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | e0cad951a180 | evaluated | S2 70 % S4 153 % S6 134 % | c0060 | 0/6 | -1.55 | underpower / overvoltage / ripple |
| 22 | 2 | ga-065 | new_topology | 2af4cab6b3e3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 269317004913 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 384356eb64fc | screen_failed | S2 34 % S4 23 % S6 60 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | cf2cff52e03e | screen_failed | S2 39 % S4 11 % S6 74 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | bca164226adb | screen_failed | S2 -52 % S4 -346 % S6 -114 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | a51cfcc0a69e | screen_failed | S2 46 % S4 27 % S6 86 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 80e9c539ed9b | screen_failed | S2 -6 % S4 -38 % S6 -26 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | eb0bd3b0d892 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 0ffd75d10f27 | evaluated | S2 66 % S4 115 % S6 132 % | c0085 | 0/6 | 7.49 | underpower / overvoltage / slow_start / not_settled / ripple |
| 25 | 2 | ga-074 | new_topology | 74e6d8b8b12b | screen_failed | S2 49 % S4 22 % S6 96 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | babd99f42ae5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | f6bd4924ea31 | evaluated | S2 58 % S4 122 % S6 107 % | c0094 | 0/6 | -1.25 | underpower / overvoltage / ripple |
| 26 | 2 | ga-077 | new_topology | 6c297b3055f5 | screen_failed | S2 -84 % S4 -560 % S6 -195 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | f2350e8cac9f | screen_failed | S2 47 % S4 51 % S6 88 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | fcb0caf43f60 | screen_failed | S2 20 % S4 -33 % S6 18 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | d32aa3693008 | screen_failed | S2 2 % S4 -33 % S6 -6 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 580d84f12a69 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | f16ab2adbb2c | evaluated | S2 65 % S4 126 % S6 129 % | c0111 | 0/6 | 6.66 | underpower / overvoltage / slow_start / not_settled / ripple |
| 28 | 2 | ga-083 | new_topology | 23910db2dbda | screen_failed | S2 -116 % S4 -770 % S6 -297 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | b0e446ea1a13 | evaluated | S2 63 % S4 93 % S6 124 % | c0112 | 0/6 | 5.67 | underpower / overvoltage / not_settled / ripple |
| 29 | 1 | ga-085 | new_topology | fd6acc110c4e | screen_failed | S2 14 % S4 -33 % S6 14 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 8a08cac3fb05 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 4494f7d3acf1 | evaluated | S2 72 % S4 149 % S6 144 % | c0121 | 0/6 | -4.88 | underpower / overvoltage / slow_start / not_settled / ripple |
| 30 | 1 | ga-088 | new_topology | 4a96ac5b3ade | screen_failed | S2 -143527 % S4 -956844 % S6 -315759 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | bf863fa74d21 | evaluated | S2 56 % S4 86 % S6 108 % | c0130 | 0/6 | 4.32 | underpower / overvoltage / slow_start / not_settled / ripple |
| 30 | 3 | ga-090 | new_topology | 72132cc8d1cd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | aa03b6b07f93 | screen_failed | S2 31 % S4 -6 % S6 44 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 144be98969c9 | screen_failed | S2 41 % S4 17 % S6 78 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | e23c5b29020a | evaluated | S2 60 % S4 115 % S6 118 % | c0139 | 0/6 | 13.16 | underpower / overvoltage / ripple |
| 32 | 1 | ga-094 | new_topology | 12e736423ade | screen_failed | S2 5 % S4 -33 % S6 1 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 5875229cdb20 | screen_failed | S2 47 % S4 51 % S6 89 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 3b357bab9dcb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 14defacf7709 | screen_failed | S2 -273 % S4 -1825 % S6 -600 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 00f5f65fe672 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | af18e57b8d05 | screen_failed | S2 -47 % S4 -318 % S6 -119 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 1f89949ffe78 | evaluated | S2 63 % S4 130 % S6 125 % | c0164 | 0/6 | 0.51 | underpower / overvoltage / slow_start / not_settled / ripple |
| 34 | 2 | ga-101 | new_topology | e758870f2445 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | b6bca35f03e7 | screen_failed | S2 -152 % S4 -1010 % S6 -349 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | d04bdb71dfdf | screen_failed | S2 8 % S4 -6 % S6 12 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 81571859f2ff | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | a95363afca20 | evaluated | S2 68 % S4 141 % S6 134 % | c0173 | 0/6 | 8.03 | underpower / overvoltage / slow_start / not_settled / ripple |
| 36 | 1 | ga-106 | new_topology | eda9d4834e79 | screen_failed | S2 46 % S4 79 % S6 83 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 3d3587abe65d | screen_failed | S2 -82 % S4 -544 % S6 -190 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 8d72bc4baae4 | screen_failed | S2 -1 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 37fc98645069 | screen_failed | S2 37 % S4 6 % S6 64 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 44ae8f8697fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | c32240c5a78f | evaluated | S2 75 % S4 179 % S6 146 % | c0190 | 0/6 | 12.02 | underpower / overvoltage / not_settled / ripple |
| 38 | 1 | ga-112 | new_topology | b17822c89f31 | screen_failed | S2 47 % S4 51 % S6 89 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 6b79af0b4f8c | screen_failed | S2 48 % S4 52 % S6 90 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | f5d9a149d93d | evaluated | S2 67 % S4 132 % S6 133 % | c0199 | 0/6 | 13.47 | underpower / overvoltage / ripple |
| 39 | 1 | ga-115 | new_topology | 3d99d48e2bca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 0f42dcf68b2a | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | d4b784b75f24 | evaluated | S2 66 % S4 124 % S6 131 % | c0208 | 0/6 | 9.20 | underpower / overvoltage / slow_start / not_settled / ripple |
| 40 | 1 | ga-118 | new_topology | e81cd12fa642 | screen_failed | S2 -144352 % S4 -962348 % S6 -317575 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 3900d4a17f88 | screen_failed | S2 -287 % S4 -1925 % S6 -632 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | e63d8f3b3caa | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | d29462f2d3c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 1492a81f6d3f | evaluated | S2 64 % S4 113 % S6 126 % | c0225 | 0/6 | 7.47 | underpower / overvoltage / slow_start / not_settled / ripple |
| 41 | 3 | ga-123 | new_topology | 7fc6b45ac6a2 | screen_failed | S2 -5 % S4 -30 % S6 -17 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | f2d926e5c5bb | screen_failed | S2 -134525 % S4 -896857 % S6 -295955 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 1cdcc9ad3ebb | screen_failed | S2 -141132 % S4 -940883 % S6 -310491 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | bfde042b280f | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | a52d94af0326 | evaluated | S2 65 % S4 121 % S6 120 % | c0242 | 0/6 | -1.22 | underpower / overvoltage / ripple |
| 43 | 2 | ga-128 | new_topology | 9e749154242c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | b17856560cb5 | screen_failed | S2 -140845 % S4 -938978 % S6 -309859 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-045 | 48 | 12.05 | 15.20 | c0023 | 0/6 |
| c0026 | ga-054 | 48 | 6.50 | 13.91 | c0064 | 0/6 |
| c0085 | ga-073 | 48 | 7.49 | 15.28 | c0151 | 0/6 |
| c0139 | ga-093 | 48 | 13.16 | 15.28 | c0191 | 0/6 |
| c0199 | ga-114 | 32 | 13.47 | 13.88 | c0236 | 0/6 |

243 designs evaluated on the search conditions, 18 distinct structures (excluding the reference).

## Selected design

**c0191**: ga-093 (origin size, topology e23c5b29020a)

```
C1 C out pzp 1.54e-07
R1 R pzp 0 1
D1 D 0 pzp DSI
C2 C pzp pzn 1.16e-09
D2 D pzp pzn DSI
S1 S pzn out ctrl=G1
G1 SYNC ton=4.58e-06s phase=0.00282 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.45 | 2.72 | 515 | 0.04 | 18.3 | 37.3 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.46 | 1.82 | 666 | 0.08 | 14.5 | 43.7 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 9.74 | 9.9 | 320 | 0.02 | 43.1 | 57.9 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.21 | 2.3 | 176 | 0.08 | 4.89 | 8.87 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.61 | 2.86 | 491 | 0.05 | 14.5 | 29 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.26 | 2.5 | 477 | 0.04 | 15.5 | 29.9 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.98 | 2.14 | 306 | 0.07 | 8.35 | 16.4 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.33 | 2.64 | 599 | 0.0334 | 24.7 | 57.4 | ok | ok | **FAIL** | ok | ok |
| H3 | 13.3 | 13.4 | 120 | 0.02 | 17.7 | 29.8 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.84 | 2.17 | 629 | 0.04 | 17.1 | 42.5 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0191: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.515 | <= 0.05 | -9.29 |
| search | S2 | vout_min | 1.46 | >= 1.8 | -0.19 |
| search | S2 | ripple | 0.666 | <= 0.05 | -12.33 |
| search | S3 | vout_max | 9.9 | <= 3.6 | -1.75 |
| search | S3 | ripple | 0.32 | <= 0.05 | -5.41 |
| search | S4 | ripple | 0.176 | <= 0.05 | -2.52 |
| search | S5 | ripple | 0.491 | <= 0.05 | -8.81 |
| search | S6 | ripple | 0.477 | <= 0.05 | -8.54 |
| heldout | H1 | ripple | 0.306 | <= 0.05 | -5.12 |
| heldout | H2 | ripple | 0.599 | <= 0.05 | -10.98 |
| heldout | H3 | vout_max | 13.4 | <= 3.6 | -2.71 |
| heldout | H3 | ripple | 0.12 | <= 0.05 | -1.40 |
| heldout | H4 | ripple | 0.629 | <= 0.05 | -11.59 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2680 s |
| model calls | 43 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18367 s |
| simulation wall time | 2668 s |
| screening simulations | 1551 |
| screening wall time | 949 s |
| value sizing wall time | 1392 s |
| designs proposed / invalid / duplicate | 129 / 0 / 0 |
| structures / passed the screen | 129 / 18 |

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
