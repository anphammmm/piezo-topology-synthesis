# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed5`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

## Specification

Every criterion must hold under every operating condition (0.8 s cold-start transient).

| criterion | measurement | requirement | meaning |
|---|---|---|---|
| vout_min | vavg | >= 2.5 V | settled mean output reaches the load's minimum supply |
| vout_max | vmax | <= 3.6 V | output never exceeds the load's absolute maximum |
| ripple | vpp | <= 0.05 V | peak-to-peak ripple in the final window |
| startup | tup | <= 0.4 s | cold start: first time output reaches 2.5 V |
| settled | dv | <= 0.02 V | mean output changes little between the last two windows |

Limits: at most 16 components, 4 switches, 2 SYNC controllers (each draws 0.5 uA from out); L 1e-05-0.01 H with series resistance 2 Ohm + 5 Ohm/mH; C up to 4.7e-05 F.

## Test conditions

| id | set | description | Ip uA pk | f Hz | Cp nF | RL kOhm | T C |
|---|---|---|---|---|---|---|---|
| S1 | search | nominal | 60 | 60 | 47 | 1e+03 | 27 |
| S2 | search | heavy load | 60 | 60 | 47 | 470 | 27 |
| S3 | search | strong excitation, light load | 120 | 60 | 47 | 4.7e+03 | 27 |
| S4 | search | weak excitation | 40 | 60 | 47 | 2.2e+03 | 27 |
| S5 | search | low frequency | 45 | 45 | 47 | 1e+03 | 27 |
| S6 | search | Cp +20 %, hot | 60 | 60 | 56.4 | 1e+03 | 60 |
| H1 | held-out | weak excitation, mid load | 50 | 60 | 47 | 1.5e+03 | 27 |
| H2 | held-out | high frequency, Cp -15 % | 70 | 70 | 40 | 680 | 27 |
| H3 | held-out | very strong excitation, open load, cold | 140 | 60 | 47 | 1e+04 | -20 |
| H4 | held-out | hot, heavy load | 60 | 60 | 47 | 680 | 85 |

Held-out conditions were never shown to the model and were not used for scoring, selection or stopping.

## Reference results

Reference: full-bridge rectifier, 4 x Schottky, 2.2 uF (candidate c0000).

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Proposals tried

| round | # | name | move | topology | outcome | screen (power vs need) / detail | candidate | cond. pass | score | problems found |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | sa-001 | new_topology | 34fcd91db293 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | sa-003 | new_topology | 98d67c240a14 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 7b4e5d771fec | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | cc672863f6dd | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6cbc6cb3c794 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | cd15ef466c5b | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | e31131dba6b5 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 5f842528fb87 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | d3718083aa93 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c76f4dc3ba6f | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 35fd26d59693 | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 7a56ca595258 | screen_failed | S2 4 % S4 6 % S6 7 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 5553b9b80294 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 9154c10ad9ca | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | e091a976e306 | screen_failed | S2 -332 % S4 -1553 % S6 -706 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 98864e7a41e7 | screen_failed | S2 4 % S4 6 % S6 8 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 458d868634e0 | screen_failed | S2 7 % S4 21 % S6 16 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | bc8ca2cfed3c | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | bdd396c63786 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 24cc4c7f2885 | screen_failed | S2 10 % S4 35 % S6 22 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 58c8ea358389 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 71b2813f5458 | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | 157edf56a63d | screen_failed | S2 11 % S4 41 % S6 26 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | d90688078342 | screen_failed | S2 11 % S4 39 % S6 25 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 6cdc35c23b02 | screen_failed | S2 8 % S4 28 % S6 19 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 221b350d483c | screen_failed | S2 11 % S4 38 % S6 24 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | e2894f7320b5 | screen_failed | S2 5 % S4 11 % S6 9 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | f126e578e43c | screen_failed | S2 11 % S4 38 % S6 24 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 6ab9c9d53dec | screen_failed | S2 9 % S4 34 % S6 22 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 67431199253d | screen_failed | S2 5 % S4 13 % S6 10 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 714fc51f9ead | screen_failed | S2 11 % S4 40 % S6 26 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | e0b4200f2302 | screen_failed | S2 -467 % S4 -2185 % S6 -1020 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 0efdf1e54798 | screen_failed | S2 -11 % S4 -50 % S6 -23 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 7f16f34d173c | screen_failed | S2 11 % S4 40 % S6 26 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 50f69f28f307 | screen_failed | S2 11 % S4 40 % S6 26 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 7df8d8bafa14 | screen_failed | S2 15 % S4 46 % S6 32 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | dc81426824bf | screen_failed | S2 -1 % S4 -6 % S6 -3 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | ddaca8b22a02 | screen_failed | S2 10 % S4 37 % S6 23 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 34475ce66668 | screen_failed | S2 8 % S4 26 % S6 19 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 1fa4d037d815 | screen_failed | S2 15 % S4 45 % S6 31 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 6a3358b585da | screen_failed | S2 15 % S4 45 % S6 32 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 1360e174ef8d | screen_failed | S2 15 % S4 47 % S6 33 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 4aa3b396f38f | screen_failed | S2 14 % S4 42 % S6 29 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | d6928ce5cef0 | screen_failed | S2 10 % S4 30 % S6 22 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 32819002ebed | screen_failed | S2 8 % S4 24 % S6 17 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 15a17391d832 | screen_failed | S2 15 % S4 46 % S6 32 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | b1d710a32ee8 | screen_failed | S2 10 % S4 31 % S6 23 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 8e3afccd5033 | screen_failed | S2 12 % S4 37 % S6 27 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 9f024c9e793b | screen_failed | S2 15 % S4 46 % S6 33 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 5ff925015fa3 | screen_failed | S2 15 % S4 46 % S6 32 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | c2b2ead05c44 | screen_failed | S2 15 % S4 47 % S6 33 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 264e6a050b41 | screen_failed | S2 14 % S4 42 % S6 30 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 3f031d272867 | screen_failed | S2 12 % S4 37 % S6 26 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | b2b84f9065cc | screen_failed | S2 1 % S4 -13 % S6 2 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 3e5027302e8f | screen_failed | S2 13 % S4 40 % S6 29 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 92d5764009c1 | screen_failed | S2 13 % S4 39 % S6 29 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | d66818bfeb71 | screen_failed | S2 6 % S4 18 % S6 13 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 4db2eed33e21 | screen_failed | S2 11 % S4 33 % S6 23 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | fe4292e68b67 | screen_failed | S2 13 % S4 39 % S6 29 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 549142b31ad6 | screen_failed | S2 -3 % S4 -9 % S6 -5 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | ab7df4474bd1 | screen_failed | S2 -460539 % S4 -2155715 % S6 -979870 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | b8a7d26c9686 | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 9c108e3738d0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | a947433e895f | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 9b1b67880237 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | e7ecb1a23e72 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 6224e59276aa | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 8c07123c9b24 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 24710b255b71 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 06c65b867c90 | screen_failed | S2 3 % S4 11 % S6 10 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 8f7a4ea96c1e | screen_failed | S2 -13 % S4 -62 % S6 -28 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 8536f8f611f6 | screen_failed | S2 1 % S4 3 % S6 10 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 888c7a468e45 | screen_failed | S2 8 % S4 12 % S6 14 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 9befebabda92 | screen_failed | S2 1 % S4 4 % S6 5 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | e9f7b11d0441 | screen_failed | S2 8 % S4 11 % S6 14 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 93a53bf284c3 | screen_failed | S2 7 % S4 9 % S6 13 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 9fa50703feea | screen_failed | S2 3 % S4 2 % S6 5 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 44d416a41b4a | screen_failed | S2 9 % S4 10 % S6 16 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 386420ab0f79 | screen_failed | S2 10 % S4 17 % S6 22 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 056003665789 | screen_failed | S2 4 % S4 6 % S6 8 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | b2f129217f6c | screen_failed | S2 7 % S4 12 % S6 16 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 6e12a271ac35 | screen_failed | S2 10 % S4 17 % S6 25 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 1f9205205468 | screen_failed | S2 10 % S4 30 % S6 21 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 7b33e832becd | screen_failed | S2 -218215 % S4 -1021435 % S6 -494166 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 5ef6bffecfe5 | screen_failed | S2 12 % S4 34 % S6 25 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | e812781a4bb5 | screen_failed | S2 5 % S4 15 % S6 12 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 09a3445efd93 | screen_failed | S2 -1 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 07db3c4c4368 | screen_failed | S2 11 % S4 32 % S6 22 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 66c68fb9a410 | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 480a51237033 | screen_failed | S2 -284662 % S4 -1332463 % S6 -634222 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 591fcedbc062 | screen_failed | S2 -1460 % S4 -6810 % S6 -3207 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 576cac0e6ae2 | screen_failed | S2 4 % S4 11 % S6 10 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 189ff3ec3e83 | screen_failed | S2 8 % S4 24 % S6 19 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 55d7b5c090a3 | screen_failed | S2 4 % S4 12 % S6 11 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 8dc858762a91 | screen_failed | S2 -7 % S4 -25 % S6 -13 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 2a674163037a | screen_failed | S2 11 % S4 34 % S6 25 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | bfbb7df04e16 | screen_failed | S2 10 % S4 36 % S6 25 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 8d9a8374bb50 | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 1f3694bf8354 | screen_failed | S2 9 % S4 26 % S6 21 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | c27bf83526e2 | screen_failed | S2 16 % S4 49 % S6 33 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 8a7d4d7c90df | screen_failed | S2 5 % S4 16 % S6 14 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | ed328765d9a3 | screen_failed | S2 -365 % S4 -1703 % S6 -776 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 871888399724 | screen_failed | S2 10 % S4 31 % S6 22 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 465ef0b7d3b0 | screen_failed | S2 5 % S4 16 % S6 14 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 35655bdbc6b3 | screen_failed | S2 5 % S4 16 % S6 13 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 5def18402707 | screen_failed | S2 -258422 % S4 -1209634 % S6 -575855 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | bad79a238012 | screen_failed | S2 7 % S4 20 % S6 16 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | de57347ba13d | screen_failed | S2 11 % S4 34 % S6 24 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 00624c2119bc | screen_failed | S2 15 % S4 45 % S6 32 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 6fd49a984c30 | screen_failed | S2 12 % S4 39 % S6 29 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 74f2d5fb1d6b | screen_failed | S2 -272620 % S4 -1276092 % S6 -580041 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 17196b1c0b4b | screen_failed | S2 14 % S4 47 % S6 32 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 017bfd00ac56 | screen_failed | S2 14 % S4 44 % S6 31 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | c6b24fba78cc | screen_failed | S2 -2 % S4 -8 % S6 -1 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 99d8f301b7e8 | screen_failed | S2 9 % S4 28 % S6 20 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | ecbe470d6d5c | screen_failed | S2 14 % S4 44 % S6 30 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 711a51a744e1 | evaluated | S2 89 % S4 164 % S6 144 % | c0001 | 0/6 | -13.63 | underpower / ripple |
| 40 | 2 | sa-119 | new_topology | 83b287d2124e | screen_failed | S2 15 % S4 47 % S6 33 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 5eb39aae7ca7 | screen_failed | S2 14 % S4 46 % S6 31 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 1f67e96713e2 | screen_failed | S2 15 % S4 46 % S6 33 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 12a673b9bbaf | screen_failed | S2 11 % S4 34 % S6 25 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | e7506f176856 | screen_failed | S2 6 % S4 18 % S6 14 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 2e8e8696386d | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 598f5475f1eb | screen_failed | S2 13 % S4 41 % S6 29 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 41dafa9ef3df | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | b98cc7f7e32c | screen_failed | S2 11 % S4 32 % S6 24 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | dfd027a8f5d2 | screen_failed | S2 3 % S4 7 % S6 6 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | aeb2b6a7474c | screen_failed | S2 11 % S4 34 % S6 24 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 1ad89f6603a6 | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 755d6ca3ca66 | screen_failed | S2 10 % S4 32 % S6 22 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 30ac4c015c23 | screen_failed | S2 13 % S4 40 % S6 30 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 01d9d8d2d65f | screen_failed | S2 12 % S4 39 % S6 29 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 5ac4b51a1dc0 | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 060d5e1f1d06 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | fd0296839354 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | da652e599b5e | screen_failed | S2 13 % S4 41 % S6 29 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | ac6d846b2058 | screen_failed | S2 10 % S4 30 % S6 22 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 6eb382a837db | screen_failed | S2 15 % S4 44 % S6 31 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | a74fb896ca2a | screen_failed | S2 16 % S4 47 % S6 34 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | b4a357aef153 | screen_failed | S2 15 % S4 46 % S6 33 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 009f46af5232 | screen_failed | S2 5 % S4 22 % S6 12 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 31a0edd00086 | screen_failed | S2 7 % S4 23 % S6 17 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | effed1ebfaf4 | screen_failed | S2 15 % S4 47 % S6 33 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | fff5e42cd7b4 | screen_failed | S2 6 % S4 19 % S6 15 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 7b6c258e75b5 | screen_failed | S2 14 % S4 44 % S6 32 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 83e217ba7df4 | screen_failed | S2 14 % S4 42 % S6 30 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 9f91fbb7e3fa | screen_failed | S2 12 % S4 35 % S6 26 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | b1e54ee6159c | screen_failed | S2 11 % S4 44 % S6 25 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 1c9453f417a4 | screen_failed | S2 10 % S4 31 % S6 25 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | a88ba4e93a90 | screen_failed | S2 15 % S4 46 % S6 32 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 47f16a1a04fe | screen_failed | S2 10 % S4 30 % S6 22 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | a8ad263fc932 | screen_failed | S2 8 % S4 25 % S6 18 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | c27dcf193341 | screen_failed | S2 7 % S4 23 % S6 15 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 2d0ecf9c2cba | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | e24028350411 | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 2dff605c48fe | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 24732063bd82 | screen_failed | S2 8 % S4 23 % S6 17 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 1670c2ee0e78 | screen_failed | S2 7 % S4 21 % S6 15 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | faf12b73dd0b | screen_failed | S2 7 % S4 20 % S6 15 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 8a3bb79fa5b8 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 98c427e9a5d7 | screen_failed | S2 15 % S4 47 % S6 33 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 1db80d966915 | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | b2252fa0f7b3 | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | e46a473624df | screen_failed | S2 8 % S4 24 % S6 18 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 2c77b9900dd4 | screen_failed | S2 11 % S4 33 % S6 26 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 718e4b8f466d | screen_failed | S2 10 % S4 32 % S6 24 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | bcbf7d3a8f49 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 20966a81c816 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | b06d384572aa | screen_failed | S2 6 % S4 18 % S6 9 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 97f72614dad1 | screen_failed | S2 15 % S4 46 % S6 32 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | d29c17c787b4 | screen_failed | S2 -3 % S4 -9 % S6 -7 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 9397f1b6b93e | screen_failed | S2 8 % S4 23 % S6 16 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 3dd7313b339b | screen_failed | S2 10 % S4 30 % S6 21 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 469543c0fc61 | screen_failed | S2 6 % S4 19 % S6 14 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 8f2ef90504a6 | screen_failed | S2 13 % S4 38 % S6 27 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 22e57bafec0e | screen_failed | S2 14 % S4 45 % S6 31 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | a401e103deab | screen_failed | S2 14 % S4 44 % S6 31 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | fac3b8192b2d | screen_failed | S2 6 % S4 19 % S6 11 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | b60183be5a91 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | ab1c59e43d40 | screen_failed | S2 9 % S4 28 % S6 18 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | cb8db3138c28 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 8a8ffe2c4c1a | screen_failed | S2 8 % S4 24 % S6 17 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | efb30969f459 | screen_failed | S2 8 % S4 25 % S6 18 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | e34d3c775dc8 | screen_failed | S2 14 % S4 43 % S6 28 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 7155f78da94d | screen_failed | S2 11 % S4 26 % S6 24 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | e80efb538f33 | screen_failed | S2 9 % S4 27 % S6 18 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | d89240d7f919 | screen_failed | S2 15 % S4 46 % S6 28 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | fd8dc1f26b0a | screen_failed | S2 8 % S4 24 % S6 12 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 8a7cfc5f0e71 | screen_failed | S2 15 % S4 47 % S6 33 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 1aba732c2e95 | screen_failed | S2 6 % S4 19 % S6 12 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 17f17c7aef33 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 73f1ca80858d | screen_failed | S2 12 % S4 43 % S6 26 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | d22932a92160 | screen_failed | S2 11 % S4 42 % S6 28 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 968a81186ef0 | screen_failed | S2 -1 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | c4146ad21b5d | screen_failed | S2 13 % S4 40 % S6 23 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | b3374b9c5a92 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 15c5859e6134 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | be5f4b558e75 | screen_failed | S2 6 % S4 20 % S6 15 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 454d1fb1597b | screen_failed | S2 6 % S4 20 % S6 12 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | ed1f11df754e | screen_failed | S2 6 % S4 21 % S6 12 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | c243ddd6dd94 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 10d2fbbe4e6a | screen_failed | S2 -776 % S4 -3628 % S6 -1650 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | aacde1a507bb | screen_failed | S2 14 % S4 44 % S6 30 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 1b5f8d02fac2 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 07b918fdd0a1 | screen_failed | S2 10 % S4 32 % S6 21 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 7e36cd2a31be | screen_failed | S2 6 % S4 20 % S6 15 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 7b9f8fdb8662 | screen_failed | S2 8 % S4 24 % S6 11 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | fedefcea1378 | screen_failed | S2 13 % S4 39 % S6 27 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 07cbb14cc370 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | e60fc7d24d9c | screen_failed | S2 6 % S4 20 % S6 11 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 9724b0a984d1 | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 3efe7f714863 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | e7ec31e48b7c | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | a53d7a8ac6d2 | screen_failed | S2 -6 % S4 -21 % S6 -17 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 0780825c9677 | screen_failed | S2 14 % S4 42 % S6 29 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 8ea7891ef047 | screen_failed | S2 10 % S4 31 % S6 22 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 8b2307f0ca33 | screen_failed | S2 14 % S4 45 % S6 31 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | ee76ddde16f4 | screen_failed | S2 16 % S4 49 % S6 34 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | a6bb0d1f67ce | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 8cb5e0dc0def | screen_failed | S2 5 % S4 16 % S6 12 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | ce5ecf73b698 | screen_failed | S2 -447015 % S4 -2092413 % S6 -951097 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 83f9b7e213bc | screen_failed | S2 14 % S4 44 % S6 30 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 584b2e8873df | screen_failed | S2 6 % S4 18 % S6 14 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | aaaea131541d | screen_failed | S2 -1 % S4 -4 % S6 -1 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-118 | 48 | -13.63 | 8.33 | c0040 | 0/6 |

50 designs evaluated on the search conditions, 1 distinct structures (excluding the reference).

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
| S1 | 2.85 | 2.86 | 32.9 | 0.357 | 8.11 | 11.4 | ok | ok | ok | ok | **FAIL** |
| S2 | 2.62 | 2.63 | 31.9 | 0.474 | 14.6 | 18.1 | ok | ok | ok | **FAIL** | **FAIL** |
| S3 | 6.27 | 6.3 | 71.4 | 0.0965 | 8.35 | 20.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.92 | 1.93 | 21.8 | - | 1.68 | 3.21 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| S5 | 2.71 | 2.74 | 58.5 | 0.499 | 7.35 | 12.1 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 2.41 | 2.43 | 22 | - | 5.83 | 11.1 | **FAIL** | ok | ok | **FAIL** | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |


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
| search | S1 | settled | 0.0338 | <= 0.02 | -0.69 |
| search | S2 | startup | 0.474 | <= 0.4 | -0.18 |
| search | S2 | settled | 0.0236 | <= 0.02 | -0.18 |
| search | S3 | vout_max | 6.3 | <= 3.6 | -0.75 |
| search | S3 | ripple | 0.0714 | <= 0.05 | -0.43 |
| search | S3 | settled | 0.0901 | <= 0.02 | -3.50 |
| search | S4 | vout_min | 1.92 | >= 2.5 | -0.23 |
| search | S4 | startup | not reached | <= 0.4 | -1.00 |
| search | S4 | settled | 0.0261 | <= 0.02 | -0.31 |
| search | S5 | ripple | 0.0585 | <= 0.05 | -0.17 |
| search | S5 | startup | 0.499 | <= 0.4 | -0.25 |
| search | S5 | settled | 0.0617 | <= 0.02 | -2.08 |
| search | S6 | vout_min | 2.41 | >= 2.5 | -0.03 |
| search | S6 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | vout_min | 2.4 | >= 2.5 | -0.04 |
| heldout | H1 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H1 | settled | 0.031 | <= 0.02 | -0.55 |
| heldout | H2 | settled | 0.0351 | <= 0.02 | -0.76 |
| heldout | H3 | vout_max | 7.28 | <= 3.6 | -1.02 |
| heldout | H3 | ripple | 0.0821 | <= 0.05 | -0.64 |
| heldout | H3 | settled | 0.107 | <= 0.02 | -4.34 |
| heldout | H4 | vout_min | 2.29 | >= 2.5 | -0.08 |
| heldout | H4 | startup | not reached | <= 0.4 | -1.00 |
| heldout | H4 | settled | 0.0242 | <= 0.02 | -0.21 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2484 s |
| model calls | 75 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3167 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 16676 s |
| simulation wall time | 2481 s |
| screening simulations | 2703 |
| screening wall time | 1956 s |
| value sizing wall time | 348 s |
| designs proposed / invalid / duplicate | 225 / 0 / 0 |
| structures / passed the screen | 225 / 1 |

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
