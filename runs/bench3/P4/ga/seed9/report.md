# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/ga/seed9`. Stop reason: **sim_budget**. Selected design: **c0039** (ga-022).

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
| 1 | 1 | ga-001 | new_topology | fb5f2c3638af | screen_failed | S2 -438 % S4 -885 % S6 -255 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -534534 % S4 -786079 % S6 -163083 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -478 % S4 -692 % S6 -217 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 0833d9277817 | screen_failed | S2 -97522 % S4 -143415 % S6 -28683 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 10982d523eda | screen_failed | S2 -498190 % S4 -732632 % S6 -154254 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | c14cc0229076 | screen_failed | S2 -564500 % S4 -830147 % S6 -166030 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 3483780d3328 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -20 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e5fbfac0916a | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -237 % S4 -316 % S6 -133 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | ga-012 | new_topology | 564be67efecb | screen_failed | S2 -626718 % S4 -921645 % S6 -184329 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 59b93c133fe3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 14031b6d237d | screen_failed | S2 -937 % S4 -1378 % S6 -504 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 1d7e5a33b4c5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | db3913e98725 | screen_failed | S2 -450370 % S4 -662308 % S6 -132462 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ebcc695030a1 | screen_failed | S2 3 % S4 -6 % S6 1 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | f2e8365a290d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | a5c21d7a4ab3 | screen_failed | S2 -160 % S4 -235 % S6 -47 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | c8e3db277783 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | a4c26d82aa58 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 57c37d36c2d6 | evaluated | S2 180 % S4 220 % S6 70 % | c0001 | 0/6 | -11.53 | underpower / slow_start / not_settled / ripple |
| 8 | 2 | ga-023 | new_topology | 655c1dccfa96 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | d7ba61f3e4d6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | b301358d6eb6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 8323b3fcbf65 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | dae8d48312d1 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 1694e520d9c4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | b290be4db2b8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 80c9b3bcf18b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | d627277446fb | evaluated | S2 183 % S4 227 % S6 72 % | c0026 | 0/6 | -9.17 | underpower / overvoltage / slow_start / not_settled / ripple |
| 11 | 2 | ga-032 | new_topology | b8f6975c5128 | screen_failed | S2 0 % S4 0 % S6 -2 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 9dd0352c43cf | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 70af572881e7 | screen_failed | S2 6 % S4 9 % S6 2 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 0addd991e5c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 10fb5dde0681 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | a7b4586f5751 | screen_failed | S2 -20 % S4 -30 % S6 -7 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 2300e4c978a8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 4bae9a3d8b84 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 6ac474a1b385 | screen_failed | S2 -2 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | f9f3342fc3c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | d581fdeba10a | screen_failed | S2 -35 % S4 -59 % S6 -12 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 12ae1445e853 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 78d985417a11 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 57cc1c89b8e4 | evaluated | S2 164 % S4 189 % S6 85 % | c0059 | 0/6 | -7.10 | pinned / underpower |
| 16 | 1 | ga-046 | new_topology | 2181dc11c7a1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | ad12a89dc52c | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | f0cef2aca664 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | d1fda2dfa149 | screen_failed | S2 44 % S4 46 % S6 30 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 25b81458d58a | screen_failed | S2 9 % S4 13 % S6 0 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | d3f49e706dcc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 31cb8abf7bc8 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | aa8051bab32e | screen_failed | S2 5 % S4 5 % S6 1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 0da7045fcfcc | screen_failed | S2 3 % S4 4 % S6 3 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 952857c846bd | evaluated | S2 156 % S4 176 % S6 78 % | c0092 | 0/6 | -10.98 | underpower / ripple |
| 19 | 2 | ga-056 | new_topology | 82c6e711e231 | screen_failed | S2 76 % S4 86 % S6 44 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 31b2e59a6926 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | e6ef94c7fca8 | evaluated | S2 150 % S4 168 % S6 99 % | c0101 | 0/6 | 17.46 | underpower / ripple |
| 20 | 2 | ga-059 | new_topology | 1c53a1d13ea4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 99f86847ee50 | screen_failed | S2 -18 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 5cae09da4db7 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 3acca7376921 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | e9b1f3c497e6 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | 4939cbb4b7f3 | screen_failed | S2 -17 % S4 -27 % S6 -5 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 493f976ef22d | evaluated | S2 152 % S4 195 % S6 94 % | c0118 | 0/6 | -11.89 | underpower / not_settled / ripple |
| 22 | 3 | ga-066 | new_topology | b94666bef694 | screen_failed | S2 25 % S4 37 % S6 8 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | f9227f3fc268 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | 4e19ef0341fb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 29d84392d754 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 18724313f768 | screen_failed | S2 10 % S4 14 % S6 3 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 7ba7d219b2fe | screen_failed | S2 6 % S4 7 % S6 1 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | c01519d1fae8 | evaluated | S2 105 % S4 138 % S6 71 % | c0135 | 0/6 | -10.77 | underpower / slow_start / not_settled / ripple |
| 25 | 1 | ga-073 | new_topology | 6c33474c3d9a | evaluated | S2 175 % S4 210 % S6 90 % | c0144 | 0/6 | -12.97 | underpower / ripple |
| 25 | 2 | ga-074 | new_topology | cecca0c12f7d | screen_failed | S2 -2 % S4 -3 % S6 -5 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | da2f528e68ec | screen_failed | S2 -33 % S4 -48 % S6 -8 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | fe660fa8ed97 | screen_failed | S2 3 % S4 4 % S6 2 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | df4183d89671 | screen_failed | S2 -14 % S4 -17 % S6 -9 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | e1bb80a3f36e | screen_failed | S2 -4 % S4 -7 % S6 5 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | c4c9464eb61f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 116de8bc209a | evaluated | S2 178 % S4 219 % S6 72 % | c0161 | 0/6 | -8.79 | underpower / slow_start / not_settled / ripple |
| 27 | 3 | ga-081 | new_topology | 60b59a3780be | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 974ca1f93042 | screen_failed | S2 -1 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 9d3da70b764e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | e0998a760029 | evaluated | S2 173 % S4 202 % S6 108 % | c0170 | 0/6 | -12.12 | underpower / ripple |
| 29 | 1 | ga-085 | new_topology | 28c833ace6cd | screen_failed | S2 -0 % S4 -0 % S6 -4 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | f7947e6d4b61 | screen_failed | S2 21 % S4 31 % S6 -4 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | bd538a3d4de5 | evaluated | S2 88 % S4 114 % S6 56 % | c0179 | 0/6 | -10.00 | underpower / ripple |
| 30 | 1 | ga-088 | new_topology | fd7fa7e25e67 | screen_failed | S2 -4 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | f911860c2369 | evaluated | S2 157 % S4 176 % S6 103 % | c0188 | 0/6 | -12.45 | underpower / slow_start / not_settled / ripple |
| 30 | 3 | ga-090 | new_topology | 07bb0f1fedc3 | evaluated | S2 107 % S4 117 % S6 73 % | c0189 | 0/6 | -2.85 | underpower / not_settled / ripple |
| 31 | 1 | ga-091 | new_topology | ee5c14843fa7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | 6c67830f1eb3 | evaluated | S2 174 % S4 215 % S6 70 % | c0198 | 1/6 | 24.94 | underpower / not_settled / ripple |
| 31 | 3 | ga-093 | new_topology | 524d55ddf94d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | addff938481f | evaluated | S2 156 % S4 177 % S6 105 % | c0207 | 0/6 | 10.09 | underpower / ripple |
| 32 | 2 | ga-095 | new_topology | 5949c22a1343 | screen_failed | S2 -38 % S4 -56 % S6 -13 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 6135d29316e6 | evaluated | S2 142 % S4 157 % S6 92 % | c0208 | 0/6 | -10.96 | underpower / slow_start / not_settled / ripple |
| 33 | 1 | ga-097 | new_topology | a7cf485717dd | screen_failed | S2 -13 % S4 -19 % S6 -6 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | b324f957d8f0 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 2d60f9e9ca88 | screen_failed | S2 -38 % S4 -52 % S6 -12 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | d6fe5f5b8ff5 | evaluated | S2 162 % S4 190 % S6 86 % | c0225 | 0/6 | -6.59 | pinned / underpower |
| 34 | 2 | ga-101 | new_topology | a95639065bec | evaluated | S2 164 % S4 214 % S6 113 % | c0226 | 0/6 | -6.24 | underpower / ripple |
| 34 | 3 | ga-102 | new_topology | 47e0522a2220 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | e1d51949ab02 | evaluated | S2 167 % S4 196 % S6 109 % | c0235 | 0/6 | 10.30 | underpower / ripple |
| 35 | 2 | ga-104 | new_topology | 1b601fd59f06 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | 99fefffc72db | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 9daa53adf814 | screen_failed | S2 0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 1b1d98b20b12 | evaluated | S2 180 % S4 233 % S6 75 % | c0244 | 0/6 | 8.88 | underpower / ripple |
| 36 | 3 | ga-108 | new_topology | af6992d36419 | screen_failed | S2 23 % S4 19 % S6 10 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 175605e00855 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 68bf9f8d5948 | evaluated | S2 177 % S4 216 % S6 68 % | c0253 | 0/6 | -7.92 | pinned / underpower |
| 37 | 3 | ga-111 | new_topology | 27aa489e1ac9 | screen_failed | S2 4 % S4 7 % S6 3 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 240d3b994136 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 10b94f37a979 | screen_failed | S2 -622160 % S4 -914942 % S6 -182988 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 107096eb79cb | screen_failed | S2 -18 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | 0f110b4fa343 | evaluated | S2 77 % S4 94 % S6 94 % | c0270 | 1/6 | 22.93 | underpower / slow_start / not_settled / ripple |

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
| c0001 | ga-022 | 48 | -11.53 | 34.06 | c0039 | 2/6 |
| c0026 | ga-031 | 48 | -9.17 | 15.23 | c0094 | 0/6 |
| c0101 | ga-058 | 48 | 17.46 | 22.84 | c0138 | 1/6 |
| c0135 | ga-072 | 48 | -10.77 | 23.56 | c0261 | 1/6 |
| c0198 | ga-092 | 48 | 24.94 | 29.17 | c0218 | 1/6 |
| c0235 | ga-103 | 8 | 10.30 | 10.30 | c0265 | 0/6 |

271 designs evaluated on the search conditions, 22 distinct structures (excluding the reference).

## Selected design

**c0039**: ga-022 (origin size, topology 57c37d36c2d6)

```
R1 R n3 pzp 1.79e+04
C1 C pzp pzn 1e-10
C2 C out 0 1.01e-06
D1 D 0 pzp DZ33
D2 D pzn pzp DSCH
R2 R n1 pzn 6.47e+06
S1 S pzp n1 ctrl=G1
R3 R 0 pzn 67.2
D3 D n3 out DSCH
S2 S pzp n3 ctrl=G1
G1 SYNC ton=0.001s phase=0.0582 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.5 | 2.53 | 64.4 | 0.215 | 18.9 | 29.7 | ok | ok | **FAIL** | ok | ok |
| S2 | 2.23 | 2.3 | 149 | 0.447 | 7.31 | 14 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 3.26 | 3.26 | 4.37 | 0.076 | 2.26 | 71.4 | ok | ok | ok | ok | ok |
| S4 | 2.25 | 2.31 | 142 | 0.448 | 5.04 | 11.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.12 | 2.14 | 49.2 | 0.143 | 29.8 | 47.1 | ok | ok | ok | ok | ok |
| S6 | 1.44 | 1.48 | 79.1 | - | 10.4 | 26.2 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.45 | 97.1 | 0.299 | 12.3 | 17.6 | ok | ok | **FAIL** | ok | **FAIL** |
| H2 | 2.45 | 2.47 | 50.8 | 0.13 | 27.2 | 52.5 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.17 | 3.17 | 2.83 | 0.0668 | 1.01 | 95.2 | ok | ok | ok | ok | ok |
| H4 | 1.75 | 1.8 | 104 | 0.791 | 6.55 | 14.2 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0039: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 100 % |
| S4 | 0 % |
| S5 | 56 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 56 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.0644 | <= 0.05 | -0.29 |
| search | S2 | ripple | 0.149 | <= 0.05 | -1.98 |
| search | S2 | startup | 0.447 | <= 0.4 | -0.12 |
| search | S2 | settled | 0.11 | <= 0.02 | -4.48 |
| search | S4 | ripple | 0.142 | <= 0.05 | -1.85 |
| search | S4 | startup | 0.448 | <= 0.4 | -0.12 |
| search | S4 | settled | 0.116 | <= 0.02 | -4.81 |
| search | S6 | vout_min | 1.44 | >= 1.8 | -0.20 |
| search | S6 | ripple | 0.0791 | <= 0.05 | -0.58 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | ripple | 0.0971 | <= 0.05 | -0.94 |
| heldout | H1 | settled | 0.0604 | <= 0.02 | -2.02 |
| heldout | H2 | ripple | 0.0508 | <= 0.05 | -0.02 |
| heldout | H4 | vout_min | 1.75 | >= 1.8 | -0.03 |
| heldout | H4 | ripple | 0.104 | <= 0.05 | -1.08 |
| heldout | H4 | startup | 0.791 | <= 0.4 | -0.98 |
| heldout | H4 | settled | 0.0481 | <= 0.02 | -1.41 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2960 s |
| model calls | 39 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19095 s |
| simulation wall time | 2957 s |
| screening simulations | 1383 |
| screening wall time | 1079 s |
| value sizing wall time | 1531 s |
| designs proposed / invalid / duplicate | 115 / 0 / 0 |
| structures / passed the screen | 115 / 22 |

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
