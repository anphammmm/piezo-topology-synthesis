# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P3/sa/seed5`. Stop reason: **sim_budget**. Selected design: **c0049** (sa-055).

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
| 1 | 1 | sa-001 | new_topology | 34fcd91db293 | screen_failed | S2 -191 % S4 -618 % S6 -281 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | sa-003 | new_topology | 98d67c240a14 | screen_failed | S2 3 % S4 6 % S6 3 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 7b4e5d771fec | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | cc672863f6dd | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6cbc6cb3c794 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | cd15ef466c5b | screen_failed | S2 12 % S4 25 % S6 16 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | e31131dba6b5 | screen_failed | S2 3 % S4 7 % S6 10 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 5f842528fb87 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | d3718083aa93 | screen_failed | S2 7 % S4 15 % S6 8 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c76f4dc3ba6f | screen_failed | S2 8 % S4 17 % S6 10 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 35fd26d59693 | screen_failed | S2 7 % S4 15 % S6 9 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 1800cb6eaa86 | screen_failed | S2 6 % S4 12 % S6 -10 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 222492c3df8d | screen_failed | S2 8 % S4 17 % S6 10 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 2f53844fe135 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | cae1f67115f7 | screen_failed | S2 8 % S4 17 % S6 10 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 28c253fd5c4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | aa657215bd0b | screen_failed | S2 8 % S4 17 % S6 10 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 916520e507e5 | screen_failed | S2 7 % S4 16 % S6 9 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 929afb07aa01 | screen_failed | S2 6 % S4 12 % S6 7 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | b8bfb8cb10f2 | screen_failed | S2 23 % S4 50 % S6 34 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 9adcb67ad111 | screen_failed | S2 14 % S4 30 % S6 36 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | a4064518daf8 | screen_failed | S2 33 % S4 72 % S6 49 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 26e60546a4bf | screen_failed | S2 22 % S4 48 % S6 33 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 4a61c15033a1 | screen_failed | S2 19 % S4 41 % S6 28 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 908892bd1c37 | screen_failed | S2 33 % S4 71 % S6 49 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 80e6378c59d0 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 2b58a1b674bc | screen_failed | S2 15 % S4 32 % S6 22 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 65a8518fb0e7 | screen_failed | S2 4 % S4 6 % S6 6 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 2b8892d7d656 | screen_failed | S2 -41 % S4 -146 % S6 -60 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 0415e83e87fd | screen_failed | S2 34 % S4 72 % S6 45 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 04654a58e189 | screen_failed | S2 33 % S4 72 % S6 49 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 3c5183cedaf7 | screen_failed | S2 21 % S4 45 % S6 32 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | c23ead7f5530 | screen_failed | S2 43 % S4 87 % S6 98 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | f61890bf21e4 | screen_failed | S2 27 % S4 59 % S6 49 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 066a24a196a0 | screen_failed | S2 14 % S4 29 % S6 34 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 609e8053b5a7 | screen_failed | S2 12 % S4 28 % S6 15 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 858104fd77e5 | screen_failed | S2 -2723 % S4 -8819 % S6 -4104 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | d67d38e14eaf | evaluated | S2 50 % S4 102 % S6 93 % | c0001 | 0/6 | 6.48 | pinned / underpower |
| 14 | 1 | sa-040 | new_topology | 68d8f40225ce | evaluated | S2 67 % S4 136 % S6 96 % | c0002 | 0/6 | 6.52 | pinned / underpower |
| 14 | 2 | sa-041 | new_topology | 65ec15db1d61 | evaluated | S2 54 % S4 111 % S6 96 % | c0003 | 0/6 | 6.49 | pinned / underpower |
| 14 | 3 | sa-042 | new_topology | 578b41b7e611 | screen_failed | S2 -2 % S4 -7 % S6 -16 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | b4299045e28a | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 4641a3d20f34 | evaluated | S2 55 % S4 111 % S6 83 % | c0004 | 0/6 | 6.49 | pinned / underpower |
| 15 | 3 | sa-045 | new_topology | 7e7ab3a07b53 | screen_failed | S2 -169 % S4 -571 % S6 -216 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 1c30e26d1ace | evaluated | S2 54 % S4 109 % S6 82 % | c0005 | 0/6 | 6.51 | pinned / underpower |
| 16 | 2 | sa-047 | new_topology | 18f5fcf7ab80 | screen_failed | S2 -6661877 % S4 -21553132 % S6 -9796878 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 8927756d7ab0 | screen_failed | S2 34 % S4 69 % S6 51 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 424295ca0f2e | evaluated | S2 57 % S4 121 % S6 79 % | c0006 | 0/6 | 6.49 | pinned / underpower |
| 17 | 2 | sa-050 | new_topology | 163dcdfe8098 | screen_failed | S2 -2 % S4 -6 % S6 -19 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 936f0d8a22f4 | screen_failed | S2 -19 % S4 -470 % S6 48 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | b99b8ee7d68d | evaluated | S2 64 % S4 136 % S6 88 % | c0007 | 0/6 | 6.53 | pinned / underpower |
| 18 | 2 | sa-053 | new_topology | a7b7f1efe1eb | evaluated | S2 73 % S4 155 % S6 100 % | c0008 | 0/6 | 6.54 | pinned / underpower |
| 18 | 3 | sa-054 | new_topology | 64b6c094d7e3 | screen_failed | S2 34 % S4 73 % S6 47 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 3f53a86efb3b | evaluated | S2 854 % S4 1255 % S6 1116 % | c0009 | 0/6 | -6.66 | underpower / ripple |
| 19 | 2 | sa-056 | new_topology | ad6165e38375 | screen_failed | S2 -11596 % S4 -37516 % S6 -17052 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 8c9fc65da6a3 | screen_failed | S2 -1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 6ab3b3e93c72 | screen_failed | S2 10 % S4 21 % S6 12 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | e7dca0ddc516 | screen_failed | S2 29 % S4 61 % S6 72 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 553b93bcc7c8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 67d510ed8c6f | screen_failed | S2 1 % S4 -49 % S6 16 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 39007d2542c5 | screen_failed | S2 33 % S4 70 % S6 45 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 6857e6b403b5 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 004790d6861c | screen_failed | S2 9 % S4 -43 % S6 35 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 7387235ec642 | screen_failed | S2 33 % S4 70 % S6 47 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | c87a81e0ed73 | evaluated | S2 62 % S4 132 % S6 86 % | c0034 | 0/6 | 6.52 | pinned / underpower |
| 23 | 1 | sa-067 | new_topology | 6e2c87585297 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 8299ccd58e3a | screen_failed | S2 -5 % S4 -54 % S6 -6 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 4f00a02a0d29 | evaluated | S2 55 % S4 116 % S6 75 % | c0043 | 0/6 | 6.54 | pinned / underpower |
| 24 | 1 | sa-070 | new_topology | 6643199629b4 | evaluated | S2 55 % S4 116 % S6 75 % | c0052 | 0/6 | 6.50 | pinned / underpower |
| 24 | 2 | sa-071 | new_topology | b009da4d7807 | screen_failed | S2 34 % S4 74 % S6 65 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 6ca3ebfcac09 | evaluated | S2 54 % S4 114 % S6 74 % | c0053 | 0/6 | 6.53 | pinned / underpower |
| 25 | 1 | sa-073 | new_topology | ae42176cb174 | screen_failed | S2 48 % S4 102 % S6 66 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | d6ae50839efb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | cfb16592b29c | evaluated | S2 65 % S4 137 % S6 90 % | c0062 | 0/6 | 6.46 | pinned / underpower |
| 26 | 1 | sa-076 | new_topology | d2f832f0eb10 | screen_failed | S2 26 % S4 56 % S6 37 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | e3417d442cb7 | screen_failed | S2 26 % S4 56 % S6 37 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 632569127198 | screen_failed | S2 27 % S4 56 % S6 37 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 00a2c33e0982 | screen_failed | S2 37 % S4 78 % S6 53 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 116a1ef16a0b | screen_failed | S2 28 % S4 59 % S6 38 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | a303c53dedb1 | screen_failed | S2 50 % S4 105 % S6 73 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 9552fc3c6def | screen_failed | S2 13 % S4 28 % S6 13 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 6dd5da25e02a | screen_failed | S2 41 % S4 71 % S6 61 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | d7cc53219770 | evaluated | S2 63 % S4 134 % S6 87 % | c0063 | 0/6 | 6.52 | pinned / underpower |
| 29 | 1 | sa-085 | new_topology | 4d99011a20a3 | screen_failed | S2 41 % S4 86 % S6 57 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 8a8aa9c2f892 | evaluated | S2 52 % S4 111 % S6 72 % | c0064 | 0/6 | 6.52 | pinned / underpower |
| 29 | 3 | sa-087 | new_topology | 6312ccf99eba | screen_failed | S2 26 % S4 44 % S6 38 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 98db5dfdc653 | screen_failed | S2 26 % S4 56 % S6 37 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 40dcbc4ff811 | evaluated | S2 50 % S4 106 % S6 69 % | c0065 | 0/6 | 6.52 | pinned / underpower |
| 30 | 3 | sa-090 | new_topology | 8df9c1f5afc3 | screen_failed | S2 31 % S4 65 % S6 42 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 8156b58b99c1 | screen_failed | S2 -8429 % S4 -27272 % S6 -12396 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 21317b3ee3c3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | f2c61af23983 | screen_failed | S2 45 % S4 96 % S6 63 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 06c20afa8ce9 | screen_failed | S2 29 % S4 61 % S6 41 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 6070f03b3823 | evaluated | S2 57 % S4 120 % S6 78 % | c0066 | 0/6 | 6.49 | pinned / underpower |
| 32 | 3 | sa-096 | new_topology | d1a015f735db | screen_failed | S2 26 % S4 56 % S6 37 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 3bda2898b67c | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | fc6ca0f07cb2 | screen_failed | S2 45 % S4 96 % S6 63 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | a456483525cd | screen_failed | S2 35 % S4 73 % S6 48 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 6e9c9763b72e | screen_failed | S2 35 % S4 74 % S6 48 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | ca94b09d7853 | screen_failed | S2 40 % S4 84 % S6 56 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 259162783f27 | screen_failed | S2 16 % S4 34 % S6 20 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 2647f8afa784 | evaluated | S2 72 % S4 153 % S6 99 % | c0067 | 0/6 | 6.54 | pinned / underpower |
| 35 | 2 | sa-104 | new_topology | bda58171a2a0 | screen_failed | S2 13 % S4 28 % S6 14 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | e0260ca470c3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | c7d60ffbd88b | screen_failed | S2 13 % S4 28 % S6 15 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 0b9506cedc53 | evaluated | S2 73 % S4 155 % S6 100 % | c0068 | 0/6 | 6.53 | pinned / underpower |
| 36 | 3 | sa-108 | new_topology | 341ade2ab263 | screen_failed | S2 43 % S4 92 % S6 60 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | ffeb4240e156 | screen_failed | S2 -1 % S4 -0 % S6 1 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 6d0f9ee8607b | evaluated | S2 59 % S4 125 % S6 77 % | c0069 | 0/6 | 6.49 | pinned / underpower |
| 37 | 3 | sa-111 | new_topology | 6e11ed18ad4b | screen_failed | S2 19 % S4 32 % S6 28 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 31e5d0901578 | screen_failed | S2 36 % S4 77 % S6 50 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | ef76be051680 | evaluated | S2 67 % S4 142 % S6 90 % | c0070 | 0/6 | 6.54 | pinned / underpower |
| 38 | 3 | sa-114 | new_topology | 2cb250630caf | evaluated | S2 53 % S4 110 % S6 72 % | c0071 | 0/6 | 6.52 | pinned / underpower |
| 39 | 1 | sa-115 | new_topology | c8d198c43e0e | screen_failed | S2 28 % S4 59 % S6 37 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 47eb18f19a30 | screen_failed | S2 -9 % S4 -19 % S6 -12 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | e2409780971f | evaluated | S2 65 % S4 138 % S6 89 % | c0072 | 0/6 | 6.52 | pinned / underpower |
| 40 | 1 | sa-118 | new_topology | 834605db1b4c | evaluated | S2 70 % S4 148 % S6 93 % | c0073 | 0/6 | 6.53 | pinned / underpower |
| 40 | 2 | sa-119 | new_topology | 612102601937 | screen_failed | S2 39 % S4 83 % S6 53 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 75e1efe06483 | evaluated | S2 65 % S4 137 % S6 88 % | c0074 | 0/6 | 6.51 | pinned / underpower |
| 41 | 1 | sa-121 | new_topology | c19eee728cbc | screen_failed | S2 -0 % S4 0 % S6 4 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | a270d51529c5 | evaluated | S2 56 % S4 117 % S6 73 % | c0075 | 0/6 | 6.54 | pinned / underpower |
| 41 | 3 | sa-123 | new_topology | 3c7dbd2ce291 | screen_failed | S2 26 % S4 56 % S6 37 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | dd3669dafd89 | screen_failed | S2 -2 % S4 -4 % S6 2 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | da2ad1454682 | screen_failed | S2 39 % S4 76 % S6 61 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | cec1c7dd0f05 | evaluated | S2 60 % S4 125 % S6 79 % | c0076 | 0/6 | 6.51 | pinned / underpower |
| 43 | 1 | sa-127 | new_topology | fff66242acee | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 95826a3f5dd5 | screen_failed | S2 49 % S4 102 % S6 64 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 064fadd6e22d | evaluated | S2 65 % S4 135 % S6 87 % | c0077 | 0/6 | 6.50 | pinned / underpower |
| 44 | 1 | sa-130 | new_topology | 217d2dd3a7e2 | screen_failed | S2 27 % S4 56 % S6 37 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | b15d31aa1baa | evaluated | S2 156 % S4 157 % S6 208 % | c0078 | 0/6 | 3.25 | underpower / ripple |
| 44 | 3 | sa-132 | new_topology | 6e7f98a8ff99 | evaluated | S2 52 % S4 108 % S6 69 % | c0079 | 0/6 | 6.50 | pinned / underpower |
| 45 | 1 | sa-133 | new_topology | 8d4d37672c89 | screen_failed | S2 -191833 % S4 -620647 % S6 -340080 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | cf4fedc6699c | evaluated | S2 58 % S4 120 % S6 78 % | c0088 | 0/6 | 6.49 | pinned / underpower |
| 45 | 3 | sa-135 | new_topology | fa6acc639078 | screen_failed | S2 25 % S4 51 % S6 34 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 025650bce12a | screen_failed | S2 -2 % S4 -4 % S6 0 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 715267412d79 | screen_failed | S2 29 % S4 59 % S6 39 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | a8b60994652b | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | c7418cf46bbe | screen_failed | S2 36 % S4 75 % S6 48 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | ad0d102e9538 | evaluated | S2 64 % S4 132 % S6 86 % | c0105 | 0/6 | 6.51 | pinned / underpower |
| 47 | 3 | sa-141 | new_topology | f63ec53bd30d | evaluated | S2 72 % S4 151 % S6 97 % | c0106 | 0/6 | 6.54 | pinned / underpower |
| 48 | 1 | sa-142 | new_topology | ee6b6041c663 | screen_failed | S2 29 % S4 60 % S6 38 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | e2ce492530e7 | screen_failed | S2 24 % S4 48 % S6 15 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 8568a43e39c4 | evaluated | S2 57 % S4 120 % S6 77 % | c0115 | 0/6 | 6.51 | pinned / underpower |
| 49 | 1 | sa-145 | new_topology | d5925ba2ba8d | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 493d10c8e920 | screen_failed | S2 25 % S4 51 % S6 34 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 42f1ccc9d849 | screen_failed | S2 -3 % S4 -4 % S6 2 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 26fdf0d97f3a | screen_failed | S2 35 % S4 73 % S6 46 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 70fc0c5b93b3 | screen_failed | S2 28 % S4 58 % S6 39 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 83792cdc8d6d | evaluated | S2 65 % S4 137 % S6 85 % | c0132 | 0/6 | 6.51 | pinned / underpower |
| 51 | 1 | sa-151 | new_topology | a914fa513553 | screen_failed | S2 25 % S4 52 % S6 34 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 2a445c585582 | screen_failed | S2 -2 % S4 -4 % S6 0 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | ab6dd6b75dbb | screen_failed | S2 12 % S4 23 % S6 12 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 2e635b15e1c4 | screen_failed | S2 12 % S4 24 % S6 11 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | ee7e2042fe77 | screen_failed | S2 14 % S4 28 % S6 -23 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | a07a630bdc3f | screen_failed | S2 34 % S4 71 % S6 47 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 97ff4df7ab14 | screen_failed | S2 33 % S4 53 % S6 47 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | b0164121812a | screen_failed | S2 10 % S4 20 % S6 10 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | f4a96d32f541 | screen_failed | S2 11 % S4 12 % S6 -25 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | d93bfaf9ba53 | screen_failed | S2 26 % S4 53 % S6 35 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | f6b02986d32e | screen_failed | S2 12 % S4 24 % S6 13 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 993da29fc3cf | screen_failed | S2 41 % S4 85 % S6 53 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 7deef886bd05 | evaluated | S2 63 % S4 131 % S6 84 % | c0133 | 0/6 | 6.52 | pinned / underpower |
| 55 | 2 | sa-164 | new_topology | 08bd2dc78410 | screen_failed | S2 -797352 % S4 -2579678 % S6 -1312410 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 6741a570fe61 | screen_failed | S2 36 % S4 75 % S6 49 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 43ca1335dfba | screen_failed | S2 -2 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | c45ffea9bad0 | screen_failed | S2 34 % S4 70 % S6 46 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | b69d2eb5f87a | evaluated | S2 51 % S4 103 % S6 78 % | c0134 | 0/6 | 6.49 | pinned / underpower |
| 57 | 1 | sa-169 | new_topology | 555712a2bfac | evaluated | S2 71 % S4 149 % S6 97 % | c0135 | 0/6 | 6.54 | pinned / underpower |
| 57 | 2 | sa-170 | new_topology | 3c89106b6d25 | screen_failed | S2 26 % S4 53 % S6 34 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | ad0c709decf4 | screen_failed | S2 29 % S4 60 % S6 39 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 539a9684bfc0 | screen_failed | S2 47 % S4 98 % S6 71 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 780d0554f989 | screen_failed | S2 34 % S4 70 % S6 46 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 3ff31e3cc56a | screen_failed | S2 4 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | bac9b81f7302 | screen_failed | S2 48 % S4 80 % S6 70 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | a33d33b5f87b | evaluated | S2 63 % S4 131 % S6 82 % | c0136 | 0/6 | 6.50 | pinned / underpower |
| 59 | 3 | sa-177 | new_topology | 36527e906b91 | evaluated | S2 66 % S4 140 % S6 88 % | c0137 | 0/6 | 6.50 | pinned / underpower |
| 60 | 1 | sa-178 | new_topology | 1de5883ee355 | evaluated | S2 67 % S4 141 % S6 91 % | c0138 | 0/6 | 6.51 | pinned / underpower |
| 60 | 2 | sa-179 | new_topology | 50cb4a5a2c6b | evaluated | S2 54 % S4 113 % S6 72 % | c0139 | 0/6 | 6.54 | pinned / underpower |
| 60 | 3 | sa-180 | new_topology | 3e7104bd915d | screen_failed | S2 43 % S4 85 % S6 65 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 -38 %, S4 -122 %, S6 -839 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0009 | sa-055 | 48 | -6.66 | 10.68 | c0049 | 0/6 |
| c0078 | sa-131 | 48 | 3.25 | 7.51 | c0124 | 0/6 |

140 designs evaluated on the search conditions, 43 distinct structures (excluding the reference).

## Selected design

**c0049**: sa-055 (origin size, topology 3f53a86efb3b)

```
L1 L pzp n4 0.00184
R1 R pzn 0 2.86e+07
C1 C pzn out 4.21e-09
C2 C n2 n1 2.55e-09
C3 C 0 n3 4.7e-05
D1 D 0 n4 DZ33
C4 C n3 n1 5.09e-08
C5 C n3 n2 1.67e-08
C6 C n2 out 4.36e-05
D2 D n4 n2 DSCH
C7 C n1 out 1e-10
C8 C n1 out 2.51e-06
C9 C n1 out 1.08e-10
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0.742 | 0.747 | 10.9 | - | 0.055 | 0.153 | **FAIL** | ok | ok | **FAIL** | ok |
| S2 | 0.674 | 0.68 | 12.5 | - | 0.0668 | 0.177 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 3.22 | 3.26 | 63.2 | 0.0992 | 0.472 | 2 | ok | ok | **FAIL** | ok | ok |
| S4 | 0.42 | 0.422 | 4.56 | - | 0.00802 | 0.0503 | **FAIL** | ok | ok | **FAIL** | ok |
| S5 | 0.74 | 0.747 | 15 | - | 0.0547 | 0.155 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 0.114 | 0.116 | 2.28 | - | 0.00131 | 0.14 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.596 | 0.6 | 7.03 | - | 0.0237 | 0.0891 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.949 | 0.956 | 14.9 | - | 0.132 | 0.289 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 3.2 | 3.27 | 127 | 0.0776 | 0.103 | 3.72 | ok | ok | **FAIL** | ok | ok |
| H4 | 0.0357 | 0.0487 | 4.83 | - | 0.000188 | 0.0783 | **FAIL** | ok | ok | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 0.447 | 0.452 | 10.4 | - | 0.0133 | 0.227 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 0.716 | 0.722 | 12.8 | - | 0.0754 | 0.462 | **FAIL** | ok | ok | **FAIL** | ok |
| H3 | 2.68 | 2.7 | 42.4 | 0.233 | 0.0717 | 3.29 | ok | ok | ok | ok | **FAIL** |
| H4 | 0.438 | 0.443 | 9.98 | - | 0.0282 | 1.75 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0049: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 6 % |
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
| search | S1 | vout_min | 0.742 | >= 1.8 | -0.59 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | vout_min | 0.674 | >= 1.8 | -0.63 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S3 | ripple | 0.0632 | <= 0.05 | -0.26 |
| search | S4 | vout_min | 0.42 | >= 1.8 | -0.77 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | vout_min | 0.74 | >= 1.8 | -0.59 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 0.114 | >= 1.8 | -0.94 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 0.596 | >= 1.8 | -0.67 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | vout_min | 0.949 | >= 1.8 | -0.47 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H3 | ripple | 0.127 | <= 0.05 | -1.55 |
| heldout | H4 | vout_min | 0.0357 | >= 1.8 | -0.98 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2560 s |
| model calls | 60 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3171 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16504 s |
| simulation wall time | 2557 s |
| screening simulations | 2163 |
| screening wall time | 1294 s |
| value sizing wall time | 694 s |
| designs proposed / invalid / duplicate | 180 / 0 / 0 |
| structures / passed the screen | 180 / 43 |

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
