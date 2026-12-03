# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/ga/seed1`. Stop reason: **sim_budget**. Selected design: **c0162** (ga-087).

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
| 4 | 2 | ga-011 | new_topology | f26ff7d62e5d | screen_failed | S2 47 % S4 51 % S6 88 % | - | - | - | underpower |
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
| 15 | 3 | ga-045 | new_topology | 965a8ebcb61a | evaluated | S2 53 % S4 82 % S6 103 % | c0001 | 0/6 | 10.63 | underpower / overvoltage / ripple |
| 16 | 1 | ga-046 | new_topology | 107e364acb38 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | e99330e37dd2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 38f817b83d22 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | b008e0594a7f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 244e35b7d952 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 178570389ec1 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 7f77f173ceb0 | screen_failed | S2 45 % S4 42 % S6 82 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 299115701536 | screen_failed | S2 -117811 % S4 -785406 % S6 -266908 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 90cb1276eae6 | evaluated | S2 65 % S4 118 % S6 130 % | c0026 | 0/6 | -3.13 | underpower / overvoltage / slow_start / not_settled / ripple |
| 19 | 1 | ga-055 | new_topology | 7363cca6e57c | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 540bcb18bb2d | screen_failed | S2 49 % S4 39 % S6 95 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | cd3195ade104 | screen_failed | S2 40 % S4 60 % S6 76 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 5e092fe8c5e6 | screen_failed | S2 -4 % S4 -37 % S6 -33 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | edbfbca5b5e9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | de5c926bc12c | evaluated | S2 64 % S4 107 % S6 121 % | c0043 | 0/6 | -1.09 | underpower / overvoltage / ripple |
| 21 | 1 | ga-061 | new_topology | 99706ad71ca1 | screen_failed | S2 41 % S4 16 % S6 78 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 45513fd67643 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 570220cf9996 | screen_failed | S2 48 % S4 47 % S6 93 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | c132708d60aa | screen_failed | S2 3 % S4 -36 % S6 -16 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 2743e4c87da9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 97628f6901a9 | screen_failed | S2 -98684 % S4 -657895 % S6 -217105 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | a55a5080a8e9 | screen_failed | S2 23 % S4 44 % S6 54 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | ba51da74080c | evaluated | S2 55 % S4 86 % S6 104 % | c0068 | 0/6 | -0.49 | underpower / overvoltage / ripple |
| 23 | 3 | ga-069 | new_topology | 1e2103f2ea65 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | c4406111eeef | screen_failed | S2 -104 % S4 -695 % S6 -239 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 2707e49a735c | evaluated | S2 59 % S4 89 % S6 117 % | c0077 | 0/6 | 5.63 | underpower / overvoltage / slow_start / not_settled / ripple |
| 24 | 3 | ga-072 | new_topology | 78ef26697c96 | screen_failed | S2 39 % S4 42 % S6 70 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 0e4def478b07 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 5a57835a22d5 | screen_failed | S2 -342 % S4 -2279 % S6 -752 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 6c72890a942f | screen_failed | S2 -5 % S4 -34 % S6 -11 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 7421e97fb48a | screen_failed | S2 47 % S4 80 % S6 84 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 423ab7bb6fc7 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 651e4f0b73d0 | screen_failed | S2 -19 % S4 -132 % S6 -42 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 3c9c506d00c4 | screen_failed | S2 50 % S4 48 % S6 96 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 8055ded5d5f4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | e23775abf349 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 1234bf8bedb9 | screen_failed | S2 47 % S4 51 % S6 89 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | f31c5b5e19dd | screen_failed | S2 30 % S4 37 % S6 79 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 8a4075ac536e | screen_failed | S2 26 % S4 -31 % S6 35 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 0aa92ee21f0d | screen_failed | S2 -3 % S4 -25 % S6 -7 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | eb63d32a3ac9 | evaluated | S2 76 % S4 182 % S6 153 % | c0118 | 0/6 | -3.68 | underpower / overvoltage / slow_start / not_settled / ripple |
| 29 | 3 | ga-087 | new_topology | 72e3757db4cf | evaluated | S2 62 % S4 125 % S6 121 % | c0119 | 0/6 | 12.10 | underpower / overvoltage / slow_start / ripple |
| 30 | 1 | ga-088 | new_topology | 1df937988e13 | evaluated | S2 67 % S4 143 % S6 129 % | c0128 | 0/6 | -1.33 | underpower / overvoltage / ripple |
| 30 | 2 | ga-089 | new_topology | 37844ce823cf | screen_failed | S2 47 % S4 51 % S6 89 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 73a5173ea554 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 40cbacdfd129 | screen_failed | S2 -22 % S4 -144 % S6 -47 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 0e085ae7829f | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 5192625d27be | screen_failed | S2 -26 % S4 -173 % S6 -59 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | f3af92e09ccc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | 00be83e1c8d9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | d4632066833e | screen_failed | S2 -15 % S4 -103 % S6 -33 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 81571859f2ff | screen_failed | S2 -3 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 32b52cab66f5 | evaluated | S2 58 % S4 82 % S6 115 % | c0153 | 0/6 | 8.45 | underpower / overvoltage / not_settled / ripple |
| 33 | 3 | ga-099 | new_topology | 521cd6d37081 | screen_failed | S2 37 % S4 -21 % S6 69 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 13b543c2d41c | screen_failed | S2 39 % S4 38 % S6 68 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 0d0b1d2cc287 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | cccb6c3bfe3e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 0204f88fde14 | screen_failed | S2 -46 % S4 -309 % S6 -107 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 42495c622611 | screen_failed | S2 40 % S4 8 % S6 75 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 8481e26e49e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 18374ba15cce | evaluated | S2 53 % S4 100 % S6 97 % | c0178 | 0/6 | -0.71 | underpower / overvoltage / ripple |
| 36 | 2 | ga-107 | new_topology | 97d9ce6cd82e | screen_failed | S2 40 % S4 8 % S6 75 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | cfc59df0e0c6 | screen_failed | S2 -21 % S4 -140 % S6 -46 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | cf512ba2d3d2 | screen_failed | S2 39 % S4 38 % S6 68 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 786bce17ccfc | screen_failed | S2 12 % S4 15 % S6 21 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | e2cd0212bdde | screen_failed | S2 -85 % S4 -568 % S6 -188 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 3405db968275 | screen_failed | S2 -3 % S4 -34 % S6 -8 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 4454c2976393 | screen_failed | S2 37 % S4 36 % S6 66 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 1f2b14b96c06 | screen_failed | S2 -4 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 61108f2e54e1 | screen_failed | S2 -5 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 6825798abe9a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 513a402a8de7 | screen_failed | S2 47 % S4 106 % S6 91 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 7bab8cde120d | screen_failed | S2 -53 % S4 -352 % S6 -131 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | dbbb183d22af | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | f1289ddca6e3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 3f5a64e8f714 | screen_failed | S2 -127848 % S4 -852363 % S6 -281267 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 670386a1625f | screen_failed | S2 38 % S4 37 % S6 67 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | b0e446ea1a13 | screen_failed | S2 47 % S4 51 % S6 89 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | d77ea2aad62f | screen_failed | S2 -6 % S4 -36 % S6 -12 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | a2b162d6cace | screen_failed | S2 -4 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 63e15e162509 | evaluated | S2 58 % S4 88 % S6 114 % | c0227 | 0/6 | 8.01 | underpower / overvoltage / not_settled / ripple |
| 43 | 1 | ga-127 | new_topology | 8a08cac3fb05 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | c2c05b03bcc9 | screen_failed | S2 5 % S4 -33 % S6 -1 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | c2f2e47131b8 | screen_failed | S2 -24 % S4 -140 % S6 -53 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-045 | 48 | 10.63 | 15.20 | c0023 | 0/6 |
| c0026 | ga-054 | 48 | -3.13 | 15.21 | c0090 | 0/6 |
| c0077 | ga-071 | 48 | 5.63 | 15.10 | c0187 | 0/6 |
| c0119 | ga-087 | 48 | 12.10 | 15.26 | c0162 | 0/6 |
| c0153 | ga-098 | 40 | 8.45 | 15.22 | c0223 | 0/6 |

244 designs evaluated on the search conditions, 11 distinct structures (excluding the reference).

## Selected design

**c0162**: ga-087 (origin size, topology 72e3757db4cf)

```
L1 L 0 pzp 0.000305
C1 C out pzp 1.46e-07
R1 R pzp 0 3.15
D1 D pzp 0 DSI
C2 C pzp pzn 1.74e-09
D2 D pzp pzn DSI
S1 S pzn out ctrl=G1
G1 SYNC ton=9.08e-06s phase=-0.0275 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.4 | 2.67 | 531 | 0.0397 | 17.5 | 35.7 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.44 | 1.81 | 689 | 0.0997 | 14 | 41.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 9.48 | 9.65 | 329 | 0.0197 | 40.9 | 55 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.15 | 2.24 | 181 | 0.0797 | 4.63 | 8.45 | ok | ok | **FAIL** | ok | ok |
| S5 | 2.55 | 2.81 | 506 | 0.0497 | 13.9 | 27.7 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.21 | 2.47 | 492 | 0.0397 | 14.9 | 28.7 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.93 | 2.09 | 315 | 0.0697 | 7.96 | 15.7 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.28 | 2.6 | 618 | 0.0331 | 23.7 | 54.7 | ok | ok | **FAIL** | ok | ok |
| H3 | 12.9 | 13 | 123 | 0.0297 | 16.7 | 28.4 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.8 | 2.15 | 651 | 0.0397 | 16.5 | 40.8 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0162: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | ripple | 0.531 | <= 0.02 | -25.53 |
| search | S2 | vout_min | 1.44 | >= 1.8 | -0.20 |
| search | S2 | ripple | 0.689 | <= 0.02 | -33.43 |
| search | S3 | vout_max | 9.65 | <= 3.6 | -1.68 |
| search | S3 | ripple | 0.329 | <= 0.02 | -15.45 |
| search | S4 | ripple | 0.181 | <= 0.02 | -8.06 |
| search | S5 | ripple | 0.506 | <= 0.02 | -24.31 |
| search | S6 | ripple | 0.492 | <= 0.02 | -23.61 |
| heldout | H1 | ripple | 0.315 | <= 0.02 | -14.75 |
| heldout | H2 | ripple | 0.618 | <= 0.02 | -29.89 |
| heldout | H3 | vout_max | 13 | <= 3.6 | -2.61 |
| heldout | H3 | ripple | 0.123 | <= 0.02 | -5.15 |
| heldout | H4 | ripple | 0.651 | <= 0.02 | -31.53 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2694 s |
| model calls | 44 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18898 s |
| simulation wall time | 2692 s |
| screening simulations | 1551 |
| screening wall time | 928 s |
| value sizing wall time | 1504 s |
| designs proposed / invalid / duplicate | 129 / 0 / 0 |
| structures / passed the screen | 129 / 11 |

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
