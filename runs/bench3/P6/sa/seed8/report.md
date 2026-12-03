# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed8`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 4dc0d9df177f | screen_failed | S2 -440064 % S4 -2059873 % S6 -936306 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 28f010b64735 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | c9654044ecba | screen_failed | S2 -391544 % S4 -1832759 % S6 -849599 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 8226aabafc7d | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 35c335fc0ce9 | screen_failed | S2 -10 % S4 -46 % S6 -21 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 6555655dab81 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | f9418a94fe63 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 985cb5f03af4 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 65e0e140861a | screen_failed | S2 -1 % S4 -45 % S6 -11 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 3599c8c796a1 | screen_failed | S2 -5 % S4 -45 % S6 -14 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | c9af24cb340a | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | bee8ef101ec6 | screen_failed | S2 -8 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | cc226508e27b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 27af44c3edb9 | screen_failed | S2 51 % S4 -45 % S6 55 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 9faa57fcc16a | screen_failed | S2 -14 % S4 -67 % S6 -29 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | c2bd4cb84cec | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | e923c41b251d | screen_failed | S2 -13 % S4 -63 % S6 -30 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | fae58c14a7f3 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 0a452e1323e9 | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 80086963ff2a | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | 5c91f3069161 | screen_failed | S2 -14 % S4 -63 % S6 -30 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 1b35c7f811ed | screen_failed | S2 -9 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 6e11197e326d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | c3651d39a29d | screen_failed | S2 -18 % S4 -87 % S6 -40 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 2eeaff1e3128 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | af7b10841137 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 0b77900cbeb0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 9eaae091e7fa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 9910d8f6dc5b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | a373084fc352 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | c8f239602983 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 8d7ba8c48291 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 634b5ff8796b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | a85e7e977e0e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 4d0c8847e338 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | cfacfe44dc9f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | f2c070f01dbf | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 32f3dbc13a52 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 0e5c6ce8d3e8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | f43c32214b08 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 3047b72844e7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 382fdf485cb3 | screen_failed | S2 -3 % S4 -14 % S6 -5 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 55c1a3a68e29 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 1d2bf13d6daf | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 764fdd404dc7 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | c77bc4e60c83 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | bfe1e9cdd225 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | c413c2199407 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | e4cee9cfbcdd | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | c8eb2f255a41 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 3aa39e1c7995 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | c00f82751c2b | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 973b8b24b1e6 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | ead53b844fd1 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 5b6729336fb4 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 1400fab566fe | screen_failed | S2 -0 % S4 -2 % S6 -0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 8fb97f3b427e | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 2f89d339a3d3 | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 67dd85e99d76 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | ae38d8c17c57 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 1920d60bbb1a | screen_failed | S2 1 % S4 1 % S6 5 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | d48f6921bf7b | screen_failed | S2 1 % S4 2 % S6 4 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 0a9c1feffe64 | screen_failed | S2 2 % S4 2 % S6 3 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 97ecfed625c8 | screen_failed | S2 2 % S4 3 % S6 4 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 975a5c74c0b1 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 73bdbec8b484 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 38184e95e719 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 332f384bae02 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 826f3aeab0da | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 4e5d9c120730 | screen_failed | S2 -8 % S4 -42 % S6 -17 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 41d1cf029f55 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 864cffa9236f | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | b730faf425e9 | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 3d4421d4279e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 801938fbcae2 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | a9d3b448a122 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 78ab7485f737 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | ae1d08fa65e5 | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 710e1502ec07 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 7a218073cbb2 | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 1774b8630b19 | screen_failed | S2 1 % S4 2 % S6 3 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 561ce8cf1066 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | f7f701c6a068 | screen_failed | S2 2 % S4 3 % S6 3 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 859df834dd16 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | b19ab92a7315 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 464fe7dc6277 | screen_failed | S2 2 % S4 2 % S6 3 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | a9ccbded72b2 | screen_failed | S2 -3 % S4 -34 % S6 -4 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 01985bca54fe | screen_failed | S2 2 % S4 2 % S6 3 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | eee243409954 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | ea58723fe070 | screen_failed | S2 1 % S4 2 % S6 5 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | fbcf0d15b50d | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | b104fb6b2422 | screen_failed | S2 2 % S4 2 % S6 3 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 3013de7c61c2 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 954eff7aba6e | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 5e5b539c8a43 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 750aa0a5981c | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 0bfcdad5093c | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | b7c81dd8180a | screen_failed | S2 0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 966f43c9826c | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 0c93e672341e | screen_failed | S2 0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 5a0ef4dbfd32 | screen_failed | S2 -9 % S4 -46 % S6 -22 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 4587844873fb | screen_failed | S2 0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 60fdf7c30b68 | screen_failed | S2 0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 673601eadd77 | screen_failed | S2 -1 % S4 -3 % S6 -12 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 7c98598e3c21 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 548f48b67a08 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | a7c150cae437 | screen_failed | S2 0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | ec2fdcaecfab | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | a0c26dcbeb4b | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | d038a9666367 | screen_failed | S2 -0 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | d65da4e8a9b9 | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | f8acd8b422a0 | screen_failed | S2 0 % S4 -2 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 3daaa2f79e5c | screen_failed | S2 0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 6c767f42918e | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 43c0d2c25ebc | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 74319572d800 | screen_failed | S2 -0 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | bbc7bbe8915d | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | d52fd010b87d | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 50e744bba856 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 4eb8bf83e946 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | e4cb8a13bc11 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 29b047608476 | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 357db55cd9e4 | screen_failed | S2 1 % S4 -2 % S6 -28 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | eaedb00e9427 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | c2cc8979e864 | screen_failed | S2 2 % S4 3 % S6 1 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 426de6532ede | screen_failed | S2 1 % S4 0 % S6 1 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 043d7d83cc5f | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | f8f2b8e59f0a | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 6a807939bddb | screen_failed | S2 -1 % S4 -5 % S6 -4 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 8ea6df314623 | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 02b9e352f993 | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | ab69d8612c1c | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 54a0a252180b | screen_failed | S2 1 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | a4633fd8c6ee | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 5b311a278ec0 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 9a0db375d2c2 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 31535a5a5a06 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 54c9ff65c907 | screen_failed | S2 3 % S4 5 % S6 3 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 4aba10c10a06 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | dca1fb86f7b8 | screen_failed | S2 0 % S4 2 % S6 0 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 6610619b904c | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 8e467a9374fe | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | ee9cfdd1c59c | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | fa1805a0ccc5 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | bda975094471 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 4c106f7b0dde | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | d45a01a0224e | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 7ddf0503e897 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 8ee0881d0b74 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 7201552dc228 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 4b179e77ea9d | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | d4c649b01bdf | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | fa84350b7fe2 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 8814fc1888fb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 038fa3f1a40f | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | daa2c1bcc6a2 | screen_failed |  | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 76d81f375630 | screen_failed | S2 0 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 245f4fbe3800 | screen_failed | S2 1 % S4 0 % S6 -1 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 58035e853f8a | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 4785f893dc57 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 4defc096d218 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | f2d7fb6407e3 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 9b6bd3986424 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 4ef605949d72 | screen_failed | S2 -1 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 438398ff13b6 | screen_failed | S2 1 % S4 -2 % S6 -29 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 0cc89cbe3a9f | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 137fbff42e28 | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 3d18b30a68b1 | screen_failed | S2 -1264 % S4 -5914 % S6 -2948 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 8102375f0730 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 885fdcf410ec | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 8b8570369474 | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 04373cfac1b9 | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | ca127f3b77c6 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 8b6a55531ffa | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 44179cc72bf5 | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | db922fa0a9a9 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | fefb4040d5c8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | e5d12c305c2a | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 806da28bd590 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 004843164cb1 | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 25f0c874d593 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | c8f76744581c | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 20dbc43db633 | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | a2653e04926f | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | d987bb9e119d | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 43ed9996968c | screen_failed | S2 1 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | 1a368e7232aa | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 327da4344d2e | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | 0a277ed87826 | screen_failed | S2 1 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 7012f9cbc3c9 | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | 6ff092702c2c | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 51a1e79e6245 | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | eb4cdddebd06 | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | b8233800564f | screen_failed | S2 -1 % S4 -4 % S6 -3 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 8c2545895600 | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | cf1cb19585ec | screen_failed | S2 -8 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 28126b2dc798 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | 74f9bccdc852 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | acc87f328a5e | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 7055a0717f49 | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 797b74a07501 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 1a6040314242 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | c66b7ec63a4c | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | cb7708c358b7 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | b6d994d4f074 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | aa3bb69ee484 | screen_failed | S2 1 % S4 1 % S6 0 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 2028b07c1464 | screen_failed | S2 -0 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | 8ceeb8fe6146 | screen_failed | S2 -0 % S4 -2 % S6 -2 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 2b1f26df718c | screen_failed | S2 2 % S4 2 % S6 2 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 267c300c4acc | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 33a7e501efb8 | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 48bd3518f985 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 68fbaed310fc | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | a73dea39f230 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 20085b04161b | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 3055ed203737 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | e0ea702d4e56 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 025d0615cf0d | screen_failed | S2 1 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | a7ea1a85ad6b | screen_failed | S2 2 % S4 2 % S6 1 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | e19e946d73c4 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | c1a5236d5467 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 1a4c6069cf42 | screen_failed | S2 2 % S4 3 % S6 2 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 6dcbaeb26bac | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 3ec04decafb2 | screen_failed | S2 0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | f1259900a2b3 | screen_failed | S2 1 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 57458356fb59 | screen_failed | S2 1 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | 3ee518855294 | screen_failed | S2 1 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 5a06c522e94f | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | 710f6a80fe2b | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | cc2008dc8bfe | screen_failed | S2 1 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 4132158ba030 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | 92b6fc8bba6d | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | 2cf896cb417b | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | c0dcedc4bf0e | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | c527cedf63b2 | screen_failed | S2 4 % S4 12 % S6 6 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | 14400dfed9a3 | screen_failed | S2 3 % S4 9 % S6 4 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 939c963cbbe1 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 35c5c92d2a58 | screen_failed | S2 3 % S4 11 % S6 5 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 168fdaca0930 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | e4cc52c9867c | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | acb983f1f758 | screen_failed | S2 3 % S4 9 % S6 4 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | 15694c30a093 | screen_failed | S2 4 % S4 12 % S6 6 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | a3d574734d2f | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | c4fc8a30765e | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | e077614cba1b | screen_failed | S2 -269127 % S4 -1259746 % S6 -609202 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 7b4002db6dc8 | screen_failed | S2 4 % S4 12 % S6 6 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | 4cabaf14de0c | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | 87dd72b7158f | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | dbdede669669 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | 2c7b4ebb7609 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 84 | 2 | sa-251 | new_topology | b51e61d6f5f8 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 84 | 3 | sa-252 | new_topology | 06d693151663 | screen_failed | S2 1 % S4 0 % S6 0 % | - | - | - | underpower |
| 85 | 1 | sa-253 | new_topology | 598adee18b55 | screen_failed | S2 4 % S4 11 % S6 6 % | - | - | - | underpower |
| 85 | 2 | sa-254 | new_topology | 11a92cddca63 | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 85 | 3 | sa-255 | new_topology | 3cd576196977 | screen_failed | S2 3 % S4 11 % S6 5 % | - | - | - | underpower |
| 86 | 1 | sa-256 | new_topology | 30ea06a4150a | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 86 | 2 | sa-257 | new_topology | b34dafc8f1a5 | screen_failed | S2 4 % S4 13 % S6 6 % | - | - | - | underpower |
| 86 | 3 | sa-258 | new_topology | 0300b87b1eec | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 87 | 1 | sa-259 | new_topology | 4bdcc2cd4567 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |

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
| 85 | 1 | 0 | - |
| 86 | 1 | 0 | - |
| 87 | 1 | 0 | - |

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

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
| S1 | 12 % |
| S2 | 6 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 12 % |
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
| wall time | 3630 s |
| model calls | 87 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 18082 s |
| simulation wall time | 3627 s |
| screening simulations | 3003 |
| screening wall time | 3463 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 259 / 0 / 0 |
| structures / passed the screen | 259 / 0 |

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
