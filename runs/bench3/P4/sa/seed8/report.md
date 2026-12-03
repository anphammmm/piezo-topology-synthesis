# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed8`. Stop reason: **time_budget**. Selected design: **c0170** (sa-101).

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
| S2 | search | low frequency, mid load | 25 | 50 | 25 | 680 | 27 |
| S3 | search | high frequency, small Cp, light load | 100 | 200 | 17.5 | 4.7e+03 | 27 |
| S4 | search | low frequency, large Cp | 25 | 50 | 32.5 | 1e+03 | 27 |
| S5 | search | high frequency, large Cp, heavy load | 100 | 200 | 32.5 | 150 | 27 |
| S6 | search | hot, heavy load | 50 | 100 | 25 | 200 | 85 |
| H1 | held-out | 75 Hz, Cp +12 % | 37.5 | 75 | 28 | 470 | 27 |
| H2 | held-out | 150 Hz, Cp -20 % | 75 | 150 | 20 | 220 | 27 |
| H3 | held-out | 200 Hz, strong, open load, cold | 120 | 200 | 17.5 | 1e+04 | -20 |
| H4 | held-out | 60 Hz, Cp +20 %, warm | 30 | 60 | 30 | 470 | 70 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -636688 % S4 -936306 % S6 -187261 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 28f010b64735 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c9654044ecba | screen_failed | S2 -534313 % S4 -785755 % S6 -165414 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 8226aabafc7d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 35c335fc0ce9 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6555655dab81 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | f9418a94fe63 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 985cb5f03af4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 65e0e140861a | screen_failed | S2 -0 % S4 -18 % S6 7 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 3599c8c796a1 | screen_failed | S2 12 % S4 -10 % S6 17 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c9af24cb340a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | bee8ef101ec6 | screen_failed | S2 -13 % S4 -28 % S6 -1 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | cc226508e27b | screen_failed | S2 -18 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 27af44c3edb9 | screen_failed | S2 59 % S4 26 % S6 51 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 9faa57fcc16a | screen_failed | S2 -23 % S4 -34 % S6 -8 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | a3f8bf0e0831 | screen_failed | S2 -22 % S4 -32 % S6 -8 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | c25924800968 | screen_failed | S2 45 % S4 1 % S6 41 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 61092c1b35ea | screen_failed | S2 71 % S4 47 % S6 58 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 2ad414360e07 | screen_failed | S2 9 % S4 -6 % S6 13 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 379beabc62a0 | screen_failed | S2 55 % S4 32 % S6 52 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | fadb0a1a7839 | screen_failed | S2 34 % S4 18 % S6 29 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | fbb50dfd3571 | screen_failed | S2 55 % S4 32 % S6 52 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 68426ec5d8da | screen_failed | S2 47 % S4 40 % S6 41 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 6b415b0f4173 | screen_failed | S2 -20 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 906aaeb5192b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 403038f41ddd | screen_failed | S2 -19 % S4 -28 % S6 6 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | d9c97209e992 | screen_failed | S2 14 % S4 -6 % S6 20 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | dc77b72381e3 | screen_failed | S2 16 % S4 -4 % S6 20 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 550ac1ac14ad | screen_failed | S2 10 % S4 -12 % S6 13 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | fdb97e9038ca | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | a482bc8c1cf2 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | ada36b09d412 | screen_failed | S2 6 % S4 -18 % S6 13 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 77093b60e55b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 7ba9d6655e00 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 02bb7d2f038d | screen_failed | S2 83 % S4 22 % S6 70 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 37b2992d552e | screen_failed | S2 6 % S4 -18 % S6 13 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 48d64bf1c37e | screen_failed | S2 2 % S4 -28 % S6 12 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 71bfa0158b02 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 75e403e16284 | screen_failed | S2 85 % S4 22 % S6 71 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | a5e0cb01195d | screen_failed | S2 83 % S4 22 % S6 68 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 612d6b233b51 | screen_failed | S2 84 % S4 22 % S6 71 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 5c22c0544c5c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | e015d096b7b8 | screen_failed | S2 71 % S4 12 % S6 64 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | cedca8c9ec28 | screen_failed | S2 84 % S4 22 % S6 71 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 784cae18d7d2 | screen_failed | S2 48 % S4 14 % S6 38 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | d73a28ab6eea | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 81ad403f2da6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 816a25c6f7b5 | evaluated | S2 139 % S4 118 % S6 97 % | c0001 | 0/6 | -4.85 | underpower / overvoltage / ripple |
| 17 | 1 | sa-049 | new_topology | 2d90fec4e68b | screen_failed |  | - | - | - | sim_failed |
| 17 | 2 | sa-050 | new_topology | 577d6cb151a4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | ce90d1a6c01d | evaluated | S2 146 % S4 121 % S6 100 % | c0002 | 0/6 | -3.69 | underpower / ripple |
| 18 | 1 | sa-052 | new_topology | 2eed6a50930a | screen_failed | S2 47 % S4 57 % S6 33 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 32fe802cb6c9 | screen_failed | S2 67 % S4 91 % S6 44 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | d4604e75a7fc | screen_failed | S2 -18 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 7ca51553fca4 | screen_failed | S2 56 % S4 22 % S6 39 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | c652d8d8f3ae | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | a47adb95fcd5 | screen_failed | S2 -64 % S4 -61 % S6 -38 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | fc84e28d0f75 | evaluated | S2 136 % S4 136 % S6 84 % | c0003 | 0/6 | -1.18 | underpower / overvoltage / not_settled / ripple |
| 20 | 2 | sa-059 | new_topology | 3484c949ffff | screen_failed | S2 49 % S4 22 % S6 34 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 9fe6d4a7f8ed | screen_failed | S2 16 % S4 -10 % S6 14 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | eb90d79df25d | evaluated | S2 124 % S4 113 % S6 76 % | c0012 | 0/6 | -6.56 | underpower / overvoltage / ripple |
| 21 | 2 | sa-062 | new_topology | 076ac44dd3bc | evaluated | S2 136 % S4 136 % S6 84 % | c0013 | 0/6 | 7.40 | underpower / overvoltage / ripple |
| 21 | 3 | sa-063 | new_topology | f70994a6a29e | evaluated | S2 110 % S4 89 % S6 80 % | c0014 | 0/6 | -6.90 | overvoltage / not_settled / ripple / underpower |
| 22 | 1 | sa-064 | new_topology | b4e919a7771a | evaluated | S2 136 % S4 136 % S6 84 % | c0023 | 0/6 | 6.19 | underpower / overvoltage / not_settled / ripple |
| 22 | 2 | sa-065 | new_topology | fd15a7640cfe | evaluated | S2 136 % S4 136 % S6 84 % | c0024 | 0/6 | 0.38 | sim_failed / underpower / overvoltage / ripple |
| 22 | 3 | sa-066 | new_topology | 41f5df9ebb2f | evaluated | S2 122 % S4 118 % S6 81 % | c0025 | 0/6 | 7.33 | underpower / overvoltage / ripple |
| 23 | 1 | sa-067 | new_topology | 357983fea05d | screen_failed | S2 -17 % S4 -26 % S6 14 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | efc1033bd8b5 | screen_failed | S2 -21 % S4 -31 % S6 -5 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | c3a3375e8bf5 | evaluated | S2 113 % S4 108 % S6 79 % | c0034 | 0/6 | 6.33 | underpower / overvoltage / ripple |
| 24 | 1 | sa-070 | new_topology | 3ebd54776704 | evaluated | S2 117 % S4 113 % S6 80 % | c0043 | 0/6 | 4.01 | underpower / overvoltage / ripple |
| 24 | 2 | sa-071 | new_topology | e369b399c120 | evaluated | S2 120 % S4 116 % S6 81 % | c0044 | 0/6 | 0.26 | sim_failed / underpower / overvoltage / ripple |
| 24 | 3 | sa-072 | new_topology | 4cc53bad5d64 | evaluated | S2 123 % S4 119 % S6 81 % | c0045 | 0/6 | 7.35 | underpower / overvoltage / ripple |
| 25 | 1 | sa-073 | new_topology | bfbddc587b6c | evaluated | S2 128 % S4 126 % S6 82 % | c0054 | 0/6 | 2.27 | underpower / overvoltage / ripple |
| 25 | 2 | sa-074 | new_topology | c8938367ad76 | evaluated | S2 119 % S4 115 % S6 80 % | c0055 | 0/6 | 4.82 | underpower / overvoltage / ripple |
| 25 | 3 | sa-075 | new_topology | 64f26ddb255a | screen_failed | S2 -21 % S4 -30 % S6 -5 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 46b1b573598b | evaluated | S2 107 % S4 95 % S6 88 % | c0064 | 0/6 | 7.03 | underpower / overvoltage / ripple |
| 26 | 2 | sa-077 | new_topology | d409a6554a38 | evaluated | S2 122 % S4 119 % S6 81 % | c0065 | 0/6 | -2.23 | sim_failed / underpower / overvoltage / not_settled / ripple |
| 26 | 3 | sa-078 | new_topology | 1a1491c0a3b5 | evaluated | S2 114 % S4 108 % S6 79 % | c0066 | 0/6 | 7.28 | underpower / overvoltage / ripple |
| 27 | 1 | sa-079 | new_topology | c9f78c579f62 | evaluated | S2 136 % S4 136 % S6 84 % | c0075 | 0/6 | 7.40 | underpower / overvoltage / ripple |
| 27 | 2 | sa-080 | new_topology | 92c6571853e7 | evaluated | S2 146 % S4 172 % S6 94 % | c0076 | 0/6 | -3.36 | underpower / overvoltage / ripple |
| 27 | 3 | sa-081 | new_topology | ec94538a4057 | evaluated | S2 115 % S4 110 % S6 80 % | c0077 | 0/6 | 0.14 | underpower / overvoltage / ripple |
| 28 | 1 | sa-082 | new_topology | 1adbeaa85127 | evaluated | S2 124 % S4 113 % S6 76 % | c0086 | 0/6 | 7.24 | underpower / overvoltage / ripple |
| 28 | 2 | sa-083 | new_topology | 12bf715424be | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | a3ce7e2f0946 | screen_failed | S2 -18 % S4 -30 % S6 15 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | e30adad06788 | evaluated | S2 124 % S4 113 % S6 76 % | c0095 | 0/6 | 3.38 | underpower / overvoltage / not_settled / ripple |
| 29 | 2 | sa-086 | new_topology | 2529db7eb5af | evaluated | S2 124 % S4 113 % S6 76 % | c0096 | 0/6 | 8.20 | underpower / overvoltage / ripple |
| 29 | 3 | sa-087 | new_topology | 93e7a1231f2d | screen_failed | S2 42 % S4 20 % S6 29 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | dc36571cefc4 | evaluated | S2 115 % S4 95 % S6 85 % | c0105 | 0/6 | 7.99 | underpower / overvoltage / not_settled / ripple |
| 30 | 2 | sa-089 | new_topology | 93f2e1adecd6 | evaluated | S2 162 % S4 186 % S6 93 % | c0106 | 0/6 | -4.20 | underpower / overvoltage / ripple |
| 30 | 3 | sa-090 | new_topology | 3083c36e589f | evaluated | S2 124 % S4 113 % S6 76 % | c0107 | 0/6 | 3.70 | underpower / overvoltage / not_settled / ripple |
| 31 | 1 | sa-091 | new_topology | 1b59503c4f50 | screen_failed | S2 27 % S4 -18 % S6 32 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | a2afac8e9251 | screen_failed | S2 -19 % S4 -28 % S6 5 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 9d29dd3e2c07 | evaluated | S2 115 % S4 95 % S6 85 % | c0116 | 0/6 | 2.96 | sim_failed / underpower / ripple |
| 32 | 1 | sa-094 | new_topology | 15e97cae3bae | evaluated | S2 115 % S4 95 % S6 85 % | c0125 | 0/6 | 7.47 | underpower / overvoltage / not_settled / ripple |
| 32 | 2 | sa-095 | new_topology | bb0cd565f09f | evaluated | S2 115 % S4 95 % S6 86 % | c0126 | 0/6 | 7.60 | underpower / ripple |
| 32 | 3 | sa-096 | new_topology | 817ee7aa2947 | evaluated | S2 115 % S4 95 % S6 84 % | c0127 | 0/6 | 7.11 | underpower / overvoltage / not_settled / ripple |
| 33 | 1 | sa-097 | new_topology | c9d71e3004ad | evaluated | S2 115 % S4 95 % S6 85 % | c0136 | 0/6 | 9.03 | underpower / overvoltage / ripple |
| 33 | 2 | sa-098 | new_topology | cb45e19c5644 | evaluated | S2 115 % S4 95 % S6 85 % | c0137 | 0/6 | 7.99 | underpower / overvoltage / not_settled / ripple |
| 33 | 3 | sa-099 | new_topology | cca1d71ed188 | evaluated | S2 115 % S4 95 % S6 85 % | c0138 | 0/6 | 7.99 | underpower / overvoltage / not_settled / ripple |
| 34 | 1 | sa-100 | new_topology | e93ba743d1ba | screen_failed | S2 27 % S4 -18 % S6 32 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | c00834c6faf3 | evaluated | S2 115 % S4 95 % S6 84 % | c0147 | 0/6 | 9.15 | underpower / overvoltage / ripple |
| 34 | 3 | sa-102 | new_topology | ab7176c69b1b | screen_failed | S2 26 % S4 -26 % S6 31 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 4a7c9827b65d | evaluated | S2 153 % S4 168 % S6 103 % | c0156 | 0/6 | -4.16 | underpower / overvoltage / ripple |
| 35 | 2 | sa-104 | new_topology | 91a521efb7bd | evaluated | S2 140 % S4 142 % S6 132 % | c0157 | 0/6 | 8.07 | underpower / overvoltage / ripple |
| 35 | 3 | sa-105 | new_topology | b510b6d21b75 | screen_failed | S2 -12 % S4 -28 % S6 38 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | b1e72396a51f | evaluated | S2 115 % S4 95 % S6 84 % | c0166 | 0/6 | 7.44 | underpower / overvoltage / not_settled / ripple |
| 36 | 2 | sa-107 | new_topology | e718ebedb72a | evaluated | S2 115 % S4 94 % S6 83 % | c0167 | 0/6 | 9.23 | underpower / overvoltage / ripple |
| 36 | 3 | sa-108 | new_topology | a8e618c9fef6 | evaluated | S2 115 % S4 95 % S6 84 % | c0168 | 0/6 | 9.24 | underpower / overvoltage / ripple |
| 37 | 1 | sa-109 | new_topology | 2ffadeb2eb5a | evaluated | S2 115 % S4 95 % S6 85 % | c0177 | 0/6 | 3.79 | underpower / overvoltage / ripple |
| 37 | 2 | sa-110 | new_topology | f8bbaee430e8 | evaluated | S2 115 % S4 95 % S6 84 % | c0178 | 0/6 | 9.26 | underpower / overvoltage / ripple |
| 37 | 3 | sa-111 | new_topology | 6dbfcab06329 | screen_failed | S2 -20 % S4 -29 % S6 -7 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 78073ee7e872 | screen_failed | S2 -12 % S4 -25 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 4c2930160dbf | evaluated | S2 115 % S4 95 % S6 85 % | c0187 | 0/6 | 7.39 | underpower / overvoltage / not_settled / ripple |
| 38 | 3 | sa-114 | new_topology | 1225f6305479 | evaluated | S2 115 % S4 95 % S6 84 % | c0188 | 0/6 | 8.23 | underpower / overvoltage / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0003 | sa-058 | 8 | -1.18 | 1.07 | c0009 | 0/6 |
| c0013 | sa-062 | 48 | 7.40 | 9.38 | c0037 | 0/6 |
| c0075 | sa-079 | 48 | 7.40 | 9.42 | c0130 | 0/6 |
| c0136 | sa-097 | 8 | 9.03 | 9.05 | c0142 | 0/6 |
| c0147 | sa-101 | 32 | 9.15 | 9.60 | c0170 | 0/6 |

189 designs evaluated on the search conditions, 44 distinct structures (excluding the reference).

## Selected design

**c0170**: sa-101 (origin size, topology c00834c6faf3)

```
C1 C out n1 1.61e-05
D1 D pzn out DZ33
S1 S pzp n5 ctrl=G1
D2 D n1 pzn DZ33
D3 D pzp n1 DSI
C2 C out n3 1.45e-08
L1 L n2 0 0.00323
C3 C n3 n4 1.24e-06
D4 D pzp n4 DZ33
S2 S n5 n2 ctrl=G1
R1 R pzp n6 9.01e+06
D5 D n5 n3 DSI
D6 D n2 pzp DSI
R2 R 0 n5 2.61e+03
C4 C n6 pzp 2.48e-05
G1 SYNC ton=4.01e-06s phase=-0.25 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.12 | 3.3 | 3.47e+03 | 0.00781 | 9.29 | 21.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.06 | 3.27 | 3.61e+03 | 0.0155 | 4.51 | 11.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.98 | 5.08 | 5.89e+03 | 0.00361 | 1.8 | 39.6 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 0.742 | 2.67 | 3.15e+03 | 0.0167 | 2.02 | 5.23 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 0.759 | 2.41 | 2.49e+03 | 0.00428 | 9.93 | 22.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.15 | 3.28 | 3.38e+03 | 0.0075 | 15.1 | 28.1 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.986 | 3.02 | 3.25e+03 | 0.0107 | 5.47 | 14.5 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.42 | 3.91 | 4.03e+03 | 0.00497 | 20.2 | 46.9 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 2.16 | 5.73 | 6.87e+03 | 0.00365 | 1.06 | 53.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 0.996 | 2.98 | 3.2e+03 | 0.0132 | 5.33 | 10.8 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0170: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.12 | >= 1.8 | -0.38 |
| search | S1 | ripple | 3.47 | <= 0.05 | -68.31 |
| search | S2 | vout_min | 1.06 | >= 1.8 | -0.41 |
| search | S2 | ripple | 3.61 | <= 0.05 | -71.15 |
| search | S3 | vout_max | 5.08 | <= 3.6 | -0.41 |
| search | S3 | ripple | 5.89 | <= 0.05 | -116.78 |
| search | S4 | vout_min | 0.742 | >= 1.8 | -0.59 |
| search | S4 | ripple | 3.15 | <= 0.05 | -61.90 |
| search | S5 | vout_min | 0.759 | >= 1.8 | -0.58 |
| search | S5 | ripple | 2.49 | <= 0.05 | -48.71 |
| search | S6 | vout_min | 1.15 | >= 1.8 | -0.36 |
| search | S6 | ripple | 3.38 | <= 0.05 | -66.56 |
| heldout | H1 | vout_min | 0.986 | >= 1.8 | -0.45 |
| heldout | H1 | ripple | 3.25 | <= 0.05 | -63.95 |
| heldout | H1 | settled | 0.0306 | <= 0.02 | -0.53 |
| heldout | H2 | vout_min | 1.42 | >= 1.8 | -0.21 |
| heldout | H2 | vout_max | 3.91 | <= 3.6 | -0.09 |
| heldout | H2 | ripple | 4.03 | <= 0.05 | -79.50 |
| heldout | H3 | vout_max | 5.73 | <= 3.6 | -0.59 |
| heldout | H3 | ripple | 6.87 | <= 0.05 | -136.36 |
| heldout | H3 | settled | 0.0287 | <= 0.02 | -0.44 |
| heldout | H4 | vout_min | 0.996 | >= 1.8 | -0.45 |
| heldout | H4 | ripple | 3.2 | <= 0.05 | -62.93 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3799 s |
| model calls | 38 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2673 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20778 s |
| simulation wall time | 3797 s |
| screening simulations | 1371 |
| screening wall time | 1392 s |
| value sizing wall time | 1618 s |
| designs proposed / invalid / duplicate | 114 / 0 / 0 |
| structures / passed the screen | 114 / 44 |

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
