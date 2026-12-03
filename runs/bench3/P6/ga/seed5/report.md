# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/ga/seed5`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | ga-001 | new_topology | 34fcd91db293 | screen_failed | S2 -10 % S4 -45 % S6 -20 % | - | - | - | underpower |
| 1 | 2 | ga-002 | new_topology | cc237fbfb0aa | screen_failed |  | - | - | - | sim_failed |
| 1 | 3 | ga-003 | new_topology | 98d67c240a14 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 2 | 1 | ga-004 | new_topology | 2c54a66aa7a1 | screen_failed | S2 -458647 % S4 -2146857 % S6 -975844 % | - | - | - | underpower |
| 2 | 2 | ga-005 | new_topology | 78e2ca178685 | screen_failed | S2 -13 % S4 -58 % S6 -27 % | - | - | - | underpower |
| 2 | 3 | ga-006 | new_topology | 7148b414314b | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 3 | 1 | ga-007 | new_topology | 824325c3b451 | screen_failed | S2 -326857 % S4 -1529969 % S6 -715044 % | - | - | - | underpower |
| 3 | 2 | ga-008 | new_topology | 7d27ea8a639e | screen_failed | S2 -101213 % S4 -473763 % S6 -248712 % | - | - | - | underpower |
| 3 | 3 | ga-009 | new_topology | e85a777185e8 | screen_failed | S2 -386556 % S4 -1809334 % S6 -822466 % | - | - | - | underpower |
| 4 | 1 | ga-010 | new_topology | 5e40adcc20e7 | screen_failed | S2 -1128 % S4 -5279 % S6 -2401 % | - | - | - | underpower |
| 4 | 2 | ga-011 | new_topology | 40c719b638d7 | screen_failed | S2 -448334 % S4 -2098583 % S6 -953903 % | - | - | - | underpower |
| 4 | 3 | ga-012 | new_topology | b295e6407191 | screen_failed | S2 -990 % S4 -4631 % S6 -2147 % | - | - | - | underpower |
| 5 | 1 | ga-013 | new_topology | 6c3fe2695275 | screen_failed | S2 -138379 % S4 -647729 % S6 -294444 % | - | - | - | underpower |
| 5 | 2 | ga-014 | new_topology | 0167a5954e88 | screen_failed | S2 -10 % S4 -49 % S6 -50 % | - | - | - | underpower |
| 5 | 3 | ga-015 | new_topology | 296d05e330ca | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 6 | 1 | ga-016 | new_topology | 01aa434ca593 | screen_failed | S2 -537 % S4 -2513 % S6 -1165 % | - | - | - | underpower |
| 6 | 2 | ga-017 | new_topology | a0b80014277d | screen_failed | S2 -117112 % S4 -548186 % S6 -249176 % | - | - | - | underpower |
| 6 | 3 | ga-018 | new_topology | 8e56cf5f3d6b | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 7 | 1 | ga-019 | new_topology | acee4eed20df | screen_failed | S2 -3 % S4 -12 % S6 -5 % | - | - | - | underpower |
| 7 | 2 | ga-020 | new_topology | 0d6ba9117c3e | screen_failed | S2 -1 % S4 -5 % S6 -31 % | - | - | - | underpower |
| 7 | 3 | ga-021 | new_topology | d1ad76a080c5 | screen_failed | S2 -2 % S4 -11 % S6 -5 % | - | - | - | underpower |
| 8 | 1 | ga-022 | new_topology | 41621f1a32c0 | screen_failed | S2 -46 % S4 -216 % S6 -126 % | - | - | - | underpower |
| 8 | 2 | ga-023 | new_topology | f7ce9a961e21 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 8 | 3 | ga-024 | new_topology | 86e50fd74267 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 9 | 1 | ga-025 | new_topology | cc780d491d9e | screen_failed | S2 -0 % S4 -3 % S6 -29 % | - | - | - | underpower |
| 9 | 2 | ga-026 | new_topology | 3c542644df56 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | ga-027 | new_topology | a61b8ab6ad22 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 1 | ga-028 | new_topology | f715bae67025 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 10 | 2 | ga-029 | new_topology | d3718083aa93 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 10 | 3 | ga-030 | new_topology | d41cea8de6e4 | screen_failed | S2 -0 % S4 -1 % S6 -8 % | - | - | - | underpower |
| 11 | 1 | ga-031 | new_topology | dfe081f44b7f | screen_failed | S2 7 % S4 21 % S6 8 % | - | - | - | underpower |
| 11 | 2 | ga-032 | new_topology | 5862ffec1c86 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 11 | 3 | ga-033 | new_topology | 146916b85f3b | screen_failed | S2 -0 % S4 -0 % S6 -2 % | - | - | - | underpower |
| 12 | 1 | ga-034 | new_topology | b786734066c2 | screen_failed | S2 -223200 % S4 -1044766 % S6 -474894 % | - | - | - | underpower |
| 12 | 2 | ga-035 | new_topology | 40a0faa2fbd5 | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 12 | 3 | ga-036 | new_topology | affb6e2df0a8 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | ga-037 | new_topology | e10e2fe118ea | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 2 | ga-038 | new_topology | ed2579abb31c | screen_failed | S2 -2 % S4 -7 % S6 -4 % | - | - | - | underpower |
| 13 | 3 | ga-039 | new_topology | b9a8a88d9bb7 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 14 | 1 | ga-040 | new_topology | a1b6ad087cc4 | screen_failed | S2 6 % S4 19 % S6 13 % | - | - | - | underpower |
| 14 | 2 | ga-041 | new_topology | afa1e3b504e4 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 3 | ga-042 | new_topology | 595f334853c9 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 15 | 1 | ga-043 | new_topology | e637254c4df4 | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 15 | 2 | ga-044 | new_topology | 743b4ad194cf | screen_failed | S2 -102 % S4 -231 % S6 -207 % | - | - | - | underpower |
| 15 | 3 | ga-045 | new_topology | 5712d2df3162 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 16 | 1 | ga-046 | new_topology | f4087fae3ab2 | screen_failed | S2 -1 % S4 -5 % S6 -5 % | - | - | - | underpower |
| 16 | 2 | ga-047 | new_topology | f7bab2cd4583 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 16 | 3 | ga-048 | new_topology | b7421f824d48 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | ga-049 | new_topology | d53730615bf8 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 17 | 2 | ga-050 | new_topology | aa21e35555c7 | screen_failed | S2 8 % S4 26 % S6 13 % | - | - | - | underpower |
| 17 | 3 | ga-051 | new_topology | 8e4fcb74cd62 | screen_failed | S2 8 % S4 26 % S6 13 % | - | - | - | underpower |
| 18 | 1 | ga-052 | new_topology | ae0b4f1532fa | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 18 | 2 | ga-053 | new_topology | c08e3da5b62d | screen_failed | S2 -897 % S4 -4198 % S6 -1936 % | - | - | - | underpower |
| 18 | 3 | ga-054 | new_topology | d19157a8a1d7 | screen_failed | S2 -6 % S4 -34 % S6 -12 % | - | - | - | underpower |
| 19 | 1 | ga-055 | new_topology | 127abd7d11d1 | screen_failed | S2 6 % S4 15 % S6 12 % | - | - | - | underpower |
| 19 | 2 | ga-056 | new_topology | 9308a958d90e | screen_failed | S2 5 % S4 17 % S6 12 % | - | - | - | underpower |
| 19 | 3 | ga-057 | new_topology | 7d082108262b | screen_failed | S2 -2 % S4 -9 % S6 9 % | - | - | - | underpower |
| 20 | 1 | ga-058 | new_topology | 1dc4aedc6ff8 | screen_failed | S2 5 % S4 10 % S6 15 % | - | - | - | underpower |
| 20 | 2 | ga-059 | new_topology | da634a616abb | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 20 | 3 | ga-060 | new_topology | bf16607411d4 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 21 | 1 | ga-061 | new_topology | bb2fff927578 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 21 | 2 | ga-062 | new_topology | c5b120f83731 | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 21 | 3 | ga-063 | new_topology | cb5654299a05 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 22 | 1 | ga-064 | new_topology | e6fc9ede08f0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 2 | ga-065 | new_topology | ff6fd5081a44 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 22 | 3 | ga-066 | new_topology | 802585383f5f | screen_failed | S2 8 % S4 24 % S6 15 % | - | - | - | underpower |
| 23 | 1 | ga-067 | new_topology | 252885dcbd35 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 23 | 2 | ga-068 | new_topology | b56be187090c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 23 | 3 | ga-069 | new_topology | d3dd261548c8 | screen_failed | S2 8 % S4 26 % S6 16 % | - | - | - | underpower |
| 24 | 1 | ga-070 | new_topology | 5bd4a639d717 | screen_failed | S2 7 % S4 21 % S6 14 % | - | - | - | underpower |
| 24 | 2 | ga-071 | new_topology | 665d3ed768f2 | screen_failed | S2 6 % S4 15 % S6 11 % | - | - | - | underpower |
| 24 | 3 | ga-072 | new_topology | 8c9334cee4dd | screen_failed | S2 7 % S4 21 % S6 14 % | - | - | - | underpower |
| 25 | 1 | ga-073 | new_topology | 05c2dc702545 | screen_failed | S2 -2 % S4 -5 % S6 -3 % | - | - | - | underpower |
| 25 | 2 | ga-074 | new_topology | 006ca8564cc7 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 25 | 3 | ga-075 | new_topology | a1213f27cf00 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 26 | 1 | ga-076 | new_topology | ac74a8f7009f | screen_failed | S2 6 % S4 22 % S6 7 % | - | - | - | underpower |
| 26 | 2 | ga-077 | new_topology | bf1a4a8cf0c9 | screen_failed | S2 4 % S4 13 % S6 7 % | - | - | - | underpower |
| 26 | 3 | ga-078 | new_topology | 01823c521868 | screen_failed | S2 8 % S4 24 % S6 17 % | - | - | - | underpower |
| 27 | 1 | ga-079 | new_topology | 2eca19539d77 | screen_failed | S2 -224147 % S4 -1049196 % S6 -504390 % | - | - | - | underpower |
| 27 | 2 | ga-080 | new_topology | f96dbc6e89a0 | screen_failed | S2 8 % S4 26 % S6 16 % | - | - | - | underpower |
| 27 | 3 | ga-081 | new_topology | d4fe6d1b8a2c | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 28 | 1 | ga-082 | new_topology | 0d8c9c739487 | screen_failed | S2 -4135 % S4 -19358 % S6 -8831 % | - | - | - | underpower |
| 28 | 2 | ga-083 | new_topology | 1223edbc7c84 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 28 | 3 | ga-084 | new_topology | fc15049d796f | screen_failed | S2 7 % S4 21 % S6 14 % | - | - | - | underpower |
| 29 | 1 | ga-085 | new_topology | c998297f40aa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 29 | 2 | ga-086 | new_topology | 9fafb7f2fdf3 | screen_failed | S2 -1 % S4 -5 % S6 -30 % | - | - | - | underpower |
| 29 | 3 | ga-087 | new_topology | 97d78ef30b7f | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 30 | 1 | ga-088 | new_topology | 19a431f79530 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 30 | 2 | ga-089 | new_topology | acf9c1e36b55 | screen_failed | S2 5 % S4 12 % S6 11 % | - | - | - | underpower |
| 30 | 3 | ga-090 | new_topology | 58376eccf410 | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 31 | 1 | ga-091 | new_topology | 79244c1dab2e | screen_failed | S2 8 % S4 25 % S6 15 % | - | - | - | underpower |
| 31 | 2 | ga-092 | new_topology | c83460beab17 | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 31 | 3 | ga-093 | new_topology | f4d986d815c0 | screen_failed | S2 -778 % S4 -3641 % S6 -1655 % | - | - | - | underpower |
| 32 | 1 | ga-094 | new_topology | 67e019b2bb43 | screen_failed | S2 -1066 % S4 -4985 % S6 -2356 % | - | - | - | underpower |
| 32 | 2 | ga-095 | new_topology | c3922ae2db98 | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |
| 32 | 3 | ga-096 | new_topology | adb053f8539b | screen_failed | S2 6 % S4 14 % S6 11 % | - | - | - | underpower |
| 33 | 1 | ga-097 | new_topology | b76fc36d1c2e | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 33 | 2 | ga-098 | new_topology | 17e66526389b | screen_failed | S2 -30 % S4 -139 % S6 -63 % | - | - | - | underpower |
| 33 | 3 | ga-099 | new_topology | 9a52f828d277 | screen_failed | S2 7 % S4 19 % S6 -14 % | - | - | - | underpower |
| 34 | 1 | ga-100 | new_topology | 912c61e3690b | screen_failed | S2 -574 % S4 -2683 % S6 -1269 % | - | - | - | underpower |
| 34 | 2 | ga-101 | new_topology | 0d734635f6b8 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 34 | 3 | ga-102 | new_topology | c9be026bc01d | screen_failed | S2 8 % S4 26 % S6 13 % | - | - | - | underpower |
| 35 | 1 | ga-103 | new_topology | b04a4385f43c | screen_failed | S2 8 % S4 26 % S6 12 % | - | - | - | underpower |
| 35 | 2 | ga-104 | new_topology | 0c984664dfb2 | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 35 | 3 | ga-105 | new_topology | dee26396a318 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 36 | 1 | ga-106 | new_topology | ca02968cfb57 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 36 | 2 | ga-107 | new_topology | 15ec19909650 | screen_failed | S2 8 % S4 26 % S6 18 % | - | - | - | underpower |
| 36 | 3 | ga-108 | new_topology | eb7fa50b7f7e | screen_failed | S2 0 % S4 1 % S6 5 % | - | - | - | underpower |
| 37 | 1 | ga-109 | new_topology | 8477efdb854c | evaluated | S2 202 % S4 485 % S6 441 % | c0001 | 0/6 | -10.70 | underpower / ripple |
| 37 | 2 | ga-110 | new_topology | a5c8b1826899 | screen_failed | S2 -6 % S4 -36 % S6 -3 % | - | - | - | underpower |
| 37 | 3 | ga-111 | new_topology | a7df3ed74b60 | screen_failed | S2 5 % S4 15 % S6 10 % | - | - | - | underpower |
| 38 | 1 | ga-112 | new_topology | cae06ef4cf93 | screen_failed | S2 0 % S4 2 % S6 9 % | - | - | - | underpower |
| 38 | 2 | ga-113 | new_topology | 418a5947461f | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 38 | 3 | ga-114 | new_topology | 38b36a303780 | screen_failed | S2 -1002 % S4 -4689 % S6 -2131 % | - | - | - | underpower |
| 39 | 1 | ga-115 | new_topology | c554c38119a1 | screen_failed | S2 1 % S4 6 % S6 1 % | - | - | - | underpower |
| 39 | 2 | ga-116 | new_topology | 2e5402260269 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 39 | 3 | ga-117 | new_topology | 94324dfd1c8d | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 40 | 1 | ga-118 | new_topology | 11f0e7a14f62 | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 40 | 2 | ga-119 | new_topology | 4cc3b81f6b41 | screen_failed | S2 1 % S4 7 % S6 2 % | - | - | - | underpower |
| 40 | 3 | ga-120 | new_topology | dffda258b961 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 41 | 1 | ga-121 | new_topology | 0796c0ce9faa | screen_failed | S2 1 % S4 6 % S6 2 % | - | - | - | underpower |
| 41 | 2 | ga-122 | new_topology | 623bd6ae955f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 41 | 3 | ga-123 | new_topology | 17221af083d5 | screen_failed | S2 6 % S4 15 % S6 13 % | - | - | - | underpower |
| 42 | 1 | ga-124 | new_topology | 4e7a8a274d9e | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 42 | 2 | ga-125 | new_topology | 7538e162d2df | screen_failed | S2 -605 % S4 -2824 % S6 -1326 % | - | - | - | underpower |
| 42 | 3 | ga-126 | new_topology | 3762416c45a0 | screen_failed | S2 6 % S4 18 % S6 13 % | - | - | - | underpower |
| 43 | 1 | ga-127 | new_topology | 0c7ff561d40a | screen_failed | S2 -380429 % S4 -1780733 % S6 -809423 % | - | - | - | underpower |
| 43 | 2 | ga-128 | new_topology | 28b3c1eea098 | screen_failed | S2 8 % S4 25 % S6 16 % | - | - | - | underpower |
| 43 | 3 | ga-129 | new_topology | 6c2fe9160ce7 | screen_failed | S2 7 % S4 19 % S6 16 % | - | - | - | underpower |
| 44 | 1 | ga-130 | new_topology | 7b6cd6c56326 | screen_failed | S2 8 % S4 26 % S6 17 % | - | - | - | underpower |
| 44 | 2 | ga-131 | new_topology | 8ae63f6345d4 | screen_failed | S2 -2407 % S4 -11266 % S6 -5121 % | - | - | - | underpower |
| 44 | 3 | ga-132 | new_topology | 142351a1c032 | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 45 | 1 | ga-133 | new_topology | 644ab2aabcf4 | screen_failed | S2 -1147 % S4 -5361 % S6 -2563 % | - | - | - | underpower |
| 45 | 2 | ga-134 | new_topology | 207b61b65687 | screen_failed | S2 8 % S4 25 % S6 16 % | - | - | - | underpower |
| 45 | 3 | ga-135 | new_topology | 837ad57ff258 | evaluated | S2 171 % S4 376 % S6 378 % | c0050 | 0/6 | -10.19 | underpower / ripple |
| 46 | 1 | ga-136 | new_topology | 1138e19b5231 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 46 | 2 | ga-137 | new_topology | cb1ba4909c6b | screen_failed | S2 -423812 % S4 -1983800 % S6 -901727 % | - | - | - | underpower |
| 46 | 3 | ga-138 | new_topology | 762a87110bf1 | evaluated | S2 157 % S4 201 % S6 265 % | c0059 | 0/6 | 7.00 | pinned |
| 47 | 1 | ga-139 | new_topology | 0e72623d601d | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 47 | 2 | ga-140 | new_topology | 038ab52dea41 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 47 | 3 | ga-141 | new_topology | ae5c53927cb5 | screen_failed | S2 7 % S4 22 % S6 -12 % | - | - | - | underpower |
| 48 | 1 | ga-142 | new_topology | 7b09110f4cac | screen_failed | S2 0 % S4 0 % S6 -1 % | - | - | - | underpower |
| 48 | 2 | ga-143 | new_topology | a43fdbbe363e | evaluated | S2 51 % S4 130 % S6 123 % | c0076 | 0/6 | 5.53 | pinned / underpower |
| 48 | 3 | ga-144 | new_topology | a66496aebeb7 | screen_failed | S2 8 % S4 26 % S6 16 % | - | - | - | underpower |
| 49 | 1 | ga-145 | new_topology | 4c1d65df0bbe | screen_failed | S2 -678 % S4 -3625 % S6 -1430 % | - | - | - | underpower |
| 49 | 2 | ga-146 | new_topology | d8618b2b52b3 | screen_failed | S2 8 % S4 25 % S6 17 % | - | - | - | underpower |
| 49 | 3 | ga-147 | new_topology | 780d01928781 | screen_failed | S2 -2 % S4 -9 % S6 -4 % | - | - | - | underpower |
| 50 | 1 | ga-148 | new_topology | 369d20807849 | evaluated | S2 153 % S4 420 % S6 352 % | c0093 | 0/6 | 7.02 | pinned |
| 50 | 2 | ga-149 | new_topology | d643bc7328c0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 50 | 3 | ga-150 | new_topology | c8dcc83b676d | evaluated | S2 292 % S4 834 % S6 611 % | c0094 | 0/6 | 7.23 | underpower / ripple |
| 51 | 1 | ga-151 | new_topology | 8cb37c886817 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | ga-152 | new_topology | 79027705b29b | evaluated | S2 252 % S4 724 % S6 506 % | c0103 | 0/6 | -3.96 | underpower / overvoltage / ripple |
| 51 | 3 | ga-153 | new_topology | 84896cb5d119 | screen_failed | S2 -1 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 52 | 1 | ga-154 | new_topology | fe8729347e08 | screen_failed | S2 5 % S4 25 % S6 12 % | - | - | - | underpower |
| 52 | 2 | ga-155 | new_topology | 40762b1b7f45 | evaluated | S2 281 % S4 775 % S6 585 % | c0112 | 0/6 | -8.34 | sim_failed / underpower / ripple |
| 52 | 3 | ga-156 | new_topology | 93fa6faccc64 | evaluated | S2 237 % S4 632 % S6 498 % | c0113 | 0/6 | -11.48 | underpower / ripple |
| 53 | 1 | ga-157 | new_topology | 76a953e36c58 | screen_failed | S2 -7048 % S4 -32990 % S6 -14995 % | - | - | - | underpower |
| 53 | 2 | ga-158 | new_topology | 20f2c7f94048 | evaluated | S2 262 % S4 727 % S6 557 % | c0122 | 0/6 | 5.49 | underpower / ripple |
| 53 | 3 | ga-159 | new_topology | fc1a22264865 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 1 | ga-160 | new_topology | 30662b03341d | evaluated | S2 254 % S4 758 % S6 571 % | c0131 | 0/6 | 7.06 | pinned |
| 54 | 2 | ga-161 | new_topology | cb013b7d7178 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 54 | 3 | ga-162 | new_topology | 8b326b64fae9 | screen_failed | S2 -420 % S4 -1876 % S6 -944 % | - | - | - | underpower |
| 55 | 1 | ga-163 | new_topology | 88a2080dc0ff | evaluated | S2 275 % S4 767 % S6 587 % | c0140 | 0/6 | 6.88 | underpower / ripple |
| 55 | 2 | ga-164 | new_topology | eb50a7c55303 | evaluated | S2 303 % S4 931 % S6 657 % | c0141 | 0/6 | 7.24 | pinned |
| 55 | 3 | ga-165 | new_topology | b30425500c9a | screen_failed | S2 -1 % S4 -8 % S6 -3 % | - | - | - | underpower |
| 56 | 1 | ga-166 | new_topology | 13dcc63089bf | screen_failed | S2 -2 % S4 -10 % S6 -1 % | - | - | - | underpower |
| 56 | 2 | ga-167 | new_topology | e49e7786af2b | evaluated | S2 81 % S4 291 % S6 182 % | c0150 | 0/6 | 6.87 | pinned / underpower |
| 56 | 3 | ga-168 | new_topology | afa2cbe1eeee | evaluated | S2 160 % S4 492 % S6 353 % | c0151 | 0/6 | 6.93 | pinned |
| 57 | 1 | ga-169 | new_topology | 2ab3b9a72593 | evaluated | S2 217 % S4 823 % S6 506 % | c0160 | 0/6 | 7.26 | pinned |
| 57 | 2 | ga-170 | new_topology | c0668ac14a9f | evaluated | S2 126 % S4 402 % S6 265 % | c0161 | 0/6 | 6.99 | pinned |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | ga-109 | 48 | -10.70 | 6.53 | c0034 | 0/6 |
| c0050 | ga-135 | 48 | -10.19 | 6.93 | c0090 | 0/6 |
| c0094 | ga-150 | 48 | 7.23 | 7.64 | c0125 | 0/6 |

162 designs evaluated on the search conditions, 17 distinct structures (excluding the reference).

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
| wall time | 2913 s |
| model calls | 57 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3179 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19405 s |
| simulation wall time | 2911 s |
| screening simulations | 2043 |
| screening wall time | 1509 s |
| value sizing wall time | 952 s |
| designs proposed / invalid / duplicate | 170 / 0 / 0 |
| structures / passed the screen | 170 / 17 |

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
