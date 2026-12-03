# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P5/sa/seed2`. Stop reason: **sim_budget**. Selected design: **c0000** (FBR reference (4x Schottky, 2.2 uF)).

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
| 1 | 1 | sa-001 | new_topology | c1aafdc591d1 | screen_failed | S2 -80052 % S4 -533683 % S6 -181470 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | 547a697fdb7a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | f47a1f8a3dee | screen_failed | S2 -71141 % S4 -474268 % S6 -164033 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | b52ca5d47734 | screen_failed | S2 -4 % S4 -28 % S6 -9 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0748e9051e39 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | f9841f2d0f32 | screen_failed | S2 -4732 % S4 -31562 % S6 -10852 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 8022dc6a7fba | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | 7b54f11d859b | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | 51c89fce891d | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 6fa57da7ad26 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | 447be04f41d9 | screen_failed | S2 -142 % S4 -949 % S6 -313 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | ee4517e5fc9e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | 9ec3c1e1c3ba | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | 64245ff3ce53 | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 657a070d9321 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 3338810887d4 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | 32bfc38bf308 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | 91a6012f64b6 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 59599ffc9a8f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | 624510967dd4 | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | eef197777e9c | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | 176ddfe1c79f | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | 0545500cc296 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | d37d345a0e93 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | ec41ec5af395 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | f77f1f3e2cd4 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | c7adec4c1276 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 5e866fe1fd7f | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | f941a7684695 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | f13815b3cc5c | screen_failed | S2 1 % S4 4 % S6 3 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | 8832ce26b566 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | e265c0fb50c2 | screen_failed | S2 0 % S4 2 % S6 1 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | ffd2ed64396d | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 99b807d6a0b3 | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 4e14f91c441a | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | 62300b8b0d0f | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 04e63a4540d7 | screen_failed | S2 5 % S4 11 % S6 8 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | 3ca084ffc217 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 511c803d47fc | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | 55aafe3e6e77 | screen_failed | S2 4 % S4 10 % S6 7 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | 8070b5d2696c | screen_failed | S2 -1 % S4 -6 % S6 -2 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | e7cbee476284 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | e94958e5cca8 | screen_failed | S2 4 % S4 10 % S6 8 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | e4486c78ee99 | screen_failed | S2 -0 % S4 -3 % S6 -2 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | e67ac32c8e5d | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 432770125b72 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 7630a4fac56b | screen_failed | S2 2 % S4 5 % S6 5 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 9d3ee89f2f6a | screen_failed | S2 3 % S4 7 % S6 6 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 4b6820a6bda7 | screen_failed | S2 -1 % S4 -7 % S6 -2 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | d3bbad6f627e | screen_failed | S2 1 % S4 3 % S6 3 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | 676ae26a4daf | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | 55b1b2a03ae9 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | b7708a59a979 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 9b5ef07381eb | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | 0cb9a9453fab | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 3cfd225bf882 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 532e9b8c084b | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 183ef0dfbde6 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | a1b0c6c92c19 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | 607087af15ba | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | 87631c7356e0 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 1daf04ef7996 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | 6199f74fa350 | screen_failed | S2 1 % S4 5 % S6 3 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | a3475b57913f | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | b7e44b5592b4 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 73ff7a2d6fd2 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | c473612cab0d | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | d03f80633ca0 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | 2cdcfcba860b | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | a846e2d055e3 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | 144631741069 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | 708dc7270fac | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | b3d635d56e25 | screen_failed | S2 3 % S4 12 % S6 6 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | 784e2d259de2 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | ff4db7877ac1 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | 0be21ad81397 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | ed7db8a3b277 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | 94412ba985d6 | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | 4ef10be02965 | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | befbc696bb92 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | 5ebf055a1f87 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 5ded51be4464 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 2c9895bfc1c3 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 9101db9add27 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | a7a37fb91238 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | ea61b35ad762 | screen_failed | S2 4 % S4 12 % S6 6 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | c25fc31a0773 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 9adbb3125f53 | screen_failed | S2 -3 % S4 -23 % S6 -7 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 66412c0b930f | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | 7d791ac3aea3 | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | 7b86a9b82147 | screen_failed | S2 2 % S4 6 % S6 4 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 04ca0b2e799c | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | 9d936b30c9a5 | screen_failed | S2 1 % S4 -0 % S6 0 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 60a39dc63703 | screen_failed | S2 2 % S4 5 % S6 4 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | df2703a992e3 | screen_failed | S2 2 % S4 8 % S6 3 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 9c402ab2eaa6 | screen_failed | S2 2 % S4 9 % S6 2 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | 12591955e669 | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | ff8211d9ccd5 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | f4f6f0e1b35d | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | 1e91708bd4a6 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | dee2ad5101be | screen_failed | S2 3 % S4 9 % S6 4 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 8016fedf1f94 | screen_failed | S2 1 % S4 0 % S6 -0 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 56a25c7c88e8 | screen_failed | S2 2 % S4 6 % S6 2 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | 7af218863a44 | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | 17bc761513e7 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 77da506a5671 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | 45faa79d8b7e | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 36 | 3 | sa-108 | new_topology | 0ff5c5ed0e33 | screen_failed | S2 3 % S4 10 % S6 4 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 75771484477e | screen_failed | S2 3 % S4 13 % S6 6 % | - | - | - | underpower |
| 37 | 2 | sa-110 | new_topology | 9602ba06867b | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 370fca504689 | screen_failed | S2 3 % S4 12 % S6 5 % | - | - | - | underpower |
| 38 | 1 | sa-112 | new_topology | 27fe4235d06e | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | 01d9a26cd454 | screen_failed | S2 2 % S4 7 % S6 2 % | - | - | - | underpower |
| 38 | 3 | sa-114 | new_topology | 67ac7e79ca09 | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | 2971d28b6def | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 39 | 2 | sa-116 | new_topology | a123e543c9f3 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | 13cce57f5a7a | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 40 | 1 | sa-118 | new_topology | 46a8d276107e | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 40 | 2 | sa-119 | new_topology | d3090df06025 | screen_failed | S2 -0 % S4 -3 % S6 -1 % | - | - | - | underpower |
| 40 | 3 | sa-120 | new_topology | 12b186e3cead | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 2e8a5095f065 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 41 | 2 | sa-122 | new_topology | e6ae257f30da | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 41 | 3 | sa-123 | new_topology | 526d547cc36f | screen_failed | S2 3 % S4 9 % S6 4 % | - | - | - | underpower |
| 42 | 1 | sa-124 | new_topology | 836bd1079f78 | screen_failed | S2 1 % S4 7 % S6 2 % | - | - | - | underpower |
| 42 | 2 | sa-125 | new_topology | 9ad59c3a5560 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 42 | 3 | sa-126 | new_topology | 6a6f39288bbd | screen_failed | S2 2 % S4 8 % S6 4 % | - | - | - | underpower |
| 43 | 1 | sa-127 | new_topology | e2e487707ae6 | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 43 | 2 | sa-128 | new_topology | 3e609808aeb3 | screen_failed | S2 4 % S4 12 % S6 6 % | - | - | - | underpower |
| 43 | 3 | sa-129 | new_topology | 856aabe213ea | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 44 | 1 | sa-130 | new_topology | 3bb196ccccde | screen_failed | S2 2 % S4 7 % S6 4 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | bfa5258aa8b3 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 44 | 3 | sa-132 | new_topology | 475886e9edc8 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 6c6a1d6954b2 | screen_failed | S2 -51107 % S4 -340719 % S6 -112436 % | - | - | - | underpower |
| 45 | 2 | sa-134 | new_topology | 9943d760aac4 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 45 | 3 | sa-135 | new_topology | 833b8bd0311f | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 46 | 1 | sa-136 | new_topology | b8178b594d38 | screen_failed | S2 -0 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 46 | 2 | sa-137 | new_topology | 4c33f0a0a4b0 | screen_failed | S2 4 % S4 12 % S6 6 % | - | - | - | underpower |
| 46 | 3 | sa-138 | new_topology | b80eb71e7ee1 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 47 | 1 | sa-139 | new_topology | e80450273b89 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 47 | 2 | sa-140 | new_topology | 6639c265d22e | screen_failed | S2 0 % S4 0 % S6 -0 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | aeb2391c6b25 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 48 | 1 | sa-142 | new_topology | 0b2b4e4a1029 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | 14e98e2316f2 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 0b73d2e1e7e1 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 49 | 1 | sa-145 | new_topology | 87ac68cb8f8b | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 49 | 2 | sa-146 | new_topology | 6056f2d37937 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | e209e5edd7a1 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 50 | 1 | sa-148 | new_topology | e6fdace6ddcb | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 50 | 2 | sa-149 | new_topology | 4578cdc21c6c | screen_failed | S2 -1607 % S4 -10721 % S6 -3537 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 944ad808cd95 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 51 | 1 | sa-151 | new_topology | 20d06c219a52 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 51 | 2 | sa-152 | new_topology | 59bccc3ae74d | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 0358204bfef9 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 52 | 1 | sa-154 | new_topology | c432d88df3fe | screen_failed | S2 0 % S4 1 % S6 1 % | - | - | - | underpower |
| 52 | 2 | sa-155 | new_topology | 5701140b9f96 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 52 | 3 | sa-156 | new_topology | 8bcd6c427c26 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 53 | 1 | sa-157 | new_topology | 5ba24928c8c1 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 53 | 2 | sa-158 | new_topology | ff941b20da95 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 53 | 3 | sa-159 | new_topology | 0ad684b975f3 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 54 | 1 | sa-160 | new_topology | 544d77953eb4 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 54 | 2 | sa-161 | new_topology | dcbc3281fae9 | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 54 | 3 | sa-162 | new_topology | 3bf3fe4b5b7c | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 55 | 1 | sa-163 | new_topology | 42262dbeaf23 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 55 | 2 | sa-164 | new_topology | 5d981fd81f13 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 55 | 3 | sa-165 | new_topology | 59940372ee1c | screen_failed | S2 2 % S4 7 % S6 1 % | - | - | - | underpower |
| 56 | 1 | sa-166 | new_topology | 4a73bbb95240 | screen_failed | S2 3 % S4 8 % S6 4 % | - | - | - | underpower |
| 56 | 2 | sa-167 | new_topology | 4c3850b81f04 | screen_failed | S2 2 % S4 6 % S6 3 % | - | - | - | underpower |
| 56 | 3 | sa-168 | new_topology | 6ad70c93eeee | screen_failed | S2 2 % S4 7 % S6 3 % | - | - | - | underpower |
| 57 | 1 | sa-169 | new_topology | 37dc6073df81 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 57 | 2 | sa-170 | new_topology | e9679ef12c9e | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 57 | 3 | sa-171 | new_topology | 4d9157aadfd8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 58 | 1 | sa-172 | new_topology | b73c03eed88d | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 58 | 2 | sa-173 | new_topology | fc58c65ff897 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 58 | 3 | sa-174 | new_topology | 3515291661f9 | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 59 | 1 | sa-175 | new_topology | 752878385f44 | screen_failed | S2 1 % S4 1 % S6 -0 % | - | - | - | underpower |
| 59 | 2 | sa-176 | new_topology | 8b37d4afcacf | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 59 | 3 | sa-177 | new_topology | 64a9249e7f73 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 60 | 1 | sa-178 | new_topology | 9424ff90789c | screen_failed | S2 2 % S4 5 % S6 2 % | - | - | - | underpower |
| 60 | 2 | sa-179 | new_topology | 00a132fb8e1e | screen_failed | S2 1 % S4 5 % S6 1 % | - | - | - | underpower |
| 60 | 3 | sa-180 | new_topology | a1a10ca01468 | screen_failed | S2 1 % S4 2 % S6 2 % | - | - | - | underpower |
| 61 | 1 | sa-181 | new_topology | f83fc005d8b3 | screen_failed | S2 1 % S4 3 % S6 1 % | - | - | - | underpower |
| 61 | 2 | sa-182 | new_topology | 1da5ef756b5b | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 61 | 3 | sa-183 | new_topology | 949711cac9f4 | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 62 | 1 | sa-184 | new_topology | 9a308e962b7b | screen_failed | S2 4 % S4 14 % S6 5 % | - | - | - | underpower |
| 62 | 2 | sa-185 | new_topology | 6f29ecd7b67f | screen_failed | S2 3 % S4 11 % S6 5 % | - | - | - | underpower |
| 62 | 3 | sa-186 | new_topology | c959aa3468bf | screen_failed | S2 4 % S4 17 % S6 7 % | - | - | - | underpower |
| 63 | 1 | sa-187 | new_topology | a526aa8b6fae | screen_failed | S2 4 % S4 16 % S6 7 % | - | - | - | underpower |
| 63 | 2 | sa-188 | new_topology | 30bf430fee3d | screen_failed | S2 0 % S4 6 % S6 5 % | - | - | - | underpower |
| 63 | 3 | sa-189 | new_topology | c6e228f80064 | screen_failed | S2 3 % S4 16 % S6 6 % | - | - | - | underpower |
| 64 | 1 | sa-190 | new_topology | ba876a50a589 | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 64 | 2 | sa-191 | new_topology | b6b52ab43814 | screen_failed | S2 1 % S4 3 % S6 2 % | - | - | - | underpower |
| 64 | 3 | sa-192 | new_topology | 9641ed2cee0e | screen_failed | S2 4 % S4 14 % S6 6 % | - | - | - | underpower |
| 65 | 1 | sa-193 | new_topology | ba71cdb5d49b | screen_failed | S2 4 % S4 16 % S6 7 % | - | - | - | underpower |
| 65 | 2 | sa-194 | new_topology | f71b55e18bf3 | screen_failed | S2 -0 % S4 -1 % S6 -2 % | - | - | - | underpower |
| 65 | 3 | sa-195 | new_topology | 9f88ae76d187 | screen_failed | S2 4 % S4 17 % S6 6 % | - | - | - | underpower |
| 66 | 1 | sa-196 | new_topology | 446b5a944891 | screen_failed | S2 4 % S4 17 % S6 6 % | - | - | - | underpower |
| 66 | 2 | sa-197 | new_topology | 60499008bbcb | screen_failed | S2 4 % S4 14 % S6 2 % | - | - | - | underpower |
| 66 | 3 | sa-198 | new_topology | cd6b062f130c | screen_failed | S2 4 % S4 17 % S6 6 % | - | - | - | underpower |
| 67 | 1 | sa-199 | new_topology | 74282b0a0d2a | screen_failed | S2 4 % S4 16 % S6 5 % | - | - | - | underpower |
| 67 | 2 | sa-200 | new_topology | fe8c9764299f | screen_failed | S2 4 % S4 14 % S6 5 % | - | - | - | underpower |
| 67 | 3 | sa-201 | new_topology | 948a89f4636f | screen_failed | S2 3 % S4 12 % S6 4 % | - | - | - | underpower |
| 68 | 1 | sa-202 | new_topology | ff336320429a | screen_failed | S2 4 % S4 15 % S6 5 % | - | - | - | underpower |
| 68 | 2 | sa-203 | new_topology | d2014f58d77c | screen_failed | S2 3 % S4 15 % S6 4 % | - | - | - | underpower |
| 68 | 3 | sa-204 | new_topology | 2b9f9084e368 | screen_failed | S2 2 % S4 8 % S6 2 % | - | - | - | underpower |
| 69 | 1 | sa-205 | new_topology | 1a53aff97b49 | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 69 | 2 | sa-206 | new_topology | 9a09938187ed | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 69 | 3 | sa-207 | new_topology | 48630900ec43 | screen_failed | S2 1 % S4 6 % S6 2 % | - | - | - | underpower |
| 70 | 1 | sa-208 | new_topology | efe84e244c93 | screen_failed | S2 4 % S4 14 % S6 5 % | - | - | - | underpower |
| 70 | 2 | sa-209 | new_topology | 6cb6d463c62d | screen_failed | S2 4 % S4 16 % S6 6 % | - | - | - | underpower |
| 70 | 3 | sa-210 | new_topology | a39db8186021 | screen_failed | S2 1 % S4 6 % S6 1 % | - | - | - | underpower |
| 71 | 1 | sa-211 | new_topology | 491e45fb73e0 | screen_failed | S2 -1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 71 | 2 | sa-212 | new_topology | 9e762dbd7d7e | screen_failed | S2 4 % S4 16 % S6 6 % | - | - | - | underpower |
| 71 | 3 | sa-213 | new_topology | 92b955c551c5 | screen_failed | S2 4 % S4 16 % S6 6 % | - | - | - | underpower |
| 72 | 1 | sa-214 | new_topology | 87ed6a8f9495 | screen_failed | S2 4 % S4 16 % S6 5 % | - | - | - | underpower |
| 72 | 2 | sa-215 | new_topology | 4578529941ed | screen_failed | S2 3 % S4 11 % S6 5 % | - | - | - | underpower |
| 72 | 3 | sa-216 | new_topology | 1c8ccc417be7 | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 73 | 1 | sa-217 | new_topology | 7f5f39bc8448 | screen_failed | S2 3 % S4 13 % S6 5 % | - | - | - | underpower |
| 73 | 2 | sa-218 | new_topology | 78e8eb7559f9 | screen_failed | S2 4 % S4 16 % S6 2 % | - | - | - | underpower |
| 73 | 3 | sa-219 | new_topology | fefc96eb4ac3 | screen_failed | S2 3 % S4 11 % S6 4 % | - | - | - | underpower |
| 74 | 1 | sa-220 | new_topology | 6e8509b95fc2 | screen_failed | S2 4 % S4 16 % S6 7 % | - | - | - | underpower |
| 74 | 2 | sa-221 | new_topology | 31d1ca7967a7 | screen_failed | S2 4 % S4 14 % S6 6 % | - | - | - | underpower |
| 74 | 3 | sa-222 | new_topology | e65c889c6e80 | screen_failed | S2 3 % S4 12 % S6 5 % | - | - | - | underpower |
| 75 | 1 | sa-223 | new_topology | 93c8ea2be031 | screen_failed | S2 4 % S4 17 % S6 7 % | - | - | - | underpower |
| 75 | 2 | sa-224 | new_topology | 767b0d415847 | screen_failed | S2 4 % S4 16 % S6 7 % | - | - | - | underpower |
| 75 | 3 | sa-225 | new_topology | f3c9ea262a83 | screen_failed | S2 -1 % S4 -3 % S6 0 % | - | - | - | underpower |
| 76 | 1 | sa-226 | new_topology | 5bac88872738 | screen_failed | S2 -0 % S4 -0 % S6 0 % | - | - | - | underpower |
| 76 | 2 | sa-227 | new_topology | ab05e0059f62 | screen_failed | S2 3 % S4 10 % S6 4 % | - | - | - | underpower |
| 76 | 3 | sa-228 | new_topology | 4543292d54a0 | screen_failed | S2 4 % S4 17 % S6 6 % | - | - | - | underpower |
| 77 | 1 | sa-229 | new_topology | 970963b31478 | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 77 | 2 | sa-230 | new_topology | 94558c2093af | screen_failed | S2 4 % S4 17 % S6 6 % | - | - | - | underpower |
| 77 | 3 | sa-231 | new_topology | 6c31e99b866d | screen_failed | S2 4 % S4 14 % S6 6 % | - | - | - | underpower |
| 78 | 1 | sa-232 | new_topology | e88cfa8cadcb | screen_failed | S2 3 % S4 11 % S6 4 % | - | - | - | underpower |
| 78 | 2 | sa-233 | new_topology | 472e2ab8e33a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 78 | 3 | sa-234 | new_topology | 135e5663d644 | screen_failed | S2 3 % S4 13 % S6 5 % | - | - | - | underpower |
| 79 | 1 | sa-235 | new_topology | 449166ee199a | screen_failed | S2 0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 79 | 2 | sa-236 | new_topology | dd9cfb3fe92e | screen_failed | S2 3 % S4 11 % S6 4 % | - | - | - | underpower |
| 79 | 3 | sa-237 | new_topology | 53741d8599fe | screen_failed | S2 2 % S4 11 % S6 4 % | - | - | - | underpower |
| 80 | 1 | sa-238 | new_topology | 38ca43028e53 | screen_failed | S2 4 % S4 17 % S6 6 % | - | - | - | underpower |
| 80 | 2 | sa-239 | new_topology | 6295498a7247 | screen_failed | S2 4 % S4 16 % S6 6 % | - | - | - | underpower |
| 80 | 3 | sa-240 | new_topology | 5a31d4fe8069 | screen_failed | S2 3 % S4 11 % S6 5 % | - | - | - | underpower |
| 81 | 1 | sa-241 | new_topology | 046832da991d | screen_failed | S2 4 % S4 15 % S6 6 % | - | - | - | underpower |
| 81 | 2 | sa-242 | new_topology | 7ae4213a220f | screen_failed | S2 3 % S4 12 % S6 5 % | - | - | - | underpower |
| 81 | 3 | sa-243 | new_topology | c78ea5a3f5f9 | screen_failed | S2 3 % S4 11 % S6 5 % | - | - | - | underpower |
| 82 | 1 | sa-244 | new_topology | bffa81467f65 | screen_failed | S2 3 % S4 12 % S6 5 % | - | - | - | underpower |
| 82 | 2 | sa-245 | new_topology | 65f90ee22e9b | screen_failed | S2 3 % S4 10 % S6 9 % | - | - | - | underpower |
| 82 | 3 | sa-246 | new_topology | bc259d77cc6f | screen_failed | S2 3 % S4 11 % S6 4 % | - | - | - | underpower |
| 83 | 1 | sa-247 | new_topology | 8374ad995dac | screen_failed | S2 4 % S4 16 % S6 6 % | - | - | - | underpower |
| 83 | 2 | sa-248 | new_topology | bb43ad119a5c | screen_failed | S2 3 % S4 12 % S6 5 % | - | - | - | underpower |
| 83 | 3 | sa-249 | new_topology | a6d30a09efc8 | screen_failed | S2 1 % S4 4 % S6 2 % | - | - | - | underpower |
| 84 | 1 | sa-250 | new_topology | af6a629dafa1 | screen_failed | S2 3 % S4 12 % S6 5 % | - | - | - | underpower |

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

Reference on the screen (power delivered at 1.8 V vs need): S2 96 %, S4 -3 %, S6 141 %.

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
| S1 | 2.24 | 2.25 | 26.2 | 0.269 | 15.2 | 18.8 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S2 | 1.76 | 1.77 | 20.3 | - | 20.7 | 25.4 | **FAIL** | ok | **FAIL** | **FAIL** | ok |
| S3 | 5.68 | 5.72 | 84.4 | 0.0779 | 14.7 | 27.8 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 1.51 | 1.52 | 20.8 | - | 2.27 | 3.67 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| S5 | 2.26 | 2.28 | 43.5 | 0.318 | 10.9 | 14.9 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| S6 | 1.93 | 1.94 | 18.8 | 0.379 | 11.3 | 16.3 | ok | ok | ok | **FAIL** | **FAIL** |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 1.63 | 1.64 | 20.2 | - | 5.65 | 7.64 | **FAIL** | ok | **FAIL** | **FAIL** | **FAIL** |
| H2 | 2.41 | 2.42 | 23.9 | 0.203 | 26.4 | 31.4 | ok | ok | **FAIL** | **FAIL** | **FAIL** |
| H3 | 6.9 | 6.95 | 107 | 0.0633 | 4.77 | 24.1 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 1.55 | 1.56 | 25.4 | - | 12 | 27.9 | **FAIL** | ok | **FAIL** | **FAIL** | ok |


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
| search | S1 | ripple | 0.0262 | <= 0.02 | -0.31 |
| search | S1 | startup | 0.269 | <= 0.15 | -0.79 |
| search | S1 | settled | 0.022 | <= 0.01 | -1.20 |
| search | S2 | vout_min | 1.76 | >= 1.8 | -0.02 |
| search | S2 | ripple | 0.0203 | <= 0.02 | -0.02 |
| search | S2 | startup | not reached | <= 0.15 | -1.00 |
| search | S3 | vout_max | 5.72 | <= 3.6 | -0.59 |
| search | S3 | ripple | 0.0844 | <= 0.02 | -3.22 |
| search | S3 | settled | 0.103 | <= 0.01 | -9.29 |
| search | S4 | vout_min | 1.51 | >= 1.8 | -0.16 |
| search | S4 | ripple | 0.0208 | <= 0.02 | -0.04 |
| search | S4 | startup | not reached | <= 0.15 | -1.00 |
| search | S4 | settled | 0.024 | <= 0.01 | -1.40 |
| search | S5 | ripple | 0.0435 | <= 0.02 | -1.17 |
| search | S5 | startup | 0.318 | <= 0.15 | -1.12 |
| search | S5 | settled | 0.0439 | <= 0.01 | -3.39 |
| search | S6 | startup | 0.379 | <= 0.15 | -1.53 |
| search | S6 | settled | 0.0117 | <= 0.01 | -0.17 |
| heldout | H1 | vout_min | 1.63 | >= 1.8 | -0.09 |
| heldout | H1 | ripple | 0.0202 | <= 0.02 | -0.01 |
| heldout | H1 | startup | not reached | <= 0.15 | -1.00 |
| heldout | H1 | settled | 0.0199 | <= 0.01 | -0.99 |
| heldout | H2 | ripple | 0.0239 | <= 0.02 | -0.20 |
| heldout | H2 | startup | 0.203 | <= 0.15 | -0.35 |
| heldout | H2 | settled | 0.0155 | <= 0.01 | -0.55 |
| heldout | H3 | vout_max | 6.95 | <= 3.6 | -0.93 |
| heldout | H3 | ripple | 0.107 | <= 0.02 | -4.36 |
| heldout | H3 | settled | 0.136 | <= 0.01 | -12.57 |
| heldout | H4 | vout_min | 1.55 | >= 1.8 | -0.14 |
| heldout | H4 | ripple | 0.0254 | <= 0.02 | -0.27 |
| heldout | H4 | startup | not reached | <= 0.15 | -1.00 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2069 s |
| model calls | 84 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3173 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 13481 s |
| simulation wall time | 2062 s |
| screening simulations | 3003 |
| screening wall time | 1889 s |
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
