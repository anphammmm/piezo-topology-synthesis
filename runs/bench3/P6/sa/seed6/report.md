# Piezoelectric harvester topology synthesis: run report

Run folder: `runs/bench3/P6/sa/seed6`. Stop reason: **sim_budget**. Selected design: **c0048** (sa-107).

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
| 1 | 1 | sa-001 | new_topology | 835b235dec51 | screen_failed | S2 -255 % S4 -1192 % S6 -542 % | - | - | - | underpower |
| 1 | 2 | sa-002 | new_topology | eb3c5094776e | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 1 | 3 | sa-003 | new_topology | 977946b9a845 | screen_failed | S2 -221 % S4 -1035 % S6 -471 % | - | - | - | underpower |
| 2 | 1 | sa-004 | new_topology | e184ed04e917 | screen_failed | S2 -9 % S4 -44 % S6 -20 % | - | - | - | underpower |
| 2 | 2 | sa-005 | new_topology | 0a0eb3c00965 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 2 | 3 | sa-006 | new_topology | 5917f6f0bf50 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 3 | 1 | sa-007 | new_topology | 87addf1f50d5 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 3 | 2 | sa-008 | new_topology | c26405a2f755 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 3 | 3 | sa-009 | new_topology | a14f9874ef52 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 4 | 1 | sa-010 | new_topology | 1052630c0633 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 4 | 2 | sa-011 | new_topology | eb4894e1c902 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 4 | 3 | sa-012 | new_topology | 338eddc8bdd3 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 5 | 1 | sa-013 | new_topology | ddb20a78f28b | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 5 | 2 | sa-014 | new_topology | d9c7f0a6d0f9 | screen_failed | S2 -9 % S4 -44 % S6 -21 % | - | - | - | underpower |
| 5 | 3 | sa-015 | new_topology | 01ded98c9ecb | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 1 | sa-016 | new_topology | 947129c7cb6a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 2 | sa-017 | new_topology | e52e32ba46f3 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 6 | 3 | sa-018 | new_topology | f5b7fad8c986 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 1 | sa-019 | new_topology | 118e73b34824 | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 7 | 2 | sa-020 | new_topology | cbeeb722b7aa | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 7 | 3 | sa-021 | new_topology | e4f6d175481a | screen_failed | S2 -0 % S4 -0 % S6 -1 % | - | - | - | underpower |
| 8 | 1 | sa-022 | new_topology | d21f80d3b0c8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 8 | 2 | sa-023 | new_topology | d39ecc3f9c60 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 8 | 3 | sa-024 | new_topology | e5ca30d19fee | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 1 | sa-025 | new_topology | 45518eeb7b44 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 2 | sa-026 | new_topology | 3b64119efcfb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 9 | 3 | sa-027 | new_topology | 63636b1fa70a | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 1 | sa-028 | new_topology | 02299544634e | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 2 | sa-029 | new_topology | 9ee43e6dc21f | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 10 | 3 | sa-030 | new_topology | 1139a5e91bce | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 1 | sa-031 | new_topology | bfe8c74091c8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 2 | sa-032 | new_topology | bcc9b9572da8 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 11 | 3 | sa-033 | new_topology | fd7eeabc7f21 | screen_failed | S2 -1 % S4 -4 % S6 -30 % | - | - | - | underpower |
| 12 | 1 | sa-034 | new_topology | 9283a48a0e72 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 2 | sa-035 | new_topology | 57f58e55c2f0 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 12 | 3 | sa-036 | new_topology | e46f76c69aeb | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 1 | sa-037 | new_topology | 6d2def0d83b6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 13 | 2 | sa-038 | new_topology | b3c97c4d8111 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 13 | 3 | sa-039 | new_topology | 91fc09702786 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 1 | sa-040 | new_topology | b244f9835441 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 14 | 2 | sa-041 | new_topology | b291145fd7e3 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 14 | 3 | sa-042 | new_topology | d1b9b43f15e8 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 15 | 1 | sa-043 | new_topology | d2f70d48ad85 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 15 | 2 | sa-044 | new_topology | 6cae7ff78553 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 15 | 3 | sa-045 | new_topology | 9621f090109e | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 16 | 1 | sa-046 | new_topology | 03bf6a6d5ca1 | screen_failed | S2 -70 % S4 -211 % S6 -130 % | - | - | - | underpower |
| 16 | 2 | sa-047 | new_topology | 8653c7e26718 | screen_failed | S2 0 % S4 1 % S6 0 % | - | - | - | underpower |
| 16 | 3 | sa-048 | new_topology | 26815d9bacd5 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 17 | 1 | sa-049 | new_topology | 72366436e5e1 | screen_failed | S2 -5 % S4 -20 % S6 -10 % | - | - | - | underpower |
| 17 | 2 | sa-050 | new_topology | 5757dbf85326 | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 17 | 3 | sa-051 | new_topology | fb015721c33d | screen_failed | S2 -1 % S4 -3 % S6 -3 % | - | - | - | underpower |
| 18 | 1 | sa-052 | new_topology | ae0583562e57 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 18 | 2 | sa-053 | new_topology | 652caee2dacd | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 18 | 3 | sa-054 | new_topology | 72b413f91bca | screen_failed | S2 0 % S4 1 % S6 2 % | - | - | - | underpower |
| 19 | 1 | sa-055 | new_topology | e0e4ff4ea591 | screen_failed | S2 -1 % S4 -3 % S6 -0 % | - | - | - | underpower |
| 19 | 2 | sa-056 | new_topology | 4ddcc5e68c11 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 19 | 3 | sa-057 | new_topology | 59ab45244371 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 20 | 1 | sa-058 | new_topology | 3b61f8b94df7 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 20 | 2 | sa-059 | new_topology | b7f33c35d017 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 20 | 3 | sa-060 | new_topology | b0a4b6650f54 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 21 | 1 | sa-061 | new_topology | aed4c80a4e45 | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 21 | 2 | sa-062 | new_topology | 90342f713009 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 21 | 3 | sa-063 | new_topology | b40c2d4abbac | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 22 | 1 | sa-064 | new_topology | 6b0fe57d5a07 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 22 | 2 | sa-065 | new_topology | 1e84d3c9218b | screen_failed | S2 2 % S4 6 % S6 5 % | - | - | - | underpower |
| 22 | 3 | sa-066 | new_topology | 5b8a02a75fb7 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 23 | 1 | sa-067 | new_topology | e8867b1f85b1 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 23 | 2 | sa-068 | new_topology | 9e912587fe59 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 23 | 3 | sa-069 | new_topology | ab10d1353b9f | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 24 | 1 | sa-070 | new_topology | ab4b03e6612f | screen_failed | S2 1 % S4 1 % S6 1 % | - | - | - | underpower |
| 24 | 2 | sa-071 | new_topology | ac665f33e835 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 24 | 3 | sa-072 | new_topology | ac302bf67810 | screen_failed | S2 2 % S4 6 % S6 5 % | - | - | - | underpower |
| 25 | 1 | sa-073 | new_topology | a0290df76069 | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 25 | 2 | sa-074 | new_topology | f864fa0592c5 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 25 | 3 | sa-075 | new_topology | f1762730d6fc | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 26 | 1 | sa-076 | new_topology | e3b290694ad7 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 26 | 2 | sa-077 | new_topology | fcd9b7a6c96a | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 26 | 3 | sa-078 | new_topology | e481b60e1bbf | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 27 | 1 | sa-079 | new_topology | e7f36b9c056a | screen_failed | S2 -458481 % S4 -2146083 % S6 -975492 % | - | - | - | underpower |
| 27 | 2 | sa-080 | new_topology | 07d7c0365cb7 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 27 | 3 | sa-081 | new_topology | c633c8dbd03e | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 28 | 1 | sa-082 | new_topology | 280a656be51f | screen_failed | S2 3 % S4 9 % S6 6 % | - | - | - | underpower |
| 28 | 2 | sa-083 | new_topology | 8d0d3f37eee7 | screen_failed | S2 -7 % S4 -35 % S6 -14 % | - | - | - | underpower |
| 28 | 3 | sa-084 | new_topology | 78773f3e6510 | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 29 | 1 | sa-085 | new_topology | 707ba01d2bdb | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 29 | 2 | sa-086 | new_topology | 18627702c6ec | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 29 | 3 | sa-087 | new_topology | 724159042058 | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 1 | sa-088 | new_topology | 5a74faa06e1b | screen_failed | S2 -1 % S4 -2 % S6 -1 % | - | - | - | underpower |
| 30 | 2 | sa-089 | new_topology | 2feea741f61f | screen_failed | S2 -0 % S4 -1 % S6 -0 % | - | - | - | underpower |
| 30 | 3 | sa-090 | new_topology | acd2b60d504c | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 31 | 1 | sa-091 | new_topology | c8182cdc61e9 | screen_failed | S2 0 % S4 0 % S6 1 % | - | - | - | underpower |
| 31 | 2 | sa-092 | new_topology | 045855c81b3d | screen_failed | S2 -0 % S4 -1 % S6 -1 % | - | - | - | underpower |
| 31 | 3 | sa-093 | new_topology | a816dfe03715 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 32 | 1 | sa-094 | new_topology | 4cde1c0aeb77 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 32 | 2 | sa-095 | new_topology | c0fbc3d4aae1 | screen_failed | S2 3 % S4 11 % S6 6 % | - | - | - | underpower |
| 32 | 3 | sa-096 | new_topology | 015e6115e1ca | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 33 | 1 | sa-097 | new_topology | ebadb67b2f21 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 33 | 2 | sa-098 | new_topology | ba779c696a2d | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 33 | 3 | sa-099 | new_topology | 873695632f69 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 34 | 1 | sa-100 | new_topology | a2979aae0a7c | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 34 | 2 | sa-101 | new_topology | 04393b90a623 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 34 | 3 | sa-102 | new_topology | 93b7fb582831 | screen_failed | S2 3 % S4 10 % S6 6 % | - | - | - | underpower |
| 35 | 1 | sa-103 | new_topology | 40f74fce85ee | screen_failed | S2 1 % S4 2 % S6 1 % | - | - | - | underpower |
| 35 | 2 | sa-104 | new_topology | f4155d7fee35 | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 35 | 3 | sa-105 | new_topology | fda2721ef20c | screen_failed | S2 -1 % S4 -5 % S6 -2 % | - | - | - | underpower |
| 36 | 1 | sa-106 | new_topology | 427251fad397 | screen_failed | S2 3 % S4 8 % S6 5 % | - | - | - | underpower |
| 36 | 2 | sa-107 | new_topology | bf21a2a0375e | evaluated | S2 275 % S4 745 % S6 590 % | c0001 | 0/6 | 0.59 | overvoltage / ripple |
| 36 | 3 | sa-108 | new_topology | 7b74300ba1d7 | screen_failed | S2 3 % S4 10 % S6 5 % | - | - | - | underpower |
| 37 | 1 | sa-109 | new_topology | 5d07bda906b2 | evaluated | S2 276 % S4 748 % S6 593 % | c0010 | 0/6 | 0.82 | overvoltage / ripple |
| 37 | 2 | sa-110 | new_topology | 5e828f730df6 | screen_failed | S2 -0 % S4 -0 % S6 -0 % | - | - | - | underpower |
| 37 | 3 | sa-111 | new_topology | 654c5d5cceab | evaluated | S2 275 % S4 746 % S6 590 % | c0011 | 0/6 | 0.56 | overvoltage / ripple |
| 38 | 1 | sa-112 | new_topology | 4cf9e6421e73 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 38 | 2 | sa-113 | new_topology | e06589eaf2b9 | evaluated | S2 276 % S4 749 % S6 594 % | c0020 | 0/6 | 3.01 | overvoltage / ripple |
| 38 | 3 | sa-114 | new_topology | 976da40fcc3f | screen_failed | S2 -459725 % S4 -2151918 % S6 -978139 % | - | - | - | underpower |
| 39 | 1 | sa-115 | new_topology | ad7c70c67e3f | evaluated | S2 276 % S4 749 % S6 594 % | c0029 | 0/6 | 0.09 | overvoltage / ripple |
| 39 | 2 | sa-116 | new_topology | 8c3b7c074fa2 | screen_failed | S2 -31872 % S4 -149691 % S6 -67808 % | - | - | - | underpower |
| 39 | 3 | sa-117 | new_topology | e332bc8ab248 | evaluated | S2 275 % S4 746 % S6 591 % | c0030 | 0/6 | 0.50 | overvoltage / ripple |
| 40 | 1 | sa-118 | new_topology | f0590938d035 | evaluated | S2 275 % S4 745 % S6 590 % | c0039 | 0/6 | 0.59 | overvoltage / ripple |
| 40 | 2 | sa-119 | new_topology | df8d4a244c41 | evaluated | S2 271 % S4 735 % S6 579 % | c0040 | 0/6 | 0.18 | overvoltage / ripple |
| 40 | 3 | sa-120 | new_topology | 36ed35f303bb | screen_failed | S2 2 % S4 5 % S6 3 % | - | - | - | underpower |
| 41 | 1 | sa-121 | new_topology | 97052f75c076 | evaluated | S2 276 % S4 749 % S6 593 % | c0049 | 0/6 | 1.53 | overvoltage / ripple |
| 41 | 2 | sa-122 | new_topology | be319ddef949 | evaluated | S2 275 % S4 745 % S6 591 % | c0050 | 0/6 | 2.79 | overvoltage / ripple |
| 41 | 3 | sa-123 | new_topology | bd2e980cf7aa | evaluated | S2 262 % S4 683 % S6 554 % | c0051 | 0/6 | 2.48 | overvoltage / ripple |
| 42 | 1 | sa-124 | new_topology | 801b97c7c2eb | evaluated | S2 276 % S4 749 % S6 593 % | c0060 | 0/6 | 2.69 | overvoltage / ripple |
| 42 | 2 | sa-125 | new_topology | 6cc39670a24e | evaluated | S2 276 % S4 749 % S6 593 % | c0061 | 0/6 | 3.57 | underpower / overvoltage / ripple |
| 42 | 3 | sa-126 | new_topology | ddd891cd1036 | evaluated | S2 276 % S4 747 % S6 592 % | c0062 | 0/6 | 0.84 | overvoltage / ripple |
| 43 | 1 | sa-127 | new_topology | dc906be1a5f4 | evaluated | S2 313 % S4 919 % S6 665 % | c0071 | 0/6 | 2.12 | overvoltage / ripple |
| 43 | 2 | sa-128 | new_topology | ee7c0261a427 | evaluated | S2 145 % S4 135 % S6 260 % | c0072 | 0/6 | 0.22 | overvoltage / ripple |
| 43 | 3 | sa-129 | new_topology | dd07ee062f80 | evaluated | S2 288 % S4 805 % S6 621 % | c0073 | 0/6 | 1.21 | overvoltage / ripple |
| 44 | 1 | sa-130 | new_topology | b35d9ed68bb7 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 44 | 2 | sa-131 | new_topology | f2a4bd60e9a8 | evaluated | S2 276 % S4 748 % S6 592 % | c0082 | 0/6 | 3.01 | overvoltage / ripple |
| 44 | 3 | sa-132 | new_topology | 09adfe0c0817 | screen_failed | S2 0 % S4 0 % S6 0 % | - | - | - | underpower |
| 45 | 1 | sa-133 | new_topology | 43ee1cd4f9b5 | evaluated | S2 243 % S4 597 % S6 517 % | c0091 | 0/6 | -0.06 | overvoltage / ripple |
| 45 | 2 | sa-134 | new_topology | a13b39626ab0 | evaluated | S2 276 % S4 749 % S6 593 % | c0092 | 0/6 | 0.10 | overvoltage / ripple |
| 45 | 3 | sa-135 | new_topology | 5d97709ae6a6 | evaluated | S2 263 % S4 687 % S6 556 % | c0093 | 0/6 | 0.88 | overvoltage / ripple |
| 46 | 1 | sa-136 | new_topology | 8eecea598155 | evaluated | S2 288 % S4 804 % S6 621 % | c0102 | 0/6 | 0.43 | overvoltage / ripple |
| 46 | 2 | sa-137 | new_topology | 26b29827d703 | evaluated | S2 315 % S4 923 % S6 669 % | c0103 | 0/6 | 0.94 | overvoltage / ripple |
| 46 | 3 | sa-138 | new_topology | 0c5b29015ff4 | evaluated | S2 294 % S4 833 % S6 629 % | c0104 | 0/6 | 0.68 | overvoltage / ripple |
| 47 | 1 | sa-139 | new_topology | e30f48e6ea3c | evaluated | S2 269 % S4 716 % S6 582 % | c0113 | 0/6 | 2.89 | overvoltage / ripple |
| 47 | 2 | sa-140 | new_topology | 4ef8b8b275ff | screen_failed | S2 -3 % S4 -12 % S6 -7 % | - | - | - | underpower |
| 47 | 3 | sa-141 | new_topology | e7e3162f9897 | evaluated | S2 276 % S4 747 % S6 592 % | c0114 | 0/6 | 0.15 | overvoltage / ripple |
| 48 | 1 | sa-142 | new_topology | b4b4959d20d7 | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 48 | 2 | sa-143 | new_topology | ed062696807f | screen_failed | S2 3 % S4 9 % S6 5 % | - | - | - | underpower |
| 48 | 3 | sa-144 | new_topology | 4e944be63d98 | evaluated | S2 276 % S4 749 % S6 594 % | c0123 | 0/6 | 0.19 | overvoltage / ripple |
| 49 | 1 | sa-145 | new_topology | 5f6a6ac1836f | evaluated | S2 275 % S4 746 % S6 591 % | c0132 | 0/6 | 2.82 | overvoltage / ripple |
| 49 | 2 | sa-146 | new_topology | 2db3baed272d | screen_failed | S2 3 % S4 10 % S6 7 % | - | - | - | underpower |
| 49 | 3 | sa-147 | new_topology | 66e9d6b698b1 | evaluated | S2 295 % S4 834 % S6 629 % | c0133 | 0/6 | 3.08 | overvoltage / ripple |
| 50 | 1 | sa-148 | new_topology | 11403c0b8b38 | evaluated | S2 276 % S4 750 % S6 594 % | c0142 | 0/6 | 1.44 | overvoltage / ripple |
| 50 | 2 | sa-149 | new_topology | fa14a4d46e2d | screen_failed | S2 -3 % S4 -10 % S6 -7 % | - | - | - | underpower |
| 50 | 3 | sa-150 | new_topology | 535a3277b25b | evaluated | S2 276 % S4 747 % S6 592 % | c0143 | 0/6 | 2.58 | overvoltage / ripple |
| 51 | 1 | sa-151 | new_topology | 2bba7dfc4d5d | evaluated | S2 276 % S4 747 % S6 592 % | c0152 | 0/6 | 3.03 | overvoltage / ripple |
| 51 | 2 | sa-152 | new_topology | 929b3efbd610 | screen_failed | S2 68 % S4 8 % S6 81 % | - | - | - | underpower |
| 51 | 3 | sa-153 | new_topology | 5246398238d7 | evaluated | S2 80 % S4 259 % S6 172 % | c0153 | 0/6 | -5.67 | pinned / underpower |
| 52 | 1 | sa-154 | new_topology | 209d1f5d1f7e | evaluated | S2 295 % S4 835 % S6 630 % | c0162 | 0/6 | 0.62 | overvoltage / ripple |
| 52 | 2 | sa-155 | new_topology | 618771783c79 | evaluated | S2 276 % S4 747 % S6 592 % | c0163 | 0/6 | 7.90 | underpower / overvoltage / not_settled / ripple |
| 52 | 3 | sa-156 | new_topology | d1ee96336b5a | evaluated | S2 269 % S4 716 % S6 583 % | c0164 | 0/6 | 2.85 | overvoltage / ripple |
| 53 | 1 | sa-157 | new_topology | 9ba2732b43de | evaluated | S2 276 % S4 747 % S6 592 % | c0173 | 0/6 | 2.71 | overvoltage / ripple |
| 53 | 2 | sa-158 | new_topology | 0e6a8ae2353f | evaluated | S2 276 % S4 748 % S6 593 % | c0174 | 0/6 | 0.52 | overvoltage / ripple |
| 53 | 3 | sa-159 | new_topology | 368ece6b56a9 | evaluated | S2 276 % S4 749 % S6 594 % | c0175 | 0/6 | 2.89 | overvoltage / ripple |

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

Reference on the screen (power delivered at 2.5 V vs need): S2 138 %, S4 -8 %, S6 63 %.

## Value sizing

| structure (first evaluation) | name | evaluations | start score | best score | best candidate | conditions passed |
|---|---|---|---|---|---|---|
| c0001 | sa-107 | 48 | 0.59 | 25.91 | c0048 | 1/6 |
| c0061 | sa-125 | 48 | 3.57 | 13.27 | c0121 | 0/6 |
| c0020 | sa-113 | 48 | 3.01 | 15.65 | c0178 | 0/6 |

184 designs evaluated on the search conditions, 39 distinct structures (excluding the reference).

## Selected design

**c0048**: sa-107 (origin size, topology bf21a2a0375e)

```
C1 C n1 pzp 2.5e-05
D1 D 0 n7 DSI
C2 C n7 out 1.43e-09
D2 D n1 out DSCH
D3 D 0 n6 DSI
D4 D 0 n3 DZ33
C3 C out 0 3.7e-07
D5 D n3 pzn DSI
L1 L n4 n2 0.00327
D6 D n2 n8 DSI
D7 D n6 n4 DSI
R1 R 0 pzn 806
L2 L n4 n2 1e-05
R2 R pzp n5 6.51
D8 D n8 n5 DSI
```

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 3.71 | 3.79 | 146 | 0.105 | 13.8 | 21.6 | ok | **FAIL** | **FAIL** | ok | ok |
| S2 | 2.82 | 2.95 | 224 | 0.14 | 16.9 | 29.9 | ok | ok | **FAIL** | ok | ok |
| S3 | 10.8 | 10.8 | 111 | 0.0233 | 24.8 | 33.6 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| S4 | 2.55 | 2.57 | 48.1 | 0.392 | 2.96 | 5.21 | ok | ok | ok | ok | ok |
| S5 | 3.45 | 3.53 | 173 | 0.141 | 11.9 | 15.4 | ok | ok | **FAIL** | ok | ok |
| S6 | 3.26 | 3.34 | 154 | 0.108 | 10.6 | 17.6 | ok | ok | **FAIL** | ok | ok |

## Held-out check

Selected design:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 3.23 | 3.27 | 86.7 | 0.141 | 6.96 | 11.3 | ok | ok | **FAIL** | ok | ok |
| H2 | 4.01 | 4.12 | 196 | 0.0765 | 23.6 | 36.8 | ok | **FAIL** | **FAIL** | ok | ok |
| H3 | 12.8 | 12.8 | 83.7 | 0.0218 | 16.4 | 25.5 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 3.24 | 3.4 | 310 | 0.107 | 15.4 | 31.3 | ok | ok | **FAIL** | ok | ok |

Reference:

| cond | Vavg V | Vmax V | ripple mV | t_up s | P_load uW | P_ext uW | vout_min | vout_max | ripple | startup | settled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H1 | 2.4 | 2.42 | 27.4 | - | 3.85 | 6.18 | **FAIL** | ok | ok | **FAIL** | **FAIL** |
| H2 | 3.26 | 3.27 | 37.1 | 0.248 | 15.6 | 20 | ok | ok | ok | ok | **FAIL** |
| H3 | 7.24 | 7.28 | 82.1 | 0.0804 | 5.24 | 21.2 | ok | **FAIL** | **FAIL** | ok | **FAIL** |
| H4 | 2.29 | 2.32 | 44.9 | - | 7.75 | 30.2 | **FAIL** | ok | ok | **FAIL** | **FAIL** |

## Robustness

Monte Carlo on c0048: 16 samples, values drawn uniformly within R +/-5 %, C +/-20 %, L +/-10 %, switch on-time +/-5 %, switch timing +/-2 % of a period. **0 %** of samples meet every criterion on every condition.

| condition | samples passing |
|---|---|
| S1 | 0 % |
| S2 | 0 % |
| S3 | 0 % |
| S4 | 19 % |
| S5 | 0 % |
| S6 | 0 % |
| H1 | 0 % |
| H2 | 0 % |
| H3 | 0 % |
| H4 | 0 % |

## Unmet requirements

| set | condition | criterion | measured | requirement | margin |
|---|---|---|---|---|---|
| search | S1 | vout_max | 3.79 | <= 3.6 | -0.05 |
| search | S1 | ripple | 0.146 | <= 0.05 | -1.93 |
| search | S2 | ripple | 0.224 | <= 0.05 | -3.48 |
| search | S3 | vout_max | 10.8 | <= 3.6 | -2.01 |
| search | S3 | ripple | 0.111 | <= 0.05 | -1.22 |
| search | S3 | settled | 0.028 | <= 0.02 | -0.40 |
| search | S5 | ripple | 0.173 | <= 0.05 | -2.45 |
| search | S6 | ripple | 0.154 | <= 0.05 | -2.08 |
| heldout | H1 | ripple | 0.0867 | <= 0.05 | -0.73 |
| heldout | H2 | vout_max | 4.12 | <= 3.6 | -0.14 |
| heldout | H2 | ripple | 0.196 | <= 0.05 | -2.92 |
| heldout | H3 | vout_max | 12.8 | <= 3.6 | -2.57 |
| heldout | H3 | ripple | 0.0837 | <= 0.05 | -0.67 |
| heldout | H3 | settled | 0.0467 | <= 0.02 | -1.34 |
| heldout | H4 | ripple | 0.31 | <= 0.05 | -5.20 |

## Stop reason

**sim_budget**: the simulation budget was used up.
Spec met on search conditions: **False**; on all conditions including held-out: **False**.

## Time and tokens

| quantity | value |
|---|---|
| wall time | 2915 s |
| model calls | 54 |
| time in model calls | 0 s |
| prompt tokens | 0 |
| completion tokens | 0 |
| of which reasoning tokens | not reported |
| simulations run | 3183 |
| cache hits (not re-simulated) | 0 |
| simulator time (sum over parallel runs) | 19593 s |
| simulation wall time | 2911 s |
| screening simulations | 1911 |
| screening wall time | 1280 s |
| value sizing wall time | 1051 s |
| designs proposed / invalid / duplicate | 159 / 0 / 0 |
| structures / passed the screen | 159 / 39 |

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
