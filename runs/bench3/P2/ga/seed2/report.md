# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed2`. Stop reason: **sim_budget**. Selected design: **c0130** (ga-171).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 4.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 5.5 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 4.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 100 | 25 | 2.2e+03 | 27 |
| S2 | search | heavy load | 60 | 100 | 25 | 1e+03 | 27 |
| S3 | search | strong excitation, light load | 120 | 100 | 25 | 1e+04 | 27 |
| S4 | search | weak excitation | 40 | 100 | 25 | 4.7e+03 | 27 |
| S5 | search | low frequency | 50 | 80 | 25 | 3.3e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 100 | 30 | 2.2e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 45 | 100 | 25 | 3.3e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 120 | 21.2 | 1.5e+03 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 100 | 25 | 2.2e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 100 | 25 | 1.5e+03 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -601604 % S4 -2827537 % S6 -1336995 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 547a697fdb7a | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -638103 % S4 -2999080 % S6 -1422274 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | fce7e75218a6 | screen_failed | S2 -64 % S4 -303 % S6 -145 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 714ba2f5010f | screen_failed | S2 -161 % S4 -756 % S6 -359 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | cdeee3a3144d | screen_failed | S2 -220 % S4 -1032 % S6 -1441 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 930307206cf8 | screen_failed | S2 -32 % S4 -149 % S6 -69 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 3c1893acad39 | screen_failed | S2 -959828 % S4 -4511178 % S6 -2111634 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 57e9a5e798e8 | screen_failed | S2 -908966 % S4 -4272141 % S6 -2004971 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 92aa7286aed1 | screen_failed | S2 -204019 % S4 -958890 % S6 -437114 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 68062567e1a1 | screen_failed | S2 -549214 % S4 -2581307 % S6 -1224375 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | 1f6cd5b5aaa9 | screen_failed | S2 -560 % S4 -2634 % S6 -1235 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | a0b4efe688ec | screen_failed | S2 -11 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 6e211cca3bc7 | screen_failed | S2 -560 % S4 -2633 % S6 -1235 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | dbd9c7ff62a7 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 9347bf6add40 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 9f1be4a1c201 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 6fcda2217fad | screen_failed | S2 -849 % S4 -3992 % S6 -1889 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 2931ef3f8a62 | screen_failed | S2 -24 % S4 -114 % S6 -53 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | a050f3408b3a | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 35d251942be8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 5491371688a3 | screen_failed | S2 -11 % S4 -54 % S6 -27 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | ec286adfeba5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 058da781052c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | d6a76343b46b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 714af7296d26 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | b0acb11815c2 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | c9c8d12f1210 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | e51e0a926176 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 0ffca0738253 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | d2a3e4fc73df | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | b3146f330ab5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 263de01a5b28 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 83e296ebed04 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 14813a4672d5 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | a967bf3509ac | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | e8f9422346be | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | b504f67cd164 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | ad5975e3c538 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 59e3632933db | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 5ec7da4065b1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | a1d62ac2fd88 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 38eaf6f96a3e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 54624aedb38c | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | f89820770385 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 1594229b4a00 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 5f9bd3e36896 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 5005f689f320 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 2f3676faba5c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | dd6bf7aacba2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | ecc0d472d9c3 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 20f6fafaaaed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | e75645134ecb | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 6b2f5d777fd2 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | cc58e513bb0f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 6b027b461ab5 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | a03fe3c62e88 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | e6af76dccbdb | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 1232bb6033dc | screen_failed | S2 -11 % S4 -33 % S6 -22 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 250503865cb3 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 5b5e0a468ff4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 018cc44c9cf9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 28ba41d6b586 | screen_failed | S2 -204018 % S4 -958885 % S6 -437112 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | fee703412445 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | ff43f7cfe1b9 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 8bde76876b87 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 6e53d02fd321 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 3be12a5b5740 | screen_failed | S2 -37180 % S4 -174746 % S6 -88046 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 826b3cf53c30 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 5381ebc5c345 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | c4327082411c | screen_failed | S2 -1 % S4 -7 % S6 -38 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 499535aed780 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 9e14ad9741bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 4e765fbdd096 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 0150760e0885 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 62f6aab48c99 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 8029191fb7e8 | screen_failed | S2 8 % S4 6 % S6 11 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 54f6f7a1480b | screen_failed | S2 0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 9db794e06b9c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 2eb3ea842b0b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 0eaa9e1040a6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | a56c33a4832a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 76413f1fd09e | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 1232e21fd2ac | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 7919a4b4d239 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | b644a58673e0 | screen_failed | S2 8 % S4 5 % S6 10 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 420c0a8b4bb1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 5aa3013a429b | screen_failed | S2 2 % S4 7 % S6 5 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | ccd07183a10f | screen_failed | S2 2 % S4 2 % S6 4 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 5f423bce7204 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | b7e8188c897e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | b677c30a5f89 | screen_failed | S2 -1 % S4 -10 % S6 -4 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | f6c7811a58f2 | screen_failed | S2 21 % S4 66 % S6 36 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 94c298835c73 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | e25b64ea92cf | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 8f8168268719 | screen_failed | S2 -10 % S4 -47 % S6 -22 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | c75db51a261f | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | e4fd5fb4dd8e | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 42c543c5802b | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | f57caa8f06c5 | screen_failed | S2 26 % S4 81 % S6 43 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 1e7ff8c27abc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 78a7e8e97632 | screen_failed | S2 -11 % S4 -13 % S6 -7 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 6ac2c5e4d7d1 | screen_failed | S2 -0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 95bf606fb566 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 7b7911531462 | screen_failed | S2 -15 % S4 -72 % S6 -33 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 7a54baf9d7c1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 0df1fe7665ca | screen_failed | S2 19 % S4 53 % S6 31 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 2d6f7be23246 | screen_failed | S2 -1 % S4 -6 % S6 -27 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 76dc879d85bd | screen_failed | S2 -1 % S4 -6 % S6 -20 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | ad171273ed66 | screen_failed | S2 16 % S4 49 % S6 28 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | cbaeef627bc0 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 274c4f8b6923 | screen_failed | S2 9 % S4 6 % S6 12 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 24bcc19f9b38 | screen_failed | S2 1 % S4 5 % S6 3 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 0c750db0ea29 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | eae68238ad25 | screen_failed | S2 -34 % S4 -160 % S6 -109 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | a2230ed52620 | screen_failed | S2 5 % S4 12 % S6 10 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 130cb8c347cb | screen_failed | S2 44 % S4 129 % S6 78 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 9cdb7d8c3a82 | screen_failed | S2 6 % S4 19 % S6 9 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 939dc9d3fb69 | screen_failed | S2 -55 % S4 -258 % S6 -122 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | bfa0a7bbc40e | screen_failed | S2 5 % S4 16 % S6 8 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 18049bf9f104 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | a088c6632777 | screen_failed | S2 4 % S4 15 % S6 5 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 31dcbf4c0fd0 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | a34c2d48624f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 19aa2e064c77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 1e539a02f584 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | bfd5c31c736b | screen_failed | S2 124 % S4 21 % S6 173 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 97fbdbf35f08 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | b3a43a3d7967 | evaluated | S2 68 % S4 204 % S6 123 % | c0001 | 0/6 | -14.50 | underpower / ripple |
| 44 | 1 | ga-130 | new_topology | abc0618d1d2a | screen_failed | S2 -1 % S4 -4 % S6 -11 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 24951c509dd4 | evaluated | S2 92 % S4 263 % S6 161 % | c0002 | 0/6 | -9.19 | underpower / overvoltage / ripple |
| 44 | 3 | ga-132 | new_topology | 1fc9a07e66f1 | screen_failed | S2 -9 % S4 -41 % S6 -19 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | fd0e1f1b2e53 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 9f83b67633b5 | screen_failed | S2 6 % S4 20 % S6 7 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 9f95847748c8 | screen_failed | S2 0 % S4 2 % S6 0 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | 1ff6048bab58 | evaluated | S2 70 % S4 206 % S6 91 % | c0019 | 0/6 | -13.21 | underpower / ripple |
| 46 | 2 | ga-137 | new_topology | a9dd9d6212a1 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 10d5e6b896b0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | b7dae43bbb2e | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 867cc5837da3 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | 6774ea28495e | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 16c8184f0935 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 72d482bfbd07 | screen_failed | S2 28 % S4 83 % S6 47 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | cf3777b0afdb | screen_failed | S2 1 % S4 -0 % S6 2 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 5968ae0bd5b4 | screen_failed | S2 4 % S4 13 % S6 4 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 7291dc07d82f | screen_failed | S2 -1 % S4 -4 % S6 -19 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 9161208d81fb | screen_failed | S2 30 % S4 88 % S6 52 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 706ff168f5dc | screen_failed | S2 2 % S4 2 % S6 4 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | fd1668cc78d4 | screen_failed | S2 18 % S4 25 % S6 19 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 0fb8141a52bc | screen_failed | S2 107 % S4 21 % S6 143 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 8b6459d00bf6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 7f63ff6ac096 | screen_failed | S2 21 % S4 33 % S6 28 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | fabda8c44f03 | screen_failed | S2 1 % S4 3 % S6 0 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | 817ffe69c858 | screen_failed | S2 -3 % S4 -12 % S6 -75 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 500a0bfe3ad6 | evaluated | S2 148 % S4 426 % S6 255 % | c0052 | 0/6 | -10.10 | underpower / overvoltage / not_settled / ripple |
| 52 | 3 | ga-156 | new_topology | 81e45c8474b5 | screen_failed | S2 -1 % S4 -6 % S6 -38 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | ed8d861882b8 | screen_failed | S2 -3 % S4 -13 % S6 -75 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 5ec7dda4088f | screen_failed | S2 42 % S4 119 % S6 78 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | d8eb55c99061 | screen_failed | S2 35 % S4 71 % S6 61 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | f31fee6655ef | screen_failed | S2 104 % S4 22 % S6 135 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | bb5a51dda535 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | e248045e2611 | screen_failed | S2 108 % S4 30 % S6 122 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | ec7b67ef6745 | evaluated | S2 58 % S4 71 % S6 90 % | c0077 | 0/6 | -13.79 | underpower / overvoltage / ripple |
| 55 | 2 | ga-164 | new_topology | 785e64f17ca1 | screen_failed | S2 4 % S4 23 % S6 10 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | 394c1c26c589 | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 10f2d3f64a24 | screen_failed | S2 116 % S4 4 % S6 168 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | c239c4a8b008 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 39520a96b4b1 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | fd9810d1128f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | f38b368515c3 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 0394922dc7d1 | evaluated | S2 191 % S4 566 % S6 350 % | c0094 | 0/6 | -10.01 | underpower / overvoltage / not_settled / ripple |
| 58 | 1 | ga-172 | new_topology | b65bcb3c63c0 | screen_failed | S2 35 % S4 99 % S6 61 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | ccd39cbdacd6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 07e1fd336e18 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | 23e24407eb11 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 9e9d7559224d | screen_failed | S2 -1 % S4 -7 % S6 -22 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | a85fa35fa8a2 | screen_failed | S2 2 % S4 4 % S6 4 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | a828448b377d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | 3106f31e6df5 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | 4ecca9315971 | screen_failed | S2 23 % S4 34 % S6 32 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 5b86ac4730d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | 160f40f114bb | screen_failed | S2 6 % S4 17 % S6 6 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 712e27cc07a5 | screen_failed | S2 50 % S4 312 % S6 171 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0002 | ga-131 | 48 | -9.19 | -1.71 | c0050 | 0/6 |
| c0052 | ga-155 | 48 | -10.10 | 3.62 | c0101 | 0/6 |
| c0094 | ga-171 | 32 | -10.01 | 3.62 | c0130 | 0/6 |

135 designs evaluated on the search conditions, 6 distinct structures (excluding the reference).

## Selected design

**c0130**: ga-171 (origin size, topology 0394922dc7d1)

```
D1 D pzp n2 DSCH
L1 L n2 pzn 1.66e-05
D2 D 0 n2 DSCH
C1 C pzn out 4.7e-05
D3 D n2 pzn DZ33
C2 C pzn out 8.5e-07
D4 D n1 pzp DZ33
D5 D 0 n1 DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.91 | 6.52 | 6.52e+03 | 0.00817 | 6.56 | 9.04 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.66 | 6.17 | 6.17e+03 | 0.00824 | 12.5 | 16.2 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S3 | 6.79 | 14.3 | 1.43e+04 | 0.00699 | 7.34 | 13 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.88 | 4.26 | 4.26e+03 | - | 1.3 | 2.31 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S5 | 3.1 | 6.88 | 6.88e+03 | 0.0101 | 4.92 | 7.16 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 2.34 | 5.33 | 5.33e+03 | 0.0087 | 4.34 | 10 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.13 | 4.81 | 4.81e+03 | 0.00919 | 2.37 | 3.72 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 3.28 | 7.4 | 7.39e+03 | 0.00657 | 12.3 | 15.9 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 7.91 | 16.6 | 1.66e+04 | 0.00687 | 4.53 | 10.9 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.08 | 5.28 | 5.28e+03 | 0.0086 | 5.64 | 28.7 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0130: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 2.91 | >= 4.5 | -0.35 |
| search | S1 | vout_max | 6.52 | <= 5.5 | -0.18 |
| search | S1 | ripple | 6.52 | <= 0.05 | -129.30 |
| search | S2 | vout_min | 2.66 | >= 4.5 | -0.41 |
| search | S2 | vout_max | 6.17 | <= 5.5 | -0.12 |
| search | S2 | ripple | 6.17 | <= 0.05 | -122.33 |
| search | S3 | vout_max | 14.3 | <= 5.5 | -1.60 |
| search | S3 | ripple | 14.3 | <= 0.05 | -284.73 |
| search | S4 | vout_min | 1.88 | >= 4.5 | -0.58 |
| search | S4 | ripple | 4.26 | <= 0.05 | -84.11 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 3.1 | >= 4.5 | -0.31 |
| search | S5 | vout_max | 6.88 | <= 5.5 | -0.25 |
| search | S5 | ripple | 6.88 | <= 0.05 | -136.56 |
| search | S6 | vout_min | 2.34 | >= 4.5 | -0.48 |
| search | S6 | ripple | 5.33 | <= 0.05 | -105.63 |
| heldout | H1 | vout_min | 2.13 | >= 4.5 | -0.53 |
| heldout | H1 | ripple | 4.81 | <= 0.05 | -95.14 |
| heldout | H2 | vout_min | 3.28 | >= 4.5 | -0.27 |
| heldout | H2 | vout_max | 7.4 | <= 5.5 | -0.35 |
| heldout | H2 | ripple | 7.39 | <= 0.05 | -146.89 |
| heldout | H3 | vout_max | 16.6 | <= 5.5 | -2.03 |
| heldout | H3 | ripple | 16.6 | <= 0.05 | -331.83 |
| heldout | H4 | vout_min | 2.08 | >= 4.5 | -0.54 |
| heldout | H4 | ripple | 5.28 | <= 0.05 | -104.67 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2327 s |
| model calls | 62 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16010 s |
| simulation wall time | 2325 s |
| screening simulations | 2199 |
| screening wall time | 1291 s |
| value sizing wall time | 802 s |
| designs proposed / invalid / duplicate | 183 / 0 / 0 |
| structures / passed the screen | 183 / 6 |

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
