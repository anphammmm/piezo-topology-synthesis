# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P2/ga/seed9`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | fb5f2c3638af | screen_failed | S2 -1108 % S4 -4988 % S6 -2994 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | 7d3b25b5d477 | screen_failed | S2 -854268 % S4 -4015061 % S6 -1893808 % | - | - | - | underpower |
| 1 | 3 | ga-003 | new_topology | eb4a2d92a774 | screen_failed | S2 -936 % S4 -4187 % S6 -2116 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 0833d9277817 | screen_failed | S2 -143400 % S4 -673982 % S6 -315481 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 10982d523eda | screen_failed | S2 -828968 % S4 -3896151 % S6 -1841902 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | c14cc0229076 | screen_failed | S2 -830146 % S4 -3901686 % S6 -1826321 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 3483780d3328 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 95ef9fa860e2 | screen_failed | S2 -204019 % S4 -958889 % S6 -437116 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e5fbfac0916a | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | e1ce60aa16f5 | screen_failed | S2 -2145 % S4 -10024 % S6 -5091 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | e7251e5d2c2b | screen_failed |  | - | - | - | sim_failed |
| 4 | 3 | ga-012 | new_topology | 564be67efecb | screen_failed | S2 -921643 % S4 -4331724 % S6 -2027616 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 842db0f42f1c | screen_failed | S2 -19503 % S4 -91662 % S6 -43645 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 6799380bb1ba | screen_failed | S2 -415751 % S4 -1954030 % S6 -914652 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 569119c89fc1 | screen_failed | S2 -4239 % S4 -19926 % S6 -9482 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 6d81cd886834 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | 139960482aca | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 570d9b6f2274 | screen_failed | S2 -32999 % S4 -155090 % S6 -78213 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | 370dd800a19c | screen_failed | S2 -907348 % S4 -4264534 % S6 -1996165 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | a4add070db77 | screen_failed | S2 -19503 % S4 -91662 % S6 -43645 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | 0b4067af9290 | screen_failed | S2 -12 % S4 -57 % S6 -61 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 33ecc07f4e2a | screen_failed | S2 -946204 % S4 -4447158 % S6 -2081648 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | ba70f1a1b5bd | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 04fc8859c841 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | 82033a37d326 | screen_failed | S2 -12 % S4 -56 % S6 -61 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 81ffa015f2a5 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | 78cc7e7eb3e4 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | 6f17da7c8f6e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | 008dae6c5d3f | screen_failed | S2 -204019 % S4 -958889 % S6 -437114 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | 304adadb76e6 | screen_failed | S2 -11 % S4 -52 % S6 -26 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | 2ebe179291fb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 078fb5563957 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 19925b3a2544 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | e30067299f9a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | a9ec2f2bf5c6 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | 51ee0f5eb29f | screen_failed | S2 -9 % S4 -46 % S6 -20 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | 751f227eecef | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | db4389c46cf3 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | 50e0db6cbadb | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | 359b1f8eeb93 | screen_failed | S2 -12 % S4 -45 % S6 -25 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | 59a16a26a932 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 643365c2636a | screen_failed | S2 -887159 % S4 -4169646 % S6 -1951749 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | b86cb38e7291 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 208d062a4049 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 7e559b159cce | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | 7e88b6ae3a82 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | 3322a59a7cb3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | 614dccb2928b | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | 5e6be51f9eb2 | screen_failed | S2 -11 % S4 -52 % S6 -25 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | 6f028aca5597 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | d9c865b4631c | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | 5d67a7a82b0d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | 0549e02dc762 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | 63f0e7e6b374 | screen_failed | S2 -26949 % S4 -126661 % S6 -59288 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | b820b3185198 | screen_failed | S2 -8 % S4 -31 % S6 -16 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 96b0bc970ac0 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | e234c19d4cbf | screen_failed | S2 -60 % S4 -281 % S6 -131 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 65e9919d05ca | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | 90a2ce39c8bf | screen_failed | S2 -11 % S4 -43 % S6 -27 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | 76c45ac8cc97 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | c426c567418f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | 7ea632f5bcb4 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | 55283c89b0db | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | dd491c460d91 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | 4b2b364fd482 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 72b6bd2e5da3 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | f15e5c3c7a18 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | a45db18dedbb | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | 87099ea649c5 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 6da952519b59 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 7024c434ccbe | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | de9d5c53254a | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 8e602762e0b1 | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 46efdc0f739b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | 8aca8458808f | screen_failed | S2 -1 % S4 -4 % S6 -8 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | d02f4d6e1916 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | a4db8db9061b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 3e342d0bb4f8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | e89432468255 | screen_failed | S2 -798028 % S4 -3750731 % S6 -1778282 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | 232dca4aa777 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | 82ff61b09307 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 302f2c3f17aa | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 40e6f7f7812a | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | 0addf17e90d6 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | 9895e4a01ec9 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | d7336a3d46b0 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 6e53ce1f7e70 | screen_failed | S2 -5 % S4 -24 % S6 -13 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | be907708c929 | screen_failed | S2 -6 % S4 -30 % S6 -17 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | 09fee99a9e2a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 8540fcc5a29e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 75c341553dfa | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | bd8aa381c899 | screen_failed | S2 -658595 % S4 -3095398 % S6 -1448910 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | cfaccbcae1d7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | c2f2cee4fd6d | screen_failed | S2 -10 % S4 -48 % S6 -22 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | a96874cc3f61 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | 2c19f711c500 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | 36bfcf4e32dc | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 7f2f818465b8 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 6adc5bd414a5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 337aed10e930 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | ca611d83155d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | 9777d373a32d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | 1ad2be0f9407 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 53d2f1c9c05b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | df5318d33eed | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | 2fc08b01168f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | d3c774f74c62 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | 36dfe7e3f675 | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 9d03579c2651 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 37 | 2 | ga-110 | new_topology | 58cb6760f9f5 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | 3c39338dae5b | screen_failed | S2 -15 % S4 -53 % S6 -34 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | 8b0e99be523b | screen_failed | S2 -7 % S4 -33 % S6 -16 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | ac51e575edce | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 150bfa237bc8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | da11ef7e60d9 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | a0a1ed3e3224 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | a8410ad38456 | screen_failed | S2 -15 % S4 -53 % S6 -35 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 7f7e225fe831 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 14ca9807998f | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | c6a4928b9134 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 31e719f345d7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 3cf782778c4a | screen_failed | S2 -32825 % S4 -154280 % S6 -72216 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 8525079da4c6 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | d1859e5d2e3b | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 1c8afcf4498d | screen_failed | S2 -6 % S4 -29 % S6 -48 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 762ebbed4c1c | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | c2bd8b281749 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | f0f92dff87ee | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 4040a92f3a79 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | b3be1ed32243 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | d533b43f402d | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 85e547563d96 | screen_failed | S2 -57554 % S4 -270505 % S6 -126619 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 7c513aa05dc1 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | f0461f44a72c | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 70dc3488bfe8 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 1 | ga-136 | new_topology | afd450941cea | screen_failed | S2 1 % S4 3 % S6 10 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | a5b9c457da80 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 7775bb32820d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 47 | 1 | ga-139 | new_topology | a54da7450d41 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | bdffe6856d16 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | a4c36d3fcf8a | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 743174a329ba | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | 9eedb889cbf7 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 48 | 3 | ga-144 | new_topology | 9ac056c32122 | screen_failed | S2 -7 % S4 -33 % S6 -29 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 9fd32ebf037f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | 37d04cc248ae | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | f0ad3b27d28e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | d9b4caa8aa5b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 50 | 2 | ga-149 | new_topology | a0b90c2f11ae | screen_failed | S2 -783588 % S4 -3682861 % S6 -1741131 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | 7c15278ad6d6 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 51 | 1 | ga-151 | new_topology | 65847591cee5 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | e5b9dbca49b4 | screen_failed | S2 -933288 % S4 -4386455 % S6 -2053234 % | - | - | - | underpower |
| 51 | 3 | ga-153 | new_topology | 18e667efe867 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | ab06455a73a6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 85ab4189e11d | screen_failed | S2 -11 % S4 -51 % S6 -24 % | - | - | - | underpower |
| 52 | 3 | ga-156 | new_topology | 118671153d39 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 53 | 1 | ga-157 | new_topology | 018fbb0cf9e4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | e9d198d893b1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 53 | 3 | ga-159 | new_topology | 40c3b94beee3 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 5fb90801c066 | screen_failed | S2 -5 % S4 -24 % S6 -11 % | - | - | - | underpower |
| 54 | 2 | ga-161 | new_topology | b46f7ea498b6 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | ea83a076d4ff | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 4a8187aec025 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 2 | ga-164 | new_topology | 95207becbfec | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 55 | 3 | ga-165 | new_topology | c61d1e2573be | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 3d5b30120050 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | eaf42697b8d1 | screen_failed | S2 1 % S4 2 % S6 6 % | - | - | - | underpower |
| 56 | 3 | ga-168 | new_topology | 499aa8e16b28 | screen_failed | S2 -4 % S4 -17 % S6 -8 % | - | - | - | underpower |
| 57 | 1 | ga-169 | new_topology | 824e26720709 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | ga-170 | new_topology | 405bba3f67bb | screen_failed | S2 -736554 % S4 -3461805 % S6 -1632874 % | - | - | - | underpower |
| 57 | 3 | ga-171 | new_topology | 1350911e0c1e | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 58 | 1 | ga-172 | new_topology | 8d7edbed969b | screen_failed | S2 -7 % S4 -32 % S6 -15 % | - | - | - | underpower |
| 58 | 2 | ga-173 | new_topology | d0a1aa29ac4a | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 58 | 3 | ga-174 | new_topology | 7d7f56d1632f | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 59 | 1 | ga-175 | new_topology | a8258103b7f9 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 59 | 2 | ga-176 | new_topology | 172039c54231 | screen_failed | S2 -65 % S4 -266 % S6 -134 % | - | - | - | underpower |
| 59 | 3 | ga-177 | new_topology | c621677b2c74 | screen_failed | S2 1 % S4 5 % S6 1 % | - | - | - | underpower |
| 60 | 1 | ga-178 | new_topology | fdd122f6a5a0 | screen_failed | S2 4 % S4 13 % S6 8 % | - | - | - | underpower |
| 60 | 2 | ga-179 | new_topology | db9a9c7ed181 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 60 | 3 | ga-180 | new_topology | d9768942c0a7 | screen_failed | S2 -4 % S4 -18 % S6 -8 % | - | - | - | underpower |
| 61 | 1 | ga-181 | new_topology | 40b1ba395e28 | screen_failed | S2 -37184 % S4 -174766 % S6 -88048 % | - | - | - | underpower |
| 61 | 2 | ga-182 | new_topology | ae7809977b1d | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 61 | 3 | ga-183 | new_topology | 49a013426b73 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 62 | 1 | ga-184 | new_topology | 6a5ffac3bee1 | screen_failed | S2 -10 % S4 -37 % S6 -21 % | - | - | - | underpower |
| 62 | 2 | ga-185 | new_topology | 8acc8aedb3e6 | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 62 | 3 | ga-186 | new_topology | 9e0168381c5b | screen_failed | S2 -816452 % S4 -3837325 % S6 -1814108 % | - | - | - | underpower |
| 63 | 1 | ga-187 | new_topology | f24ecd8a1d27 | screen_failed | S2 0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 63 | 2 | ga-188 | new_topology | 6276361ea708 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 63 | 3 | ga-189 | new_topology | 6c9f2ef7cc8a | screen_failed | S2 2 % S4 4 % S6 2 % | - | - | - | underpower |
| 64 | 1 | ga-190 | new_topology | 7c7861499e52 | screen_failed | S2 -7 % S4 -29 % S6 -15 % | - | - | - | underpower |
| 64 | 2 | ga-191 | new_topology | 66ef33c856c2 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 64 | 3 | ga-192 | new_topology | 9c952784bfb4 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 1 | ga-193 | new_topology | d8e42a2b255c | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 65 | 2 | ga-194 | new_topology | 747f21f1d097 | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 65 | 3 | ga-195 | new_topology | 378be3d61199 | screen_failed | S2 -344562 % S4 -1619439 % S6 -768530 % | - | - | - | underpower |
| 66 | 1 | ga-196 | new_topology | 80d0d7d75b6b | screen_failed | S2 4 % S4 12 % S6 9 % | - | - | - | underpower |
| 66 | 2 | ga-197 | new_topology | 02d504e8c43f | screen_failed | S2 -1 % S4 -6 % S6 -4 % | - | - | - | underpower |
| 66 | 3 | ga-198 | new_topology | 0d2590036926 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 67 | 1 | ga-199 | new_topology | aec85b3e6d77 | screen_failed | S2 -11 % S4 -52 % S6 -24 % | - | - | - | underpower |
| 67 | 2 | ga-200 | new_topology | 11e62dd21a4c | screen_failed | S2 3 % S4 11 % S6 7 % | - | - | - | underpower |
| 67 | 3 | ga-201 | new_topology | 0b07eb51efd7 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 68 | 1 | ga-202 | new_topology | b1b8872e7f8c | screen_failed | S2 -45 % S4 -212 % S6 -99 % | - | - | - | underpower |
| 68 | 2 | ga-203 | new_topology | 81ebf8ccbb71 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 68 | 3 | ga-204 | new_topology | 9c63a1fd58c8 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 69 | 1 | ga-205 | new_topology | 71b503e31154 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 69 | 2 | ga-206 | new_topology | 298316103562 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 69 | 3 | ga-207 | new_topology | 31a87a176dda | screen_failed | S2 3 % S4 8 % S6 7 % | - | - | - | underpower |
| 70 | 1 | ga-208 | new_topology | 30ed3d4d6dae | screen_failed | S2 3 % S4 7 % S6 5 % | - | - | - | underpower |
| 70 | 2 | ga-209 | new_topology | e14442e63fad | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 70 | 3 | ga-210 | new_topology | 6d1416047848 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 71 | 1 | ga-211 | new_topology | 024dcb6a0223 | screen_failed | S2 4 % S4 15 % S6 9 % | - | - | - | underpower |
| 71 | 2 | ga-212 | new_topology | 7b8b4905a655 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 71 | 3 | ga-213 | new_topology | d59e023e97d5 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 72 | 1 | ga-214 | new_topology | aefad90df0f6 | screen_failed | S2 -6 % S4 -36 % S6 -15 % | - | - | - | underpower |
| 72 | 2 | ga-215 | new_topology | 523880ffc356 | screen_failed | S2 5 % S4 18 % S6 11 % | - | - | - | underpower |
| 72 | 3 | ga-216 | new_topology | 5698fc047dda | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 73 | 1 | ga-217 | new_topology | 47c58569a7a9 | screen_failed | S2 -34 % S4 -160 % S6 -75 % | - | - | - | underpower |
| 73 | 2 | ga-218 | new_topology | 109ac54826f7 | screen_failed | S2 3 % S4 9 % S6 7 % | - | - | - | underpower |
| 73 | 3 | ga-219 | new_topology | 7123b8e4e403 | screen_failed | S2 5 % S4 18 % S6 11 % | - | - | - | underpower |
| 74 | 1 | ga-220 | new_topology | 9b5e7dedccd4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 74 | 2 | ga-221 | new_topology | e9b21d3579f8 | screen_failed | S2 6 % S4 21 % S6 13 % | - | - | - | underpower |
| 74 | 3 | ga-222 | new_topology | c1f072b1d3ee | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 75 | 1 | ga-223 | new_topology | b91dbfdda3f4 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 75 | 2 | ga-224 | new_topology | ff66e7eb6a99 | screen_failed | S2 4 % S4 13 % S6 8 % | - | - | - | underpower |
| 75 | 3 | ga-225 | new_topology | 6b16b13af68e | screen_failed | S2 -7 % S4 -36 % S6 -15 % | - | - | - | underpower |
| 76 | 1 | ga-226 | new_topology | 4221941e7bc4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 76 | 2 | ga-227 | new_topology | ccc2241dfd6b | screen_failed | S2 -0 % S4 0 % S6 0 % | - | - | - | underpower |
| 76 | 3 | ga-228 | new_topology | 0188cbcc7729 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 77 | 1 | ga-229 | new_topology | 96a6985e531e | screen_failed | S2 -170035 % S4 -799166 % S6 -379554 % | - | - | - | underpower |
| 77 | 2 | ga-230 | new_topology | fd500eea9130 | screen_failed | S2 4 % S4 13 % S6 8 % | - | - | - | underpower |
| 77 | 3 | ga-231 | new_topology | f40b344d0c1f | screen_failed | S2 -435 % S4 -2046 % S6 -978 % | - | - | - | underpower |
| 78 | 1 | ga-232 | new_topology | 8410edbf1e27 | screen_failed | S2 -2514 % S4 -11813 % S6 -5605 % | - | - | - | underpower |
| 78 | 2 | ga-233 | new_topology | 9e18ca1896e4 | screen_failed | S2 5 % S4 16 % S6 10 % | - | - | - | underpower |
| 78 | 3 | ga-234 | new_topology | d456d13cf091 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 79 | 1 | ga-235 | new_topology | d3dff551abce | screen_failed | S2 4 % S4 12 % S6 8 % | - | - | - | underpower |
| 79 | 2 | ga-236 | new_topology | 1f0e7fc76f64 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 79 | 3 | ga-237 | new_topology | 80b6c1937ab1 | screen_failed | S2 0 % S4 2 % S6 0 % | - | - | - | underpower |
| 80 | 1 | ga-238 | new_topology | 655ff26d98ec | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 80 | 2 | ga-239 | new_topology | b77cc338c690 | screen_failed | S2 -160924 % S4 -756345 % S6 -359238 % | - | - | - | underpower |
| 80 | 3 | ga-240 | new_topology | d74756151005 | screen_failed | S2 4 % S4 15 % S6 8 % | - | - | - | underpower |
| 81 | 1 | ga-241 | new_topology | f62c4b1d4400 | screen_failed | S2 4 % S4 11 % S6 7 % | - | - | - | underpower |
| 81 | 2 | ga-242 | new_topology | 8d878ed9510e | screen_failed | S2 4 % S4 12 % S6 7 % | - | - | - | underpower |
| 81 | 3 | ga-243 | new_topology | 8579d610661d | screen_failed | S2 4 % S4 14 % S6 9 % | - | - | - | underpower |
| 82 | 1 | ga-244 | new_topology | bab1fa85d3dd | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 82 | 2 | ga-245 | new_topology | 48760636707f | screen_failed | S2 -177770 % S4 -835518 % S6 -402310 % | - | - | - | underpower |
| 82 | 3 | ga-246 | new_topology | 531617df7d46 | screen_failed | S2 -724307 % S4 -3404245 % S6 -1635383 % | - | - | - | underpower |
| 83 | 1 | ga-247 | new_topology | 8f5b7d0764a8 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 83 | 2 | ga-248 | new_topology | b04234221a68 | screen_failed | S2 -138 % S4 -582 % S6 -294 % | - | - | - | underpower |
| 83 | 3 | ga-249 | new_topology | 24ee284aa38f | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 84 | 1 | ga-250 | new_topology | 4ffb574ecf93 | screen_failed | S2 5 % S4 16 % S6 11 % | - | - | - | underpower |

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
| wall time | 1905 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 12120 s |
| simulation wall time | 1903 s |
| screening simulations | 3003 |
| screening wall time | 1744 s |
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
