# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/sa/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 8462338318ec | screen_failed | S2 -676818 % S4 -3181046 % S6 -1500583 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -9 % S4 -41 % S6 -20 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 8d85f3765471 | screen_failed | S2 -533 % S4 -2506 % S6 -1172 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 462e44dcd78e | screen_failed | S2 -979462 % S4 -4603470 % S6 -2154816 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9cebf49885c8 | screen_failed | S2 -9 % S4 -40 % S6 -19 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 79290cde4493 | screen_failed | S2 -7 % S4 -31 % S6 -15 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 9e59ed455ef9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a8a08ff9fce2 | screen_failed | S2 -9 % S4 -43 % S6 -21 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e9082de82153 | screen_failed | S2 -16 % S4 -73 % S6 -35 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 2d6a61f8a91c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 0c743b0bcadc | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 5cb298cda43d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 4e6524ede12a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | d3a5cb1e97b1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 47b90a4e5450 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 8da2aaf29326 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 6ed59ba66148 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 9f05b59852e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 16bd1cf322f0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 4b2a47229c92 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 6b7e22cf21cb | screen_failed | S2 -6101 % S4 -28675 % S6 -13225 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1d3d64d059d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 8dc2f04f8ffb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 8c3d413b06ce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | bf065a6241e1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3263b2f2ef50 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | a8e82b690d0a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | f334ff037eee | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 9e9e3b0f0d85 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 74ac395bff87 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 19254f0c56ff | screen_failed | S2 -1 % S4 -5 % S6 -37 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | f9aa839fb2ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a20352fb1fec | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 93a9736693b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | c2f57329b565 | screen_failed | S2 -28873 % S4 -135704 % S6 -63521 % | - | - | - | underpower |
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
| 18 | 2 | sa-053 | new_topology | 3364c6468a4b | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | e9027fff49d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | a69a616d3745 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 162b235c930c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 6ffc099e5f33 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 52f2581d625a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 4e9d1a892731 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 54b8b000bebe | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | ac4aace81503 | screen_failed | S2 2 % S4 9 % S6 1 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 5d402e77790e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | dba3e735c640 | screen_failed | S2 -15418 % S4 -72466 % S6 -34880 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 442b3178fa83 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | a1fe004d4481 | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | bcc8de83e74b | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 3052e109bbb2 | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 3408ae77550f | screen_failed | S2 3 % S4 13 % S6 2 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 1951e43b775f | screen_failed | S2 1 % S4 5 % S6 1 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 225fc5d71e64 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | efde6a31d881 | screen_failed | S2 -11 % S4 -51 % S6 -25 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 73b8fb8a0b06 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | be608af57445 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 7c80d561d5c8 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 45ac97917e2c | screen_failed | S2 -0 % S4 1 % S6 -1 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | dc574df6a4d4 | screen_failed | S2 0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 8452cf9cd2fc | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | ca55459ae038 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | ce52a3c6506f | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 330e6520f415 | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | aa0daac99c34 | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 2f5d9922424f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | dc5b53571315 | screen_failed | S2 1 % S4 3 % S6 0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 2fedb95f0262 | screen_failed | S2 2 % S4 7 % S6 0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 4ca77617ebbd | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 4393c2fece26 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 6e036062109f | screen_failed | S2 0 % S4 1 % S6 -1 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | e8ad31c24e58 | screen_failed | S2 -17534 % S4 -82409 % S6 -39634 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | f9b917e9ef93 | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | d5297079317a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | ec53552dbf9e | screen_failed | S2 -1 % S4 -4 % S6 1 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 46bb872e3884 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 5db9bf80eef8 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 7b750c7016d7 | screen_failed | S2 -1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 00366962b10b | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 5800f23a76f0 | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | be3ebc80f46b | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 3b7541455a75 | screen_failed | S2 -0 % S4 -1 % S6 1 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | d4aa337a71ee | screen_failed | S2 1 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 6611b601be11 | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | df600ac1cce6 | screen_failed | S2 -22814 % S4 -107224 % S6 -50805 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 2fc35ab6c476 | screen_failed | S2 2 % S4 5 % S6 1 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 7c06f0fc0114 | screen_failed | S2 1 % S4 1 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | dc25b9b94516 | screen_failed | S2 2 % S4 6 % S6 -0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | e1a2206c1f3d | screen_failed | S2 1 % S4 2 % S6 -34 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | e291fcb2b814 | screen_failed | S2 -41474 % S4 -194928 % S6 -94240 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 76c80f4154c6 | screen_failed | S2 -4134 % S4 -19428 % S6 -9811 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 85323e4f5c39 | screen_failed | S2 2 % S4 4 % S6 1 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 8d6febf8bb9c | screen_failed | S2 -18523 % S4 -87059 % S6 -42155 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 46f1492fa409 | screen_failed | S2 1 % S4 1 % S6 -2 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 998821a0fafa | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 2633120aebaa | screen_failed | S2 0 % S4 1 % S6 -2 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 0a4a9af1b6c5 | screen_failed | S2 1 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 0e967c6f4fb8 | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 2a05d87df73c | screen_failed | S2 -3881 % S4 -18239 % S6 -8800 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 7c584629ced3 | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 50f06704003e | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | e43e176914ce | screen_failed | S2 0 % S4 -2 % S6 3 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | f339990f4b1b | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 612da38211db | screen_failed | S2 -0 % S4 -2 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 7b140f7f341e | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | a11a0120c297 | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 091c8ee3c03f | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 3e82eaa77d2d | screen_failed | S2 0 % S4 -3 % S6 3 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 645501d9e965 | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 43fa291d42d1 | screen_failed | S2 1 % S4 2 % S6 -2 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 5f00f655264d | screen_failed | S2 2 % S4 7 % S6 1 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 970bb525e082 | screen_failed | S2 -25031 % S4 -117644 % S6 -55739 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | ee1293eee44a | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 65b5e74fd98d | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 84f19f29942b | screen_failed | S2 1 % S4 4 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 68b63953f350 | screen_failed | S2 -12466 % S4 -58591 % S6 -28164 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 115233c26fdb | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | d572675f2e33 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 2d3b76d138c4 | screen_failed | S2 2 % S4 7 % S6 2 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 15ad4e68553d | screen_failed | S2 3 % S4 11 % S6 3 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 9b78a9ae8338 | screen_failed | S2 1 % S4 0 % S6 2 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 110086243a7f | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 2fafd60693bd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | deff006e546e | screen_failed | S2 -18037 % S4 -84773 % S6 -40827 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | bcdfcaaf27e3 | screen_failed | S2 2 % S4 7 % S6 2 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | b453e7298f40 | screen_failed | S2 2 % S4 7 % S6 1 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 3ba2bbd82415 | screen_failed | S2 -7 % S4 -31 % S6 -46 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | ff1c4d2c8241 | screen_failed | S2 1 % S4 5 % S6 -0 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | e6def1677ac6 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | a33519ff7cd4 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 3ca3ef6e611c | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | f3241c26f9d4 | screen_failed | S2 1 % S4 2 % S6 -0 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 517825b87d8a | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | aa66ba5eea92 | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 973948432600 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 01ddf53f1f9b | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 47a5a6d0acad | screen_failed | S2 -47 % S4 -222 % S6 -105 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 20dc780b2497 | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | a73871205f9f | screen_failed | S2 3 % S4 10 % S6 1 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | e74c5298517e | screen_failed | S2 0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | fc9bed5c614e | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 78b212cb896a | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 9e7bf7adf8ad | screen_failed | S2 3 % S4 10 % S6 2 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 63478a1cbe6c | screen_failed | S2 2 % S4 4 % S6 4 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 9c84a033095d | screen_failed | S2 -49272 % S4 -231576 % S6 -109546 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 96496325171c | screen_failed | S2 3 % S4 8 % S6 2 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 20a04ac5da4b | screen_failed | S2 1 % S4 5 % S6 0 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | ef41e06a5061 | screen_failed | S2 1 % S4 4 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | c5da4ab874c1 | screen_failed | S2 -751 % S4 -3516 % S6 -2163 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 31c171c99ad5 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | d2c86bd22327 | screen_failed | S2 1 % S4 0 % S6 2 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | e2d23eaf65b6 | screen_failed | S2 -17645 % S4 -82931 % S6 -39270 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 5f1024b399ea | screen_failed | S2 -1 % S4 -4 % S6 2 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | bf243c446efc | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 00a296986e07 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | e910a4fe4095 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 92902f9da7e1 | screen_failed | S2 3 % S4 10 % S6 3 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 8ce5c04b5b59 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 432d6c6a3883 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 9ab2cb5bd9b4 | screen_failed | S2 -2320 % S4 -10900 % S6 -5175 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 553ddd8d153e | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 07dd8500d2ad | screen_failed | S2 -23778 % S4 -111755 % S6 -52313 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 238935e0dae9 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 910dbe9a33d1 | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | e91836cc13e6 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 90bd366ad3be | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 0e2cf4d3e9fb | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | e9f0a39105ee | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | c92fb0f9c4c2 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | d1876e835e49 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | f9998c888b8f | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 65471c430a8a | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 0a33e188f466 | screen_failed | S2 -1 % S4 -9 % S6 -35 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 22df7d6b8098 | screen_failed | S2 1 % S4 5 % S6 1 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | b8cf9e28ff63 | screen_failed | S2 -325 % S4 -1527 % S6 -728 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 877690a59e79 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | a099422bb00e | screen_failed | S2 2 % S4 4 % S6 4 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 0964e1396a22 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | e3663321e6e8 | screen_failed | S2 1 % S4 3 % S6 0 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | fc539df6827e | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 0d6b75cc6474 | screen_failed | S2 -127 % S4 -579 % S6 -281 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 4d9673aee948 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | fbb98db7e898 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 0425a347b562 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | c9cdcdc0db68 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 82f5b94bd268 | screen_failed | S2 -20020 % S4 -94094 % S6 -44045 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 13bcdc1b7c3f | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 298aa6203bc9 | screen_failed | S2 -20712 % S4 -97345 % S6 -45567 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 415feef4e7f6 | screen_failed | S2 -1818 % S4 -8528 % S6 -3985 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 894f9a80242c | screen_failed | S2 -1 % S4 -4 % S6 1 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | d8e2a6fd77a3 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 7515e66148a5 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | b2e9494a3f9c | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 280fb137cd73 | screen_failed | S2 -6 % S4 -27 % S6 -33 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 06c8b28db573 | screen_failed | S2 0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | a6c6b52f5c28 | screen_failed | S2 2 % S4 3 % S6 4 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | b3d416407c57 | screen_failed | S2 -1 % S4 -3 % S6 -4 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 2ab08f60faad | screen_failed | S2 -149 % S4 -702 % S6 -334 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 58c00fb4f069 | screen_failed | S2 0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | adb51b54b980 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 9775cddd4602 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | cc536abca478 | screen_failed | S2 4 % S4 13 % S6 5 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 09ff27b3934d | screen_failed | S2 2 % S4 7 % S6 0 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | af64720fde59 | screen_failed | S2 1 % S4 1 % S6 2 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 0fc7a88b522c | screen_failed | S2 1 % S4 1 % S6 -1 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 3c232986541d | screen_failed | S2 2 % S4 4 % S6 4 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 1b88866f4c9c | screen_failed | S2 3 % S4 8 % S6 2 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | b9c3c33a8528 | screen_failed | S2 2 % S4 5 % S6 15 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | a994f68c5657 | screen_failed | S2 -11 % S4 -47 % S6 -128 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 98ac6fe4946a | screen_failed | S2 2 % S4 -1 % S6 2 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 4362c8aafac5 | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 06af562e463f | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | dfc27a163628 | screen_failed | S2 4 % S4 13 % S6 5 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | dc4f5eddef05 | screen_failed | S2 -18045 % S4 -84809 % S6 -40160 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 43315abcf1f7 | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | 33088a0545ea | screen_failed | S2 -45158 % S4 -212240 % S6 -100407 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | 657c9234363b | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 23693a8f1ad5 | screen_failed | S2 -0 % S4 -4 % S6 8 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | d502ca733f92 | screen_failed | S2 -1 % S4 -5 % S6 -1 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 2e563b3b8119 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | a45462eb0885 | screen_failed | S2 -1 % S4 -4 % S6 -0 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 4f61de9bc373 | screen_failed | S2 3 % S4 10 % S6 2 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 6c894c498466 | screen_failed | S2 -17203 % S4 -80852 % S6 -37848 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | 342fce66f760 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | b7af86a00887 | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | c74dc21b168b | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | ffcaa79fe782 | screen_failed | S2 2 % S4 10 % S6 1 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | 5b5ffe6943e4 | screen_failed | S2 2 % S4 0 % S6 6 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | ae1ff671bc67 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 3e598b71a3ba | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | d28f0f49c0b1 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | 95d36446db83 | screen_failed | S2 -1 % S4 -4 % S6 -2 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | e0fd4dce2861 | screen_failed | S2 6 % S4 17 % S6 12 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | f83b788979df | screen_failed | S2 6 % S4 17 % S6 11 % | - | - | - | underpower |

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
| 78 | 1 | 0 | - |
| 79 | 1 | 0 | - |
| 80 | 1 | 0 | - |
| 81 | 1 | 0 | - |
| 82 | 1 | 0 | - |
| 83 | 1 | 0 | - |
| 84 | 1 | 0 | - |

Reference on the screen (power delivered at 4.5 V vs need): S2 -2 %, S4 -10 %, S6 -74 %.

## Value sizing

No structure was sized (none passed the screen with an output to tune, or sizing was off).

1 designs evaluated on the search conditions, 0 distinct structures (excluding the reference).

## Selected design

**c0000**: FBR reference (4x Schottky, 2.2 uF) (origin reference, topology 3b1b75bd21b9)

```
D1 D pzp out DSCH
D2 D pzn out DSCH
D3 D 0 pzp DSCH
D4 D 0 pzn DSCH
C1 C out 0 2.2e-06
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.33 | 3.36 | 49.3 | - | 5.05 | 10 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S2 | 3.18 | 3.2 | 44.2 | - | 10.1 | 14.9 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S3 | 7.08 | 7.13 | 110 | 0.209 | 5.01 | 25.4 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.21 | 2.22 | 33.8 | - | 1.04 | 3.39 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 3.4 | 3.44 | 83.3 | - | 3.5 | 11.3 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.81 | 2.83 | 28.1 | - | 3.6 | 10.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.49 | 2.5 | 37.5 | - | 1.87 | 4.79 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.78 | 3.8 | 51.4 | - | 9.52 | 15.6 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 8.16 | 8.22 | 128 | 0.168 | 3.03 | 29.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.71 | 2.74 | 50.6 | - | 4.91 | 32 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 3.33 | >= 4.5 | -0.26 |
| search | S1 | startup | not reached | <= 0.4 | -1.00 |
| search | S1 | settled | 0.0603 | <= 0.02 | -2.02 |
| search | S2 | vout_min | 3.18 | >= 4.5 | -0.29 |
| search | S2 | startup | not reached | <= 0.4 | -1.00 |
| search | S2 | settled | 0.0507 | <= 0.02 | -1.54 |
| search | S3 | vout_max | 7.13 | <= 5.5 | -0.30 |
| search | S3 | ripple | 0.11 | <= 0.05 | -1.20 |
| search | S3 | settled | 0.139 | <= 0.02 | -5.96 |
| search | S4 | vout_min | 2.21 | >= 4.5 | -0.51 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0424 | <= 0.02 | -1.12 |
| search | S5 | vout_min | 3.4 | >= 4.5 | -0.24 |
| search | S5 | ripple | 0.0833 | <= 0.05 | -0.67 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S5 | settled | 0.0993 | <= 0.02 | -3.97 |
| search | S6 | vout_min | 2.81 | >= 4.5 | -0.37 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | settled | 0.032 | <= 0.02 | -0.60 |
| heldout | H1 | vout_min | 2.49 | >= 4.5 | -0.45 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.0467 | <= 0.02 | -1.33 |
| heldout | H2 | vout_min | 3.78 | >= 4.5 | -0.16 |
| heldout | H2 | ripple | 0.0514 | <= 0.05 | -0.03 |
| heldout | H2 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H2 | settled | 0.0622 | <= 0.02 | -2.11 |
| heldout | H3 | vout_max | 8.22 | <= 5.5 | -0.49 |
| heldout | H3 | ripple | 0.128 | <= 0.05 | -1.55 |
| heldout | H3 | settled | 0.162 | <= 0.02 | -7.12 |
| heldout | H4 | vout_min | 2.71 | >= 4.5 | -0.40 |
| heldout | H4 | ripple | 0.0506 | <= 0.05 | -0.01 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0465 | <= 0.02 | -1.33 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2022 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13085 s |
| simulation wall time | 2014 s |
| screening simulations | 3003 |
| screening wall time | 1848 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 250 / 0 / 0 |
| structures / passed the screen | 250 / 0 |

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
