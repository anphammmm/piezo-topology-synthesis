# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed6`. Stop reason: **time_budget**. Selected design: **c0237** (ga-106).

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
| 1 | 1 | ga-001 | new_topology | 835b235dec51 | screen_failed | S2 -315 % S4 -463 % S6 -179 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | eb3c5094776e | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | 977946b9a845 | screen_failed | S2 -206 % S4 -303 % S6 -116 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | b9ddbcab0fc0 | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 8ce09a646ffa | screen_failed | S2 -112987 % S4 -166167 % S6 -33301 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | eec1254b9e8d | screen_failed | S2 -436 % S4 -673 % S6 -302 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | fa6c7b10f333 | screen_failed | S2 -217917 % S4 -320466 % S6 -77742 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 2e1314fe97a6 | screen_failed | S2 -356 % S4 -564 % S6 -223 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | 19ef87fe298f | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | f5390652b735 | screen_failed | S2 -4 % S4 -6 % S6 -95 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 8990a4f265a9 | screen_failed | S2 36 % S4 -14 % S6 30 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | e64f6a68fe9a | screen_failed | S2 -369501 % S4 -543383 % S6 -114013 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 99f74d8f3f65 | screen_failed | S2 -536 % S4 -819 % S6 -324 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 14944a99b931 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 558a263b586d | screen_failed | S2 -194 % S4 -285 % S6 -112 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | ee8c6d527baa | screen_failed | S2 40 % S4 -5 % S6 32 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ca9be18235a8 | screen_failed | S2 -96 % S4 -141 % S6 -49 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 549bda589615 | screen_failed | S2 -2187 % S4 -3258 % S6 -1281 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 8de2ee3041fd | screen_failed | S2 -207013 % S4 -304431 % S6 -73846 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 074864eb2b6a | screen_failed | S2 -616596 % S4 -906759 % S6 -181352 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 3356e5b8cfca | screen_failed | S2 -24611 % S4 -36201 % S6 -7281 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 0c1078f87ddc | screen_failed | S2 43 % S4 2 % S6 -12 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | ae5a20d04883 | screen_failed | S2 -22 % S4 -32 % S6 -53 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | b200fe30f506 | screen_failed | S2 -88 % S4 -130 % S6 -93 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | c69726bc06ad | screen_failed | S2 -70 % S4 -111 % S6 -80 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 4fa078ea278d | screen_failed | S2 -83 % S4 -132 % S6 -44 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | ab8eeb2762e2 | screen_failed | S2 -35 % S4 -51 % S6 -63 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | b48c11d7e093 | screen_failed | S2 -57 % S4 -89 % S6 -72 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | cbef61e1f8a9 | screen_failed | S2 11 % S4 -18 % S6 -32 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | ae74e7ea6c4c | screen_failed | S2 -130 % S4 -180 % S6 -56 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 9401d76311cd | screen_failed | S2 117 % S4 111 % S6 30 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 78c657703545 | screen_failed | S2 -21 % S4 -31 % S6 -53 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 87590319a233 | screen_failed | S2 -50 % S4 -70 % S6 -13 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | a87e46c0cb37 | screen_failed | S2 -2 % S4 -3 % S6 -50 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 5ff1fbcb9181 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 4846709844c1 | screen_failed | S2 -21 % S4 -30 % S6 -7 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | f27aab869d2f | screen_failed | S2 7 % S4 -11 % S6 11 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | f83aaad1eac6 | screen_failed | S2 -23 % S4 -33 % S6 -101 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 5a8285cb96f0 | screen_failed | S2 -100 % S4 -163 % S6 -99 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 8d026a5fa244 | screen_failed | S2 -21 % S4 -30 % S6 -6 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 86df1c736697 | screen_failed | S2 -293588 % S4 -431748 % S6 -104226 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 6c315507e9b8 | screen_failed | S2 32 % S4 -8 % S6 -19 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 2ccb3394a4c1 | screen_failed | S2 40 % S4 -4 % S6 33 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 12a1f2a5d66f | screen_failed | S2 41 % S4 -2 % S6 -13 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 1e9a74e7e36d | evaluated | S2 203 % S4 214 % S6 130 % | c0001 | 0/6 | -0.07 | overvoltage / ripple |
| 16 | 1 | ga-046 | new_topology | fcb75ea0a219 | screen_failed | S2 13 % S4 -8 % S6 -32 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | d9247cd8bd44 | screen_failed | S2 -14873 % S4 -21903 % S6 -4408 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 600afddc755a | screen_failed | S2 92 % S4 91 % S6 18 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 3712d7a641e8 | screen_failed | S2 40 % S4 -4 % S6 33 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | ce5c23eef09e | screen_failed | S2 72 % S4 50 % S6 55 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | ebbfc5e724e8 | screen_failed | S2 -30759 % S4 -45238 % S6 -9085 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 465de2047e6c | screen_failed | S2 28 % S4 -3 % S6 25 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 20fd7d4b1399 | screen_failed | S2 -101 % S4 -138 % S6 -100 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | f69bf485f43d | screen_failed | S2 -20 % S4 -29 % S6 -6 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 59bb21e96817 | screen_failed | S2 75 % S4 91 % S6 50 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 76f08456383a | screen_failed | S2 34 % S4 -13 % S6 32 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 64b3a477ec6b | evaluated | S2 250 % S4 276 % S6 159 % | c0034 | 0/6 | 4.03 | overvoltage / ripple |
| 20 | 1 | ga-058 | new_topology | 16ea32063dfd | evaluated | S2 108 % S4 113 % S6 70 % | c0043 | 0/6 | 6.21 | underpower / overvoltage / ripple |
| 20 | 2 | ga-059 | new_topology | a84fbb566e6e | evaluated | S2 213 % S4 215 % S6 132 % | c0044 | 0/6 | -0.00 | overvoltage / ripple |
| 20 | 3 | ga-060 | new_topology | f237b1cfc984 | evaluated | S2 180 % S4 191 % S6 116 % | c0045 | 0/6 | 0.31 | overvoltage / ripple |
| 21 | 1 | ga-061 | new_topology | 1be91b911b16 | screen_failed | S2 -13 % S4 -27 % S6 30 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 2470a0e2557c | screen_failed | S2 -280 % S4 -403 % S6 -163 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 60303ee2eb57 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | b0ea653699d4 | evaluated | S2 151 % S4 79 % S6 100 % | c0062 | 0/6 | 6.76 | underpower / overvoltage / ripple |
| 22 | 2 | ga-065 | new_topology | bdcfefb334da | screen_failed | S2 -265 % S4 -412 % S6 -147 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 3e90d7ee8dc2 | screen_failed | S2 66 % S4 49 % S6 51 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 7644e80c4250 | evaluated | S2 193 % S4 217 % S6 73 % | c0071 | 0/6 | 0.30 | overvoltage / ripple / underpower |
| 23 | 2 | ga-068 | new_topology | e6d95d2f74ab | screen_failed | S2 -23 % S4 -33 % S6 -7 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 4ad9fa0b520f | screen_failed | S2 83 % S4 80 % S6 7 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 61f4a2235854 | screen_failed | S2 -651532 % S4 -958136 % S6 -191625 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 88d9634ef153 | evaluated | S2 206 % S4 213 % S6 132 % | c0080 | 0/6 | -18.71 | sim_failed / overvoltage / ripple |
| 24 | 3 | ga-072 | new_topology | 895f6295c46e | screen_failed | S2 -14 % S4 -24 % S6 -2 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 5fb0662e16af | evaluated | S2 147 % S4 130 % S6 95 % | c0089 | 0/6 | 5.42 | underpower / overvoltage / ripple |
| 25 | 2 | ga-074 | new_topology | 6d4ede00d7cb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 39a42c08b57b | screen_failed | S2 -22 % S4 -10 % S6 -7 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 9440fed1a86a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | a539072e2ad1 | screen_failed | S2 -201 % S4 -275 % S6 -115 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 97c46c4b2b62 | evaluated | S2 206 % S4 209 % S6 128 % | c0098 | 0/6 | -0.07 | overvoltage / ripple |
| 27 | 1 | ga-079 | new_topology | 1d6033499bd3 | evaluated | S2 286 % S4 393 % S6 109 % | c0107 | 0/6 | 2.32 | overvoltage / ripple |
| 27 | 2 | ga-080 | new_topology | 708508e37a96 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 131b48a82d55 | screen_failed | S2 -150 % S4 -251 % S6 -82 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 6364e883396e | evaluated | S2 167 % S4 164 % S6 55 % | c0116 | 0/6 | -2.07 | overvoltage / ripple / underpower |
| 28 | 2 | ga-083 | new_topology | 8bc5367264b3 | screen_failed | S2 56 % S4 34 % S6 39 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | be803c97d420 | screen_failed | S2 -11 % S4 16 % S6 -1 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 7e40551aec1f | screen_failed | S2 72 % S4 69 % S6 47 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 5f530ca1f8bb | evaluated | S2 223 % S4 277 % S6 68 % | c0125 | 0/6 | 1.96 | overvoltage / ripple / underpower |
| 29 | 3 | ga-087 | new_topology | 143082384e8e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | fc45f63af56e | screen_failed | S2 42 % S4 35 % S6 29 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 0df68bbb42ed | evaluated | S2 299 % S4 417 % S6 69 % | c0134 | 0/6 | 1.88 | overvoltage / ripple / underpower |
| 30 | 3 | ga-090 | new_topology | ed8e540f3204 | evaluated | S2 140 % S4 146 % S6 90 % | c0135 | 0/6 | 9.97 | underpower / ripple |
| 31 | 1 | ga-091 | new_topology | 8bce4c5b7266 | evaluated | S2 210 % S4 220 % S6 135 % | c0144 | 0/6 | -16.68 | sim_failed / underpower / ripple |
| 31 | 2 | ga-092 | new_topology | f7075d19a555 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | 270d4677b5ea | screen_failed | S2 -182 % S4 -269 % S6 -104 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | ea2b65509a5a | evaluated | S2 96 % S4 133 % S6 59 % | c0153 | 0/6 | 3.98 | overvoltage / ripple / underpower |
| 32 | 2 | ga-095 | new_topology | 87dcfb72a5c9 | evaluated | S2 103 % S4 122 % S6 68 % | c0154 | 0/6 | 5.82 | underpower / overvoltage / ripple |
| 32 | 3 | ga-096 | new_topology | 956fbba8e76a | screen_failed | S2 54 % S4 48 % S6 39 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | f45a8ea02a31 | evaluated | S2 173 % S4 162 % S6 114 % | c0163 | 0/6 | -1.59 | overvoltage / ripple |
| 33 | 2 | ga-098 | new_topology | ce58b63a6674 | screen_failed | S2 9 % S4 26 % S6 12 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | c90d5a300384 | evaluated | S2 307 % S4 448 % S6 68 % | c0164 | 0/6 | 1.57 | overvoltage / ripple / underpower |
| 34 | 1 | ga-100 | new_topology | 323d2452e841 | evaluated | S2 128 % S4 119 % S6 83 % | c0173 | 0/6 | 5.76 | underpower / overvoltage / ripple |
| 34 | 2 | ga-101 | new_topology | 1d07c33e62fe | evaluated | S2 153 % S4 171 % S6 98 % | c0174 | 0/6 | 3.52 | overvoltage / ripple / underpower |
| 34 | 3 | ga-102 | new_topology | 4aed225402c3 | evaluated | S2 148 % S4 174 % S6 94 % | c0175 | 0/6 | 5.30 | underpower / overvoltage / ripple |
| 35 | 1 | ga-103 | new_topology | 9fcd4afb69c5 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | adc3d574384c | evaluated | S2 77 % S4 65 % S6 56 % | c0184 | 0/6 | 3.99 | overvoltage / ripple / underpower |
| 35 | 3 | ga-105 | new_topology | ae046b14206c | screen_failed | S2 -584979 % S4 -860265 % S6 -172042 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | a4346a5214e5 | evaluated | S2 136 % S4 140 % S6 51 % | c0193 | 0/6 | 9.85 | underpower / ripple |
| 36 | 2 | ga-107 | new_topology | 9f8d2992ea5f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | c2a302dcea07 | screen_failed | S2 -179 % S4 -296 % S6 -96 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | ca8d119872a5 | evaluated | S2 161 % S4 180 % S6 105 % | c0202 | 0/6 | 9.11 | underpower / overvoltage / ripple |
| 37 | 2 | ga-110 | new_topology | 0a71e0b00714 | evaluated | S2 167 % S4 174 % S6 107 % | c0203 | 0/6 | 5.12 | underpower / overvoltage / ripple |
| 37 | 3 | ga-111 | new_topology | e976f2cc9334 | screen_failed | S2 62 % S4 56 % S6 45 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | e95b7ae079d0 | screen_failed | S2 53 % S4 45 % S6 40 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | b69094201761 | evaluated | S2 166 % S4 171 % S6 108 % | c0212 | 0/6 | 2.63 | overvoltage / ripple |
| 38 | 3 | ga-114 | new_topology | 0dc5af8e0903 | screen_failed | S2 40 % S4 20 % S6 32 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 99e9fb498963 | evaluated | S2 75 % S4 55 % S6 56 % | c0221 | 0/6 | 4.13 | overvoltage / ripple / underpower |
| 39 | 2 | ga-116 | new_topology | 461d9bd8ae5b | screen_failed | S2 70 % S4 52 % S6 47 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 36c0eeb5566a | screen_failed | S2 -57 % S4 -83 % S6 -28 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 5b73c3e14266 | screen_failed | S2 -17378 % S4 -25611 % S6 -5183 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | c9d856bb2ae1 | evaluated | S2 163 % S4 169 % S6 106 % | c0230 | 0/6 | 3.96 | overvoltage / ripple |
| 40 | 3 | ga-120 | new_topology | 1ca6dd7c8ecb | evaluated | S2 211 % S4 229 % S6 105 % | c0231 | 0/6 | -0.33 | overvoltage / ripple |
| 41 | 1 | ga-121 | new_topology | b5b5ff59c2b2 | screen_failed | S2 13 % S4 49 % S6 16 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 35750843ded6 | evaluated | S2 101 % S4 105 % S6 68 % | c0240 | 0/6 | 6.40 | underpower / overvoltage / ripple |
| 41 | 3 | ga-123 | new_topology | 7f6003dc8b64 | evaluated | S2 92 % S4 111 % S6 54 % | c0241 | 0/6 | 4.01 | overvoltage / ripple / underpower |
| 42 | 1 | ga-124 | new_topology | 8f17e4329c8f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 156b5dfc897a | screen_failed | S2 -650473 % S4 -956579 % S6 -191312 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-045 | 48 | -0.07 | 6.39 | c0018 | 0/6 |
| c0043 | ga-058 | 24 | 6.21 | 7.06 | c0128 | 0/6 |
| c0062 | ga-064 | 48 | 6.76 | 12.60 | c0082 | 0/6 |
| c0135 | ga-090 | 48 | 9.97 | 11.11 | c0168 | 0/6 |
| c0193 | ga-106 | 48 | 9.85 | 12.77 | c0237 | 0/6 |

250 designs evaluated on the search conditions, 33 distinct structures (excluding the reference).

## Selected design

**c0237**: ga-106 (origin size, topology a4346a5214e5)

```
S1 S pzp out ctrl=G1
D1 D 0 n1 DSCH
C1 C pzn out 2.97e-08
D2 D 0 out DZ33
C2 C pzp n1 1.99e-10
L1 L pzn out 0.000243
D3 D 0 pzp DSI
C3 C pzn out 6.66e-09
S2 S pzp n1 ctrl=G1
G1 SYNC ton=1.11e-05s phase=-0.0477 edges=pos
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.67 | 3.54 | 3.68e+03 | 0.00452 | 14.3 | 48.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.62 | 3.55 | 4.18e+03 | 0.00905 | 6.88 | 24.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.85 | 3.57 | 3.96e+03 | 0.00226 | 1.26 | 136 | ok | ok | **FAIL** | ok | ok |
| S4 | 1.54 | 3.5 | 4.11e+03 | 0.00905 | 4.33 | 13.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.56 | 3.43 | 3.59e+03 | 0.00226 | 27.9 | 56.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.63 | 3.58 | 4.37e+03 | 0.00452 | 22.8 | 53.2 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.66 | 3.52 | 3.86e+03 | 0.00603 | 9.93 | 32.2 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.75 | 3.56 | 3.57e+03 | 0.00302 | 23 | 97.9 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.85 | 3.56 | 4.06e+03 | 0.00226 | 0.616 | 201 | ok | ok | **FAIL** | ok | ok |
| H4 | 1.59 | 3.54 | 4.3e+03 | 0.00754 | 9.37 | 22.3 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0237: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.67 | >= 1.8 | -0.07 |
| search | S1 | ripple | 3.68 | <= 0.05 | -72.55 |
| search | S2 | vout_min | 1.62 | >= 1.8 | -0.10 |
| search | S2 | ripple | 4.18 | <= 0.05 | -82.68 |
| search | S3 | ripple | 3.96 | <= 0.05 | -78.11 |
| search | S4 | vout_min | 1.54 | >= 1.8 | -0.14 |
| search | S4 | ripple | 4.11 | <= 0.05 | -81.17 |
| search | S5 | vout_min | 1.56 | >= 1.8 | -0.13 |
| search | S5 | ripple | 3.59 | <= 0.05 | -70.78 |
| search | S6 | vout_min | 1.63 | >= 1.8 | -0.09 |
| search | S6 | ripple | 4.37 | <= 0.05 | -86.39 |
| heldout | H1 | vout_min | 1.66 | >= 1.8 | -0.08 |
| heldout | H1 | ripple | 3.86 | <= 0.05 | -76.12 |
| heldout | H1 | settled | 0.0945 | <= 0.02 | -3.73 |
| heldout | H2 | vout_min | 1.75 | >= 1.8 | -0.03 |
| heldout | H2 | ripple | 3.57 | <= 0.05 | -70.48 |
| heldout | H3 | ripple | 4.06 | <= 0.05 | -80.19 |
| heldout | H4 | vout_min | 1.59 | >= 1.8 | -0.12 |
| heldout | H4 | ripple | 4.3 | <= 0.05 | -84.97 |

## Stop reason

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3837 s |
| model calls | 42 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 24001 s |
| simulation wall time | 3816 s |
| screening simulations | 1503 |
| screening wall time | 1298 s |
| value sizing wall time | 1717 s |
| designs proposed / invalid / duplicate | 125 / 0 / 0 |
| structures / passed the screen | 125 / 33 |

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
