# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed7`. Stop reason: **sim_budget**. Selected design: **c0038** (sa-225).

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
| 1 | 1 | sa-001 | new_topology | 8462338318ec | screen_failed | S2 -65253 % S4 -435017 % S6 -148625 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 8d85f3765471 | screen_failed | S2 -83 % S4 -550 % S6 -182 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 462e44dcd78e | screen_failed | S2 -146919 % S4 -979462 % S6 -323222 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9cebf49885c8 | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 79290cde4493 | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 9e59ed455ef9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a8a08ff9fce2 | screen_failed | S2 -1 % S4 -9 % S6 -3 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e9082de82153 | screen_failed | S2 -2 % S4 -16 % S6 -5 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 2d6a61f8a91c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 0c743b0bcadc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 5cb298cda43d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 4e6524ede12a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | d3a5cb1e97b1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 47b90a4e5450 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 8da2aaf29326 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 6ed59ba66148 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 9f05b59852e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 16bd1cf322f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 4b2a47229c92 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 6b7e22cf21cb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1d3d64d059d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 8dc2f04f8ffb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 8c3d413b06ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | bf065a6241e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3263b2f2ef50 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | a8e82b690d0a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | f334ff037eee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 9e9e3b0f0d85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 74ac395bff87 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 19254f0c56ff | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | f9aa839fb2ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a20352fb1fec | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 93a9736693b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | c2f57329b565 | screen_failed | S2 -4331 % S4 -28873 % S6 -9528 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 64e34486c85f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 5f7153e45b15 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 9de9d2a609f8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 56423cf13f19 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | cdbf6b28908f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 2353aa9dcbe2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | d8894badaf69 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 6fa1e898058b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | e1de4dcf9a21 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 4a58552ebf3a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 5ffa6b2be631 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | f65ba7568a90 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | f3bdd750922d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | a166910f7334 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 14e27b482cd3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 08c89c897911 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 0d0251141214 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 3364c6468a4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | e9027fff49d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | a69a616d3745 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 162b235c930c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 6ffc099e5f33 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 662aff45a52c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 792127a1796e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | b7d82c5b6cb8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 64513bf6645d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 4737901128f1 | screen_failed | S2 1 % S4 5 % S6 1 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | bbb60f3b0fe7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 0bffefcdfa66 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | cfbd2761b196 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | e45b0bdd350e | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 03073aea46df | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 040b9e1712ab | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | f51a5080b926 | screen_failed | S2 -4 % S4 -27 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 3a22fdde2b91 | screen_failed | S2 -341 % S4 -2280 % S6 -751 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | a4ee63935e4c | screen_failed | S2 -2556 % S4 -17040 % S6 -6287 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 45642e35de80 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 06acc40410a5 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 0cd24a3bcf17 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 7764d9a95c5d | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 10896e16cee6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | b17e1568a064 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 162e231b57f2 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 269e1b7dd5ca | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | dbf6a9f81387 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 0e2990cb4d61 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 7ae012888b95 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 9be1d75e2ca7 | screen_failed | S2 -0 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | c881a57339b3 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 94fc45c9dda3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 803fcb3a9171 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | fe04057c413c | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 5141a45a9064 | screen_failed | S2 -1 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | c3befc8e4da7 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | c6408e5f7106 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | c9ef320fee74 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 13ad91abc371 | screen_failed | S2 4 % S4 14 % S6 8 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 7da64db11a07 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | c87c591cfee8 | screen_failed | S2 5 % S4 19 % S6 8 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | e53587ba8059 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | a1c9dc028abc | screen_failed | S2 8 % S4 30 % S6 17 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 1fc1e1f6fdd1 | screen_failed | S2 3 % S4 6 % S6 6 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | adfc6282920f | screen_failed | S2 7 % S4 25 % S6 16 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 10a6acb6bde8 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 85f20c462ea2 | screen_failed | S2 5 % S4 12 % S6 12 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 8335d0cdeade | screen_failed | S2 2 % S4 11 % S6 3 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 1d0e888d241a | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | fd9f88351f7a | screen_failed | S2 2 % S4 7 % S6 5 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 0d751d45e469 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 1da17d70cce3 | screen_failed | S2 6 % S4 19 % S6 13 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 42b538415216 | screen_failed | S2 5 % S4 19 % S6 8 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | cc876c13019c | screen_failed | S2 2 % S4 6 % S6 6 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 7bad3a9ff057 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 336015295e4b | screen_failed | S2 1 % S4 4 % S6 0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 34a5c0a5046a | screen_failed | S2 0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 06f592b24b1f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 93443855f3e0 | screen_failed | S2 1 % S4 6 % S6 39 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 2f9a215f4e49 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 15dfc2af75c9 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 9f1e99abac7e | screen_failed | S2 3 % S4 8 % S6 7 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 1a8c17f7c416 | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 798d6d9e4587 | screen_failed | S2 4 % S4 10 % S6 9 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 590ac0525a5b | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 1af7624f9415 | screen_failed | S2 3 % S4 9 % S6 7 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 72d5429a1100 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 4f85b8fe357a | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 90e54e12f883 | screen_failed | S2 5 % S4 18 % S6 12 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 3a6bad2eb479 | screen_failed | S2 2 % S4 4 % S6 4 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | c853f90b24cc | screen_failed | S2 7 % S4 25 % S6 15 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | b900e98709b0 | screen_failed | S2 2 % S4 8 % S6 5 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 92a6a5e8e697 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | fb0d25354c84 | screen_failed | S2 1 % S4 4 % S6 1 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 473cadce3869 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | f505e4940c03 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | e279900c7559 | screen_failed | S2 -1 % S4 -4 % S6 -14 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 906bcb135ca0 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | f393f92aa715 | screen_failed | S2 10 % S4 32 % S6 21 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 09d9128f0cbc | screen_failed | S2 -1 % S4 -4 % S6 -14 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | c27f331de389 | screen_failed | S2 6 % S4 21 % S6 13 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | a73429a8cf40 | screen_failed | S2 -0 % S4 -3 % S6 0 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | e8c60a1ce306 | screen_failed | S2 -1 % S4 -4 % S6 -14 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 6c1eccefd237 | screen_failed | S2 9 % S4 32 % S6 19 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | df96890df1ba | screen_failed | S2 8 % S4 27 % S6 15 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 32aa1197fe9c | screen_failed | S2 8 % S4 28 % S6 17 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 0fa8870e2a04 | screen_failed | S2 4 % S4 1 % S6 -4 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 5415313df130 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 592d4e22a648 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 53ccfed6bfc6 | screen_failed | S2 11 % S4 38 % S6 25 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | d5082ecde383 | screen_failed | S2 6 % S4 17 % S6 13 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | b3ef930d7e72 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 793bf801bd54 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | a703de4423c8 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 0c235691dd90 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | ee0dd9d3757f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 5197ba1ca879 | screen_failed | S2 2 % S4 2 % S6 10 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | f372ce28f42f | screen_failed | S2 5 % S4 7 % S6 12 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 70cd2eeb690a | screen_failed | S2 12 % S4 40 % S6 25 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | f3f6f1d33f4d | screen_failed | S2 2 % S4 2 % S6 12 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 37ae62e07f77 | screen_failed | S2 9 % S4 12 % S6 22 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | db1e244592cc | screen_failed | S2 8 % S4 14 % S6 19 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 896e48daabd0 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | acd9db5df34f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | a7618e6c24d6 | screen_failed | S2 7 % S4 13 % S6 14 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | becf4a8d0057 | screen_failed | S2 4 % S4 13 % S6 8 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 44b90cec0a9e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 71691ba5274a | screen_failed | S2 2 % S4 1 % S6 11 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 5291a2c8dc4d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 0a6ac027079e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 09fa4425d5ef | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 34e4b22094f7 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 772c55dee535 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | aeb170edfe69 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 64053f04b399 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 031d061dd54c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 97d65a991914 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 6165a55f99f4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 0b39b62105ea | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | e5e494ce996d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 46f5b714707b | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 24ef21c334bd | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 380631fd5cac | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | abbe2d131bf4 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 8a8a495cdd5d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 13d74c5e1ea4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | e2cf2357ffff | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | f7ac0ab52da8 | screen_failed | S2 -5654 % S4 -37703 % S6 -13107 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 93a9fbe5a1f9 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 0964d641a8fd | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | ce513495280d | screen_failed | S2 0 % S4 1 % S6 -1 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | cace950915fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 86e9bbd0c6d4 | screen_failed | S2 0 % S4 -0 % S6 2 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 65be923953cd | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 1f7c702ed7d2 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | f2d00748e4ac | evaluated | S2 58 % S4 91 % S6 158 % | c0001 | 0/6 | -4.87 | underpower / ripple |
| 64 | 1 | sa-190 | new_topology | f1b95ad9d6f1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 21a25cc95229 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | b1ce837225f5 | evaluated | S2 56 % S4 82 % S6 158 % | c0002 | 0/6 | -4.84 | underpower / ripple |
| 65 | 1 | sa-193 | new_topology | cd95638b3190 | evaluated | S2 66 % S4 129 % S6 163 % | c0003 | 0/6 | -4.75 | underpower / ripple |
| 65 | 2 | sa-194 | new_topology | ad98159ff268 | screen_failed | S2 19 % S4 11 % S6 89 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 8345dc0913c0 | screen_failed | S2 47 % S4 61 % S6 137 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 9a883e53098e | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | c30b373aace5 | evaluated | S2 51 % S4 65 % S6 135 % | c0004 | 0/6 | -4.93 | underpower / ripple |
| 66 | 3 | sa-198 | new_topology | 354bc8664d46 | screen_failed | S2 4 % S4 1 % S6 25 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 66991328ddf1 | screen_failed | S2 -1 % S4 -4 % S6 -15 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 1c4175926700 | evaluated | S2 70 % S4 141 % S6 170 % | c0005 | 0/6 | -4.69 | underpower / ripple |
| 67 | 3 | sa-201 | new_topology | c750c64ff4c0 | evaluated | S2 57 % S4 81 % S6 138 % | c0006 | 0/6 | -4.86 | underpower / ripple |
| 68 | 1 | sa-202 | new_topology | 4d5fd8b40f84 | evaluated | S2 76 % S4 180 % S6 181 % | c0007 | 0/6 | -2.50 | underpower / ripple |
| 68 | 2 | sa-203 | new_topology | 64a00bb10952 | screen_failed | S2 26 % S4 11 % S6 91 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | f335c75e4ca2 | screen_failed | S2 13 % S4 27 % S6 20 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | a0bd59519f27 | screen_failed | S2 44 % S4 40 % S6 124 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 38a0ad83ebc2 | screen_failed | S2 26 % S4 13 % S6 96 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 5ce550e7c63b | evaluated | S2 72 % S4 166 % S6 185 % | c0008 | 0/6 | -2.57 | underpower / ripple |
| 70 | 1 | sa-208 | new_topology | b3e8de69a1f8 | screen_failed | S2 -1 % S4 -4 % S6 -14 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | b064a0646c4c | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | cab4f14f59ae | evaluated | S2 62 % S4 95 % S6 159 % | c0009 | 0/6 | -4.89 | underpower / ripple |
| 71 | 1 | sa-211 | new_topology | ab5fe827a4da | screen_failed | S2 7 % S4 3 % S6 53 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 3f87c8235ca2 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 46a6b2cfbdf4 | evaluated | S2 61 % S4 98 % S6 156 % | c0010 | 0/6 | -4.85 | underpower / ripple |
| 72 | 1 | sa-214 | new_topology | 5091558a7383 | evaluated | S2 78 % S4 189 % S6 198 % | c0011 | 0/6 | -2.46 | underpower / ripple |
| 72 | 2 | sa-215 | new_topology | 791db8d598bd | screen_failed | S2 37 % S4 25 % S6 118 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 4d4ca8331e11 | screen_failed | S2 -0 % S4 -3 % S6 -14 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | efbbff804477 | screen_failed | S2 36 % S4 25 % S6 125 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | b2015da9ae08 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 942bbbdf1309 | screen_failed | S2 42 % S4 46 % S6 133 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | d1b6c59e4b13 | evaluated | S2 66 % S4 128 % S6 178 % | c0012 | 0/6 | -4.75 | underpower / ripple |
| 74 | 2 | sa-221 | new_topology | e3c4749d6281 | evaluated | S2 123 % S4 472 % S6 269 % | c0013 | 0/6 | 10.66 | underpower / ripple |
| 74 | 3 | sa-222 | new_topology | 65fd8d9a1978 | evaluated | S2 87 % S4 262 % S6 218 % | c0014 | 0/6 | -4.65 | underpower / ripple |
| 75 | 1 | sa-223 | new_topology | ec0f31a46021 | evaluated | S2 114 % S4 409 % S6 250 % | c0023 | 0/6 | 10.34 | underpower / ripple |
| 75 | 2 | sa-224 | new_topology | 3cfc53234021 | evaluated | S2 123 % S4 472 % S6 269 % | c0024 | 0/6 | 10.66 | underpower / ripple |
| 75 | 3 | sa-225 | new_topology | fcbbddaa9a85 | evaluated | S2 123 % S4 472 % S6 269 % | c0025 | 0/6 | 11.05 | underpower / ripple |
| 76 | 1 | sa-226 | new_topology | c3289e657983 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 305fe45b924f | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 715592912e35 | evaluated | S2 123 % S4 472 % S6 269 % | c0034 | 0/6 | 11.04 | underpower / ripple |
| 77 | 1 | sa-229 | new_topology | 09a85b1f518a | evaluated | S2 113 % S4 408 % S6 249 % | c0043 | 0/6 | 10.28 | underpower / ripple |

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
| 74 | 1 | 0 | - |
| 75 | 1 | 0 | - |
| 76 | 1 | 0 | - |
| 77 | 1 | 0 | - |

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0013 | sa-221 | 8 | 10.66 | 10.66 | c0020 | 0/6 |
| c0025 | sa-225 | 16 | 11.05 | 11.06 | c0038 | 0/6 |

44 designs evaluated on the search conditions, 19 distinct structures (excluding the reference).

## Selected design

**c0038**: sa-225 (origin size, topology fcbbddaa9a85)

```
D1 D pzn pzp DSCH
R1 R out n1 1.65e+03
C1 C pzp n5 1.36e-06
R2 R n1 n3 1.97e+03
C2 C n6 n3 2.92e-06
R3 R n2 pzn 54.1
D2 D pzp n6 DSCH
R4 R pzp n7 1.5e+06
D3 D 0 n2 DSI
C3 C n4 pzp 4.7e-05
D4 D n4 n5 DSI
L1 L n6 n7 0.00193
R5 R pzp n6 3.08e+07
L2 L n1 n4 0.000141
D5 D 0 out DZ33
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.44 | 3.39 | 3.39e+03 | 0.00205 | 12.1 | 28.6 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.26 | 3.36 | 3.36e+03 | 0.00218 | 22.1 | 30.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.6 | 3.42 | 3.46e+03 | 0.00133 | 2.25 | 98.2 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1.34 | 3.16 | 3.07e+03 | 0.00272 | 3.13 | 4.1 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.46 | 3.39 | 3.39e+03 | 0.00254 | 8.69 | 22.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.43 | 3.39 | 3.4e+03 | 0.00226 | 11.7 | 21.5 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.36 | 3.32 | 3.27e+03 | 0.00253 | 7.26 | 9.29 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.41 | 3.4 | 3.4e+03 | 0.00159 | 18.2 | 42.3 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.58 | 3.4 | 3.56e+03 | 0.00123 | 0.497 | 132 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.27 | 3.37 | 3.4e+03 | 0.00223 | 16.8 | 28.5 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0038: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.44 | >= 1.8 | -0.20 |
| search | S1 | ripple | 3.39 | <= 0.02 | -168.60 |
| search | S2 | vout_min | 1.26 | >= 1.8 | -0.30 |
| search | S2 | ripple | 3.36 | <= 0.02 | -166.78 |
| search | S3 | vout_min | 1.6 | >= 1.8 | -0.11 |
| search | S3 | ripple | 3.46 | <= 0.02 | -171.86 |
| search | S4 | vout_min | 1.34 | >= 1.8 | -0.26 |
| search | S4 | ripple | 3.07 | <= 0.02 | -152.67 |
| search | S5 | vout_min | 1.46 | >= 1.8 | -0.19 |
| search | S5 | ripple | 3.39 | <= 0.02 | -168.45 |
| search | S6 | vout_min | 1.43 | >= 1.8 | -0.21 |
| search | S6 | ripple | 3.4 | <= 0.02 | -168.86 |
| heldout | H1 | vout_min | 1.36 | >= 1.8 | -0.24 |
| heldout | H1 | ripple | 3.27 | <= 0.02 | -162.61 |
| heldout | H2 | vout_min | 1.41 | >= 1.8 | -0.21 |
| heldout | H2 | ripple | 3.4 | <= 0.02 | -168.88 |
| heldout | H3 | vout_min | 1.58 | >= 1.8 | -0.12 |
| heldout | H3 | ripple | 3.56 | <= 0.02 | -177.15 |
| heldout | H4 | vout_min | 1.27 | >= 1.8 | -0.29 |
| heldout | H4 | ripple | 3.4 | <= 0.02 | -169.09 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2152 s |
| model calls | 77 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13686 s |
| simulation wall time | 2137 s |
| screening simulations | 2751 |
| screening wall time | 1591 s |
| value sizing wall time | 165 s |
| designs proposed / invalid / duplicate | 229 / 0 / 0 |
| structures / passed the screen | 229 / 19 |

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
