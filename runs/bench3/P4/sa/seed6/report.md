# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P4/sa/seed6`. Stop reason: **time_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | 835b235dec51 | screen_failed | S2 -315 % S4 -463 % S6 -179 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | eb3c5094776e | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 977946b9a845 | screen_failed | S2 -206 % S4 -303 % S6 -116 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | e184ed04e917 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0a0eb3c00965 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 5917f6f0bf50 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 32334ca9161b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | a75bacdd4f5b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 21768701e15b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 86f32ed063d3 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | a7213c39dd1a | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 47d9731ac9cd | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 9fee9507ca94 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | e6e218c5d71f | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 48b8d0b51cb3 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | b9653fbe5608 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 190dd4c0cfc3 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 3b0614891239 | screen_failed | S2 -26 % S4 -39 % S6 -11 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 2079a08131fb | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 64659e0e6248 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | e06334ea5ea9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | f4ee00ab97d0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 0abc3a5d94c1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | dba90f514530 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | c41c34dd8b4a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 19317c29457c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 983592bee6d2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 9d9dbece2b23 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | eccbf646b9c4 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | e0b095375200 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | f9c74716680a | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | 5a49bfda0899 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | 6ed4c35dcf29 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 2b796f9a1980 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | a652df76e1ab | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 7bd8e78482fa | screen_failed | S2 -16 % S4 -27 % S6 -3 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 45b1a564129c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 1a3dfe19bdef | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | de04985a72d5 | screen_failed | S2 -16 % S4 -27 % S6 -3 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | f4c08b115b31 | screen_failed | S2 -5 % S4 -20 % S6 3 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | cd708c6140e8 | screen_failed | S2 -16 % S4 -27 % S6 -3 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | bb6f4775747b | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | 9bdba3c0cf69 | screen_failed | S2 -1 % S4 -15 % S6 5 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 2fb02a8923c6 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 1e85337bab6e | screen_failed | S2 -12 % S4 -27 % S6 -1 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 011774f2ec5e | screen_failed | S2 -9 % S4 -24 % S6 -0 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 69a411ac7c33 | screen_failed | S2 -13 % S4 -27 % S6 -2 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 28d9ab1b944b | screen_failed | S2 -12 % S4 -24 % S6 -2 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 4156112bbd34 | screen_failed | S2 -17 % S4 -25 % S6 -7 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 1d55a13d3a3f | screen_failed | S2 -15 % S4 -21 % S6 -6 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | c223a6e58309 | screen_failed | S2 -14 % S4 -28 % S6 -4 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | f69585ec07c0 | screen_failed |  | - | - | - | sim_failed |
| 18 | 2 | sa-053 | new_topology | f53779fa8995 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | b42c717a2a31 | screen_failed | S2 -16 % S4 -23 % S6 -51 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 81d5f24d57a5 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | e688ef9b7749 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | bef0b66ac5a2 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 5edb054824e0 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | 46d1ada7d147 | screen_failed | S2 -128586 % S4 -189097 % S6 -51039 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 1dcab8478a1c | screen_failed | S2 -29 % S4 -34 % S6 -13 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 228f1a449e70 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | dcf8bd288e52 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 3ea54948a870 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 2aeca2f14a5b | screen_failed | S2 -82952 % S4 -121992 % S6 -34661 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 404eada04a25 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 395a89a05573 | screen_failed | S2 -16 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | 770714d75529 | screen_failed | S2 -16 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 7a7be1f40446 | screen_failed | S2 -17 % S4 -26 % S6 -5 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 7c8cc6904d9f | screen_failed | S2 -16 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | cb930e081999 | screen_failed | S2 -16 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 8038f4142123 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 360bdfed13d5 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | ff77499c36d7 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | e5fd49572296 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | 3e032849a531 | screen_failed | S2 -16 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 3feba1918a84 | screen_failed | S2 -16 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | 31dae21ff96a | screen_failed | S2 -285114 % S4 -419275 % S6 -91014 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 596d523787b6 | screen_failed | S2 -17 % S4 -26 % S6 -6 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 9d20ddd99fc7 | screen_failed | S2 -8 % S4 -18 % S6 1 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | db5182d0ba56 | screen_failed | S2 -17 % S4 -27 % S6 -51 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | d9ba04f2e0ec | screen_failed | S2 -16 % S4 -25 % S6 -5 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 89e855f92026 | screen_failed | S2 -10 % S4 -19 % S6 -1 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | b0b2a33de445 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 0f6bf4f94984 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | e93b40a49375 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 73450a6dfc1d | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 19f6ad64ab1b | screen_failed |  | - | - | - | sim_failed |
| 30 | 1 | sa-088 | new_topology | 237afbaeebf0 | screen_failed | S2 -15 % S4 -24 % S6 -5 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 3be2ebb5c7b1 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | cf0eca2f5d5f | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 916387711a10 | screen_failed | S2 -15 % S4 -24 % S6 -5 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 9d4b723a4d93 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | fb12f4196575 | screen_failed | S2 -16 % S4 -24 % S6 -5 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 305dc460fd40 | screen_failed | S2 -15 % S4 -24 % S6 -5 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | 99f7286d2620 | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 514cec7b2bde | screen_failed | S2 -20 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 642702a8f4e2 | screen_failed | S2 -15 % S4 -24 % S6 -5 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | bc45da1f3686 | screen_failed | S2 -15 % S4 -24 % S6 -5 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 32841b80a7b6 | screen_failed | S2 -17 % S4 -26 % S6 -6 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 26d2118dfad2 | screen_failed | S2 -12 % S4 -22 % S6 -2 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 695352986454 | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | c2eccfc2c659 | screen_failed |  | - | - | - | sim_failed |
| 35 | 1 | sa-103 | new_topology | 6e7c8266ad7a | screen_failed | S2 -11 % S4 -22 % S6 -2 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 471998677821 | screen_failed | S2 -18 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | fd7adf50072b | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | d24b8017d6de | screen_failed | S2 -8 % S4 -19 % S6 -0 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 038bd7d041c3 | screen_failed | S2 -19 % S4 -29 % S6 -8 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 8af1f6920ba9 | screen_failed |  | - | - | - | sim_failed |
| 37 | 1 | sa-109 | new_topology | 8248e60e2753 | screen_failed | S2 -19 % S4 -27 % S6 -8 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 031fd061ec8b | screen_failed | S2 -8 % S4 -19 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | ae5f62833f59 | screen_failed | S2 -1 % S4 -11 % S6 0 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | f6d13f0d02cf | screen_failed | S2 -11 % S4 -24 % S6 -4 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 6d64a0db075e | screen_failed | S2 -1 % S4 -11 % S6 0 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 1f2c2be3490b | screen_failed | S2 -1 % S4 -11 % S6 0 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | d3015e2a31d2 | screen_failed | S2 -1 % S4 -11 % S6 0 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | c4ea294862d7 | screen_failed | S2 -1 % S4 -11 % S6 0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 3d7a26afe129 | screen_failed | S2 3 % S4 -7 % S6 3 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 1cf02cbe70cf | screen_failed | S2 -14 % S4 -22 % S6 -5 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | 77e05d7f3d73 | screen_failed | S2 -17 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 971d6a3bd1f2 | screen_failed | S2 26 % S4 21 % S6 18 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 7a86558229bd | screen_failed | S2 -19 % S4 -28 % S6 -7 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | 16fded9922a3 | screen_failed | S2 -7 % S4 -10 % S6 15 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 6eebb72de775 | screen_failed | S2 -16 % S4 -23 % S6 3 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 036ffd2410b4 | screen_failed | S2 26 % S4 21 % S6 18 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | eba5983440a2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | c4a5dd7d0665 | screen_failed | S2 18 % S4 9 % S6 10 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | d3c2e57b4dd1 | screen_failed | S2 26 % S4 21 % S6 20 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 4ac3be7d155e | screen_failed | S2 -5 % S4 -7 % S6 9 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | d772c69dd2d4 | screen_failed | S2 29 % S4 23 % S6 19 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 1fac4f96bea6 | screen_failed | S2 22 % S4 17 % S6 3 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | 6f7ba984eb0a | screen_failed | S2 -13 % S4 -21 % S6 2 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 72135ea96f8d | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | dfe77b6c2074 | screen_failed | S2 -21 % S4 -30 % S6 -8 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | ece479204d5a | screen_failed | S2 -33 % S4 -48 % S6 -14 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | ff9adc7d2d58 | screen_failed | S2 24 % S4 18 % S6 19 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | 39dbba9915a8 | screen_failed | S2 25 % S4 20 % S6 20 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | b6a521405d53 | screen_failed | S2 28 % S4 17 % S6 14 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | 822933f63ace | screen_failed | S2 -16 % S4 -23 % S6 3 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | 6112f9104e3f | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | ae73721163f1 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | 064b869e113c | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | e5be4b200755 | screen_failed | S2 -19 % S4 -28 % S6 -5 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | cecc103698a1 | screen_failed | S2 25 % S4 16 % S6 12 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 34ec89e47654 | screen_failed | S2 29 % S4 18 % S6 9 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | d0c59d6547b3 | screen_failed | S2 21 % S4 14 % S6 17 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | d9b4fb505b4d | screen_failed | S2 25 % S4 19 % S6 18 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 35ecda36c59a | screen_failed | S2 40 % S4 38 % S6 -6 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | 90d0e491ae25 | screen_failed | S2 32 % S4 28 % S6 17 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 144f732f807c | screen_failed | S2 -3 % S4 -4 % S6 13 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | d2efbd7ccc59 | screen_failed | S2 25 % S4 20 % S6 18 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | ab71d7b8a8dc | screen_failed | S2 0 % S4 -8 % S6 18 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | ac44de52ebd6 | screen_failed | S2 11 % S4 2 % S6 17 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 703783f468cb | screen_failed | S2 -19 % S4 -28 % S6 -8 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | c5a03d16b2be | screen_failed | S2 30 % S4 18 % S6 15 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 436c81f55a1d | screen_failed | S2 -18 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 2b9f949aff96 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 36b761e56199 | screen_failed | S2 17 % S4 9 % S6 15 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | 5c83c4b98544 | screen_failed | S2 32 % S4 29 % S6 21 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 6895ed85ccec | screen_failed | S2 25 % S4 20 % S6 18 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | d511c39afeaa | screen_failed | S2 32 % S4 29 % S6 22 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | 2a5336f844a9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 450ac2dc857d | screen_failed | S2 47 % S4 49 % S6 -4 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 9bc1e6bfcdd2 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | fa5d7c96c8ea | screen_failed | S2 -19 % S4 -27 % S6 -7 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | a87f84945b51 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 10480d05d8ae | screen_failed | S2 25 % S4 25 % S6 19 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | d8722a01bce5 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 2d9e0176937a | screen_failed | S2 32 % S4 29 % S6 22 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | e207f8efda4c | screen_failed | S2 24 % S4 19 % S6 17 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | 205c20c83c10 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | f80109301542 | screen_failed | S2 -367120 % S4 -539887 % S6 -117071 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | 7d4cdad07061 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | 8802bc1330e1 | screen_failed | S2 -14 % S4 -21 % S6 4 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | a182c127484c | screen_failed | S2 32 % S4 29 % S6 22 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | f5277c86fef0 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | e83d48c8d6a8 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | efdec9fe25b9 | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 9eba7f991d64 | screen_failed | S2 -16 % S4 -23 % S6 3 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 0096d272ea5f | screen_failed | S2 24 % S4 17 % S6 13 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | 14cd6960ecb5 | screen_failed | S2 17 % S4 10 % S6 21 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | 007518b8b533 | screen_failed | S2 21 % S4 14 % S6 15 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | b36a94dc199e | screen_failed | S2 -19 % S4 -28 % S6 -6 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | abf7985549c1 | screen_failed | S2 21 % S4 15 % S6 27 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 77c52e3cef66 | screen_failed | S2 28 % S4 25 % S6 20 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 2716427f6833 | screen_failed | S2 48 % S4 52 % S6 31 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | 5a189759bf9e | screen_failed | S2 32 % S4 29 % S6 21 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | c8046f6620e4 | screen_failed | S2 -19 % S4 -29 % S6 -6 % | - | - | - | underpower |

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
| S1 | 44 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 0 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 88 % |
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

**time_budget**: the wall-clock budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 3776 s |
| model calls | 63 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 2417 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 22280 s |
| simulation wall time | 3774 s |
| screening simulations | 2247 |
| screening wall time | 3594 s |
| value sizing wall time | 0 s |
| designs proposed / invalid / duplicate | 187 / 0 / 0 |
| structures / passed the screen | 187 / 0 |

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
