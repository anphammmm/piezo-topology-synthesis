# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed8`. Stop reason: **sim_budget**. Selected design: **c0071** (sa-206).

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
| 1 | 1 | sa-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -140446 % S4 -936306 % S6 -308981 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 28f010b64735 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c9654044ecba | screen_failed | S2 -117864 % S4 -785759 % S6 -267028 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 8226aabafc7d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 35c335fc0ce9 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6555655dab81 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | f9418a94fe63 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 985cb5f03af4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 65e0e140861a | screen_failed | S2 4 % S4 -28 % S6 2 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 3599c8c796a1 | screen_failed | S2 9 % S4 -27 % S6 11 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c9af24cb340a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | bee8ef101ec6 | screen_failed | S2 -2 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | cc226508e27b | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 27af44c3edb9 | screen_failed | S2 29 % S4 -26 % S6 48 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 9faa57fcc16a | screen_failed | S2 -6 % S4 -42 % S6 -14 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | a3f8bf0e0831 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | c25924800968 | screen_failed | S2 23 % S4 -28 % S6 32 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 61092c1b35ea | screen_failed | S2 34 % S4 -8 % S6 62 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 2ad414360e07 | screen_failed | S2 8 % S4 -15 % S6 11 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 379beabc62a0 | screen_failed | S2 7 % S4 -17 % S6 10 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | fadb0a1a7839 | screen_failed | S2 19 % S4 11 % S6 30 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 382e83eb326c | screen_failed | S2 24 % S4 12 % S6 39 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 4869e90dad77 | screen_failed | S2 26 % S4 19 % S6 43 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 071c44c851a9 | screen_failed | S2 -5 % S4 -31 % S6 -18 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | cb200db52d3d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | bfa1e890efb7 | screen_failed | S2 7 % S4 -12 % S6 10 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 270bf9ba805f | screen_failed | S2 13 % S4 -20 % S6 18 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 411218bfa431 | screen_failed | S2 17 % S4 -5 % S6 30 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | ad05aaf64f58 | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 310d82c54809 | screen_failed | S2 27 % S4 12 % S6 72 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 22bae8016397 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 82decb12665f | screen_failed | S2 27 % S4 12 % S6 72 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 4ea0e578a856 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 18238ef49f4a | screen_failed | S2 27 % S4 12 % S6 72 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 1d8120d4c78d | screen_failed | S2 27 % S4 12 % S6 71 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 2555ba3e191b | screen_failed | S2 3 % S4 -28 % S6 2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | f28db9efbb94 | screen_failed | S2 18 % S4 -14 % S6 37 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 6029b0839aa8 | screen_failed | S2 26 % S4 12 % S6 70 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | be3b4d932afb | screen_failed | S2 -4 % S4 -29 % S6 -9 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 82079869c2eb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | ae3fa031e39b | screen_failed | S2 32 % S4 42 % S6 85 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 49f39a850691 | screen_failed | S2 21 % S4 15 % S6 59 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | a300de5842e4 | screen_failed | S2 32 % S4 41 % S6 85 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | d9f73c994d14 | screen_failed | S2 32 % S4 42 % S6 85 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 8fd3090f8084 | screen_failed | S2 32 % S4 42 % S6 85 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | badd15934fe4 | screen_failed | S2 32 % S4 42 % S6 85 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 5183f4722013 | screen_failed | S2 27 % S4 42 % S6 57 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 894d35a3d819 | screen_failed | S2 7 % S4 -3 % S6 17 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | d30895996d79 | screen_failed | S2 0 % S4 -4 % S6 0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 81c9d46e1708 | screen_failed | S2 32 % S4 42 % S6 84 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 68d7aada97f3 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 7dc0c0a71411 | screen_failed | S2 -5 % S4 -30 % S6 -12 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 29575139500e | screen_failed | S2 32 % S4 42 % S6 84 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 3fc7b14c83dd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 51120091f546 | screen_failed | S2 32 % S4 42 % S6 85 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 7fab6a42670a | screen_failed | S2 32 % S4 46 % S6 83 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | e320b38fec83 | screen_failed | S2 32 % S4 42 % S6 84 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 9e558c58b4a3 | screen_failed | S2 -0 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 45eedc769bd4 | screen_failed | S2 32 % S4 46 % S6 83 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 4a4b95e910b6 | screen_failed | S2 -5 % S4 -35 % S6 -12 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | db1c9df057c0 | screen_failed | S2 -43808 % S4 -292156 % S6 -107679 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 66bc71a5b683 | screen_failed | S2 32 % S4 46 % S6 83 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | d6d92d10c06d | screen_failed | S2 -15623 % S4 -104192 % S6 -49775 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | b08da6266193 | screen_failed | S2 -5 % S4 -32 % S6 -11 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | d89991ca9d67 | screen_failed | S2 32 % S4 43 % S6 84 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 7d88461b108e | screen_failed | S2 22 % S4 57 % S6 61 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 77fcf66a8243 | screen_failed | S2 32 % S4 44 % S6 84 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 0657d7e8763f | screen_failed | S2 31 % S4 43 % S6 83 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 2e8d117c8ef0 | screen_failed | S2 0 % S4 -30 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | b5561be2f2c9 | screen_failed | S2 32 % S4 44 % S6 84 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 1a25c7f8f3cd | screen_failed | S2 26 % S4 8 % S6 71 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 5efe0d38a9bf | screen_failed | S2 32 % S4 43 % S6 84 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 65532267c3c7 | screen_failed | S2 32 % S4 52 % S6 73 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | aa54af83c524 | screen_failed | S2 -7 % S4 -50 % S6 -19 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | b5aa96802037 | screen_failed | S2 32 % S4 108 % S6 88 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 5f03e2660ac2 | screen_failed | S2 -38167 % S4 -254521 % S6 -93807 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 950f86280033 | screen_failed |  | - | - | - | sim_failed |
| 26 | 3 | sa-078 | new_topology | 749b51ed7de7 | screen_failed | S2 4 % S4 15 % S6 12 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | bebd16dbad41 | screen_failed | S2 32 % S4 52 % S6 73 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 6c4f032dfc2d | screen_failed | S2 31 % S4 41 % S6 72 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | a96ebe5fd22c | evaluated | S2 51 % S4 87 % S6 88 % | c0001 | 0/6 | -0.52 | underpower / overvoltage / ripple |
| 28 | 1 | sa-082 | new_topology | db1410f5749b | screen_failed | S2 -9 % S4 -58 % S6 -20 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 8ab74d921fee | evaluated | S2 51 % S4 88 % S6 88 % | c0002 | 0/6 | -0.52 | underpower / overvoltage / ripple |
| 28 | 3 | sa-084 | new_topology | 5540beedf68d | screen_failed | S2 -14 % S4 -76 % S6 -32 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 8f9ba5c8a71a | screen_failed | S2 35 % S4 -23 % S6 58 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 136eced20498 | evaluated | S2 51 % S4 88 % S6 88 % | c0003 | 0/6 | -0.52 | underpower / overvoltage / ripple |
| 29 | 3 | sa-087 | new_topology | c848677fdba7 | screen_failed | S2 31 % S4 32 % S6 53 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | f03b57f98040 | evaluated | S2 55 % S4 93 % S6 95 % | c0004 | 0/6 | -0.64 | underpower / overvoltage / ripple |
| 30 | 2 | sa-089 | new_topology | 68bbf5bee756 | screen_failed | S2 -44704 % S4 -298115 % S6 -109891 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 07c67d225a6d | screen_failed | S2 49 % S4 76 % S6 87 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 5e117bd1f80d | evaluated | S2 59 % S4 124 % S6 101 % | c0005 | 0/6 | -0.83 | underpower / overvoltage / ripple |
| 31 | 2 | sa-092 | new_topology | 584fd7b52b2d | evaluated | S2 57 % S4 97 % S6 92 % | c0006 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 31 | 3 | sa-093 | new_topology | e6cda1f101d5 | evaluated | S2 55 % S4 93 % S6 95 % | c0007 | 0/6 | -0.64 | underpower / overvoltage / ripple |
| 32 | 1 | sa-094 | new_topology | 1a7e0f41155e | screen_failed | S2 -3 % S4 -26 % S6 -6 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | e40a523617a7 | screen_failed | S2 -8 % S4 -54 % S6 -17 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 5b3e4f375472 | screen_failed | S2 -44770 % S4 -298508 % S6 -110053 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 47eac922041b | evaluated | S2 57 % S4 97 % S6 92 % | c0008 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 33 | 2 | sa-098 | new_topology | f7df6b5dbe3a | evaluated | S2 56 % S4 95 % S6 78 % | c0009 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 33 | 3 | sa-099 | new_topology | afb71848613b | screen_failed | S2 20 % S4 14 % S6 30 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 027c46f77105 | screen_failed | S2 48 % S4 87 % S6 84 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 97701b8aa1ae | evaluated | S2 53 % S4 97 % S6 92 % | c0010 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 34 | 3 | sa-102 | new_topology | 851f3cfd659f | screen_failed | S2 43 % S4 87 % S6 76 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 87182671760a | evaluated | S2 53 % S4 97 % S6 92 % | c0011 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 35 | 2 | sa-104 | new_topology | d60987e26d2e | screen_failed | S2 44 % S4 84 % S6 76 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | b0703c54e1c8 | screen_failed | S2 31 % S4 29 % S6 50 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 4066fbc4875c | evaluated | S2 53 % S4 97 % S6 92 % | c0012 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 36 | 2 | sa-107 | new_topology | 2e1533d13e23 | evaluated | S2 58 % S4 97 % S6 93 % | c0013 | 0/6 | -4.31 | sim_failed / underpower / overvoltage / ripple |
| 36 | 3 | sa-108 | new_topology | d672194354fb | evaluated | S2 53 % S4 97 % S6 92 % | c0014 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 37 | 1 | sa-109 | new_topology | f2ceb44bdb1a | evaluated | S2 61 % S4 162 % S6 92 % | c0015 | 0/6 | -2.28 | overvoltage / ripple / underpower |
| 37 | 2 | sa-110 | new_topology | 389488eccbda | screen_failed | S2 -8 % S4 -54 % S6 -20 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | c2cf34a14553 | evaluated | S2 53 % S4 97 % S6 92 % | c0016 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 38 | 1 | sa-112 | new_topology | 7317b871208e | screen_failed | S2 36 % S4 59 % S6 76 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | d84c7162dca1 | evaluated | S2 57 % S4 128 % S6 98 % | c0017 | 0/6 | -0.46 | underpower / overvoltage / ripple |
| 38 | 3 | sa-114 | new_topology | 06c82f30f5a8 | screen_failed | S2 20 % S4 15 % S6 29 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | c7e7443b93a6 | evaluated | S2 60 % S4 157 % S6 110 % | c0018 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 39 | 2 | sa-116 | new_topology | cc32e4f37999 | screen_failed | S2 25 % S4 29 % S6 44 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | a2e560994c2c | screen_failed | S2 22 % S4 29 % S6 34 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 8234d9d27a32 | evaluated | S2 60 % S4 157 % S6 110 % | c0019 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | 8c3036dbfd49 | evaluated | S2 57 % S4 121 % S6 114 % | c0020 | 0/6 | -0.34 | underpower / overvoltage / ripple |
| 40 | 3 | sa-120 | new_topology | f0fcd09493f1 | evaluated | S2 52 % S4 144 % S6 97 % | c0021 | 0/6 | 0.74 | underpower / overvoltage / ripple |
| 41 | 1 | sa-121 | new_topology | f37119a13e20 | evaluated | S2 60 % S4 157 % S6 108 % | c0022 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 41 | 2 | sa-122 | new_topology | 539565e0570e | evaluated | S2 66 % S4 157 % S6 111 % | c0023 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 41 | 3 | sa-123 | new_topology | b844898157a8 | evaluated | S2 63 % S4 188 % S6 116 % | c0024 | 0/6 | -0.37 | underpower / overvoltage / ripple |
| 42 | 1 | sa-124 | new_topology | 1e8c79f82132 | screen_failed | S2 42 % S4 105 % S6 76 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 8342634c651e | screen_failed | S2 -6 % S4 -40 % S6 -14 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 1e8597fd52f7 | screen_failed | S2 44 % S4 117 % S6 93 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | ab95cb820b67 | evaluated | S2 60 % S4 157 % S6 108 % | c0025 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 43 | 2 | sa-128 | new_topology | 8c17dc93cb71 | evaluated | S2 60 % S4 157 % S6 108 % | c0026 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 43 | 3 | sa-129 | new_topology | 7a973faf4c01 | evaluated | S2 53 % S4 98 % S6 92 % | c0027 | 0/6 | -0.26 | underpower / overvoltage / ripple |
| 44 | 1 | sa-130 | new_topology | dc467b634bd8 | evaluated | S2 60 % S4 157 % S6 110 % | c0028 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 44 | 2 | sa-131 | new_topology | 7ed2c873158a | evaluated | S2 54 % S4 91 % S6 102 % | c0029 | 0/6 | -0.54 | underpower / overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | 2306e9d7a569 | evaluated | S2 58 % S4 144 % S6 106 % | c0030 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 45 | 1 | sa-133 | new_topology | 8487e119f131 | evaluated | S2 61 % S4 144 % S6 104 % | c0031 | 0/6 | 0.80 | underpower / overvoltage / ripple |
| 45 | 2 | sa-134 | new_topology | bca71c6b6f68 | evaluated | S2 60 % S4 161 % S6 107 % | c0032 | 0/6 | -9.31 | sim_failed / underpower / overvoltage / ripple |
| 45 | 3 | sa-135 | new_topology | 685a6b8605fb | screen_failed | S2 43 % S4 105 % S6 91 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | a6382772bedf | evaluated | S2 54 % S4 118 % S6 89 % | c0033 | 0/6 | 0.97 | underpower / overvoltage / ripple |
| 46 | 2 | sa-137 | new_topology | c42017cd46c1 | evaluated | S2 58 % S4 125 % S6 99 % | c0034 | 0/6 | 0.79 | underpower / overvoltage / ripple |
| 46 | 3 | sa-138 | new_topology | a361ea1af064 | evaluated | S2 58 % S4 129 % S6 85 % | c0035 | 0/6 | -0.34 | underpower / overvoltage / ripple |
| 47 | 1 | sa-139 | new_topology | 2d1a36488953 | evaluated | S2 51 % S4 103 % S6 86 % | c0036 | 0/6 | 0.96 | underpower / overvoltage / ripple |
| 47 | 2 | sa-140 | new_topology | 6f7ac530cf36 | evaluated | S2 60 % S4 144 % S6 104 % | c0037 | 0/6 | 0.82 | underpower / overvoltage / ripple |
| 47 | 3 | sa-141 | new_topology | 5d9d2b34ed0d | screen_failed | S2 39 % S4 77 % S6 71 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 836f570a46e4 | screen_failed | S2 49 % S4 103 % S6 85 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | f9d729518ca3 | evaluated | S2 51 % S4 101 % S6 86 % | c0038 | 0/6 | 0.96 | underpower / overvoltage / ripple |
| 48 | 3 | sa-144 | new_topology | bb866d5a7834 | screen_failed | S2 29 % S4 119 % S6 61 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | b033fdf67374 | evaluated | S2 59 % S4 91 % S6 112 % | c0039 | 0/6 | 0.82 | underpower / overvoltage / ripple |
| 49 | 2 | sa-146 | new_topology | ea654326fa0d | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 46064d5716c6 | screen_failed | S2 50 % S4 103 % S6 88 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | eba5a6ceccf5 | screen_failed | S2 49 % S4 87 % S6 83 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 8e7733bc4f78 | screen_failed | S2 33 % S4 75 % S6 62 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 5bfeabd82648 | evaluated | S2 52 % S4 108 % S6 87 % | c0040 | 0/6 | 0.94 | underpower / overvoltage / ripple |
| 51 | 1 | sa-151 | new_topology | e1498ad1f71f | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 2106a8f7ebfb | evaluated | S2 53 % S4 103 % S6 86 % | c0041 | 0/6 | 0.95 | underpower / overvoltage / ripple |
| 51 | 3 | sa-153 | new_topology | beeab555b5ea | screen_failed | S2 47 % S4 67 % S6 83 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 009fab2aba52 | evaluated | S2 54 % S4 103 % S6 89 % | c0042 | 0/6 | -0.27 | underpower / overvoltage / ripple |
| 52 | 2 | sa-155 | new_topology | daa1a26cc566 | evaluated | S2 59 % S4 137 % S6 100 % | c0043 | 0/6 | -0.41 | underpower / overvoltage / ripple |
| 52 | 3 | sa-156 | new_topology | 55cf3324850d | evaluated | S2 52 % S4 99 % S6 84 % | c0044 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 53 | 1 | sa-157 | new_topology | fd6906c92b4e | screen_failed | S2 3 % S4 -13 % S6 3 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | cc740b61f8b1 | evaluated | S2 51 % S4 107 % S6 83 % | c0045 | 0/6 | -0.43 | underpower / overvoltage / ripple |
| 53 | 3 | sa-159 | new_topology | 087a645d3b6c | screen_failed | S2 -15 % S4 -81 % S6 -33 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 7e627860e74e | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 9fbefbe9f02d | screen_failed | S2 47 % S4 48 % S6 87 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | cfb9bd6a3601 | screen_failed | S2 -7 % S4 -43 % S6 -17 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 1f4a3f037a46 | screen_failed | S2 -12 % S4 -80 % S6 -28 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | eb267b8ae251 | evaluated | S2 62 % S4 125 % S6 102 % | c0046 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 55 | 3 | sa-165 | new_topology | a42625462da0 | evaluated | S2 52 % S4 99 % S6 84 % | c0047 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 56 | 1 | sa-166 | new_topology | f3986081dc99 | evaluated | S2 52 % S4 102 % S6 86 % | c0048 | 0/6 | 0.97 | underpower / overvoltage / ripple |
| 56 | 2 | sa-167 | new_topology | 8f98af8e7c9e | screen_failed | S2 46 % S4 69 % S6 74 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 44d601bc5ea6 | screen_failed | S2 4 % S4 -15 % S6 3 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | f51e866f12cd | evaluated | S2 62 % S4 125 % S6 103 % | c0049 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 57 | 2 | sa-170 | new_topology | a298a91509cd | evaluated | S2 53 % S4 104 % S6 87 % | c0050 | 0/6 | 0.96 | underpower / overvoltage / ripple |
| 57 | 3 | sa-171 | new_topology | e6606099127d | evaluated | S2 51 % S4 98 % S6 84 % | c0051 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 58 | 1 | sa-172 | new_topology | 4092b49f3dd4 | evaluated | S2 51 % S4 98 % S6 84 % | c0052 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 58 | 2 | sa-173 | new_topology | 27c16b0dcbf3 | screen_failed | S2 46 % S4 69 % S6 74 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 3ef0f838e3dd | evaluated | S2 51 % S4 98 % S6 84 % | c0053 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 59 | 1 | sa-175 | new_topology | 7f171ea354a6 | screen_failed | S2 44 % S4 59 % S6 75 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | f844939e74d6 | evaluated | S2 52 % S4 100 % S6 85 % | c0054 | 0/6 | 0.97 | underpower / overvoltage / ripple |
| 59 | 3 | sa-177 | new_topology | 3414b441c264 | evaluated | S2 51 % S4 100 % S6 88 % | c0055 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 60 | 1 | sa-178 | new_topology | e8770441194d | screen_failed | S2 50 % S4 104 % S6 84 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | fe693b844622 | evaluated | S2 61 % S4 124 % S6 102 % | c0056 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 60 | 3 | sa-180 | new_topology | aefcdf43be87 | screen_failed | S2 3 % S4 -32 % S6 0 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 1c066324f4cc | evaluated | S2 52 % S4 99 % S6 84 % | c0057 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 61 | 2 | sa-182 | new_topology | 74179cb0e414 | screen_failed | S2 46 % S4 64 % S6 92 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 1876896e0cdc | evaluated | S2 51 % S4 98 % S6 84 % | c0058 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 62 | 1 | sa-184 | new_topology | 6fd2c65c5286 | screen_failed | S2 46 % S4 68 % S6 74 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 3b9eeed2bd58 | evaluated | S2 52 % S4 99 % S6 84 % | c0059 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 62 | 3 | sa-186 | new_topology | b4af5bf8bb6f | evaluated | S2 51 % S4 102 % S6 86 % | c0060 | 0/6 | 0.97 | underpower / overvoltage / ripple |
| 63 | 1 | sa-187 | new_topology | 5ab15474b74f | evaluated | S2 53 % S4 103 % S6 87 % | c0061 | 0/6 | 0.96 | underpower / overvoltage / ripple |
| 63 | 2 | sa-188 | new_topology | af2712f79906 | evaluated | S2 61 % S4 125 % S6 102 % | c0062 | 0/6 | 0.82 | underpower / overvoltage / ripple |
| 63 | 3 | sa-189 | new_topology | 7c99c09b078e | screen_failed | S2 44 % S4 58 % S6 76 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | a3d451ceb871 | evaluated | S2 52 % S4 102 % S6 86 % | c0063 | 0/6 | 0.97 | underpower / overvoltage / ripple |
| 64 | 2 | sa-191 | new_topology | da767d8e1231 | screen_failed | S2 36 % S4 69 % S6 72 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | abddcf7644f5 | evaluated | S2 61 % S4 124 % S6 102 % | c0064 | 0/6 | 0.83 | underpower / overvoltage / ripple |
| 65 | 1 | sa-193 | new_topology | 282daa3619c1 | evaluated | S2 52 % S4 95 % S6 87 % | c0065 | 0/6 | -0.23 | underpower / overvoltage / ripple |
| 65 | 2 | sa-194 | new_topology | 3cd12a11d1fd | screen_failed | S2 20 % S4 24 % S6 31 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 8510b4344f9f | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | e7a01b6c3d2e | evaluated | S2 52 % S4 99 % S6 85 % | c0066 | 0/6 | -10.02 | sim_failed / underpower / overvoltage / ripple |
| 66 | 2 | sa-197 | new_topology | e0bbad5faddf | evaluated | S2 52 % S4 99 % S6 84 % | c0067 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 66 | 3 | sa-198 | new_topology | f71080f575e4 | evaluated | S2 52 % S4 102 % S6 86 % | c0068 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 67 | 1 | sa-199 | new_topology | d0874913900f | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 23bec33d96f9 | screen_failed | S2 50 % S4 95 % S6 83 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | f4b5da87d3f7 | screen_failed | S2 47 % S4 70 % S6 76 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | d29b3b83779f | evaluated | S2 52 % S4 108 % S6 87 % | c0069 | 0/6 | -0.52 | underpower / overvoltage / ripple |
| 68 | 2 | sa-203 | new_topology | 8cbd87c8099a | evaluated | S2 62 % S4 127 % S6 104 % | c0070 | 0/6 | 0.83 | underpower / overvoltage / ripple |
| 68 | 3 | sa-204 | new_topology | 849606e45f24 | screen_failed | S2 -24 % S4 -100 % S6 -54 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 60e464a54696 | screen_failed | S2 10 % S4 8 % S6 15 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 3aec9a1367eb | evaluated | S2 52 % S4 103 % S6 85 % | c0071 | 0/6 | 0.98 | underpower / overvoltage / ripple |
| 69 | 3 | sa-207 | new_topology | 57900d01981b | screen_failed | S2 20 % S4 20 % S6 38 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | a4719ffb0a89 | screen_failed | S2 44 % S4 61 % S6 76 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 6bce78aec90e | evaluated | S2 62 % S4 127 % S6 97 % | c0072 | 0/6 | 0.81 | underpower / overvoltage / ripple |
| 70 | 3 | sa-210 | new_topology | a9c1aff29646 | evaluated | S2 61 % S4 127 % S6 97 % | c0073 | 0/6 | 0.82 | underpower / overvoltage / ripple |
| 71 | 1 | sa-211 | new_topology | a203fb0111fb | screen_failed | S2 48 % S4 103 % S6 84 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 2001f079d75c | screen_failed | S2 48 % S4 51 % S6 89 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 5a421d1cd3cc | screen_failed | S2 20 % S4 26 % S6 32 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

74 designs evaluated on the search conditions, 73 distinct structures (excluding the reference).

## Selected design

**c0071**: sa-206 (origin llm, topology 3aec9a1367eb)

```
L1 L pzn n1 0.00912
D1 D pzn n6 DSCH
S1 S pzp 0 ctrl=G1
D2 D n1 n2 DSCH
D3 D pzp n1 DSI
D4 D out n2 DZ33
C1 C n1 out 6.25e-07
D5 D out n4 DZ33
R1 R n3 n6 7.52e+05
D6 D n5 pzp DSI
D7 D n3 n5 DZ33
C2 C n6 out 2.55e-07
D8 D n7 n6 DSCH
D9 D n4 n7 DSI
L2 L n1 n7 0.000612
G1 SYNC ton=4.74e-05s phase=-0.175 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | -0.143 | 4.03 | 4.13e+03 | 0.00825 | 0.302 | 12.4 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | -0.0548 | 4.1 | 4.04e+03 | 0.00825 | 0.53 | 12.6 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S3 | -1.02 | 7.5 | 8.57e+03 | 0.00825 | 0.627 | 54.8 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S4 | -0.484 | 1.95 | 2.43e+03 | 0.00825 | 0.262 | 3.73 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | -0.216 | 3.91 | 4.11e+03 | 0.0103 | 0.233 | 11.7 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | -0.146 | 3.39 | 3.51e+03 | 0.00825 | 0.238 | 9.28 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | -0.219 | 2.66 | 2.85e+03 | 0.00825 | 0.182 | 5.44 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | -0.0806 | 4.85 | 4.84e+03 | 0.00688 | 0.625 | 18 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | -4.59 | 6.94 | 1.18e+04 | 0.00825 | 2.17 | 77.5 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H4 | -0.0784 | 4.2 | 4.21e+03 | 0.00825 | 0.445 | 14.1 | **FAIL** | **FAIL** | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0071: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | -0.143 | >= 1.8 | -1.08 |
| search | S1 | vout_max | 4.03 | <= 3.6 | -0.12 |
| search | S1 | ripple | 4.13 | <= 0.02 | -205.42 |
| search | S2 | vout_min | -0.0548 | >= 1.8 | -1.03 |
| search | S2 | vout_max | 4.1 | <= 3.6 | -0.14 |
| search | S2 | ripple | 4.04 | <= 0.02 | -201.18 |
| search | S3 | vout_min | -1.02 | >= 1.8 | -1.57 |
| search | S3 | vout_max | 7.5 | <= 3.6 | -1.08 |
| search | S3 | ripple | 8.57 | <= 0.02 | -427.52 |
| search | S4 | vout_min | -0.484 | >= 1.8 | -1.27 |
| search | S4 | ripple | 2.43 | <= 0.02 | -120.32 |
| search | S5 | vout_min | -0.216 | >= 1.8 | -1.12 |
| search | S5 | vout_max | 3.91 | <= 3.6 | -0.09 |
| search | S5 | ripple | 4.11 | <= 0.02 | -204.47 |
| search | S6 | vout_min | -0.146 | >= 1.8 | -1.08 |
| search | S6 | ripple | 3.51 | <= 0.02 | -174.32 |
| heldout | H1 | vout_min | -0.219 | >= 1.8 | -1.12 |
| heldout | H1 | ripple | 2.85 | <= 0.02 | -141.29 |
| heldout | H2 | vout_min | -0.0806 | >= 1.8 | -1.04 |
| heldout | H2 | vout_max | 4.85 | <= 3.6 | -0.35 |
| heldout | H2 | ripple | 4.84 | <= 0.02 | -241.23 |
| heldout | H3 | vout_min | -4.59 | >= 1.8 | -3.55 |
| heldout | H3 | vout_max | 6.94 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 11.8 | <= 0.02 | -589.33 |
| heldout | H4 | vout_min | -0.0784 | >= 1.8 | -1.04 |
| heldout | H4 | vout_max | 4.2 | <= 3.6 | -0.17 |
| heldout | H4 | ripple | 4.21 | <= 0.02 | -209.55 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3493 s |
| model calls | 71 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19914 s |
| simulation wall time | 3490 s |
| screening simulations | 2559 |
| screening wall time | 2359 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 213 / 0 / 0 |
| structures / passed the screen | 213 / 73 |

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
