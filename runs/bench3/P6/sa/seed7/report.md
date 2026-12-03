# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed7`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 8462338318ec | screen_failed | S2 -256233 % S4 -1199390 % S6 -555660 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 047d56b7e0ab | screen_failed | S2 -4 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 8d85f3765471 | screen_failed | S2 -213 % S4 -995 % S6 -454 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | 462e44dcd78e | screen_failed | S2 -460347 % S4 -2154816 % S6 -979462 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 9cebf49885c8 | screen_failed | S2 -4 % S4 -19 % S6 -9 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 79290cde4493 | screen_failed | S2 -3 % S4 -15 % S6 -7 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 9e59ed455ef9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a8a08ff9fce2 | screen_failed | S2 -4 % S4 -21 % S6 -9 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | e9082de82153 | screen_failed | S2 -7 % S4 -34 % S6 -16 % | - | - | - | underpower |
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
| 7 | 2 | sa-020 | new_topology | 4b2a47229c92 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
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
| 11 | 1 | sa-031 | new_topology | 19254f0c56ff | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | f9aa839fb2ad | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a20352fb1fec | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 93a9736693b7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | c2f57329b565 | screen_failed | S2 -13570 % S4 -63521 % S6 -28873 % | - | - | - | underpower |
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
| 20 | 3 | sa-060 | new_topology | 54b8b000bebe | screen_failed | S2 1 % S4 2 % S6 0 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | ac4aace81503 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 5d402e77790e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | dba3e735c640 | screen_failed | S2 -5746 % S4 -26896 % S6 -13037 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 3ff6c8b56e4c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 995afd896842 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 7e3ec04762b3 | screen_failed | S2 2 % S4 3 % S6 4 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 408ed67c5807 | screen_failed | S2 -0 % S4 -1 % S6 0 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 15451ea5f54d | screen_failed | S2 2 % S4 3 % S6 4 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 2bc323c8fa00 | screen_failed | S2 1 % S4 1 % S6 5 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 082c08fe34f1 | screen_failed | S2 -9 % S4 -45 % S6 -18 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 0a8e9081600d | screen_failed | S2 -365 % S4 -1711 % S6 -779 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | fbf0e27d267c | screen_failed | S2 -2210 % S4 -10332 % S6 -5141 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 8ab471106077 | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 3fb5ca645c40 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 088390d14cda | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | ec5f7af70a0f | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 07dc6df3c0e2 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | e4dfda13f76b | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | b05fed6880c0 | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 5a0befcad257 | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 6d878a588a3e | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 4b643b99f02a | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 306b75ac865d | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | f08a5e1c5f7c | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 0b1bcbb90fdd | screen_failed | S2 -8 % S4 -41 % S6 -17 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 1b50ac1f7c01 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 7874395088fc | screen_failed | S2 -528 % S4 -2419 % S6 -1138 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 65e010627cba | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 504d57dafb1a | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 89a7edac9aa1 | screen_failed | S2 -8 % S4 -40 % S6 -18 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | aca1a0813540 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | f8e241da593d | screen_failed | S2 -8 % S4 -41 % S6 -18 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 38dae1650581 | screen_failed | S2 -8 % S4 -39 % S6 -16 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 6e3bcb1695d3 | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | d57b2ecb94ef | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 0ac0b827edd5 | screen_failed | S2 -7 % S4 -38 % S6 -16 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 6c0de9db6461 | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | fadf05a0a4c9 | screen_failed | S2 -6 % S4 -34 % S6 -13 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 71c9fd8e3bc2 | screen_failed | S2 -9 % S4 -43 % S6 -18 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 36acbe4bc149 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | ea431e890ade | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | c2ea7de7a227 | screen_failed | S2 -8 % S4 -39 % S6 -18 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 00e83abd6fed | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 921079295ce4 | screen_failed | S2 -7 % S4 -38 % S6 -16 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 9d5d943057ec | screen_failed | S2 -9 % S4 -42 % S6 -19 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | f5008671bbc1 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | c0fc9037bf96 | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 526ccb04e974 | screen_failed | S2 -344 % S4 -1605 % S6 -781 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 566f5f904f43 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 1490fe27c130 | screen_failed | S2 -9 % S4 -42 % S6 -18 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 97f962d14d81 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 03eca0eb07d4 | screen_failed | S2 -9 % S4 -45 % S6 -19 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 790b4dc286d9 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | e9761efb15f2 | screen_failed | S2 -8 % S4 -41 % S6 -18 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 031e981ba1f4 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | 7c42535ea116 | screen_failed | S2 -10120 % S4 -47364 % S6 -22041 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 15bcee438e80 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 8339bd6be004 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 9b91c3cd1a85 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 62d39c2db609 | screen_failed | S2 -7 % S4 -38 % S6 -20 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | e65e579a353e | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | bdfc15faeabf | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 898393036253 | screen_failed | S2 -8 % S4 -40 % S6 -18 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | da86595911ea | screen_failed | S2 -8 % S4 -40 % S6 -20 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | a3f872b87371 | screen_failed | S2 -9 % S4 -43 % S6 -18 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 594750d6666a | screen_failed | S2 -19456 % S4 -91068 % S6 -42399 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | 7340fb6904ca | screen_failed | S2 -10 % S4 -45 % S6 -21 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 78490445a2de | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 730897012568 | screen_failed | S2 -331 % S4 -1551 % S6 -754 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | efb02650d710 | screen_failed | S2 -12 % S4 -41 % S6 -33 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 23121f690ba3 | screen_failed | S2 -6 % S4 -35 % S6 -18 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 3c8e83717336 | screen_failed | S2 -7 % S4 -38 % S6 -20 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | f2d9ea41033a | screen_failed | S2 -308 % S4 -1442 % S6 -684 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | a70fd8ca88a1 | screen_failed | S2 -9 % S4 -43 % S6 -20 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 456832eaaf43 | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 780b877b8d8e | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 98d250d99c5f | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 8abdbcbfc8f8 | screen_failed | S2 -7 % S4 -38 % S6 -19 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 79cff8b310bc | screen_failed | S2 -9 % S4 -42 % S6 -20 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 74d3ace39e80 | screen_failed | S2 -35090 % S4 -164253 % S6 -76360 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 9d0ababe0f06 | screen_failed | S2 -4 % S4 -30 % S6 -4 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 4aed752ea0b4 | screen_failed | S2 -5 % S4 -35 % S6 -8 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 2e11d79e48a8 | screen_failed | S2 1 % S4 1 % S6 17 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 893654930f04 | screen_failed | S2 -5 % S4 -35 % S6 -9 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 80f6b45f6826 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | b194f77ed922 | screen_failed | S2 1 % S4 3 % S6 11 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 1ffdb8b252cb | screen_failed | S2 -0 % S4 -3 % S6 28 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 1fb5ca36ba41 | screen_failed | S2 1 % S4 3 % S6 15 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 4f9538207e5c | screen_failed | S2 -156 % S4 -728 % S6 -368 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | fed0568085a5 | screen_failed | S2 1 % S4 1 % S6 17 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 12bfc745ef0c | screen_failed | S2 -0 % S4 -2 % S6 2 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | cb7c0e638f9d | screen_failed | S2 2 % S4 6 % S6 10 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | f26081f17648 | screen_failed | S2 1 % S4 4 % S6 30 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | 6b5abf2e8816 | screen_failed | S2 1 % S4 2 % S6 16 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 86adbbaf308e | screen_failed | S2 -1 % S4 -5 % S6 16 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 1ba7ee0d941b | screen_failed | S2 1 % S4 1 % S6 10 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 4835624da9c1 | screen_failed | S2 1 % S4 0 % S6 5 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 8c6d8c67a30c | screen_failed | S2 1 % S4 3 % S6 10 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 43d3373a7a0b | screen_failed | S2 1 % S4 2 % S6 6 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 1fe0a9c65906 | screen_failed | S2 1 % S4 3 % S6 9 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 2fd7736c01a9 | screen_failed | S2 -12857 % S4 -60183 % S6 -27999 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | a3fb605caaee | screen_failed | S2 -1 % S4 -4 % S6 9 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 2e225a725a75 | screen_failed | S2 -220191 % S4 -1030683 % S6 -494801 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | b1300964a24a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | c5bf4c3d1581 | screen_failed | S2 1 % S4 2 % S6 4 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 78685127f9c8 | screen_failed | S2 -1 % S4 -5 % S6 11 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 40f56301abf4 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 3c5ce3a04220 | screen_failed | S2 1 % S4 1 % S6 10 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | defe25cfccd1 | screen_failed | S2 1 % S4 1 % S6 10 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | c4c2f1cb7403 | screen_failed | S2 1 % S4 3 % S6 10 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 59abe037a52f | screen_failed | S2 0 % S4 1 % S6 -0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | fb9159ee9183 | screen_failed | S2 1 % S4 1 % S6 10 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | e97330f3b901 | screen_failed | S2 1 % S4 1 % S6 10 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 8a621f57ea4e | screen_failed | S2 1 % S4 2 % S6 9 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | e7f9b00a4721 | screen_failed | S2 -317432 % S4 -1485855 % S6 -688944 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 226a986b60cb | screen_failed | S2 -2 % S4 -10 % S6 -3 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 85f1ae3b991d | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 2ae442e715f8 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 1b1729e76f30 | screen_failed | S2 2 % S4 7 % S6 5 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | a6373920810b | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 4494b46a7b6f | screen_failed | S2 2 % S4 4 % S6 3 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | e0cf94ad673f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 7bfcda479924 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | d2c39ffcbc24 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | d214d7abf50f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | d98c4b7ec41f | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | f2a395847377 | screen_failed | S2 3 % S4 7 % S6 4 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | fa781bd9ab84 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | da0d37eb24b8 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | 7754cfaa3a81 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | f8430639241d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 8c743b6c3afd | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | 85e13da11b1c | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | 36781c8b6789 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | be83d782d3d0 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | b43a524e498b | screen_failed | S2 4 % S4 11 % S6 8 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | adb4cd30c473 | screen_failed | S2 2 % S4 6 % S6 5 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | f464413c1f96 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 4f3429d0f241 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | 18ba41c96d13 | screen_failed | S2 8 % S4 23 % S6 16 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 82028abd1d83 | screen_failed | S2 4 % S4 12 % S6 8 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | 99794771bca8 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | 149bafdf81b4 | screen_failed | S2 7 % S4 22 % S6 15 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 91be0ead8e71 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 5f1c6d3f74ab | screen_failed | S2 8 % S4 23 % S6 16 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 05b7169d540d | screen_failed | S2 7 % S4 22 % S6 15 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | c6c8b8860087 | screen_failed | S2 -455309 % S4 -2131235 % S6 -968743 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | c7fdd09e3f86 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 381bb96daca5 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | 7ef67a78c641 | screen_failed | S2 4 % S4 11 % S6 8 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 379a0fb5a384 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 38b80fddb6aa | screen_failed | S2 8 % S4 24 % S6 17 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 09b10eaab1d3 | screen_failed | S2 7 % S4 22 % S6 15 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 1cd769037b73 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 194bc3358a77 | screen_failed | S2 8 % S4 24 % S6 16 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 54af13a56fb9 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 0e5845b5fb25 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 841886853f9b | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | db620761dd89 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | f910b37c4c6b | screen_failed | S2 8 % S4 23 % S6 16 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 483066c159d9 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | 0f71cc2bd62c | screen_failed | S2 5 % S4 15 % S6 11 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | fe7625cf0e07 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 28a2950e3a21 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | f13f6f126a3c | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 0e23741f8660 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | ad1a11f6e709 | screen_failed | S2 -346 % S4 -1620 % S6 -737 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 7e19c19e500c | screen_failed | S2 7 % S4 21 % S6 15 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | cc238cfa3e18 | screen_failed | S2 8 % S4 24 % S6 16 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | dc8882c67f3d | screen_failed | S2 8 % S4 23 % S6 16 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 40ad73bff084 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | 1558bcdf5848 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | af6336a53248 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 21b996bf905b | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 356a7f6a1eab | screen_failed | S2 8 % S4 24 % S6 16 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | a77acb33c359 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 16c97e8791a7 | screen_failed | S2 -127101 % S4 -594945 % S6 -292991 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | f0c197a3e3c2 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | a940c42180ff | screen_failed | S2 8 % S4 24 % S6 17 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | 86dfa5030d57 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | a031e359c6f4 | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | b15d4ecd4513 | screen_failed | S2 -0 % S4 -0 % S6 1 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | 2b43411585fd | screen_failed | S2 6 % S4 14 % S6 12 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | ded13316448d | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | 89f7b420a496 | screen_failed | S2 6 % S4 14 % S6 12 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | 7805f6bb6dde | screen_failed | S2 7 % S4 23 % S6 16 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | d10ad5576217 | screen_failed | S2 5 % S4 7 % S6 17 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | 0f0dc0267f39 | screen_failed | S2 7 % S4 22 % S6 16 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | 2a495f985fb2 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | e7dd5b5e07e7 | screen_failed | S2 5 % S4 16 % S6 11 % | - | - | - | underpower |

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
| S2 | 12 % |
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
| wall time | 2150 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 14030 s |
| simulation wall time | 2147 s |
| screening simulations | 3003 |
| screening wall time | 1984 s |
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
