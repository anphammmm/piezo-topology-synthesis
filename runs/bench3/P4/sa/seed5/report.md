# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed5`. Stop reason: **sim_budget**. Selected design: **c0234** (sa-096).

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
| 1 | 1 | sa-001 | new_topology | 34fcd91db293 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | sa-003 | new_topology | 98d67c240a14 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 7b4e5d771fec | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | cc672863f6dd | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6cbc6cb3c794 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | cd15ef466c5b | screen_failed | S2 4 % S4 5 % S6 2 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | e31131dba6b5 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 5f842528fb87 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | d3718083aa93 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c76f4dc3ba6f | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 35fd26d59693 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | a1f7be2369b2 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | aa9b554c12ef | screen_failed | S2 3 % S4 4 % S6 2 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | d4ef9cafc770 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 61f4fddcd94c | screen_failed | S2 -407118 % S4 -598703 % S6 -129773 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 6e1c24b40649 | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | d5a05004e306 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 72739b474032 | screen_failed | S2 3 % S4 3 % S6 1 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 435e5d3492fe | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | adf035ea8eb9 | screen_failed | S2 3 % S4 3 % S6 1 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 2da765336e79 | screen_failed | S2 3 % S4 4 % S6 2 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 3d16f2df9316 | screen_failed | S2 67 % S4 80 % S6 43 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 7b062f826d36 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 000b48d4f55e | screen_failed | S2 57 % S4 69 % S6 44 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | c5f62314e2d4 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 78a312310f9a | evaluated | S2 80 % S4 99 % S6 61 % | c0001 | 0/6 | -3.83 | underpower / ripple |
| 10 | 1 | sa-028 | new_topology | aae1476692eb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 52d5deadf397 | screen_failed | S2 3 % S4 4 % S6 2 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 919f2c42e837 | screen_failed | S2 -634 % S4 -949 % S6 -172 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 89e19e9a793a | screen_failed | S2 -453 % S4 -688 % S6 -120 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 9d3deff520bd | evaluated | S2 107 % S4 132 % S6 50 % | c0018 | 0/6 | -2.81 | underpower / ripple |
| 11 | 3 | sa-033 | new_topology | f8783cea0346 | evaluated | S2 151 % S4 193 % S6 82 % | c0019 | 0/6 | -2.70 | underpower / ripple |
| 12 | 1 | sa-034 | new_topology | c1c86c639b8c | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | a31ea3585455 | screen_failed | S2 68 % S4 81 % S6 49 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 4a4a5e33caa5 | screen_failed | S2 -371 % S4 -546 % S6 -123 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | c8ca363f57ae | screen_failed | S2 25 % S4 12 % S6 19 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 4d30d5739937 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 68e5c24bff01 | screen_failed | S2 -309 % S4 -454 % S6 -111 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | c266e1bbf7a4 | screen_failed | S2 25 % S4 12 % S6 19 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 369a0af5e954 | screen_failed | S2 66 % S4 78 % S6 47 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | a7dbf2c61772 | evaluated | S2 98 % S4 119 % S6 62 % | c0044 | 0/6 | -2.62 | underpower / ripple |
| 15 | 1 | sa-043 | new_topology | fb27fe3cf1db | screen_failed | S2 5 % S4 6 % S6 2 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 9ed21be858a0 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 08540a6d67c6 | evaluated | S2 138 % S4 179 % S6 91 % | c0053 | 0/6 | 9.31 | underpower / overvoltage / ripple |
| 16 | 1 | sa-046 | new_topology | 82cdfca10fb4 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 9ad2c8a11468 | evaluated | S2 127 % S4 166 % S6 64 % | c0062 | 0/6 | 9.06 | underpower / overvoltage / ripple |
| 16 | 3 | sa-048 | new_topology | 3b797d3213f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 5d24ddfea07a | screen_failed | S2 2 % S4 3 % S6 0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | ee3f2a016577 | screen_failed | S2 0 % S4 0 % S6 9 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 3e22d6a9c6bc | screen_failed | S2 58 % S4 79 % S6 22 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 13bc48fa9043 | evaluated | S2 230 % S4 331 % S6 136 % | c0079 | 0/6 | 7.68 | underpower / overvoltage / ripple |
| 18 | 2 | sa-053 | new_topology | 156d191900e5 | evaluated | S2 65 % S4 86 % S6 58 % | c0080 | 0/6 | 4.77 | underpower / ripple |
| 18 | 3 | sa-054 | new_topology | b1cd73a69f60 | evaluated | S2 199 % S4 287 % S6 127 % | c0081 | 0/6 | 3.63 | underpower / overvoltage / ripple |
| 19 | 1 | sa-055 | new_topology | 0694e413dc92 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | feb9c26aac56 | screen_failed | S2 47 % S4 51 % S6 15 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 148eea095382 | screen_failed | S2 77 % S4 99 % S6 37 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 45f3f4fd615c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | b3d2fd0c2244 | screen_failed | S2 48 % S4 69 % S6 39 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 5a129510b423 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 46d96bfcc9b6 | evaluated | S2 239 % S4 336 % S6 113 % | c0106 | 0/6 | 2.12 | underpower / overvoltage / ripple |
| 21 | 2 | sa-062 | new_topology | e24a63cc7c9e | screen_failed | S2 7 % S4 10 % S6 3 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 070efb8f30d2 | evaluated | S2 200 % S4 285 % S6 124 % | c0107 | 0/6 | 3.50 | underpower / overvoltage / ripple |
| 22 | 1 | sa-064 | new_topology | bbf03a4a56fd | screen_failed | S2 8 % S4 12 % S6 3 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 2a56a7e63ab6 | screen_failed | S2 92 % S4 118 % S6 22 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 0365b0fec207 | evaluated | S2 130 % S4 162 % S6 56 % | c0116 | 0/6 | 7.44 | underpower / overvoltage / ripple |
| 23 | 1 | sa-067 | new_topology | a0836569a612 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 61b65b6d3689 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 0b156f4e8915 | screen_failed | S2 105 % S4 129 % S6 43 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | b8e3d82753c6 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | b0d2837edf83 | screen_failed | S2 -70 % S4 -103 % S6 -23 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | c72e0ae37470 | screen_failed | S2 59 % S4 81 % S6 42 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | fcb5d048caf7 | evaluated | S2 79 % S4 110 % S6 54 % | c0141 | 0/6 | -0.73 | underpower / overvoltage / ripple |
| 25 | 2 | sa-074 | new_topology | 1a7b9e3d2c7d | screen_failed | S2 75 % S4 103 % S6 45 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 2b990a85cd82 | evaluated | S2 102 % S4 132 % S6 50 % | c0142 | 0/6 | 5.78 | underpower / overvoltage / ripple |
| 26 | 1 | sa-076 | new_topology | f751d9ff3be6 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 552cdfdb675e | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 9c83ae3d9dc7 | screen_failed | S2 53 % S4 75 % S6 40 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | a5587c9eb8a8 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 63623bd83654 | screen_failed | S2 10 % S4 13 % S6 18 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | cb80cb611c9c | evaluated | S2 175 % S4 249 % S6 134 % | c0159 | 0/6 | 0.57 | underpower / overvoltage / ripple |
| 28 | 1 | sa-082 | new_topology | cf7a59c4bfaa | evaluated | S2 103 % S4 134 % S6 77 % | c0168 | 0/6 | 8.67 | underpower / overvoltage / ripple |
| 28 | 2 | sa-083 | new_topology | 1456ff61927e | screen_failed | S2 25 % S4 32 % S6 18 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 272032183a50 | evaluated | S2 104 % S4 137 % S6 77 % | c0169 | 0/6 | 7.68 | underpower / overvoltage / ripple |
| 29 | 1 | sa-085 | new_topology | 7a1f114f598d | screen_failed | S2 12 % S4 14 % S6 23 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | b0fa1b4ac6f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 2442adb532ae | screen_failed | S2 47 % S4 64 % S6 44 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | d8e574f5b869 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 18bff22a627e | screen_failed | S2 35 % S4 38 % S6 31 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 0dfdb8b93999 | screen_failed | S2 53 % S4 70 % S6 45 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 40e773c6a2b1 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 1c35808ea34d | screen_failed | S2 54 % S4 76 % S6 48 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | c14a8bdadaf7 | screen_failed | S2 44 % S4 61 % S6 48 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | a35c15cd656b | evaluated | S2 75 % S4 95 % S6 53 % | c0202 | 0/6 | 6.95 | underpower / overvoltage / ripple |
| 32 | 2 | sa-095 | new_topology | d091bb92b225 | evaluated | S2 55 % S4 74 % S6 51 % | c0203 | 0/6 | 4.25 | underpower / overvoltage / ripple |
| 32 | 3 | sa-096 | new_topology | 7e1794370091 | evaluated | S2 125 % S4 166 % S6 69 % | c0204 | 0/6 | 8.94 | underpower / overvoltage / ripple |
| 33 | 1 | sa-097 | new_topology | a4ae1fd72e5b | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | a854f3735970 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 0a5d55a15112 | evaluated | S2 235 % S4 339 % S6 138 % | c0213 | 0/6 | 3.50 | underpower / overvoltage / ripple |
| 34 | 1 | sa-100 | new_topology | 3d95cd822929 | screen_failed | S2 82 % S4 105 % S6 37 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 92bec4376cde | screen_failed | S2 80 % S4 101 % S6 34 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 900c8225f6f1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 9d0f020d18fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 882c56f4ea4e | evaluated | S2 246 % S4 354 % S6 138 % | c0230 | 0/6 | 5.44 | underpower / overvoltage / ripple |
| 35 | 3 | sa-105 | new_topology | 2765abd768ee | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 27e9b089ff22 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 7d12af5a72c2 | evaluated | S2 253 % S4 351 % S6 117 % | c0239 | 0/6 | -1.87 | underpower / overvoltage / ripple |
| 36 | 3 | sa-108 | new_topology | 94e4a23fb57f | screen_failed | S2 39 % S4 56 % S6 28 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 8581b4dcdef6 | evaluated | S2 123 % S4 158 % S6 63 % | c0248 | 0/6 | 3.37 | underpower / ripple |
| 37 | 2 | sa-110 | new_topology | ef7d214c0a35 | screen_failed | S2 87 % S4 116 % S6 47 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 5a0965efa022 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 8b0b47c2a41e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 2a03535a8cdd | screen_failed | S2 31 % S4 43 % S6 13 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 3b4909b11d78 | screen_failed | S2 73 % S4 93 % S6 41 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 6786b1fcea64 | evaluated | S2 144 % S4 188 % S6 74 % | c0265 | 0/6 | 9.33 | underpower / overvoltage / ripple |
| 39 | 2 | sa-116 | new_topology | e2f6f05c87c9 | evaluated | S2 109 % S4 148 % S6 66 % | c0266 | 0/6 | 8.71 | underpower / overvoltage / ripple |
| 39 | 3 | sa-117 | new_topology | 525c127bd787 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-027 | 48 | -3.83 | 9.48 | c0037 | 0/6 |
| c0053 | sa-045 | 48 | 9.31 | 9.62 | c0098 | 0/6 |
| c0062 | sa-047 | 48 | 9.06 | 9.52 | c0143 | 0/6 |
| c0079 | sa-052 | 8 | 7.68 | 7.72 | c0161 | 0/6 |
| c0168 | sa-082 | 48 | 8.67 | 9.49 | c0214 | 0/6 |
| c0204 | sa-096 | 40 | 8.94 | 9.64 | c0234 | 0/6 |

267 designs evaluated on the search conditions, 26 distinct structures (excluding the reference).

## Selected design

**c0234**: sa-096 (origin size, topology 7e1794370091)

```
L1 L pzp n2 0.01
R1 R pzn pzp 1.73e+05
C1 C pzn out 4.7e-05
C2 C n2 n1 4.04e-08
L2 L 0 n3 0.000719
D1 D n1 pzn DSI
D2 D n3 n1 DSCH
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.38 | 3.59 | 3.58e+03 | 0.00684 | 11.5 | 30.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.2 | 3.1 | 3.13e+03 | 0.0135 | 4.26 | 17.3 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 3.82 | 8.14 | 8.43e+03 | 0.00322 | 5.05 | 60.7 | ok | **FAIL** | **FAIL** | ok | ok |
| S4 | 1.19 | 2.94 | 2.99e+03 | 0.0141 | 2.72 | 13.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.11 | 3.04 | 2.93e+03 | 0.00369 | 16.7 | 34.4 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.04 | 3.1 | 3.36e+03 | 0.00683 | 13.4 | 28.1 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.31 | 3.24 | 3.25e+03 | 0.00925 | 7 | 21.5 | **FAIL** | ok | **FAIL** | ok | **FAIL** |
| H2 | 1.66 | 4.39 | 4.36e+03 | 0.00443 | 25.3 | 55 | **FAIL** | **FAIL** | **FAIL** | ok | ok |
| H3 | 4.6 | 9.78 | 1e+04 | 0.00317 | 3.42 | 84.1 | ok | **FAIL** | **FAIL** | ok | ok |
| H4 | 1.05 | 2.87 | 3.14e+03 | 0.0116 | 5.29 | 16.1 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0234: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.38 | >= 1.8 | -0.23 |
| search | S1 | ripple | 3.58 | <= 0.05 | -70.57 |
| search | S2 | vout_min | 1.2 | >= 1.8 | -0.33 |
| search | S2 | ripple | 3.13 | <= 0.05 | -61.63 |
| search | S3 | vout_max | 8.14 | <= 3.6 | -1.26 |
| search | S3 | ripple | 8.43 | <= 0.05 | -167.69 |
| search | S4 | vout_min | 1.19 | >= 1.8 | -0.34 |
| search | S4 | ripple | 2.99 | <= 0.05 | -58.83 |
| search | S5 | vout_min | 1.11 | >= 1.8 | -0.38 |
| search | S5 | ripple | 2.93 | <= 0.05 | -57.59 |
| search | S6 | vout_min | 1.04 | >= 1.8 | -0.42 |
| search | S6 | ripple | 3.36 | <= 0.05 | -66.12 |
| heldout | H1 | vout_min | 1.31 | >= 1.8 | -0.27 |
| heldout | H1 | ripple | 3.25 | <= 0.05 | -63.96 |
| heldout | H1 | settled | 0.0952 | <= 0.02 | -3.76 |
| heldout | H2 | vout_min | 1.66 | >= 1.8 | -0.08 |
| heldout | H2 | vout_max | 4.39 | <= 3.6 | -0.22 |
| heldout | H2 | ripple | 4.36 | <= 0.05 | -86.16 |
| heldout | H3 | vout_max | 9.78 | <= 3.6 | -1.72 |
| heldout | H3 | ripple | 10 | <= 0.05 | -199.88 |
| heldout | H4 | vout_min | 1.05 | >= 1.8 | -0.42 |
| heldout | H4 | ripple | 3.14 | <= 0.05 | -61.71 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3035 s |
| model calls | 39 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 21190 s |
| simulation wall time | 3032 s |
| screening simulations | 1407 |
| screening wall time | 1041 s |
| value sizing wall time | 1577 s |
| designs proposed / invalid / duplicate | 117 / 0 / 0 |
| structures / passed the screen | 117 / 26 |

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
