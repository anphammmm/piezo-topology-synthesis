# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed6`. Stop reason: **sim_budget**. Selected design: **c0169** (sa-146).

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
| 1 | 1 | sa-001 | new_topology | 835b235dec51 | screen_failed | S2 -135 % S4 -896 % S6 -296 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | eb3c5094776e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 977946b9a845 | screen_failed | S2 -87 % S4 -578 % S6 -191 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | e184ed04e917 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0a0eb3c00965 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 5917f6f0bf50 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 32334ca9161b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a75bacdd4f5b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 21768701e15b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 86f32ed063d3 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | a7213c39dd1a | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 47d9731ac9cd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | e2ae4a0addb6 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 92758c26fb2c | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 3e3c2bbd5ba2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 95656fd63e26 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 29bb226f4758 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | dbdcb5a00d60 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 92945ddc2238 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | b5740a1d85f5 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | cca5224303e0 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 80dc28dd32ab | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | a27a70434254 | screen_failed | S2 -4 % S4 -30 % S6 -9 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | b4dac4a1e096 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 0a5279d85319 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 921ed5f23c18 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 16f671ebc9de | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 940e7c31eb84 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | da80feea19d3 | screen_failed | S2 -4 % S4 -29 % S6 -15 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 4d1fa44e42ae | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 1a9376488c04 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 78342fa7787e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | a0f38c8253b1 | screen_failed | S2 -5 % S4 -31 % S6 -18 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 3deef8847b89 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 14eca91bf32b | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | a4aa3f866565 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 5106e5758d66 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | f9158ca356cf | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | e4049d33b51e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | e5be7ac30d74 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 5db447c19201 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | 89c248a84691 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 404d156b4150 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 1e0ad651c4dd | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 3d38516ac628 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 56dafcf9a1ba | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 4b766cf2e509 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | cc355006e4db | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 3359cd51cc49 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | e4aa7c21190e | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | d201e0b7f06f | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 6541c66e81cd | screen_failed | S2 -40339 % S4 -268924 % S6 -99147 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 5d4abb829378 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 95c5d2dc4f93 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | a28ab5db51d5 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 93d60ebddc54 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 93c7f7624ae2 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | aec241c62dfb | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 39ffe1736c55 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | cd5e7041d615 | screen_failed | S2 -49613 % S4 -330753 % S6 -121956 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | a5846dff6b31 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 0b601e0f34e9 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 068b5c1dcbec | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 21e3feca195d | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | bc3d5b59fc51 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 0cdae717dff2 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 6b55ca5b7dfa | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 4909d116c3f1 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 7637e63267e9 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | 4de748de6672 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 057e03a5c32e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 5c905f06a00f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | 0e0acd103416 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | cf0ea528ef08 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 6ef1bc466e75 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | c05d65e174b0 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | e3c1297d875e | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 4741bf53db2f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 814ee1bda1c7 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 3f8b1184a689 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 27d3a3bb62d8 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 645f711ac18e | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | dd229b48b6e5 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 3563411e1ae1 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 716f73385cdb | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | f57b6aa10da6 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 7f953cc245b1 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 477e5d70bcb1 | screen_failed | S2 -5 % S4 -33 % S6 -11 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 14714abb744a | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 7f0ec49113fe | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 7ddfa6be0458 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 6b8c71a3a283 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | f31f6f8d5220 | screen_failed | S2 -3 % S4 -25 % S6 -7 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 2f8facfa93ad | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 7cb400378918 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 47375b3cf060 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 7c0293117fbb | screen_failed | S2 -4 % S4 -26 % S6 -9 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | d18110b7ef9b | screen_failed | S2 -3 % S4 -25 % S6 -7 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | fad965b796f8 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 742b9d8e253f | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 0abc23582de5 | screen_failed | S2 -3 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 356b42e28229 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 3758e2011d28 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | fe50ed24d09a | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 3224f4bfae73 | evaluated | S2 113 % S4 408 % S6 244 % | c0001 | 0/6 | 5.31 | underpower / overvoltage / ripple |
| 36 | 1 | sa-106 | new_topology | 904dece82a56 | screen_failed | S2 7 % S4 -29 % S6 47 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 80e2851b0d4a | screen_failed | S2 7 % S4 10 % S6 16 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 1825b13e626e | screen_failed | S2 57 % S4 31 % S6 91 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 11dc8b7bb8d6 | evaluated | S2 113 % S4 408 % S6 244 % | c0018 | 0/6 | 4.11 | underpower / overvoltage / ripple |
| 37 | 2 | sa-110 | new_topology | a353e746e25c | evaluated | S2 112 % S4 397 % S6 240 % | c0019 | 0/6 | -1.49 | overvoltage / ripple |
| 37 | 3 | sa-111 | new_topology | 1fb04ae8b2de | evaluated | S2 113 % S4 408 % S6 244 % | c0020 | 0/6 | 3.06 | sim_failed / underpower / ripple |
| 38 | 1 | sa-112 | new_topology | d3a743e471b2 | evaluated | S2 114 % S4 408 % S6 244 % | c0029 | 0/6 | 4.25 | underpower / overvoltage / ripple |
| 38 | 2 | sa-113 | new_topology | 440eabe96e53 | evaluated | S2 76 % S4 158 % S6 146 % | c0030 | 0/6 | 8.32 | underpower / overvoltage / ripple |
| 38 | 3 | sa-114 | new_topology | 238800e64349 | evaluated | S2 113 % S4 408 % S6 244 % | c0031 | 0/6 | 1.25 | sim_failed / underpower / overvoltage / ripple |
| 39 | 1 | sa-115 | new_topology | 3c28ddd324fc | evaluated | S2 75 % S4 153 % S6 144 % | c0040 | 0/6 | 10.33 | underpower / ripple |
| 39 | 2 | sa-116 | new_topology | 4e704c334ebe | screen_failed |  | - | - | - | sim_failed |
| 39 | 3 | sa-117 | new_topology | b14d58f2793d | evaluated | S2 76 % S4 157 % S6 145 % | c0041 | 0/6 | 7.21 | underpower / overvoltage / ripple |
| 40 | 1 | sa-118 | new_topology | ec6901b458df | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 4508d774583d | screen_failed | S2 -5 % S4 -32 % S6 -23 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 534f8ce951f5 | evaluated | S2 76 % S4 155 % S6 144 % | c0050 | 0/6 | 10.33 | underpower / ripple |
| 41 | 1 | sa-121 | new_topology | 9ec0d003a2f8 | evaluated | S2 71 % S4 127 % S6 140 % | c0059 | 0/6 | 9.97 | underpower / ripple |
| 41 | 2 | sa-122 | new_topology | 70dfe19b84be | evaluated | S2 66 % S4 90 % S6 124 % | c0060 | 0/6 | 9.47 | underpower / ripple |
| 41 | 3 | sa-123 | new_topology | 478c37f5c018 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 569c2d7f3659 | evaluated | S2 63 % S4 77 % S6 121 % | c0069 | 0/6 | 9.30 | underpower / ripple |
| 42 | 2 | sa-125 | new_topology | 49aed42ebfdd | evaluated | S2 74 % S4 141 % S6 142 % | c0070 | 0/6 | 6.66 | underpower / overvoltage / ripple |
| 42 | 3 | sa-126 | new_topology | df9d3334c26c | evaluated | S2 76 % S4 156 % S6 145 % | c0071 | 0/6 | 10.33 | underpower / ripple |
| 43 | 1 | sa-127 | new_topology | 23de2f865dab | evaluated | S2 76 % S4 158 % S6 145 % | c0080 | 0/6 | 10.33 | underpower / ripple |
| 43 | 2 | sa-128 | new_topology | f5e1b87436f0 | screen_failed | S2 -3 % S4 -23 % S6 -8 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 2aa88990ff86 | screen_failed | S2 -102 % S4 -332 % S6 -208 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | a9d8a5f523c3 | evaluated | S2 85 % S4 219 % S6 164 % | c0089 | 0/6 | 8.07 | underpower / overvoltage / ripple |
| 44 | 2 | sa-131 | new_topology | 4ec786f60769 | evaluated | S2 72 % S4 128 % S6 141 % | c0090 | 0/6 | 9.97 | underpower / ripple |
| 44 | 3 | sa-132 | new_topology | 8521c7efb884 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 18fe4675b94f | evaluated | S2 76 % S4 155 % S6 144 % | c0099 | 0/6 | 10.33 | underpower / ripple |
| 45 | 2 | sa-134 | new_topology | a31a45a2e2fb | evaluated | S2 76 % S4 156 % S6 145 % | c0100 | 0/6 | 10.33 | underpower / ripple |
| 45 | 3 | sa-135 | new_topology | 64d00498322a | evaluated | S2 76 % S4 157 % S6 145 % | c0101 | 0/6 | 10.33 | underpower / ripple |
| 46 | 1 | sa-136 | new_topology | 86ab3729029f | screen_failed | S2 -102 % S4 -332 % S6 -208 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | fa5b028aa5ad | screen_failed | S2 -3 % S4 -23 % S6 -8 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 10730e40fb8d | evaluated | S2 76 % S4 159 % S6 146 % | c0110 | 0/6 | 8.32 | underpower / overvoltage / ripple |
| 47 | 1 | sa-139 | new_topology | 26d45bf590e5 | evaluated | S2 76 % S4 155 % S6 144 % | c0119 | 0/6 | 10.33 | underpower / ripple |
| 47 | 2 | sa-140 | new_topology | de5839ba5f8e | evaluated | S2 76 % S4 159 % S6 146 % | c0120 | 0/6 | 2.73 | underpower / overvoltage / ripple |
| 47 | 3 | sa-141 | new_topology | 63ead254b920 | evaluated | S2 76 % S4 159 % S6 146 % | c0121 | 0/6 | 10.33 | underpower / ripple |
| 48 | 1 | sa-142 | new_topology | 815cc7f083ef | evaluated | S2 85 % S4 219 % S6 164 % | c0130 | 0/6 | 8.07 | underpower / overvoltage / ripple |
| 48 | 2 | sa-143 | new_topology | ffdf0da3b392 | evaluated | S2 76 % S4 156 % S6 145 % | c0131 | 0/6 | 10.31 | underpower / ripple |
| 48 | 3 | sa-144 | new_topology | f16440a47a7f | evaluated | S2 77 % S4 161 % S6 147 % | c0132 | 0/6 | 3.58 | sim_failed / underpower / ripple |
| 49 | 1 | sa-145 | new_topology | 62b56153f268 | evaluated | S2 76 % S4 153 % S6 144 % | c0141 | 0/6 | 10.33 | underpower / ripple |
| 49 | 2 | sa-146 | new_topology | 2d01f06a0228 | evaluated | S2 76 % S4 158 % S6 146 % | c0142 | 0/6 | 10.33 | underpower / ripple |
| 49 | 3 | sa-147 | new_topology | 640524728360 | evaluated | S2 76 % S4 157 % S6 145 % | c0143 | 0/6 | 10.33 | underpower / ripple |
| 50 | 1 | sa-148 | new_topology | a014570cfe7b | evaluated | S2 76 % S4 157 % S6 145 % | c0152 | 0/6 | 10.33 | underpower / ripple |
| 50 | 2 | sa-149 | new_topology | ba3230b55aeb | evaluated | S2 76 % S4 158 % S6 146 % | c0153 | 0/6 | 10.33 | underpower / ripple |
| 50 | 3 | sa-150 | new_topology | 1cb915e5d1b7 | evaluated | S2 76 % S4 157 % S6 145 % | c0154 | 0/6 | 10.33 | underpower / ripple |
| 51 | 1 | sa-151 | new_topology | 86ed024f7310 | screen_failed | S2 -4 % S4 -29 % S6 -10 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | ffde9e390d51 | evaluated | S2 76 % S4 156 % S6 145 % | c0163 | 0/6 | 10.33 | underpower / ripple |
| 51 | 3 | sa-153 | new_topology | 101abf41362d | evaluated | S2 76 % S4 154 % S6 144 % | c0164 | 0/6 | 10.33 | underpower / ripple |
| 52 | 1 | sa-154 | new_topology | 7685c4dd5909 | evaluated | S2 76 % S4 156 % S6 145 % | c0173 | 0/6 | 10.33 | underpower / ripple |
| 52 | 2 | sa-155 | new_topology | 8e29afab7773 | evaluated | S2 76 % S4 155 % S6 145 % | c0174 | 0/6 | 10.33 | underpower / ripple |
| 52 | 3 | sa-156 | new_topology | 469c011addd9 | evaluated | S2 76 % S4 156 % S6 145 % | c0175 | 0/6 | 10.33 | underpower / ripple |
| 53 | 1 | sa-157 | new_topology | 6c484dae2e67 | evaluated | S2 76 % S4 154 % S6 145 % | c0184 | 0/6 | 10.33 | underpower / ripple |
| 53 | 2 | sa-158 | new_topology | 3a9e18b32be1 | screen_failed | S2 -4 % S4 -28 % S6 -10 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-105 | 24 | 5.31 | 7.36 | c0021 | 0/6 |
| c0030 | sa-113 | 8 | 8.32 | 8.37 | c0039 | 0/6 |
| c0040 | sa-115 | 48 | 10.33 | 10.33 | c0095 | 0/6 |
| c0080 | sa-127 | 32 | 10.33 | 10.33 | c0135 | 0/6 |
| c0142 | sa-146 | 32 | 10.33 | 10.33 | c0169 | 0/6 |

185 designs evaluated on the search conditions, 40 distinct structures (excluding the reference).

## Selected design

**c0169**: sa-146 (origin size, topology 2d01f06a0228)

```
L1 L n1 pzp 0.00222
D1 D 0 n1 DSCH
S1 S pzp n5 ctrl=G1
R1 R pzn n8 39.1
D2 D pzn n6 DSCH
D3 D n3 n7 DZ33
L2 L n3 n4 1.98e-05
L3 L n4 pzp 8.37e-05
L4 L n5 n9 0.00061
R2 R n6 out 1
D4 D out n2 DSCH
C1 C n8 n6 1.8e-05
R3 R n7 n6 1
C2 C 0 pzp 1e-10
D5 D n2 n9 DSCH
G1 SYNC ton=1e-07s phase=0.25 edges=neg
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 1.27 | 3.25 | 3.5e+03 | 0.00723 | 10.9 | 28.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S2 | 1.15 | 3.2 | 3.32e+03 | 0.00733 | 20.1 | 31 | **FAIL** | ok | **FAIL** | ok | ok |
| S3 | 1.27 | 3.32 | 4.07e+03 | 0.00646 | 2.18 | 91.5 | **FAIL** | ok | **FAIL** | ok | ok |
| S4 | 1 | 2.81 | 3.39e+03 | 0.00806 | 2.55 | 4.37 | **FAIL** | ok | **FAIL** | ok | ok |
| S5 | 1.26 | 3.25 | 3.59e+03 | 0.00902 | 7.82 | 22.8 | **FAIL** | ok | **FAIL** | ok | ok |
| S6 | 1.24 | 3.31 | 3.76e+03 | 0.00741 | 11 | 21.7 | **FAIL** | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.14 | 3.09 | 3.41e+03 | 0.00779 | 6.27 | 9.37 | **FAIL** | ok | **FAIL** | ok | ok |
| H2 | 1.28 | 3.24 | 3.43e+03 | 0.00588 | 16.5 | 42 | **FAIL** | ok | **FAIL** | ok | ok |
| H3 | 1.13 | 3.23 | 4.18e+03 | 0.00638 | 0.475 | 118 | **FAIL** | ok | **FAIL** | ok | ok |
| H4 | 1.17 | 3.35 | 3.91e+03 | 0.00716 | 18.5 | 30.8 | **FAIL** | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |

## Robustness

Monte Carlo on c0169: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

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
| search | S1 | vout_min | 1.27 | >= 1.8 | -0.29 |
| search | S1 | ripple | 3.5 | <= 0.02 | -173.94 |
| search | S2 | vout_min | 1.15 | >= 1.8 | -0.36 |
| search | S2 | ripple | 3.32 | <= 0.02 | -164.94 |
| search | S3 | vout_min | 1.27 | >= 1.8 | -0.29 |
| search | S3 | ripple | 4.07 | <= 0.02 | -202.67 |
| search | S4 | vout_min | 1 | >= 1.8 | -0.44 |
| search | S4 | ripple | 3.39 | <= 0.02 | -168.50 |
| search | S5 | vout_min | 1.26 | >= 1.8 | -0.30 |
| search | S5 | ripple | 3.59 | <= 0.02 | -178.32 |
| search | S6 | vout_min | 1.24 | >= 1.8 | -0.31 |
| search | S6 | ripple | 3.76 | <= 0.02 | -186.89 |
| heldout | H1 | vout_min | 1.14 | >= 1.8 | -0.36 |
| heldout | H1 | ripple | 3.41 | <= 0.02 | -169.51 |
| heldout | H2 | vout_min | 1.28 | >= 1.8 | -0.29 |
| heldout | H2 | ripple | 3.43 | <= 0.02 | -170.40 |
| heldout | H3 | vout_min | 1.13 | >= 1.8 | -0.37 |
| heldout | H3 | ripple | 4.18 | <= 0.02 | -208.21 |
| heldout | H4 | vout_min | 1.17 | >= 1.8 | -0.35 |
| heldout | H4 | ripple | 3.91 | <= 0.02 | -194.48 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3398 s |
| model calls | 53 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3177 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 20750 s |
| simulation wall time | 3394 s |
| screening simulations | 1899 |
| screening wall time | 1476 s |
| value sizing wall time | 1164 s |
| designs proposed / invalid / duplicate | 158 / 0 / 0 |
| structures / passed the screen | 158 / 40 |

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
