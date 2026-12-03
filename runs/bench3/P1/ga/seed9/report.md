# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P1/ga/seed9`. Stop reason: **sim_budget**. Selected design: **c0036** (ga-022).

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | ok | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | ok | ok | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | ok | ok |
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | ga-001 | new_topology | fb5f2c3638af | screen_failed | S2 -189 % S4 -1136 % S6 -522 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -117912 % S4 -786082 % S6 -264898 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -148 % S4 -731 % S6 -335 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 0833d9277817 | screen_failed | S2 -21512 % S4 -143415 % S6 -47327 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 10982d523eda | screen_failed | S2 -109895 % S4 -732632 % S6 -248998 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | c14cc0229076 | screen_failed | S2 -124522 % S4 -830149 % S6 -273949 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 3483780d3328 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -5 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e5fbfac0916a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -100 % S4 -319 % S6 -205 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | ga-012 | new_topology | 564be67efecb | screen_failed | S2 -138247 % S4 -921645 % S6 -304143 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 59b93c133fe3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 14031b6d237d | screen_failed | S2 -377 % S4 -2512 % S6 -831 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 1d7e5a33b4c5 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | db3913e98725 | screen_failed | S2 -99346 % S4 -662309 % S6 -218562 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | ebcc695030a1 | screen_failed | S2 4 % S4 -12 % S6 4 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | f2e8365a290d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | a5c21d7a4ab3 | screen_failed | S2 -35 % S4 -235 % S6 -78 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | c8e3db277783 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | a4c26d82aa58 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 57c37d36c2d6 | evaluated | S2 81 % S4 197 % S6 151 % | c0001 | 0/6 | -12.21 | underpower / slow_start / not_settled / ripple |
| 8 | 2 | ga-023 | new_topology | 655c1dccfa96 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | d7ba61f3e4d6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | b301358d6eb6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 8323b3fcbf65 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | dae8d48312d1 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 1694e520d9c4 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | b290be4db2b8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 80c9b3bcf18b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | d627277446fb | evaluated | S2 85 % S4 214 % S6 162 % | c0026 | 0/6 | -10.96 | underpower / overvoltage / not_settled / ripple |
| 11 | 2 | ga-032 | new_topology | b8f6975c5128 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 9dd0352c43cf | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | 70af572881e7 | screen_failed | S2 1 % S4 8 % S6 3 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 0addd991e5c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 10fb5dde0681 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | a7b4586f5751 | screen_failed | S2 -4 % S4 -30 % S6 -10 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | 2300e4c978a8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 4bae9a3d8b84 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 6ac474a1b385 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | f9f3342fc3c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | d581fdeba10a | screen_failed | S2 -12 % S4 -42 % S6 -25 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | 12ae1445e853 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 78d985417a11 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 57cc1c89b8e4 | evaluated | S2 75 % S4 156 % S6 145 % | c0059 | 0/6 | -6.69 | pinned / underpower |
| 16 | 1 | ga-046 | new_topology | 2181dc11c7a1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | ad12a89dc52c | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | f0cef2aca664 | screen_failed | S2 0 % S4 3 % S6 1 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 15f60cd11bbb | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 25b81458d58a | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | d3f49e706dcc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | a32187fc60ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 21b02f6f0d2d | evaluated | S2 88 % S4 239 % S6 167 % | c0084 | 0/6 | 9.12 | underpower / overvoltage / ripple |
| 18 | 3 | ga-054 | new_topology | 0a5cda3e03c4 | screen_failed | S2 -4 % S4 -16 % S6 -16 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | a633586facac | screen_failed | S2 -4 % S4 -27 % S6 -8 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 78ec45d095d7 | screen_failed | S2 24 % S4 115 % S6 69 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 35d6e650ec4c | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | f327549e0eca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 83a785c0d102 | screen_failed | S2 -4 % S4 -20 % S6 -9 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | b26f7be4c106 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | 16fdff34eb23 | screen_failed | S2 -7 % S4 -48 % S6 -16 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | e9b1f3c497e6 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 914c10c88894 | screen_failed | S2 -6 % S4 -36 % S6 -12 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | f39bcc36a4b5 | evaluated | S2 80 % S4 201 % S6 140 % | c0117 | 0/6 | -12.51 | underpower / ripple |
| 22 | 2 | ga-065 | new_topology | f17c9191d362 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | c693fdf67161 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 9eb258d2ac06 | screen_failed | S2 0 % S4 3 % S6 1 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | a2b1a6670d3b | screen_failed | S2 20 % S4 148 % S6 59 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | c919056711a6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | b03d7c3b9791 | evaluated | S2 72 % S4 135 % S6 147 % | c0134 | 0/6 | -3.35 | overvoltage / ripple / underpower |
| 24 | 2 | ga-071 | new_topology | 3b65e94d0fcf | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 62250cf5e894 | evaluated | S2 85 % S4 215 % S6 162 % | c0135 | 0/6 | -4.67 | pinned / underpower |
| 25 | 1 | ga-073 | new_topology | 991b4917d18e | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 03468c637e13 | evaluated | S2 80 % S4 213 % S6 143 % | c0144 | 0/6 | 9.20 | underpower / overvoltage / ripple |
| 25 | 3 | ga-075 | new_topology | 11e31e20230a | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | 268d3c439125 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | 372d9ecca0f5 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 3b5100bc72ca | screen_failed | S2 38 % S4 36 % S6 54 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 2067ecd9b8f6 | screen_failed | S2 -4 % S4 -29 % S6 -11 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 8380c082cdbc | screen_failed | S2 -90025 % S4 -600304 % S6 -198061 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 1ead4c358b6e | screen_failed | S2 -7 % S4 -41 % S6 -27 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | e4faaaaf3493 | evaluated | S2 88 % S4 239 % S6 161 % | c0169 | 0/6 | 9.14 | underpower / overvoltage / ripple |
| 28 | 2 | ga-083 | new_topology | 7cfa6e0cfebe | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | ebe5def7b597 | screen_failed | S2 -8 % S4 -46 % S6 -29 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 178c8fa0c3e3 | screen_failed | S2 9 % S4 25 % S6 3 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 7701be9ca5ad | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 59f874534e09 | evaluated | S2 79 % S4 189 % S6 153 % | c0178 | 0/6 | -13.57 | underpower / ripple |
| 30 | 1 | ga-088 | new_topology | 69f679e41908 | screen_failed | S2 -5 % S4 -31 % S6 -23 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | f909860e0af9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | a5867773ebc7 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | c4337a398db0 | evaluated | S2 74 % S4 146 % S6 152 % | c0195 | 0/6 | -2.92 | overvoltage / ripple / underpower |
| 31 | 2 | ga-092 | new_topology | f60b75ca8530 | evaluated | S2 90 % S4 249 % S6 162 % | c0196 | 0/6 | 8.08 | underpower / overvoltage / ripple |
| 31 | 3 | ga-093 | new_topology | c3312c1315fe | evaluated | S2 73 % S4 144 % S6 150 % | c0197 | 0/6 | -9.17 | pinned / underpower |
| 32 | 1 | ga-094 | new_topology | 52596ffd9bf7 | evaluated | S2 81 % S4 200 % S6 152 % | c0206 | 0/6 | -8.32 | pinned / underpower |
| 32 | 2 | ga-095 | new_topology | d1710670c7b4 | evaluated | S2 88 % S4 242 % S6 157 % | c0207 | 0/6 | 9.14 | underpower / overvoltage / ripple |
| 32 | 3 | ga-096 | new_topology | e3d7dfb526c8 | evaluated | S2 79 % S4 197 % S6 153 % | c0208 | 0/6 | 7.97 | underpower / overvoltage / ripple |
| 33 | 1 | ga-097 | new_topology | 86ed98dedab7 | evaluated | S2 83 % S4 207 % S6 164 % | c0217 | 0/6 | -13.07 | pinned / underpower |
| 33 | 2 | ga-098 | new_topology | 7f04ff0e903e | screen_failed | S2 -145105 % S4 -967367 % S6 -319231 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | ac743befb415 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | f5e1ef8b1250 | screen_failed | S2 -5 % S4 -30 % S6 -11 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 24cbd01af76e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 5d93ee4c594b | evaluated | S2 80 % S4 184 % S6 155 % | c0226 | 0/6 | 6.99 | underpower / overvoltage / ripple |
| 35 | 1 | ga-103 | new_topology | 45af372db389 | evaluated | S2 72 % S4 155 % S6 134 % | c0235 | 0/6 | 7.93 | underpower / overvoltage / ripple |
| 35 | 2 | ga-104 | new_topology | fe222a31eafb | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | e8b21e338de8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | c770e34c1713 | evaluated | S2 87 % S4 234 % S6 164 % | c0244 | 0/6 | 9.14 | underpower / overvoltage / ripple |
| 36 | 2 | ga-107 | new_topology | 9da14e2c92f8 | screen_failed | S2 -7 % S4 -41 % S6 -28 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 0b4714f095b6 | evaluated | S2 78 % S4 172 % S6 148 % | c0245 | 0/6 | 5.48 | underpower / overvoltage / ripple |
| 37 | 1 | ga-109 | new_topology | dd8d347ae16e | evaluated | S2 81 % S4 195 % S6 154 % | c0254 | 0/6 | -7.26 | pinned / underpower |
| 37 | 2 | ga-110 | new_topology | eeb7bc0de95d | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 515ee83ec24e | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 62a768dbb71e | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | b32b01a12c3f | evaluated | S2 81 % S4 190 % S6 160 % | c0263 | 0/6 | -2.46 | overvoltage / ripple / underpower |
| 38 | 3 | ga-114 | new_topology | e180b56b4d11 | evaluated | S2 87 % S4 236 % S6 159 % | c0264 | 0/6 | 10.94 | underpower / ripple |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-022 | 48 | -12.21 | 29.02 | c0036 | 1/6 |
| c0026 | ga-031 | 48 | -10.96 | 15.30 | c0079 | 0/6 |
| c0084 | ga-053 | 48 | 9.12 | 9.81 | c0202 | 0/6 |
| c0144 | ga-074 | 48 | 9.20 | 10.21 | c0149 | 0/6 |
| c0169 | ga-082 | 48 | 9.14 | 10.21 | c0229 | 0/6 |
| c0264 | ga-114 | 8 | 10.94 | 11.05 | c0265 | 0/6 |

273 designs evaluated on the search conditions, 24 distinct structures (excluding the reference).

## Selected design

**c0036**: ga-022 (origin size, topology 57c37d36c2d6)

```
R1 R n3 pzp 7.95e+04
C1 C pzp pzn 1.69e-10
C2 C out 0 5.94e-07
D1 D 0 pzp DZ33
D2 D pzn pzp DSCH
R2 R n1 pzn 1e+08
S1 S pzp n1 ctrl=G1
R3 R 0 pzn 232
D3 D n3 out DSCH
S2 S pzp n3 ctrl=G1
G1 SYNC ton=0.001s phase=-0.25 edges=both
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.34 | 2.38 | 86.5 | 0.153 | 16.7 | 23.5 | ok | ok | **FAIL** | ok | ok |
| S2 | 1.43 | 1.48 | 110 | - | 13.7 | 22 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 3.25 | 3.26 | 27.2 | 0.053 | 4.8 | 84.2 | ok | ok | ok | ok | ok |
| S4 | 2.1 | 2.13 | 47.7 | 0.323 | 4.43 | 7.31 | ok | ok | ok | ok | **FAIL** |
| S5 | 2.42 | 2.46 | 82.6 | 0.179 | 12.5 | 19.8 | ok | ok | **FAIL** | ok | ok |
| S6 | 2.09 | 2.12 | 84.7 | 0.185 | 13.2 | 19.2 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.91 | 1.93 | 56.8 | 0.345 | 7.78 | 11.3 | ok | ok | **FAIL** | ok | ok |
| H2 | 2.27 | 2.31 | 106 | 0.128 | 23.3 | 32.1 | ok | ok | **FAIL** | ok | ok |
| H3 | 3.17 | 3.18 | 10.1 | 0.0527 | 1.01 | 109 | ok | ok | ok | ok | ok |
| H4 | 1.34 | 1.39 | 114 | - | 9.04 | 21.6 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | ok | **FAIL** | ok |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | ok | ok | ok |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Robustness

Monte Carlo on c0036: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 100 % |
| S4 | 44 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 100 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | ripple | 0.0865 | <= 0.05 | -0.73 |
| search | S2 | vout_min | 1.43 | >= 1.8 | -0.20 |
| search | S2 | ripple | 0.11 | <= 0.05 | -1.21 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0227 | <= 0.02 | -0.13 |
| search | S5 | ripple | 0.0826 | <= 0.05 | -0.65 |
| search | S6 | ripple | 0.0847 | <= 0.05 | -0.69 |
| heldout | H1 | ripple | 0.0568 | <= 0.05 | -0.14 |
| heldout | H2 | ripple | 0.106 | <= 0.05 | -1.12 |
| heldout | H4 | vout_min | 1.34 | >= 1.8 | -0.25 |
| heldout | H4 | ripple | 0.114 | <= 0.05 | -1.28 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2716 s |
| model calls | 39 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18953 s |
| simulation wall time | 2713 s |
| screening simulations | 1371 |
| screening wall time | 771 s |
| value sizing wall time | 1557 s |
| designs proposed / invalid / duplicate | 114 / 0 / 0 |
| structures / passed the screen | 114 / 24 |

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
