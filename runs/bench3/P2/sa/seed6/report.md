# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed6`. Stop reason: **sim_budget**. Selected design: **c0048** (sa-181).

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
| 1 | 1 | sa-001 | new_topology | 835b235dec51 | screen_failed | S2 -138216 % S4 -649613 % S6 -313344 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | eb3c5094776e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 977946b9a845 | screen_failed | S2 -562 % S4 -2640 % S6 -1236 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | e184ed04e917 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0a0eb3c00965 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 5917f6f0bf50 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 87addf1f50d5 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | c26405a2f755 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a14f9874ef52 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 77a0c1770657 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 8c0102168fa3 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | cf87876b54ad | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 20230800133f | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 58bbf977853d | screen_failed | S2 -742144 % S4 -3488076 % S6 -1675585 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 8223d6d8a785 | screen_failed | S2 -11 % S4 -53 % S6 -26 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 0f1483d5f7e3 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 52a8b895e01f | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | d287174efa89 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 62f832479706 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 89f6248240d6 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | b520a03b2720 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 47b02482d3a8 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | e5dfa5470faa | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 196473478f3e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 3483b714a739 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 1381915ec29c | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 6464c065e561 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 8c123e7ae12b | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 23cd3d71f2d2 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 912e9bc37431 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | bf3861054f12 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 0047e4f0ed6f | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 4af59ff12a56 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 965dc982dae7 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 2cff6b41b0ef | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 00a659267f08 | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 3eae03efcf94 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | ce583de8d2c4 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | c46dad31825d | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 5ae2301807bc | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | fef85cf96232 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | aed409ae179f | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 935dfd5053bd | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 2fdd4fe4dd46 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | f116ae8c5a50 | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 2dd5f1b6407e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | be12cdeb2e8a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 1b9b540b04e5 | screen_failed | S2 -13 % S4 -59 % S6 -62 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 7e66f2064e63 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | af1b07c9af3d | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 6cc18db8020b | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | c74d027e785b | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 22be1aba5344 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | b6eedc98738b | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 0601281a7a16 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 06d0b0255df2 | screen_failed | S2 -12 % S4 -54 % S6 -25 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | ad45a5c0e2d7 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | dda40ba074bc | screen_failed | S2 -12 % S4 -57 % S6 -13 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 17c5c2ecb14d | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 42f5a53c008e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 459d5300c5ad | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | c176909041ca | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | eae4db2d069a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 8fd579af82b9 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 72db5728afcd | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 12d0878907d5 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 761694930f54 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | ee3a6040a4a5 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 9eaf083e9696 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 651bd8643345 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 92c4956e6b22 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 8957b33c0c5a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 34c0bb943643 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 4ba2e0db432b | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 3e2223104935 | screen_failed | S2 -11 % S4 -52 % S6 -20 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | e443a5d2068d | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 33ee00c270e6 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | bd72b53c3426 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | d69b2fdf40a1 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 48ee75878471 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | d64e3c4cbb1d | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 0d4148112e60 | screen_failed | S2 -12 % S4 -55 % S6 -26 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 5be06a670209 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | b0db6509671c | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | dc191269068c | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 62722c5853eb | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | fc6bb11e4def | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 214bf4b22dee | screen_failed | S2 -12 % S4 -58 % S6 -62 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | f746b77d9689 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 20cf37cbfddb | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 557cf15110f4 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | af5c5ade992c | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | c9ac29cb1adb | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | cb1687e38bb5 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | a35300b2809b | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | f42c250d6b95 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 74dc36e81458 | screen_failed | S4 -52 % S6 -26 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 2a31de017b72 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | ebeba47eabba | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | e814196fa09e | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 1de93e4665ee | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 31df951828b6 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | d6a144a3dca5 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | a459610e09a5 | screen_failed |  | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | a8b38fc4a586 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | ef258ad6b587 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 31b6ab2b40e9 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 9b77cc663084 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 95b4ca13944e | screen_failed | S2 -11 % S4 -52 % S6 -8 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | a22590de3011 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | e499b6983c76 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 656e7130aa72 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 5186feb9da87 | screen_failed | S2 -11 % S4 -52 % S6 -8 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 49501546a10c | screen_failed | S2 -11 % S4 -52 % S6 -13 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 1db27a666bdc | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 7374129f7c5a | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 1f6edde4a0e1 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 38efaabadd50 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | dc728aaeff38 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 1582e292ea24 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 412702a6eb31 | screen_failed |  | - | - | - | sim_failed |
| 41 | 2 | sa-122 | new_topology | 6670bc38d598 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 6086a19fa092 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 62c3065cdc75 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 9abd042bdf2d | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 989890ddcab4 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 8f4552e67579 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 4f8f57d282d6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | c52ea8e7ebd6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 91571c6a7d7e | screen_failed | S2 -11 % S4 -53 % S6 -24 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | bacad0602a34 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 780948980fd6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | ab9188ef9a8c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | f8b87a7e081b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 9a0e145b3eb4 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 3b07977e8aee | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 56116d2e7f72 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 5f0c39cb9a27 | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 7cff73041910 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 6dcff3c0f5c3 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | bc2d76fd31c6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 9a8faf84ff8b | screen_failed | S2 -11 % S4 -53 % S6 -25 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 16060c62f072 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 592bf9e41f71 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 070ce5f8b8a0 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | d0eb0349d34c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | f220af5b327c | screen_failed |  | - | - | - | sim_failed |
| 50 | 1 | sa-148 | new_topology | c681d3e2833b | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | f9ffb079fb4a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 59b48213cc7c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 60b51b822c8f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 8c7e379b9d3c | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 07ba8badea1f | screen_failed | S2 -31135 % S4 -146333 % S6 -71146 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 9c57d3561902 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 9459b6524fac | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | d70ec6997f03 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 27c46797e74a | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 3635fea47056 | screen_failed | S2 -9 % S4 -48 % S6 -23 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | b6c878f86e3f | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | e6fa247f38f4 | screen_failed | S2 -13 % S4 -61 % S6 -63 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | f1c4aeed4f68 | screen_failed | S2 -9 % S4 -48 % S6 -23 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 6bf5d24be5fb | screen_failed | S2 -9 % S4 -46 % S6 -20 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 37c89863fd3d | screen_failed | S2 -9 % S4 -46 % S6 -20 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 1e73bf607d75 | screen_failed | S2 -20 % S4 -88 % S6 -43 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | aac4d406a006 | screen_failed | S2 -9 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | d9faa16b98bc | screen_failed | S2 -9 % S4 -48 % S6 -23 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 91ca0745adbc | screen_failed | S2 -8 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 290c8ee8f61d | screen_failed | S2 -12 % S4 -56 % S6 -26 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 7f5cdb8cf322 | screen_failed | S2 -12 % S4 -57 % S6 -43 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 5086458080fc | screen_failed | S2 -13 % S4 -60 % S6 -63 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 7f719a85ad51 | screen_failed | S2 -13 % S4 -60 % S6 -63 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | b85245a32747 | screen_failed | S2 -9 % S4 -48 % S6 -21 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | fe3d13b385d9 | screen_failed | S2 -13 % S4 -59 % S6 -46 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | ac14eda0a5cd | screen_failed | S2 -9 % S4 -48 % S6 -23 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 001f5bc0835c | screen_failed | S2 -9 % S4 -48 % S6 -23 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 466978a6f4dc | screen_failed | S2 -9 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 9bd1b1f86955 | screen_failed | S2 3 % S4 6 % S6 5 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 238df482b129 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 34a07f6b5382 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 026d8d22eaa5 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 226f6d03ffb3 | evaluated | S2 181 % S4 529 % S6 366 % | c0001 | 0/6 | -12.77 | underpower / overvoltage / not_settled / ripple |
| 61 | 2 | sa-182 | new_topology | 35395e8ade0f | screen_failed | S2 -2 % S4 -9 % S6 38 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | b08dabb6b4d2 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | e685e92ae02e | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 1e40aaacdc0c | screen_failed | S2 4 % S4 12 % S6 28 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 7bd4123a5651 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 5cac378f57f8 | screen_failed | S2 4 % S4 12 % S6 28 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 238e8a71169c | screen_failed | S2 4 % S4 12 % S6 29 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 306340081f78 | screen_failed | S2 4 % S4 11 % S6 29 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 8941ebd15624 | screen_failed | S2 -2 % S4 -9 % S6 -26 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 656b65c21f26 | screen_failed | S2 4 % S4 12 % S6 29 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 7a7a915c20b4 | screen_failed | S2 3 % S4 1 % S6 48 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | c6d163a47679 | screen_failed | S2 4 % S4 12 % S6 29 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | a389ab6b179b | screen_failed | S2 4 % S4 12 % S6 28 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | d4f8064ebda2 | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 06ef568a8457 | screen_failed | S2 4 % S4 12 % S6 26 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 7f5b0669161c | screen_failed | S2 3 % S4 9 % S6 13 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | e8c7510e6430 | screen_failed | S2 4 % S4 12 % S6 30 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 4d0d5d5710cc | screen_failed | S2 4 % S4 12 % S6 29 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 9837618845d3 | screen_failed | S2 4 % S4 12 % S6 26 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 134cf938aa8f | screen_failed | S2 4 % S4 10 % S6 6 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 4423ab68e20a | screen_failed | S2 4 % S4 12 % S6 31 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 365758f9cee2 | screen_failed | S2 4 % S4 12 % S6 51 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | a89fc58271ff | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 7512504870bd | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | c21d7d3422b3 | screen_failed | S2 4 % S4 8 % S6 29 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | f80a0c2d9881 | screen_failed | S2 4 % S4 12 % S6 52 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 8ca67172fc76 | evaluated | S2 70 % S4 192 % S6 138 % | c0050 | 0/6 | -5.20 | underpower / ripple |
| 70 | 2 | sa-209 | new_topology | dd9daff7f89c | screen_failed | S2 4 % S4 13 % S6 54 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | f26ac017726b | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 20cb2e1efeab | evaluated | S2 62 % S4 185 % S6 116 % | c0051 | 0/6 | -6.09 | underpower / overvoltage / ripple |
| 71 | 2 | sa-212 | new_topology | bf4a7fd7ce43 | evaluated | S2 72 % S4 188 % S6 143 % | c0052 | 0/6 | -6.90 | underpower / ripple |
| 71 | 3 | sa-213 | new_topology | fff8d1852ccd | evaluated | S2 59 % S4 157 % S6 120 % | c0053 | 0/6 | -14.43 | underpower / ripple |
| 72 | 1 | sa-214 | new_topology | 712153a3dd98 | screen_failed | S2 3 % S4 4 % S6 6 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 760d9b7116e1 | screen_failed | S2 3 % S4 8 % S6 29 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | f3159adc14eb | screen_failed | S2 55 % S4 15 % S6 90 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-181 | 48 | -12.77 | 5.36 | c0048 | 0/6 |
| c0051 | sa-211 | 16 | -6.09 | -4.05 | c0067 | 0/6 |

70 designs evaluated on the search conditions, 5 distinct structures (excluding the reference).

## Selected design

**c0048**: sa-181 (origin size, topology 226f6d03ffb3)

```
L1 L n5 pzp 0.01
D1 D 0 n8 DSCH
L2 L pzn out 0.000148
D2 D n1 out DZ33
D3 D n4 n2 DZ33
D4 D n3 n5 DSCH
C1 C n4 0 7.11e-10
C2 C n7 n2 1e-10
R1 R n6 n2 2.84e+03
R2 R n7 n6 7.45e+05
C3 C n8 n1 5.17e-08
C4 C n9 n3 1.72e-05
R3 R n9 n8 2.17e+05
D5 D n5 pzp DSI
R4 R n2 n7 42.9
D6 D pzp out DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.26 | 5.58 | 3.87e+03 | 0.0391 | 5.98 | 10.3 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.55 | 4.8 | 3.87e+03 | 0.0604 | 8.98 | 15.9 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 10.2 | 13 | 3.96e+03 | 0.00947 | 10.8 | 19.3 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 2.08 | 4.17 | 3.7e+03 | - | 1.37 | 2.29 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S5 | 3.71 | 6.09 | 3.88e+03 | 0.036 | 4.95 | 8.66 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| S6 | 2.61 | 4.73 | 3.82e+03 | 0.0799 | 4.2 | 8.03 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.35 | 4.51 | 3.75e+03 | 0.29 | 2.35 | 3.89 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 3.52 | 5.88 | 3.93e+03 | 0.025 | 10 | 17.8 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 12.8 | 15.7 | 3.99e+03 | 0.00923 | 7.52 | 16 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 2.75 | 4.84 | 3.99e+03 | 0.0402 | 6.84 | 18.7 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0048: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3.26 | >= 4.5 | -0.28 |
| search | S1 | vout_max | 5.58 | <= 5.5 | -0.01 |
| search | S1 | ripple | 3.87 | <= 0.05 | -76.45 |
| search | S2 | vout_min | 2.55 | >= 4.5 | -0.43 |
| search | S2 | ripple | 3.87 | <= 0.05 | -76.37 |
| search | S3 | vout_max | 13 | <= 5.5 | -1.37 |
| search | S3 | ripple | 3.96 | <= 0.05 | -78.21 |
| search | S4 | vout_min | 2.08 | >= 4.5 | -0.54 |
| search | S4 | ripple | 3.7 | <= 0.05 | -73.01 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 3.71 | >= 4.5 | -0.18 |
| search | S5 | vout_max | 6.09 | <= 5.5 | -0.11 |
| search | S5 | ripple | 3.88 | <= 0.05 | -76.61 |
| search | S6 | vout_min | 2.61 | >= 4.5 | -0.42 |
| search | S6 | ripple | 3.82 | <= 0.05 | -75.44 |
| heldout | H1 | vout_min | 2.35 | >= 4.5 | -0.48 |
| heldout | H1 | ripple | 3.75 | <= 0.05 | -74.06 |
| heldout | H2 | vout_min | 3.52 | >= 4.5 | -0.22 |
| heldout | H2 | vout_max | 5.88 | <= 5.5 | -0.07 |
| heldout | H2 | ripple | 3.93 | <= 0.05 | -77.54 |
| heldout | H3 | vout_max | 15.7 | <= 5.5 | -1.86 |
| heldout | H3 | ripple | 3.99 | <= 0.05 | -78.86 |
| heldout | H4 | vout_min | 2.75 | >= 4.5 | -0.39 |
| heldout | H4 | ripple | 3.99 | <= 0.05 | -78.84 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3013 s |
| model calls | 73 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18550 s |
| simulation wall time | 3010 s |
| screening simulations | 2595 |
| screening wall time | 2279 s |
| value sizing wall time | 476 s |
| designs proposed / invalid / duplicate | 216 / 0 / 0 |
| structures / passed the screen | 216 / 5 |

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
