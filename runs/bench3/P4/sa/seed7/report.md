# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 8462338318ec | screen_failed | S2 -295812 % S4 -435017 % S6 -92440 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 8d85f3765471 | screen_failed | S2 -203 % S4 -296 % S6 -111 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 462e44dcd78e | screen_failed | S2 -666034 % S4 -979462 % S6 -195892 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9cebf49885c8 | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 79290cde4493 | screen_failed | S2 -5 % S4 -7 % S6 -1 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 9e59ed455ef9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a8a08ff9fce2 | screen_failed | S2 -6 % S4 -9 % S6 -2 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e9082de82153 | screen_failed | S2 -11 % S4 -16 % S6 -3 % | - | - | - | underpower |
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
| 7 | 2 | sa-020 | new_topology | 4b2a47229c92 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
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
| 11 | 1 | sa-031 | new_topology | 19254f0c56ff | screen_failed | S2 -2 % S4 -3 % S6 -48 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | f9aa839fb2ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a20352fb1fec | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 93a9736693b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | c2f57329b565 | screen_failed | S2 -19634 % S4 -28873 % S6 -5775 % | - | - | - | underpower |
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
| 20 | 1 | sa-058 | new_topology | 059271a5f188 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 5c05ac95af7c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | d87c2e9a2f12 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 5913fd6d2f04 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 4d0e92a27b39 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 8eb95f582d94 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 5c395ef7b3e0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | a54f304b8f01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 170a5ba5c604 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 19464eea6838 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 312db64c99d1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 31df21fe8fa4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 119c66e0c21f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 53b278945521 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 658b572b8dd7 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 77ab3488339d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 98f9cb645ef2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 2009f4dc029e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 8f1c8fd154de | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 96f15d622af2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 904f151c01be | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | df8c3dbecffa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | d0f6e1fb6627 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | dd702c68dfcf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 0dbb13703c4e | screen_failed | S2 -3 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 7bf592d5d22d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 530ce679d3d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 3acbd1b722ca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 5e92dd3f7754 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 8bbaa1766f24 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 78cf5f743c7b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 60dc4dde36a9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | b3696492bbb5 | screen_failed | S2 -531869 % S4 -782160 % S6 -164656 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | c34501505eb5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 4faa55049efe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 71206a29e49d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 1ba0828ad04f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | fc521bc92fae | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 0871a47d715d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 923fc781ef9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | 9ca0d03451f6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 60f68932da54 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 777f5908e98b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 9179c236bb6d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | f7752bba5be6 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 18f5f75ea5e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | e22b574465e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | d6910e44f3d4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | bd0763a24a6a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 8168b7492e1d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 267dccaa63a3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 64ffa172c2ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | abccb84d0f4b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 8d9c4724ffcf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 7e40fc86ba26 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 4ceb9404a6c4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | fe3cd50add1a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 75367c4d5ab7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 975787eccc50 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | f2b967f4f28e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 766528c93888 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | c6311508f9c8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 8bd8b71f3a01 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 08455af2dc6b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | d6df8403fcd0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | fa6191f326b5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 9aa0ab7e5d7a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | d89f7fd825db | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 8c48ea88a52a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 627e47e4d6f3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 6b558c03998b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 5b048a0399ea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | ca8374c0e5e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 8554d5b88b6e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 7f9061ea40ec | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 61441d3de0a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 4b465c243b20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 627dc3cb7f1e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | fb04d9d4669c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 49fd15aace87 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | c241a941d879 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 3279bb62e8d2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | e537a7bbc613 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 8458a466dd16 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | fb4a2c7d4796 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | fdfbfc3ff86f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 6c9d12e4ecce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 9eaa646a7b20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 77e1fe419fdd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 9aace4009cc2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | f6202d3542ec | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | a6eae841c275 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 88b7d2fabf55 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | cc8ec3ab0523 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | a42d6819706c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 418cc480d36b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | b7fc892e1508 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 3288baeef1d9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 1e88815f1ae7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 319914926cfc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | bd3e622e76c1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | aee5fb9654ff | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | bb18726e814f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | c46398ee2d77 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 45aa39666e51 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 44bbd16846c8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 0160a24f4d0a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 84bb8becadb3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 450c0ba9d6b9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 0ffdd51119c3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | da2a9b466764 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | b25ec43ca70d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | dc3eec2678f2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 6b48353cef6c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 334b6b45db8e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | ee066269e7a4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 0958650cdff4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | f0dcb64d20e0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 39d545d4318d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | b1913358a0bc | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 32eebf2608fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | cce7bcf27585 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 0b2993ada1a5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | f5871ba456a3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | fb14e4d5f668 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 7f19b8e5573c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | c77d9d6d8b75 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 2c59748383f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 255a4b041861 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 34bf2936ccbf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | f5bdf7268fb9 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 1cb6c08bf9f5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 8714403e2962 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | dee21b35dca4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 029600f08d84 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | d9fe50c74de8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 0e1f1e3b31f7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | fb4c84dd2e9f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 257e2f60fcdb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 1c1abf27e46d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 67d2624f8f90 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | b85019f947ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | e1dce66deb1c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | f67f7f0e1bc6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 8bc049916514 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | d71ddb00a410 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 878febddda22 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 5b3c405d3b3c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 303ae2f61a41 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 9607441f02f1 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 30bebb3e917f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 8c5b517c600e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 2e8fe3b0e5b4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | e8a84fb6bfea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | adc02cb4b4ab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 837b9616b266 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 800355ec7c14 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | e06bf1433df5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 68976d9bfbed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 414b3ad58bf4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 3fc1e17d83da | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | 37e0a1f8ee7d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | ccb0729b8251 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 82bf4326b461 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 2060b971f490 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 41a87470c49e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | c3abcc37bf0f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | cf73d25a046e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | cd6b17c329a7 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | bcede7d7b6c2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | f831c65f8eb2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | 56cf97a6cd79 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | d0c45fd4f845 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | bdbffebea169 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | e8664bf51df2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | f39e18ea0566 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 34a9d5a091bf | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | f3763dad339e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 7cd5fb15bf51 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 5e767d50d989 | screen_failed | S2 -1 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 0e244dd0100f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | af0c9c62bf20 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | 2500a444803b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | e4d274278166 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | da004226956a | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | 4098d18aacca | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | 75bdf4be1004 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | 9a234d85c636 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | ea48c0954a28 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | b4bfb1d2f598 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | d33e220be768 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | ef0c86e21e6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | ddded8949480 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 223 %, S4 161 %, S6 61 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.04 | 2.09 | 83.1 | 0.518 | 6.14 | 11.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S3 | 4.2 | 4.21 | 23.2 | 0.0865 | 3.75 | 7.21 | ok | **FAIL** | ok | ok | **FAIL** |
| S4 | 1.79 | 1.82 | 57.1 | 0.759 | 3.21 | 6.47 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 1.74 | 1.74 | 8.96 | - | 20.1 | 24.6 | **FAIL** | ok | ok | **FAIL** | ok |
| S6 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.03 | 2.05 | 36.7 | 0.412 | 8.79 | 12 | ok | ok | ok | **FAIL** | **FAIL** |
| H2 | 2.7 | 2.7 | 19.5 | 0.146 | 33 | 38.6 | ok | ok | ok | ok | ok |
| H3 | 4.94 | 4.95 | 27.7 | 0.0697 | 2.44 | 6.72 | ok | **FAIL** | ok | ok | **FAIL** |
| H4 | 1.63 | 1.65 | 44.2 | - | 5.63 | 13 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


## Robustness

Monte Carlo on c0000: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 56 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 6 % |
| H2 | 94 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | settled | 0.022 | <= 0.02 | -0.10 |
| search | S2 | ripple | 0.0831 | <= 0.05 | -0.66 |
| search | S2 | startup | 0.518 | <= 0.4 | -0.30 |
| search | S2 | settled | 0.0873 | <= 0.02 | -3.37 |
| search | S3 | vout_max | 4.21 | <= 3.6 | -0.17 |
| search | S3 | settled | 0.0314 | <= 0.02 | -0.57 |
| search | S4 | vout_min | 1.79 | >= 1.8 | -0.00 |
| search | S4 | ripple | 0.0571 | <= 0.05 | -0.14 |
| search | S4 | startup | 0.759 | <= 0.4 | -0.90 |
| search | S4 | settled | 0.0621 | <= 0.02 | -2.10 |
| search | S5 | vout_min | 1.74 | >= 1.8 | -0.04 |
| search | S5 | startup | not reached | <= 0.4 | -1.00 |
| search | S6 | vout_min | 1.55 | >= 1.8 | -0.14 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | startup | 0.412 | <= 0.4 | -0.03 |
| heldout | H1 | settled | 0.0361 | <= 0.02 | -0.80 |
| heldout | H3 | vout_max | 4.95 | <= 3.6 | -0.38 |
| heldout | H3 | settled | 0.0381 | <= 0.02 | -0.90 |
| heldout | H4 | vout_min | 1.63 | >= 1.8 | -0.10 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0378 | <= 0.02 | -0.89 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2333 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 15040 s |
| simulation wall time | 2329 s |
| screening simulations | 3003 |
| screening wall time | 2145 s |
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
